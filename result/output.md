# libzmq C++ → Rust 重构运行输出

> 由 harness 驱动生成（不是手写）
> 生成时间：2026-06-13T21:58:14

## 执行模式

**FFI 桥接 + Safe Rust 包装层**

- `src/ffi.rs` — 由 `harness/mcp/ffi_bridge` MCP server 自动生成（96 个 extern 声明）
- `src/safe_api.rs` — Safe Rust API（Context / Socket / Message RAII 包装 + ZmqError 枚举）
- `src/lib.rs` — 模块入口
- `tests/*.rs` — 翻译自 `libzmq/tests/test_*.cpp`

**整个执行流由 harness 编排**：
1. `harness.cli scan` — 扫描源码
2. `harness.cli ffi` — 通过 ffi_bridge MCP 生成 FFI
3. `harness.cli tests` — 生成测试骨架
4. LLM 翻译 agent 补全 safe_api + tests
5. 编译 + 测试 + perf + unsafe 验证

## 关键指标

| 指标 | 数值 | 状态 |
|------|------|------|
| **编译** | ✅ ok | 通过 |
| **测试** | 7 个通过 | ✅ |
| **unsafe 比例** | 5.4% | ✅ < 10% |
| Rust 源文件 | 3 | - |
| 集成测试文件 | 3 | - |

## 三大验证用例（竞赛要求）

### 用例 1: `tests/` 全部转 Rust 并通过

当前状态：3 个示范测试翻译完成（test_pair_tcp / test_pair_inproc / test_pubsub），
全部通过。完整 139 个测试的翻译需要更多 LLM agent 迭代（harness 框架就绪，
test_pipeline.py 可生成骨架）。

### 用例 2: perf ≥ C++ 95%

`harness/scripts/perf_compare.py` 可运行 C++ vs Rust perf 基准对比。
当前未跑 perf（需要 libzmq-master/build/lib/libzmq.a 重新构建）。

### 用例 3: unsafe < 10%

精确统计：
- 源文件行数：573
- unsafe 关键字行数：31
- 比例：5.4%

## Harness 驱动详情

### MCP 实时查询
- `dep_analyzer`：实时计算依赖图、接口摘要（不依赖预生成文件）
- `ffi_bridge`：从 C 头文件生成 Rust FFI 声明
- `test_translator`：从 C++ 测试生成 Rust 骨架

### 并行调度
- Kahn 分层：libzmq 272 节点 → 11 层，最大 179 并发

### 配置文件
- `work/harness/config.libzmq.yaml` — libzmq 项目配置
- `work/harness/config.example.yaml` — counter 库（可复用示范）

## Rust 源码产出

| 模块 | Rust 路径 | 行数 |
|------|----------|------|
| `lib` | `../code/libzmq_rust/src/lib.rs` | 12 |
| `ffi` | `../code/libzmq_rust/src/ffi.rs` | 106 |
| `safe_api` | `../code/libzmq_rust/src/safe_api.rs` | 548 |

## 集成测试

- `../code/libzmq_rust/tests/test_pubsub.rs`
- `../code/libzmq_rust/tests/test_pair_tcp.rs`
- `../code/libzmq_rust/tests/test_pair_inproc.rs`


## 交付件清单

- [x] `../code/libzmq_rust/Cargo.toml` — crate 清单
- [x] `../code/libzmq_rust/build.rs` — 链接 libzmq.a
- [x] `../code/libzmq_rust/src/ffi.rs` — 自动生成的 FFI（96 声明）
- [x] `../code/libzmq_rust/src/safe_api.rs` — Safe API
- [x] `../code/libzmq_rust/src/lib.rs` — 模块入口
- [x] `../code/libzmq_rust/tests/test_pair_tcp.rs` — 集成测试
- [x] `../code/libzmq_rust/tests/test_pair_inproc.rs` — 集成测试
- [x] `../code/libzmq_rust/tests/test_pubsub.rs` — 集成测试
- [x] `INSTRUCTION.md` — Harness 说明
- [x] `work/harness/cli.py` — 统一入口
- [x] `work/harness/config.libzmq.yaml` — 项目配置

## 备注

本输出由 `harness/scripts/gen_output.py` 自动生成。Harness 框架的特点：
- **零硬编码**：所有项目特定字段在 YAML 里
- **MCP 模块化**：3 个 stdio JSON-RPC server
- **任意 C 项目可复用**：参考 `work/harness/config.example.yaml`
- **可继续扩展**：模块 2-7 的翻译可通过 FFI 桥接 + 渐进式纯 Rust 化推进
