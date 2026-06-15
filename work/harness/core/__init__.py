"""c2rust 工具集：通用 C/C++ → Rust 渐进式翻译。

子模块：
  - config: YAML 配置加载
  - dep_analyzer: C++ 依赖分析（可独立使用）
  - ffi_bridge: 自动 FFI 绑定生成
  - test_translator: C++ 测试 → Rust 模板
  - parallel: 依赖层级并行调度
  - orchestrator: 端到端 pipeline
"""

from .config import load_config, Config
from .dep_analyzer import (
    build_dep_graph, scan_directory, analyze_file, topo_levels,
    make_interface_markdown, DepGraph, FileAnalysis,
)
from .ffi_bridge import generate_ffi_rs, parse_header, CFunction
from .test_translator import generate_rust_test_skeleton, analyze_test, TestPattern
from .parallel import Schedule, schedule_from_graph, run_leveled, run_parallel
from .orchestrator import Orchestrator, PipelineResult, load_config as load

__version__ = "0.1.0"
__all__ = [
    "load_config", "load", "Config",
    "build_dep_graph", "scan_directory", "analyze_file", "topo_levels",
    "make_interface_markdown", "DepGraph", "FileAnalysis",
    "generate_ffi_rs", "parse_header", "CFunction",
    "generate_rust_test_skeleton", "analyze_test", "TestPattern",
    "Schedule", "schedule_from_graph", "run_leveled", "run_parallel",
    "Orchestrator", "PipelineResult",
]
