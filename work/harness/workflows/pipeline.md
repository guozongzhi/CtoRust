# Pipeline 工作流

## 端到端流程

```
1. 加载 config.yaml
2. mcp__dep_analyzer__build_dep_graph(src_root)
3. mcp__dep_analyzer__topo_levels(src_root)  → 并行调度计划
4. mcp__dep_analyzer__get_interface(src_root, file)  × N（并行）
5. for level in topo_levels:                  # 串行（依赖顺序）
     parallel for file in level:             # 并发 LLM
       call translate_agent(file)
     heal_level(level)                       # 编译自愈
6. mcp__ffi_bridge__generate_ffi_rs  (if FFI enabled)
7. cargo build / test
8. mcp__test_translator__generate_rust_skeleton  × N
9. LLM 补全测试 + cargo test
10. cargo build (perf) / cargo test
11. 统计 unsafe 比例
12. 输出 result/output.md
```

## LLM 并发

由 Opencode / Claude / Cursor 框架负责。
agent 只声明："本层可并发 N 个"，框架派发。

## 状态机

```
not_started
    ↓
scanning (调 mcp dep_analyzer)
    ↓
translating (level 0) ──→ translated (编译通过)
    ↓                        ↓
translating (level 1)    healing (5 轮内)
    ↓                        ↓
...                      translated / failed
    ↓
all_translated
    ↓
verifying (perf, unsafe, test)
    ↓
done
```

## 重入

任意阶段可中断重启：从 `progress.json` 读取已完成文件，跳过。
