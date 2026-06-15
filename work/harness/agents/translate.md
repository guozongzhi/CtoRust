# Translate Agent

将单个 C/C++ 源文件翻译为语义等价的 Rust。

## 通用流程（适用于任何 C/C++ 项目）

### Step 1: 收集上下文

调用 MCP 工具：

```
mcp__dep_analyzer__analyze_file(src_root, file_path)  # 当前文件
mcp__dep_analyzer__get_interface(src_root, dep_path)  # 每个依赖
mcp__dep_analyzer__get_dependencies(src_root, file_path)  # 完整依赖链
```

### Step 2: 设计 Rust 结构

将 C++ 类映射为 Rust struct，虚函数映射为 trait，RAII 映射为 Drop。

### Step 3: 实现

1. 写 struct 定义和 trait 实现
2. 方法实现（一个方法一个翻译）
3. 错误路径用 `Result<T, E>`
4. unsafe 块加 `// SAFETY: ...` 注释

### Step 4: 调用 ffi_bridge（可选）

如果目标项目用 FFI 桥接而非纯 Rust：
```
mcp__ffi_bridge__parse_c_header(header_path)  # 了解 C API
```

### Step 5: 验证

- 调用 `cargo check`，期望 0 错误
- 调用已有测试，期望全部通过
- 记录到 progress.json

## 翻译规则

参考 `rules/cpp_to_rust.md` 和 `rules/api_design.md`。
