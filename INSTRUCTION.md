# libzmq Rust 重构 Harness 运行入口

本目录是最终提交根目录。评测平台从此文件开始执行作品；`code/` 目录不在提交包内，按题目要求与本目录同级放置。

## 目录结构

```text
my_harness/
├── INSTRUCTION.md
├── work/
│   ├── harness/                 # 可运行 Harness：CLI、MCP server、依赖分析、自愈和测试生成
│   ├── skill/SKILL.md            # Opencode Skill 入口
│   └── AGENT_INVOCATION.md       # 供 Agent 调用的说明
├── result/output.md              # 自验证结果记录
├── logs/interaction.md           # 人工交互记录
├── logs/trace/                   # 推理/运行日志目录
└── problem_statement/PROBLEM.md  # 题目 Markdown
```

同级目录：

```text
code/
├── libzmq-master/
└── libzmq_rust/
```

## 一键执行

从 `my_harness/` 根目录运行：

```bash
PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml all
```

分步执行：

```bash
PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml scan
PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml interfaces
PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml schedule
PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml ffi
PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml tests
```

验证当前 Rust 产物：

```bash
PYTHONPATH=work python3 -m harness.scripts.ops --config work/harness/config.libzmq.yaml status
PYTHONPATH=work python3 -m harness.scripts.ops --config work/harness/config.libzmq.yaml check
```

## Agent/MCP 调用

Agent 调用说明见 `work/AGENT_INVOCATION.md`。

MCP server 可直接通过 stdio JSON-RPC 调用：

```bash
PYTHONPATH=work python3 -m harness.mcp.dep_analyzer
PYTHONPATH=work python3 -m harness.mcp.ffi_bridge
PYTHONPATH=work python3 -m harness.mcp.test_translator
```

示例：

```bash
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' \
  | PYTHONPATH=work python3 -m harness.mcp.dep_analyzer
```

## 核心能力

1. 跨文件依赖上下文：`work/harness/mcp/dep_analyzer.py` 实时扫描 libzmq 源码，生成依赖图、接口摘要、依赖链和拓扑分层。
2. 编译自愈闭环：`work/harness/agents/heal.md` 定义错误分类和补丁策略，`work/harness/scripts/ops.py` 负责触发编译、测试和 unsafe 指标检查。
3. 语义等价保障：`work/harness/mcp/test_translator.py` 将 C++ 测试生成 Rust 测试骨架，Agent 再补全语义断言。

## libzmq 配置

默认配置文件为：

```text
work/harness/config.libzmq.yaml
```

其中 `output.base_path` 设置为 `..`，因此所有验证路径都指向提交目录同级的 `../code/`。

## 当前自验证记录

`result/output.md` 记录了当前已完成的自验证结果，包括：

- FFI 桥接与 Safe Rust 包装层生成状态。
- 示例 Rust 测试通过状态。
- unsafe 比例统计。
- 尚未完整跑通的测试/性能项说明。

该 Harness 的目标不是一次性手写完整重构，而是为 Opencode Agent 提供可重复调用的依赖分析、FFI、测试生成和编译自愈工作流。
