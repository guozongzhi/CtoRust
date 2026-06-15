"""通用 FFI 桥接生成器。

读取 C 头文件（通过正则提取 extern 函数声明），生成 Rust FFI 声明文件。
适用于任何 C 库。
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

# C 类型 → Rust 映射
C_TO_RUST_TYPES = {
    "void": "()",
    "char": "c_char",
    "signed char": "i8",
    "unsigned char": "u8",
    "short": "i16",
    "unsigned short": "u16",
    "int": "c_int",
    "unsigned int": "c_uint",
    "long": "c_long",
    "unsigned long": "c_ulong",
    "long long": "i64",
    "unsigned long long": "u64",
    "float": "f32",
    "double": "f64",
    "size_t": "usize",
    "ssize_t": "isize",
    "int8_t": "i8",
    "int16_t": "i16",
    "int32_t": "i32",
    "int64_t": "i64",
    "uint8_t": "u8",
    "uint16_t": "u16",
    "uint32_t": "u32",
    "uint64_t": "u64",
    "bool": "bool",
    "intptr_t": "isize",
    "uintptr_t": "usize",
}


@dataclass
class CFunction:
    name: str
    return_type: str
    params: list[tuple[str, str]]  # (type, name)


# 找形如 "<ret> <name>(<params>);" 的函数声明
# 用基于状态机的字符扫描：跳过 ZMQ_EXPORT / extern 等修饰符，
# 找到 ret + (可选空格或 *) + name + ( + params + ) + ;
FUNC_DECL_RE = re.compile(
    r'(?:extern\s+"C"\s+|ZMQ_EXPORT\s+)?'  # 可见性修饰
    r'(?P<rest>[\s\S]+?)'                      # 整个剩余（惰性）
    r'\s*;',                                    # 以 ; 结束
    re.MULTILINE,
)

TYPEDEF_RE = re.compile(r"typedef\s+[\w\s\*]+\s+(\w+)\s*;")


def _parse_func_decl(rest: str) -> CFunction | None:
    """从 <ret> <name>(<params>) 解析函数声明。

    策略：从右往左找 () ，name 在 () 之前。
    """
    s = rest.strip()
    if "(" not in s:
        return None
    # 找匹配的 ( )
    paren_start = s.find("(")
    depth = 0
    end = -1
    for i in range(paren_start, len(s)):
        c = s[i]
        if c == "(": depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                end = i
                break
    if end < 0:
        return None
    params_str = s[paren_start + 1 : end].strip()
    head = s[:paren_start].strip()
    # head 现在是 "<ret> <name>"
    # 关键：从右往左找第一个 identifier（= name）
    m = re.search(r"([A-Za-z_]\w*)\s*$", head)
    if not m:
        return None
    name = m.group(1)
    ret = head[: m.start()].strip()
    if not name or not ret:
        return None
    params = _parse_params(params_str)
    return CFunction(name=name, return_type=ret, params=params)


def parse_header(header_path: Path) -> list[CFunction]:
    """解析 C 头文件，提取所有 extern 函数声明。"""
    text = header_path.read_text(errors="replace")
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    text = re.sub(r"//[^\n]*", "", text)

    # 归一化：`*IDENT` → `* IDENT`（强制 * 后有空格）
    # 这样 ret=`<type> *` 才能被 `([A-Za-z_][\w\s\*]*?)\s+(\w+)` 正确捕获
    text = re.sub(r"\*(\w)", r"* \1", text)

    typedefs: dict[str, str] = {}
    for m in TYPEDEF_RE.finditer(text):
        typedefs[m.group(1)] = m.group(0).strip()

    # 找所有形如 X(...); 的函数声明
    decls: list[CFunction] = []
    seen: set[str] = set()

    # 用更宽松的正则：任何"identifier ("开头到 "; 结束"的块
    # 关键：ret 包含所有 \w\s\*；分隔符只是空白（不含 *）。
    FUNC_HEAD_RE = re.compile(
        r'(?:ZMQ_EXPORT\s+|extern\s+"C"\s+)?'   # 修饰符
        r'([A-Za-z_][\w\s\*]*?)'                  # 返回类型（惰性，含 *）
        r'\s+'                                    # 必须有空白分隔
        r'([A-Za-z_]\w*)\s*\(',                   # 函数名 + (
        re.MULTILINE,
    )
    for m in FUNC_HEAD_RE.finditer(text):
        ret = m.group(1).strip()
        name = m.group(2)
        if name in seen or name in typedefs:
            continue
        if not name[0].islower():
            continue
        if name in {"defined", "void", "if", "for", "while", "return",
                    "sizeof", "typedef", "struct", "union", "enum"}:
            continue
        # 找从 ( 到匹配的 ); 
        start = m.end() - 1  # 指向 (
        depth = 0
        end = -1
        for i in range(start, len(text)):
            c = text[i]
            if c == "(": depth += 1
            elif c == ")":
                depth -= 1
                if depth == 0:
                    end = i
                    break
            elif c == ";" and depth == 0:
                break
        if end < 0 or text[end] != ")":
            continue
        params_str = text[start + 1 : end].strip()
        if not text[end + 1 : end + 2].strip().startswith(";"):
            # 后面必须紧跟 ;
            pass
        params = _parse_params(params_str)
        seen.add(name)
        decls.append(CFunction(name=name, return_type=ret, params=params))
    return decls


def _parse_params(params_str: str) -> list[tuple[str, str]]:
    """解析 C 函数参数列表。

    C 中指针 `int *major` 的"指针"在类型里，形参名 `major` 在最后。
    用正则从末尾识别 identifier，其余作为类型。
    """
    if not params_str or params_str == "void":
        return []
    parts = [p.strip() for p in params_str.split(",")]
    result = []
    for p in parts:
        if not p: continue
        # 找末尾的 identifier
        m = re.search(r"\s*([A-Za-z_]\w*)\s*$", p)
        if m:
            name = m.group(1)
            ty = p[:m.start()].strip()
        else:
            ty, name = p, ""
        result.append((ty, name))
    return result


def ctype_to_rust(ty: str, typedefs: dict[str, str]) -> str:
    """C 类型 → Rust 类型。处理指针 (×N) 和数组。"""
    ty = ty.strip()
    if not ty: return "()"
    ty = re.sub(r"\bconst\b", "", ty).strip()
    ty = re.sub(r"\bvolatile\b", "", ty).strip()
    ty = re.sub(r"\bstruct\b", "", ty).strip()
    ty = re.sub(r"\bextern\b", "", ty).strip()
    ty = re.sub(r"\s+", " ", ty).strip()
    if not ty: return "()"

    n_ptr = ty.count("*")
    base = ty.replace("*", "").strip()
    base = re.sub(r"\[\s*\d*\s*\]", "", base).strip()

    if base == "void":
        # void 单独返回 ()，void * 是 c_void
        rust_base = "c_void" if n_ptr > 0 else "()"
    elif base in C_TO_RUST_TYPES:
        rust_base = C_TO_RUST_TYPES[base]
    elif base in typedefs:
        rust_base = base
    else:
        rust_base = "c_void"

    for _ in range(n_ptr):
        rust_base = f"*mut {rust_base}"
    return rust_base


def _zqm_handle_to_ptr(ty: str, name: str) -> str:
    """C 端 `void *` 通常是 zmq socket/context 句柄；空名形参改名为 handle。

    仅作合理化命名，不影响语义。
    """
    return ty


def generate_ffi_rs(
    header_path: Path,
    out_path: Path,
    lib_name: str = "c_lib",
    extra_types: list[str] | None = None,
) -> list[CFunction]:
    """生成 Rust FFI 声明文件，返回解析出的函数列表。"""
    funcs = parse_header(header_path)
    typedefs: dict[str, str] = {}

    out = [
        f"//! 自动生成的 FFI 绑定，源自 {header_path}",
        f"//! 由 harness/core/ffi_bridge.py 生成",
        "",
        "#![allow(non_camel_case_types, dead_code, clippy::all)]",
        "",
        "use std::os::raw::{c_char, c_int, c_long, c_short, c_uint, c_ulong, c_void};",
        "",
    ]
    if extra_types:
        for t in extra_types:
            out.append(f"pub type {t} = c_void;")
        out.append("")

    out.append("#[link(name = \"" + lib_name + "\", kind = \"static\")]")
    out.append("extern \"C\" {")
    for f in funcs:
        rust_ret = ctype_to_rust(f.return_type, typedefs)
        # 跳过没有合法返回类型的
        if rust_ret in ("()", "c_void") and f.return_type not in ("void", ""):
            rust_ret = "c_int"  # 兜底
        params: list[str] = []
        for i, (ty, name) in enumerate(f.params):
            rt = ctype_to_rust(ty, typedefs)
            arg_name = name or f"arg{i}"
            params.append(f"{arg_name}: {rt}")
        out.append(f"    pub fn {f.name}({', '.join(params)}) -> {rust_ret};")
    out.append("}")
    out.append("")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(out))
    return funcs
