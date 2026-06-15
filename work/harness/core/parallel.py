"""并行调度器。

按依赖图分层（Kahn）：同一层内的文件互不依赖，可以并发处理。
实际并发由 orchestrator / LLM 框架负责；本模块只产生调度计划。
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from typing import Callable, Iterable, TypeVar

from .dep_analyzer import DepGraph, topo_levels

T = TypeVar("T")


@dataclass
class Schedule:
    """按依赖层级排序的文件列表。"""
    levels: list[list[str]]

    def __repr__(self) -> str:
        n = sum(len(l) for l in self.levels)
        depth = len(self.levels)
        return f"<Schedule: {n} files in {depth} levels, max_parallel={max((len(l) for l in self.levels), default=0)}>"


def schedule_from_graph(graph: DepGraph) -> Schedule:
    """从依赖图生成调度计划。"""
    return Schedule(levels=topo_levels(graph))


def run_parallel(
    items: list[T],
    worker: Callable[[T], None],
    max_workers: int = 4,
) -> list[tuple[T, Exception | None]]:
    """并发执行 worker(item) for each item。线程池版。"""
    if not items:
        return []
    if max_workers <= 1:
        return [(x, None) if _try(worker, x) else (x, _last_error()) for x in items]

    results: list[tuple[T, Exception | None]] = []
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futures = {pool.submit(worker, x): x for x in items}
        for fut in as_completed(futures):
            x = futures[fut]
            err = fut.exception()
            results.append((x, err))
    return results


def run_leveled(
    schedule: Schedule,
    worker: Callable[[str], None],
    max_workers: int = 4,
) -> dict[str, Exception | None]:
    """按层执行：第 0 层全完成后才进入第 1 层，但层内并发。"""
    failures: dict[str, Exception | None] = {}
    for i, level in enumerate(schedule.levels):
        results = run_parallel(level, worker, max_workers)
        for f, err in results:
            if err is not None:
                failures[f] = err
    return failures


def _try(worker, x):
    try:
        worker(x)
        return True
    except Exception:
        return False


def _last_error():
    import traceback
    return RuntimeError(traceback.format_exc())
