"""通用 C++ 测试 → Rust 测试转换器。

不绑定具体测试框架（unity/gtest/etc.）。按"模式匹配"：
  - 识别 test_context_* / setUp / tearDown / UNITY_BEGIN 等模式
  - 提取 zmq_*/lib_*/sut_* API 调用
  - 翻译为 Rust 等价（依赖 Rust 端的 Safe API）
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass
class TestPattern:
    uses_test_context: bool
    uses_setup_teardown: bool
    uses_unity: bool
    n_asserts: int
    n_test_funcs: int
    n_zmq_calls: int


# libzmq 风格的常见 API 模式
ZMQ_API_RE = re.compile(r"\bzmq_\w+\s*\(", re.MULTILINE)
TEST_FUNC_RE = re.compile(r"void\s+test_(\w+)\s*\(")
ASSERT_RE = re.compile(r"TEST_ASSERT_\w+")
SETUP_RE = re.compile(r"SETUP_TEARDOWN_TESTCONTEXT")
TEST_CTX_RE = re.compile(r"test_context_socket")
UNITY_BEGIN_RE = re.compile(r"RUNNER\(\)|UNITY_BEGIN\(|main\s*\(\s*int\s+argc")


def analyze_test(cpp_path: Path) -> TestPattern:
    text = cpp_path.read_text(errors="replace")
    return TestPattern(
        uses_test_context=bool(TEST_CTX_RE.search(text)),
        uses_setup_teardown=bool(SETUP_RE.search(text)),
        uses_unity=bool(UNITY_BEGIN_RE.search(text)),
        n_asserts=len(ASSERT_RE.findall(text)),
        n_test_funcs=len(TEST_FUNC_RE.findall(text)),
        n_zmq_calls=len(ZMQ_API_RE.findall(text)),
    )


def generate_rust_test_skeleton(cpp_path: Path, out_path: Path) -> str:
    """生成 Rust 测试骨架。

    完整翻译需要 LLM；这里只生成模板（含必要的 use、模块声明、空测试函数）。
    """
    name = cpp_path.stem
    text = cpp_path.read_text(errors="replace")
    pattern = analyze_test(cpp_path)

    test_funcs = TEST_FUNC_RE.findall(text)
    func_names = [f"test_{n}" for n in test_funcs[:10]]  # 最多 10 个示例

    lines = [
        f"//! 自动翻译自 `libzmq/tests/{cpp_path.name}`",
        f"//! 由 harness/core/test_translator.py 生成（骨架）",
        f"//!",
        f"//! 模式分析:",
        f"//!   - test_context_socket: {pattern.uses_test_context}",
        f"//!   - SETUP_TEARDOWN_TESTCONTEXT: {pattern.uses_setup_teardown}",
        f"//!   - unity 入口: {pattern.uses_unity}",
        f"//!   - TEST_ASSERT_*: {pattern.n_asserts}",
        f"//!   - test_*: {pattern.n_test_funcs}",
        f"//!   - zmq_* 调用: {pattern.n_zmq_calls}",
        "",
        "mod common;",
        "use common::*;",
        "",
    ]

    for fname in func_names:
        lines += [
            f"#[test]",
            f"fn {fname}() {{",
            f"    // TODO: 完整翻译 {fname}（参考原 C++ 实现）",
            "}",
            "",
        ]

    if not func_names:
        lines += [
            "#[test]",
            f"fn {name}() {{",
            "    // TODO: 翻译测试",
            "}",
            "",
        ]

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines))
    return "\n".join(lines)
