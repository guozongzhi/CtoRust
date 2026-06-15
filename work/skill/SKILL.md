# c2rust Skill

Opencode / Claude / Cursor 调用此 Skill 启动 c2rust pipeline。

## 调用流程

```
1. 加载 config.yaml（用户指定 --config=path）
2. 启动 dep_analyzer MCP server
3. scan → 依赖图 + 调度计划
4. for level in levels:
     parallel: 翻译每个文件
     wait: heal
5. 启动 ffi_bridge MCP（如果 FFI enabled）
   生成 src/ffi.rs
6. 启动 test_translator MCP
   生成 tests/ 骨架
7. LLM 补全测试
8. 编译 + 测试 + perf + unsafe
```

## 入口

```bash
PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml all
```

## 实时生成

每次 agent 需要 dep 信息时，调 MCP server，不依赖预生成文件。
扫描也可由 MCP `topo_levels` 现场计算。

## 并发

MCP 自身无状态，可被多个 agent 并发查询。
LLM 翻译并发：按 dep-graph 层级并发。
