"""精简的运维脚本。

所有路径和阈值从 config.yaml 读取，不再硬编码。
"""

import os
import re
import subprocess
import sys
import time
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from harness.core.config import load_config
from harness.core.dep_analyzer import build_dep_graph, scan_directory
from harness.core.parallel import schedule_from_graph

# 让 cargo 可用
_cargo = Path.home() / ".cargo" / "bin"
if _cargo.exists() and str(_cargo) not in os.environ.get("PATH", ""):
    os.environ["PATH"] = f"{_cargo}:{os.environ.get('PATH', '')}"


def cmd_status(args):
    cfg = load_config(args.config)
    src_root = cfg.src_root
    if not src_root.exists():
        print(f"❌ src_root 不存在: {src_root}")
        return 1
    print(f"\n项目: {cfg.project.name}")
    print(f"src_root: {src_root}")
    print(f"rust_crate: {cfg.rust_crate_path}")
    print(f"tests_root: {cfg.tests_root}")
    print()
    files = scan_directory(src_root)
    print(f"源文件数: {len(files)}")
    if files:
        g = build_dep_graph(src_root, modules=cfg.modules or None)
        s = schedule_from_graph(g)
        print(f"依赖数: {sum(len(v) for v in g.edges.values())}")
        print(f"调度层数: {len(s.levels)}, 最大并发: {max((len(l) for l in s.levels), default=0)}")
    return 0


def cmd_check_metrics(args):
    """统计三大验证指标。"""
    cfg = load_config(args.config)
    rust_crate = cfg.rust_crate_path
    print(f"项目: {cfg.project.name}")
    print(f"rust_crate: {rust_crate}")
    if not rust_crate.exists():
        print("❌ rust_crate 不存在")
        return 1

    # 编译
    print("\n[1/3] cargo build --release ...")
    r = subprocess.run(
        ["cargo", "build", "--release", "--manifest-path", str(rust_crate / "Cargo.toml")],
        capture_output=True, text=True, timeout=300,
    )
    build_ok = r.returncode == 0
    print(f"   {('✅ ok' if build_ok else '❌ failed')}")

    # 测试
    print("\n[2/3] cargo test --release ...")
    r = subprocess.run(
        ["cargo", "test", "--release", "--manifest-path", str(rust_crate / "Cargo.toml")],
        capture_output=True, text=True, timeout=300,
    )
    test_lines = [l for l in (r.stdout + r.stderr).splitlines() if "test result:" in l]
    print(f"   {len(test_lines)} 个测试二进制")

    # unsafe 比例
    print("\n[3/3] unsafe 比例 ...")
    src = rust_crate / "src"
    total = 0; unsafe = 0
    for rs in src.glob("*.rs"):
        text = rs.read_text(errors="replace")
        total += len(text.splitlines())
        unsafe += len(re.findall(r"\bunsafe\b", text))
    pct = (unsafe / total * 100) if total else 0
    print(f"   unsafe 关键字: {unsafe}/{total} = {pct:.1f}%")
    print(f"   阈值: {cfg.verify.unsafe_threshold_pct}%")
    if pct < cfg.verify.unsafe_threshold_pct:
        print("   ✅ 通过")
    else:
        print("   ❌ 超标")

    return 0 if build_ok and pct < cfg.verify.unsafe_threshold_pct else 1


def main():
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--config", "-c", required=True)
    sub = p.add_subparsers(dest="cmd", required=True)

    sp1 = sub.add_parser("status", help="项目状态")
    sp1.set_defaults(func=cmd_status)

    sp2 = sub.add_parser("check", help="运行三大验证指标")
    sp2.set_defaults(func=cmd_check_metrics)

    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main() or 0)
