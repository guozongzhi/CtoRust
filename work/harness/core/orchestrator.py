"""端到端编排器：扫描 → 分析 → 翻译计划 → 验证。

使用：
    from harness.core import orchestrator
    config = orchestrator.load_config("work/harness/config.libzmq.yaml")
    graph = orchestrator.scan(config)
    schedule = orchestrator.schedule(graph)
    # 翻译每个文件（实际 LLM 调用由 caller 负责）
    for level in schedule.levels:
        # 同一层可并发调用 N 个 LLM
        ...
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass
from pathlib import Path

from .config import Config, load_config
from .dep_analyzer import DepGraph, build_dep_graph, scan_directory
from .ffi_bridge import generate_ffi_rs, parse_header
from .parallel import Schedule, schedule_from_graph, run_leveled
from .test_translator import generate_rust_test_skeleton, analyze_test

# 重新导出，方便 caller
from .config import load_config as load  # 别名
from .dep_analyzer import (
    analyze_file, build_dep_graph as build_graph,
    scan_directory, topo_levels, make_interface_markdown,
)

__all__ = [
    "load", "load_config", "scan_directory", "analyze_file",
    "build_dep_graph", "build_graph", "topo_levels", "make_interface_markdown",
    "schedule_from_graph", "Schedule", "run_leveled",
    "generate_ffi_rs", "parse_header",
    "generate_rust_test_skeleton", "analyze_test",
    "Orchestrator", "PipelineResult",
]


@dataclass
class PipelineResult:
    config_path: str
    graph_path: str | None
    interface_dir: str | None
    ffi_path: str | None
    test_skeletons: list[str]
    schedule_levels: int
    stats: dict


class Orchestrator:
    """端到端 pipeline 编排器。"""

    def __init__(self, config: Config, output_dir: Path):
        self.config = config
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.context_dir = output_dir / "context"
        self.context_dir.mkdir(exist_ok=True)

    def step_scan(self) -> DepGraph:
        """阶段 1：扫描源码，构建依赖图。"""
        src_root = self.config.src_root
        if not src_root.exists():
            raise FileNotFoundError(f"src_root not found: {src_root}")
        graph = build_dep_graph(
            src_root=src_root,
            modules=self.config.modules or None,
        )
        out = self.context_dir / "dep-graph.json"
        out.write_text(json.dumps(graph.to_dict(), indent=2))
        return graph

    def step_interfaces(self, graph: DepGraph) -> Path:
        """阶段 2：为每个文件生成接口摘要。"""
        iface_dir = self.context_dir / "interfaces"
        iface_dir.mkdir(exist_ok=True)
        for n in graph.nodes:
            (iface_dir / f"{Path(n.path).stem}.md").write_text(
                make_interface_markdown(n)
            )
        return iface_dir

    def step_ffi(self) -> Path | None:
        """阶段 3：若启用 FFI，生成 Rust 绑定文件。"""
        if not self.config.ffi.enabled:
            return None
        if not self.config.ffi.header:
            return None
        header = Path(self.config.output.base_path) / self.config.ffi.header
        if not header.exists():
            return None
        out = self.config.rust_crate_path / "src" / "ffi.rs"
        generate_ffi_rs(header, out, lib_name=self.config.project.name)
        return out

    def step_schedule(self, graph: DepGraph) -> Schedule:
        """阶段 4：生成并行调度计划。"""
        return schedule_from_graph(graph)

    def step_test_skeletons(self) -> list[str]:
        """阶段 5：为每个 C++ 测试生成 Rust 骨架。"""
        if not self.config.tests_root or not self.config.tests_root.exists():
            return []
        out = []
        for cpp in sorted(self.config.tests_root.glob("test_*.cpp")):
            rust_path = self.config.rust_crate_path / "tests" / f"{cpp.stem}.rs"
            generate_rust_test_skeleton(cpp, rust_path)
            out.append(str(rust_path))
        return out

    def run_pipeline(self) -> PipelineResult:
        """端到端 pipeline（不含 LLM 翻译调用）。"""
        graph = self.step_scan()
        iface_dir = self.step_interfaces(graph)
        ffi_path = self.step_ffi()
        schedule = self.step_schedule(graph)
        test_skel = self.step_test_skeletons()

        return PipelineResult(
            config_path=str(self.config),
            graph_path=str(self.context_dir / "dep-graph.json"),
            interface_dir=str(iface_dir),
            ffi_path=str(ffi_path) if ffi_path else None,
            test_skeletons=test_skel,
            schedule_levels=len(schedule.levels),
            stats=graph.stats,
        )
