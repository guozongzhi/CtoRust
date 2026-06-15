# Verify Agent

三层验证。

## Layer 1: 编译

```bash
cargo build --manifest-path <rust_crate>/Cargo.toml --release
```

## Layer 2: C++ 测试迁移

调用 MCP：
- `mcp__test_translator__analyze_test(cpp_path)` 分析模式
- `mcp__test_translator__generate_rust_skeleton(cpp_path, rust_path)` 生成骨架
- 然后 LLM 翻译 Agent 补全

```bash
cargo test --manifest-path <rust_crate>/Cargo.toml --release
```

## Layer 3: 自生成分支覆盖

对每个 pub fn 生成所有分支的测试（if/else、Result Ok/Err、loop 进入/退出）。

## 验证阈值

```yaml
verify:
  perf_threshold_pct: 95.0    # perf ≥ C++ 95%
  unsafe_threshold_pct: 10.0  # unsafe < 10%
  test_count_target: 139      # 测试目标数
```

由 `scripts/check_metrics.py` 自动统计。
