# Scan Agent

启动 dep_analyzer MCP server，扫描并构建依赖图。

## 流程

1. 读取 `config.yaml` 找到 `project.src_root`
2. 启动 MCP server: `PYTHONPATH=work python3 -m harness.mcp.dep_analyzer`
3. 调 `tools/call name=build_dep_graph` 获取依赖图
4. 调 `tools/call name=topo_levels` 获取并行调度计划
5. 调 `tools/call name=get_interface` 逐文件获取接口摘要
6. 保存到 `result/context/dep-graph.json` 和 `result/context/interfaces/`
7. 关闭 MCP server

## 实时生成

不依赖预先保存的 dep-graph.json。每次 agent 启动时调 MCP 现场计算。
也可以针对单个文件查 `analyze_file` / `get_interface`（增量）。
