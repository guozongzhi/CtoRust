# 将 libzmq 用 Rust 重写

## 题目背景

成熟高性能 C/C++ 网络库仍会持续暴露悬空指针、双重释放、缓冲区越界等内存安全问题。Rust 的所有权、生命周期与类型系统可以在编译期减少这类问题，但直接手工重写大型项目成本高、风险高。

本题选取 ZeroMQ 的核心实现 libzmq，要求设计一个可由 LLM Agent 调用的 Harness 工程，支持渐进式、可验证、可自愈的 C/C++ 到 Rust 重构流程。

## 场景价值

- 降低遗留 C/C++ 基础设施迁移到 Rust 的工程门槛。
- 通过依赖图、FFI 边界和编译反馈闭环控制跨文件重构风险。
- 在保持原有 API 与性能基线的前提下逐步替换内部模块。

## 验证工程

- 目标项目：<https://github.com/zeromq/libzmq>
- 本地源码：`../code/libzmq-master`
- Rust 验证工程：`../code/libzmq_rust`

`code/` 目录与提交目录 `my_harness/` 同级放置，不进入最终提交包。

## 解题要求

1. 跨文件深度关联性上下文管理：Harness 必须通过 AST 或符号依赖图分析 libzmq 内部模块关系，避免单文件孤立翻译。
2. 编译/自愈双向闭环：Agent 必须能读取 C++/Rust/FFI 编译错误栈，定位根因并自动生成补丁。
3. 语义等价性保证：Agent 必须生成 Rust 测试，并以原生 C++ 测试与性能基线作为等价性校验依据。

## 验证用例

1. 将 `../code/libzmq-master/tests` 中的原生测试转换为 Rust 测试，并在 `cargo test` 中通过。
2. 运行 `../code/libzmq-master/perf` 性能基线，Rust 版本吞吐量与延迟不低于 C++ 版本的 95%。
3. 统计生成 Rust 代码中包含 `unsafe` 的行数比例，要求小于 10%。
