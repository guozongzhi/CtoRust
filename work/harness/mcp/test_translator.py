"""test_translator MCP server。

工具：
  - analyze_test(cpp_path) -> 测试模式分析
  - generate_rust_skeleton(cpp_path, out_path) -> 生成 Rust 模板
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from harness.core import test_translator
from harness.mcp.jsonrpc import serve_stdio


TOOLS = [
    {
        "name": "analyze_test",
        "description": "分析 C++ 测试文件的模式（unity/gtest/test_context）",
        "inputSchema": {
            "type": "object",
            "properties": {
                "cpp_path": {"type": "string"},
            },
            "required": ["cpp_path"],
        },
    },
    {
        "name": "generate_rust_skeleton",
        "description": "为 C++ 测试生成 Rust 测试骨架",
        "inputSchema": {
            "type": "object",
            "properties": {
                "cpp_path": {"type": "string"},
                "out_path": {"type": "string"},
            },
            "required": ["cpp_path", "out_path"],
        },
    },
]


def h_analyze(args):
    p = Path(args["cpp_path"])
    if not p.exists():
        raise ValueError(f"cpp_path not found: {p}")
    pat = test_translator.analyze_test(p)
    return {
        "content": [{
            "type": "text",
            "text": (
                f"uses_test_context: {pat.uses_test_context}\n"
                f"uses_setup_teardown: {pat.uses_setup_teardown}\n"
                f"uses_unity: {pat.uses_unity}\n"
                f"n_asserts: {pat.n_asserts}\n"
                f"n_test_funcs: {pat.n_test_funcs}\n"
                f"n_zmq_calls: {pat.n_zmq_calls}"
            )
        }]
    }


def h_generate(args):
    cpp = Path(args["cpp_path"])
    if not cpp.exists():
        raise ValueError(f"cpp_path not found: {cpp}")
    out = Path(args["out_path"])
    test_translator.generate_rust_test_skeleton(cpp, out)
    return f"生成 Rust 模板到 {out}"


HANDLERS = {
    "analyze_test": h_analyze,
    "generate_rust_skeleton": h_generate,
}


def main():
    serve_stdio("test_translator", TOOLS, HANDLERS)


if __name__ == "__main__":
    main()
