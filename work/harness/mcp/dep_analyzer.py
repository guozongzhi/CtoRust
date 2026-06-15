"""dep_analyzer MCP server。

通过 stdio 暴露以下工具：
  - scan_directory(src_root) -> 文件列表
  - analyze_file(src_root, file_path) -> 单文件分析
  - build_dep_graph(src_root, modules) -> 依赖图
  - get_interface(src_root, file_path) -> Markdown 接口摘要
  - get_dependencies(src_root, file_path, dep_graph) -> 依赖链
  - topo_levels(src_root) -> 并行调度层

实时：每个工具调用都现场计算（不依赖预先保存的 dep-graph.json）。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# 允许从提交根目录运行（my_harness/）
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from harness.core import dep_analyzer as da
from harness.mcp.jsonrpc import serve_stdio


TOOLS = [
    {
        "name": "scan_directory",
        "description": "扫描源码根目录，返回所有 .c/.cpp/.h/.hpp 文件路径（相对 src_root）",
        "inputSchema": {
            "type": "object",
            "properties": {
                "src_root": {"type": "string", "description": "源码根目录绝对路径"},
                "exts": {"type": "array", "items": {"type": "string"}, "description": "可选的文件扩展名过滤"},
            },
            "required": ["src_root"],
        },
    },
    {
        "name": "analyze_file",
        "description": "分析单个 C/C++ 文件，提取类、函数、include",
        "inputSchema": {
            "type": "object",
            "properties": {
                "src_root": {"type": "string"},
                "file_path": {"type": "string", "description": "相对 src_root 的文件路径"},
            },
            "required": ["src_root", "file_path"],
        },
    },
    {
        "name": "build_dep_graph",
        "description": "扫描整个 src_root，构建完整依赖图（含拓扑序）",
        "inputSchema": {
            "type": "object",
            "properties": {
                "src_root": {"type": "string"},
                "modules": {"type": "object", "description": "可选的模块分组（dict name→file list）"},
            },
            "required": ["src_root"],
        },
    },
    {
        "name": "get_interface",
        "description": "生成文件的接口摘要（Markdown）",
        "inputSchema": {
            "type": "object",
            "properties": {
                "src_root": {"type": "string"},
                "file_path": {"type": "string"},
            },
            "required": ["src_root", "file_path"],
        },
    },
    {
        "name": "get_dependencies",
        "description": "获取文件的直接 + 传递依赖链",
        "inputSchema": {
            "type": "object",
            "properties": {
                "src_root": {"type": "string"},
                "file_path": {"type": "string"},
            },
            "required": ["src_root", "file_path"],
        },
    },
    {
        "name": "topo_levels",
        "description": "把文件按依赖图分层：同一层文件互不依赖，可并发处理",
        "inputSchema": {
            "type": "object",
            "properties": {
                "src_root": {"type": "string"},
                "modules": {"type": "object"},
            },
            "required": ["src_root"],
        },
    },
]


def _src_root(args: dict) -> Path:
    p = Path(args["src_root"]).resolve()
    if not p.exists():
        raise ValueError(f"src_root not found: {p}")
    return p


def h_scan_directory(args: dict) -> str:
    src_root = _src_root(args)
    files = da.scan_directory(src_root, set(args["exts"]) if args.get("exts") else None)
    return json.dumps({"total": len(files), "files": files}, ensure_ascii=False)


def h_analyze_file(args: dict) -> str:
    src_root = _src_root(args)
    a = da.analyze_file(args["file_path"], src_root)
    import dataclasses
    return json.dumps(dataclasses.asdict(a), ensure_ascii=False)


def h_build_dep_graph(args: dict) -> str:
    src_root = _src_root(args)
    g = da.build_dep_graph(src_root, modules=args.get("modules"))
    return json.dumps(g.to_dict(), ensure_ascii=False)


def h_get_interface(args: dict) -> str:
    src_root = _src_root(args)
    a = da.analyze_file(args["file_path"], src_root)
    return da.make_interface_markdown(a)


def h_get_dependencies(args: dict) -> str:
    src_root = _src_root(args)
    g = da.build_dep_graph(src_root)
    if args["file_path"] not in {n.path for n in g.nodes}:
        raise ValueError(f"file not in graph: {args['file_path']}")
    direct = g.edges.get(args["file_path"], [])
    seen: set[str] = set()
    q = [(d, 1) for d in direct]
    transitive: list[dict] = []
    while q:
        d, depth = q.pop(0)
        if d in seen: continue
        seen.add(d)
        transitive.append({"file": d, "depth": depth})
        for nd in g.edges.get(d, []):
            if nd not in seen:
                q.append((nd, depth + 1))
    dependents = g.reverse.get(args["file_path"], [])
    return json.dumps({
        "file": args["file_path"],
        "direct_deps": direct,
        "transitive_deps": transitive,
        "dependents": [{"file": f, "reason": "include"} for f in dependents],
    }, ensure_ascii=False)


def h_topo_levels(args: dict) -> str:
    src_root = _src_root(args)
    g = da.build_dep_graph(src_root, modules=args.get("modules"))
    levels = da.topo_levels(g)
    return json.dumps({
        "total_levels": len(levels),
        "max_parallel": max((len(l) for l in levels), default=0),
        "levels": levels,
    }, ensure_ascii=False)


HANDLERS = {
    "scan_directory": h_scan_directory,
    "analyze_file": h_analyze_file,
    "build_dep_graph": h_build_dep_graph,
    "get_interface": h_get_interface,
    "get_dependencies": h_get_dependencies,
    "topo_levels": h_topo_levels,
}


def main():
    serve_stdio("dep_analyzer", TOOLS, HANDLERS)


if __name__ == "__main__":
    main()
