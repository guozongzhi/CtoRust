# Parallel Agent Strategy

并发加速翻译循环。

## 调度原则

同一层（dep-graph 的同一拓扑层）内的文件互不依赖 → 可并发调用 LLM agent。

**禁止**：
- 跨层并发（破坏依赖关系）
- 同层串行（浪费 LLM 并发额度）

## 调度算法

```
levels = mcp__dep_analyzer__topo_levels(src_root)

for level in levels:  # 必须串行：上层未完成，下层不能编译
    parallel_for file in level:  # 同层并发
        call translate_agent(file, deps=interface_summaries)
    wait all
    compile
    if errors: heal(level)
```

## 并发粒度选择

- 平衡：`max_parallel = min(level_size, MAX_AGENTS)`，通常 4-8
- 激进：`max_parallel = level_size`（一个 level 一次全部发出）
- 保守：`max_parallel = 2`（节省 LLM 额度）

## 失败处理

- 某层有 N 个文件失败 → 标记，下一层仍可继续
- 同一文件 5 轮 heal 失败 → 跳到下个文件，标记为 manual

## 与 orchestrator 的协作

Python 端 `core.parallel.run_leveled()` 提供线程池版（用于纯 Python 任务）。
LLM 端并发由 Opencode / Claude Code / Cursor 等调度器负责，agent 只声明"同层并发"。

## 配置文件

```yaml
verify:
  max_parallel_translations: 4
```
