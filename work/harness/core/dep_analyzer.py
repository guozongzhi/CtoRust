"""通用 C/C++ 依赖分析器。

不绑定任何特定项目：接受任意源码根目录，自动扫描 *.c/*.cpp/*.h/*.hpp 文件。
对外暴露纯函数 API；MCP server (server.py) 在此基础上加 JSON-RPC 协议。
"""

from __future__ import annotations

import json
import re
from collections import defaultdict, deque
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Iterable

# ---------------- 正则 ----------------

INCLUDE_RE = re.compile(r'^\s*#include\s+[<"]([^">]+)[">]', re.MULTILINE)
CLASS_RE = re.compile(
    r'^\s*(?:template\s*<[^>]*>\s*)?class\s+(\w+)\s*(?::\s*(?:public|protected|private)\s+(\w+))?',
    re.MULTILINE,
)
STRUCT_RE = re.compile(r'^\s*(?:template\s*<[^>]*>\s*)?struct\s+(\w+)', re.MULTILINE)
ENUM_RE = re.compile(r'^\s*enum\s+(?:class\s+)?(\w+)', re.MULTILINE)

FUNC_SIG_RE = re.compile(
    r'''
    ^[ \t]*
    (?:template\s*<[^>]*>\s*)?
    (?:virtual\s+|static\s+|inline\s+|explicit\s+|constexpr\s+)*
    (?P<ret>[\w:][\w:\s\*&<>,]*?)
    (?P<qual>[a-zA-Z_]\w*(?:::[a-zA-Z_]\w*)*::)?
    (?P<name>\w+)
    \s*\(
        (?P<params>[^()]*(?:\([^()]*\)[^()]*)*)
    \)
    \s*
    (?:const\b\s*)?
    (?:noexcept\b\s*)?
    (?:override\b\s*)?
    (?:=\s*0\s*)?
    (?:=\s*default\s*)?
    (?P<terminator>[{;])
    ''',
    re.MULTILINE | re.VERBOSE,
)

FUNC_REJECT_RET = {
    "if", "for", "while", "switch", "return", "do", "case", "default",
    "sizeof", "typedef", "using", "namespace",
}
FUNC_REJECT_NAME = {
    "if", "for", "while", "switch", "return", "do", "case",
    "sizeof", "typedef", "using", "namespace", "class", "struct",
    "enum", "public", "private", "protected", "friend", "template",
    "const", "static", "virtual", "explicit", "inline",
}

# 默认源码文件后缀
DEFAULT_EXTS = {".c", ".cpp", ".cc", ".cxx", ".h", ".hpp", ".hxx", ".hh"}


# ---------------- 数据类 ----------------

@dataclass
class FileAnalysis:
    path: str
    lines: int
    includes: list[str] = field(default_factory=list)  # 相对 src_root 的依赖路径
    classes: list[dict] = field(default_factory=list)
    structs: list[str] = field(default_factory=list)
    enums: list[str] = field(default_factory=list)
    free_functions: list[dict] = field(default_factory=list)


@dataclass
class DepGraph:
    nodes: list[FileAnalysis]
    edges: dict[str, list[str]]   # path -> [direct_dep_paths]
    reverse: dict[str, list[str]]  # path -> [dependents]
    topo_order: list[str]
    stats: dict
    modules: dict[str, list[str]] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "stats": self.stats,
            "modules": self.modules,
            "topo_order": self.topo_order,
            "nodes": [asdict(n) for n in self.nodes],
            "edges": self.edges,
        }


# ---------------- 工具函数 ----------------

def strip_comments(src: str) -> str:
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.DOTALL)
    src = re.sub(r"//[^\n]*", "", src)
    return src


def strip_function_bodies(src: str) -> str:
    """智能剥离函数体，保留类/命名空间/struct 体的花括号。"""
    out: list[str] = []
    paren_depth = 0
    in_body = 0
    in_str = False
    str_ch = '\0'
    i = 0
    n = len(src)
    while i < n:
        ch = src[i]
        if in_str:
            out.append(ch)
            if ch == '\\' and i + 1 < n:
                out.append(src[i + 1]); i += 2; continue
            if ch == str_ch:
                in_str = False
            i += 1; continue
        if ch in ('"', "'"):
            in_str = True; str_ch = ch
            out.append(ch); i += 1; continue
        if in_body > 0:
            if ch == '{': in_body += 1
            elif ch == '}':
                in_body -= 1
                if in_body == 0:
                    out.append(' ')
            i += 1; continue
        if ch == '(':
            paren_depth += 1
        elif ch == ')':
            paren_depth -= 1
        elif ch == ';' and paren_depth == 0:
            out.append(ch); i += 1; continue
        elif ch == '{' and paren_depth == 0:
            j = i - 1
            while j >= 0 and src[j] in ' \t\n\r':
                j -= 1
            if j >= 0 and src[j] == ')':
                between = src[i - (i - 1 - j):i]
                if re.match(r'^[\s\w]*$', between) and not re.search(
                    r'\b(class|struct|enum|union|namespace)\b', between
                ):
                    in_body = 1
                    out.append(';')
                    i += 1; continue
            out.append(ch); i += 1; continue
        out.append(ch); i += 1
    return ''.join(out)


def find_balanced_brace(src: str, open_pos: int) -> int | None:
    depth = 0; i = open_pos; in_str = False; str_ch = '\0'
    while i < len(src):
        ch = src[i]
        if in_str:
            if ch == '\\': i += 2; continue
            if ch == str_ch: in_str = False
            i += 1; continue
        if ch in ('"', "'"):
            in_str = True; str_ch = ch; i += 1; continue
        if ch == '{': depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0: return i
        i += 1
    return None


def extract_class_body(text: str, start: int) -> tuple[int, int]:
    i = start
    while i < len(text) and text[i] != '{' and text[i] != ';':
        i += 1
    if i >= len(text) or text[i] == ';':
        return -1, -1
    end = find_balanced_brace(text, i)
    return -1, -1 if end is None else (i, end + 1)


def resolve_include(include_path: str, current_file: str, src_root: Path) -> str | None:
    """将 #include 的相对路径解析为相对 src_root 的路径。"""
    if include_path.startswith("<"):
        return None
    src_root_resolved = src_root.resolve()
    if "/" not in include_path:
        # 同目录优先，然后 src_root 根
        current = Path(current_file).parent
        for cand_dir in (current, Path(".")):
            for ext in ("", ".hpp", ".cpp", ".h", ".cc", ".c"):
                p = (src_root / cand_dir / (include_path + ext)).resolve()
                if p.exists():
                    try:
                        return str(p.relative_to(src_root_resolved))
                    except ValueError:
                        # 跨 src_root 的依赖（外部库），不计入图
                        return None
    else:
        # 相对路径
        for ext in ("", ".hpp", ".cpp", ".h", ".cc", ".c"):
            p = (src_root / (include_path + ext)).resolve()
            if p.exists():
                try:
                    return str(p.relative_to(src_root_resolved))
                except ValueError:
                    return None
    return None


def is_valid_func_sig(ret: str, name: str, params: str, terminator: str) -> bool:
    if not ret or not name: return False
    if name in FUNC_REJECT_NAME or ret.strip() in FUNC_REJECT_RET: return False
    if not (name[0].isalpha() or name[0] == '_'): return False
    if len(ret) > 200: return False
    return True


# ---------------- 核心分析函数 ----------------

def analyze_file(file_path: str, src_root: Path) -> FileAnalysis:
    """分析单个文件。file_path 相对 src_root。"""
    full = src_root / file_path
    if not full.exists():
        return FileAnalysis(path=file_path, lines=0)

    raw = full.read_text(errors="replace")
    text = strip_comments(raw)
    decls = strip_function_bodies(text)

    includes: list[str] = []
    for m in INCLUDE_RE.finditer(text):
        resolved = resolve_include(m.group(1), file_path, src_root)
        if resolved:
            includes.append(resolved)

    classes: list[dict] = []
    for m in CLASS_RE.finditer(decls):
        cls_name = m.group(1)
        if cls_name in FUNC_REJECT_NAME:
            continue
        base = m.group(2)
        body_start, body_end = extract_class_body(decls, m.end())
        methods: list[dict] = []
        if body_start >= 0:
            body = decls[body_start:body_end]
            current_vis = "public"
            for fm in FUNC_SIG_RE.finditer(body):
                ret = fm.group("ret").strip()
                qual = (fm.group("qual") or "").strip()
                name = fm.group("name")
                params = fm.group("params").strip()
                if not is_valid_func_sig(ret, name, params, fm.group("terminator")):
                    continue
                ret_display = f"{ret} {qual}".strip() if qual else ret
                prefix = body[: fm.start()]
                last_public = prefix.rfind("public:")
                last_private = prefix.rfind("private:")
                last_protected = prefix.rfind("protected:")
                if max(last_public, last_private, last_protected) >= 0:
                    which = max(
                        (last_public, "public"),
                        (last_private, "private"),
                        (last_protected, "protected"),
                        key=lambda x: x[0],
                    )[1]
                    current_vis = which
                methods.append({
                    "name": name,
                    "signature": f"{ret_display} {name}({params})",
                    "visibility": current_vis,
                })
        classes.append({
            "name": cls_name,
            "base_classes": [base] if base else [],
            "methods": methods,
        })

    # 自由函数：移除所有类体后再匹配
    decls_no_class_bodies = decls
    for m in CLASS_RE.finditer(decls):
        body_start, body_end = extract_class_body(decls, m.end())
        if body_start >= 0:
            decls_no_class_bodies = (
                decls_no_class_bodies[:body_start] + " {} " + decls_no_class_bodies[body_end:]
            )

    structs = [m.group(1) for m in STRUCT_RE.finditer(decls_no_class_bodies)]
    enums = [m.group(1) for m in ENUM_RE.finditer(decls_no_class_bodies)]

    free_functions: list[dict] = []
    seen: set[str] = set()
    class_names = {c["name"] for c in classes}
    for fm in FUNC_SIG_RE.finditer(decls_no_class_bodies):
        ret = fm.group("ret").strip()
        qual = (fm.group("qual") or "").strip()
        name = fm.group("name")
        params = fm.group("params").strip()
        if not is_valid_func_sig(ret, name, params, fm.group("terminator")):
            continue
        if name in class_names:
            continue
        ret_display = f"{ret} {qual}".strip() if qual else ret
        key = f"{name}({params})"
        if key in seen:
            continue
        seen.add(key)
        free_functions.append({"name": name, "signature": f"{ret_display} {name}({params})"})

    return FileAnalysis(
        path=file_path,
        lines=len(raw.splitlines()),
        includes=includes,
        classes=classes,
        structs=structs,
        enums=enums,
        free_functions=free_functions,
    )


def scan_directory(src_root: Path, exts: set[str] | None = None) -> list[str]:
    """扫描 src_root，返回所有匹配扩展名的文件相对路径。"""
    exts = exts or DEFAULT_EXTS
    files = []
    for p in sorted(src_root.rglob("*")):
        if p.is_file() and p.suffix in exts:
            files.append(str(p.relative_to(src_root)))
    return files


def build_dep_graph(
    src_root: Path,
    files: list[str] | None = None,
    modules: dict[str, list[str]] | None = None,
) -> DepGraph:
    """构建完整依赖图。"""
    if files is None:
        files = scan_directory(src_root)
    src_root = src_root.resolve()

    analyses: list[FileAnalysis] = []
    for f in files:
        analyses.append(analyze_file(f, src_root))

    nodes_by_path = {n.path: n for n in analyses}

    edges: dict[str, list[str]] = {}
    reverse: dict[str, list[str]] = defaultdict(list)
    for n in analyses:
        direct = [inc for inc in n.includes if inc in nodes_by_path]
        edges[n.path] = direct
        for d in direct:
            reverse[d].append(n.path)

    for n in analyses:
        n.includes = [i for i in n.includes if i in nodes_by_path]

    in_degree = {p: len(set(edges.get(p, []))) for p in nodes_by_path}
    queue: deque[str] = deque([p for p, d in in_degree.items() if d == 0])
    topo: list[str] = []
    while queue:
        cur = queue.popleft()
        topo.append(cur)
        for dep in reverse.get(cur, []):
            in_degree[dep] -= 1
            if in_degree[dep] == 0:
                queue.append(dep)

    if len(topo) != len(nodes_by_path):
        remaining = [p for p in nodes_by_path if p not in topo]
        topo.extend(remaining)

    depth_cache: dict[str, int] = {}
    def depth_of(path: str, seen: set | None = None) -> int:
        if path in depth_cache: return depth_cache[path]
        seen = seen or set()
        if path in seen: return 0
        seen = seen | {path}
        deps = [d for d in edges.get(path, []) if d in nodes_by_path]
        if not deps:
            depth_cache[path] = 0; return 0
        d = 1 + max((depth_of(x, seen) for x in deps), default=0)
        depth_cache[path] = d; return d

    max_depth = max((depth_of(p) for p in nodes_by_path), default=0)

    stats = {
        "total_files": len([f for f in files if f.endswith(('.cpp', '.cc', '.cxx', '.c'))]),
        "total_nodes": len(files),
        "total_deps": sum(len(edges.get(p, [])) for p in nodes_by_path),
        "max_depth": max_depth,
    }

    final_modules = {}
    if modules:
        for name, mfiles in modules.items():
            final_modules[name] = [f for f in mfiles if f in nodes_by_path]

    return DepGraph(
        nodes=analyses,
        edges=edges,
        reverse=dict(reverse),
        topo_order=topo,
        stats=stats,
        modules=final_modules,
    )


# ---------------- 并行调度 ----------------

def topo_levels(graph: DepGraph) -> list[list[str]]:
    """把拓扑序分层：同一层的文件互不依赖，可以并行处理。

    Returns:
        list[level]，level[i] 是第 i 层（无依赖、可以同时翻译）的文件列表。
    """
    in_deg: dict[str, int] = {
        p: len(set(graph.edges.get(p, []))) for p in [n.path for n in graph.nodes]
    }
    levels: list[list[str]] = []
    remaining = set(in_deg.keys())
    while remaining:
        ready = sorted(p for p in remaining if in_deg[p] == 0)
        if not ready:
            # 有循环依赖
            ready = sorted(remaining)
        levels.append(ready)
        for r in ready:
            remaining.discard(r)
        for n in remaining:
            for d in graph.edges.get(n, []):
                if d in {r for r in ready}:
                    in_deg[n] -= 1
    return levels


def make_interface_markdown(analysis: FileAnalysis, dep_interfaces: dict[str, str] | None = None) -> str:
    """生成单个文件的接口摘要 Markdown。"""
    md = [f"# {analysis.path} 接口摘要\n"]
    if analysis.classes:
        md.append("## 类\n")
        for cls in analysis.classes:
            bases = f" : public {', '.join(cls['base_classes'])}" if cls['base_classes'] else ""
            md.append(f"### class {cls['name']}{bases}\n")
            if cls["methods"]:
                md.append("| 方法签名 | 可见性 |\n|---------|--------|")
                for m in cls["methods"]:
                    md.append(f"| `{m['signature']}` | {m['visibility']} |")
                md.append("")
    if analysis.structs:
        md.append("## Struct\n")
        for s in analysis.structs:
            md.append(f"- `{s}`")
        md.append("")
    if analysis.enums:
        md.append("## Enum\n")
        for e in analysis.enums:
            md.append(f"- `{e}`")
        md.append("")
    if analysis.free_functions:
        md.append("## 自由函数\n")
        for f in analysis.free_functions:
            md.append(f"- `{f['signature']}`")
        md.append("")
    if analysis.includes:
        md.append("## 依赖\n")
        for inc in analysis.includes:
            md.append(f"- `{inc}`")
        md.append("")
    return "\n".join(md)
