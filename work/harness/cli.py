"""c2rust 工具 CLI。

用法：
    PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml scan
    PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml ffi
    PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml schedule
    PYTHONPATH=work python3 -m harness.cli --config work/harness/config.libzmq.yaml all
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# 允许从提交根目录运行（my_harness/）
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from harness.core import Orchestrator, load_config
from harness.core.parallel import schedule_from_graph
from harness.core.dep_analyzer import build_dep_graph, make_interface_markdown
from harness.core.ffi_bridge import generate_ffi_rs
from harness.core.test_translator import generate_rust_test_skeleton, analyze_test


RESULT_DIR = Path("result")


def cmd_scan(args):
    cfg = load_config(args.config)
    orch = Orchestrator(cfg, RESULT_DIR)
    graph = orch.step_scan()
    print("✅ 依赖图: result/context/dep-graph.json")
    print(f"   文件: {len(graph.nodes)}, 依赖: {sum(len(v) for v in graph.edges.values())}")
    print(f"   拓扑层数: {len(schedule_from_graph(graph).levels)}")
    return 0


def cmd_interfaces(args):
    cfg = load_config(args.config)
    orch = Orchestrator(cfg, RESULT_DIR)
    graph = orch.step_scan()
    d = orch.step_interfaces(graph)
    print(f"✅ 接口摘要: {d}/")
    print(f"   共 {len(list(d.glob('*.md')))} 个")
    return 0


def cmd_ffi(args):
    cfg = load_config(args.config)
    if not cfg.ffi.enabled or not cfg.ffi.header:
        print("❌ FFI 未启用或 header 未配置（编辑 config.yaml）")
        return 1
    orch = Orchestrator(cfg, RESULT_DIR)
    p = orch.step_ffi()
    print(f"✅ FFI: {p}")
    return 0


def cmd_schedule(args):
    cfg = load_config(args.config)
    orch = Orchestrator(cfg, RESULT_DIR)
    graph = orch.step_scan()
    sched = orch.step_schedule(graph)
    print(f"✅ 调度计划: {len(sched.levels)} 层")
    for i, level in enumerate(sched.levels):
        marker = "🔨 并发" if len(level) > 1 else "  "
        print(f"  L{i}: {marker} {len(level)} 个文件: {', '.join(level[:3])}{'...' if len(level) > 3 else ''}")
    return 0


def cmd_test_skeletons(args):
    cfg = load_config(args.config)
    if not cfg.tests_root or not cfg.tests_root.exists():
        print("❌ tests_root 未配置或不存在")
        return 1
    orch = Orchestrator(cfg, RESULT_DIR)
    files = orch.step_test_skeletons()
    print(f"✅ 测试骨架: {len(files)} 个文件")
    return 0


def cmd_all(args):
    cfg = load_config(args.config)
    orch = Orchestrator(cfg, RESULT_DIR)
    res = orch.run_pipeline()
    print(f"✅ Pipeline 完成")
    print(f"   依赖图: {res.graph_path}")
    print(f"   接口摘要: {res.interface_dir}")
    print(f"   FFI 绑定: {res.ffi_path or '(skipped)'}")
    print(f"   测试骨架: {len(res.test_skeletons)} 个")
    print(f"   调度层数: {res.schedule_levels}")
    return 0


def main():
    p = argparse.ArgumentParser(description="c2rust 工具 CLI")
    p.add_argument("--config", "-c", required=True, help="config.yaml 路径")
    sub = p.add_subparsers(dest="cmd", required=True)

    for name, fn in [
        ("scan", cmd_scan),
        ("interfaces", cmd_interfaces),
        ("ffi", cmd_ffi),
        ("schedule", cmd_schedule),
        ("tests", cmd_test_skeletons),
        ("all", cmd_all),
    ]:
        sp = sub.add_parser(name, help=fn.__doc__)
        sp.set_defaults(func=fn)

    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main() or 0)
