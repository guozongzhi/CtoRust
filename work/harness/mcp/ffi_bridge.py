"""ffi_bridge MCP server。

工具：
  - parse_c_header(header_path) -> 函数声明列表
  - generate_ffi_rs(header_path, out_path, lib_name) -> 生成 .rs 文件
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from harness.core import ffi_bridge
from harness.mcp.jsonrpc import serve_stdio


TOOLS = [
    {
        "name": "parse_c_header",
        "description": "解析 C 头文件，提取所有 extern 函数声明",
        "inputSchema": {
            "type": "object",
            "properties": {
                "header_path": {"type": "string", "description": "C 头文件绝对路径"},
            },
            "required": ["header_path"],
        },
    },
    {
        "name": "generate_ffi_rs",
        "description": "从 C 头文件生成 Rust FFI 声明文件",
        "inputSchema": {
            "type": "object",
            "properties": {
                "header_path": {"type": "string"},
                "out_path": {"type": "string", "description": "生成的 .rs 文件路径"},
                "lib_name": {"type": "string", "default": "c_lib"},
            },
            "required": ["header_path", "out_path"],
        },
    },
]


def h_parse(args):
    header = Path(args["header_path"])
    if not header.exists():
        raise ValueError(f"header not found: {header}")
    funcs = ffi_bridge.parse_header(header)
    import dataclasses
    return {
        "content": [{
            "type": "text",
            "text": "[\n" + ",\n".join(
                f"  {dataclasses.asdict(f)}" for f in funcs
            ) + "\n]"
        }]
    }


def h_generate(args):
    header = Path(args["header_path"])
    if not header.exists():
        raise ValueError(f"header not found: {header}")
    out = Path(args["out_path"])
    funcs = ffi_bridge.generate_ffi_rs(header, out, lib_name=args.get("lib_name", "c_lib"))
    return f"生成 {len(funcs)} 个函数到 {out}"


HANDLERS = {
    "parse_c_header": h_parse,
    "generate_ffi_rs": h_generate,
}


def main():
    serve_stdio("ffi_bridge", TOOLS, HANDLERS)


if __name__ == "__main__":
    main()
