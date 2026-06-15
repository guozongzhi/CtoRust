# Agent 调用说明

本文档供 Opencode 或其他 LLM Agent 在评测环境中调用本 Harness。

## 运行前提

从提交根目录 `my_harness/` 执行命令；`../code/libzmq-master` 与 `../code/libzmq_rust` 需要提前存在。

```bash
PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml all
```

## MCP Server

依赖分析：

```bash
PYTHONPATH=work python3 -m harness.mcp.dep_analyzer
```

FFI 生成：

```bash
PYTHONPATH=work python3 -m harness.mcp.ffi_bridge
```

测试骨架生成：

```bash
PYTHONPATH=work python3 -m harness.mcp.test_translator
```

## 推荐 Agent 流程

1. 调用 `dep_analyzer.build_dep_graph` 获取全局依赖图。
2. 调用 `dep_analyzer.topo_levels` 获得可并发翻译层级。
3. 每个文件翻译前调用 `dep_analyzer.get_interface` 和 `get_dependencies` 获取接口上下文。
4. FFI 阶段调用 `ffi_bridge.generate_ffi_rs` 生成边界绑定。
5. 测试阶段调用 `test_translator.generate_rust_skeleton` 生成 Rust 测试骨架。
6. 执行 `PYTHONPATH=work python3 -m harness.scripts.ops --config work/harness/config.libzmq.yaml check`，根据错误栈进入 heal agent 循环。

## 自愈策略

出现编译错误时，Agent 先分类：

- 类型/API 不匹配：补齐 Rust 类型映射或 FFI 签名。
- 所有权/生命周期错误：优先调整封装层，不扩大 `unsafe` 范围。
- 链接错误：检查 `build.rs`、静态库路径和系统库配置。
- 测试语义失败：回查原 C++ 测试和对应模块依赖。

每次补丁后必须重新运行编译、测试和 unsafe 统计。
