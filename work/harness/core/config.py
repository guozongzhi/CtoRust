"""YAML 配置加载与校验。

任何 C/C++ 项目通过填写一份 config.yaml 即可被 harness 驱动，无需改代码。
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - exercised on minimal Python envs
    yaml = None


@dataclass
class ProjectConfig:
    name: str
    src_root: str
    tests_root: str | None = None
    perf_root: str | None = None
    build_dir: str | None = None
    public_header: str | None = None
    extra_c_flags: list[str] = field(default_factory=list)


@dataclass
class OutputConfig:
    rust_crate: str
    crate_name: str = "lib_rs"
    base_path: str = "."


@dataclass
class BuildConfig:
    configure: list[str] = field(default_factory=list)
    make: list[str] = field(default_factory=list)
    static_lib: str | None = None


@dataclass
class FfiConfig:
    enabled: bool = False
    header: str | None = None
    static_lib: str | None = None
    link_libs: list[str] = field(default_factory=list)
    target_os_libs: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class VerifyConfig:
    perf_threshold_pct: float = 95.0
    unsafe_threshold_pct: float = 10.0
    max_parallel_translations: int = 4
    test_count_target: int = 0


@dataclass
class Config:
    project: ProjectConfig
    output: OutputConfig
    build: BuildConfig
    ffi: FfiConfig
    verify: VerifyConfig
    modules: dict[str, list[str]] = field(default_factory=dict)
    raw: dict = field(default_factory=dict)

    @property
    def src_root(self) -> Path:
        return Path(self.output.base_path) / self.project.src_root

    @property
    def tests_root(self) -> Path | None:
        if not self.project.tests_root:
            return None
        return Path(self.output.base_path) / self.project.tests_root

    @property
    def perf_root(self) -> Path | None:
        if not self.project.perf_root:
            return None
        return Path(self.output.base_path) / self.project.perf_root

    @property
    def build_dir(self) -> Path | None:
        if not self.project.build_dir:
            return None
        return Path(self.output.base_path) / self.project.build_dir

    @property
    def rust_crate_path(self) -> Path:
        return Path(self.output.base_path) / self.output.rust_crate


def load_config(path: str | Path) -> Config:
    """加载 YAML 配置。"""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"config not found: {path}")
    text = path.read_text()
    if yaml is not None:
        raw = yaml.safe_load(text) or {}
    else:
        raw = _parse_simple_yaml(text)
    return _to_config(raw)


def _parse_simple_yaml(text: str) -> dict[str, Any]:
    """Parse the small YAML subset used by this harness when PyYAML is absent."""
    lines: list[tuple[int, str]] = []
    for raw in text.splitlines():
        line = _strip_comment(raw).rstrip()
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        lines.append((indent, line.strip()))
    if not lines:
        return {}
    value, pos = _parse_block(lines, 0, lines[0][0])
    if pos != len(lines):
        raise ValueError(f"cannot parse config near: {lines[pos][1]}")
    if not isinstance(value, dict):
        raise ValueError("top-level YAML document must be a mapping")
    return value


def _strip_comment(line: str) -> str:
    quote = ""
    escaped = False
    out = []
    for ch in line:
        if escaped:
            out.append(ch)
            escaped = False
            continue
        if ch == "\\" and quote:
            out.append(ch)
            escaped = True
            continue
        if ch in ("'", '"'):
            if quote == ch:
                quote = ""
            elif not quote:
                quote = ch
            out.append(ch)
            continue
        if ch == "#" and not quote:
            break
        out.append(ch)
    return "".join(out)


def _parse_block(lines: list[tuple[int, str]], pos: int, indent: int) -> tuple[Any, int]:
    if pos >= len(lines):
        return {}, pos
    if lines[pos][0] < indent:
        return {}, pos
    if lines[pos][1].startswith("- "):
        return _parse_list(lines, pos, indent)
    return _parse_dict(lines, pos, indent)


def _parse_dict(lines: list[tuple[int, str]], pos: int, indent: int) -> tuple[dict[str, Any], int]:
    result: dict[str, Any] = {}
    while pos < len(lines):
        line_indent, text = lines[pos]
        if line_indent < indent:
            break
        if line_indent > indent:
            raise ValueError(f"unexpected indentation near: {text}")
        if text.startswith("- "):
            break
        key_text, value_text = _split_key_value(text)
        key = _parse_key(key_text)
        if value_text:
            result[key] = _parse_scalar(value_text)
            pos += 1
            continue
        pos += 1
        if pos < len(lines) and lines[pos][0] > indent:
            child, pos = _parse_block(lines, pos, lines[pos][0])
            result[key] = child
        else:
            result[key] = {}
    return result, pos


def _parse_list(lines: list[tuple[int, str]], pos: int, indent: int) -> tuple[list[Any], int]:
    result: list[Any] = []
    while pos < len(lines):
        line_indent, text = lines[pos]
        if line_indent < indent:
            break
        if line_indent > indent:
            raise ValueError(f"unexpected indentation near: {text}")
        if not text.startswith("- "):
            break
        item = text[2:].strip()
        pos += 1
        if item:
            result.append(_parse_scalar(item))
        elif pos < len(lines) and lines[pos][0] > indent:
            child, pos = _parse_block(lines, pos, lines[pos][0])
            result.append(child)
        else:
            result.append(None)
    return result, pos


def _split_key_value(text: str) -> tuple[str, str]:
    quote = ""
    escaped = False
    for i, ch in enumerate(text):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and quote:
            escaped = True
            continue
        if ch in ("'", '"'):
            if quote == ch:
                quote = ""
            elif not quote:
                quote = ch
            continue
        if ch == ":" and not quote:
            return text[:i].strip(), text[i + 1 :].strip()
    raise ValueError(f"expected key/value pair: {text}")


def _parse_key(value: str) -> str:
    return str(_parse_scalar(value))


def _parse_scalar(value: str) -> Any:
    import ast

    value = value.strip()
    if not value:
        return ""
    lowered = value.lower()
    if lowered in {"true", "false"}:
        return lowered == "true"
    if lowered in {"null", "none", "~"}:
        return None
    if value.startswith("[") and value.endswith("]"):
        return ast.literal_eval(value)
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return ast.literal_eval(value)
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        return value


def _to_config(raw: dict) -> Config:
    p = raw.get("project", {}) or {}
    project = ProjectConfig(
        name=p.get("name", "unnamed"),
        src_root=p.get("src_root", "src"),
        tests_root=p.get("tests_root"),
        perf_root=p.get("perf_root"),
        build_dir=p.get("build_dir"),
        public_header=p.get("public_header"),
        extra_c_flags=p.get("extra_c_flags", []) or [],
    )
    o = raw.get("output", {}) or {}
    output = OutputConfig(
        rust_crate=o.get("rust_crate", "rust_out"),
        crate_name=o.get("crate_name", "lib_rs"),
        base_path=o.get("base_path", "."),
    )
    b = raw.get("build", {}) or {}
    build = BuildConfig(
        configure=b.get("configure", []) or [],
        make=b.get("make", []) or [],
        static_lib=b.get("static_lib"),
    )
    f = raw.get("ffi", {}) or {}
    ffi = FfiConfig(
        enabled=bool(f.get("enabled", False)),
        header=f.get("header"),
        static_lib=f.get("static_lib"),
        link_libs=f.get("link_libs", []) or [],
        target_os_libs=f.get("target_os_libs", {}) or {},
    )
    v = raw.get("verify", {}) or {}
    verify = VerifyConfig(
        perf_threshold_pct=float(v.get("perf_threshold_pct", 95.0)),
        unsafe_threshold_pct=float(v.get("unsafe_threshold_pct", 10.0)),
        max_parallel_translations=int(v.get("max_parallel_translations", 4)),
        test_count_target=int(v.get("test_count_target", 0)),
    )
    modules = raw.get("modules", {}) or {}
    return Config(
        project=project, output=output, build=build,
        ffi=ffi, verify=verify, modules=modules, raw=raw,
    )
