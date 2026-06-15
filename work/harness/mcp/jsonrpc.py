"""JSON-RPC 2.0 over stdio — 通用 MCP 风格服务器骨架。

MCP server 用法（Opencode / LLM agent）：
  $ PYTHONPATH=work python3 -m harness.mcp.dep_analyzer
  > {"jsonrpc":"2.0","id":1,"method":"tools/list"}
  < {"jsonrpc":"2.0","id":1,"result":{"tools":[...]}}
  > {"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"analyze_file","arguments":{"src_root":"/path","file_path":"foo.cpp"}}}
  < {"jsonrpc":"2.0","id":2,"result":{"content":[{"type":"text","text":"..."}]}}
"""

from __future__ import annotations

import json
import sys
from typing import Any, Callable


class JsonRpcError(Exception):
    def __init__(self, code: int, message: str, data: Any = None):
        self.code = code
        self.message = message
        self.data = data

    def to_dict(self) -> dict:
        d = {"code": self.code, "message": self.message}
        if self.data is not None:
            d["data"] = self.data
        return d


# 错误码（JSON-RPC 标准）
PARSE_ERROR = -32700
INVALID_REQUEST = -32600
METHOD_NOT_FOUND = -32601
INVALID_PARAMS = -32602
INTERNAL_ERROR = -32603


def make_response(id: Any, result: Any) -> dict:
    return {"jsonrpc": "2.0", "id": id, "result": result}


def make_error(id: Any, code: int, message: str, data: Any = None) -> dict:
    err = {"code": code, "message": message}
    if data is not None:
        err["data"] = data
    return {"jsonrpc": "2.0", "id": id, "error": err}


def serve_stdio(
    tool_name: str,
    tools: list[dict],
    handlers: dict[str, Callable],
    in_stream=sys.stdin,
    out_stream=sys.stdout,
) -> None:
    """在 stdio 上运行 MCP server（同步、逐行）。

    Args:
        tool_name: server 名称（用于启动日志）
        tools: 工具描述列表 [{"name": ..., "description": ..., "inputSchema": ...}]
        handlers: 工具名 → 处理函数（args dict → result dict / str）
    """
    for line in in_stream:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as e:
            _send(out_stream, make_error(None, PARSE_ERROR, f"parse error: {e}"))
            continue

        id_ = req.get("id")
        method = req.get("method", "")
        params = req.get("params", {})

        try:
            if method == "initialize":
                result = {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": tool_name, "version": "0.1.0"},
                }
            elif method == "tools/list":
                result = {"tools": tools}
            elif method == "tools/call":
                name = params.get("name")
                arguments = params.get("arguments", {})
                if name not in handlers:
                    raise JsonRpcError(METHOD_NOT_FOUND, f"unknown tool: {name}")
                raw = handlers[name](arguments)
                # 字符串结果自动包装成 MCP content
                if isinstance(raw, str):
                    result = {"content": [{"type": "text", "text": raw}]}
                elif isinstance(raw, dict) and "content" in raw:
                    result = raw
                else:
                    result = {"content": [{"type": "text", "text": json.dumps(raw, indent=2)}]}
            elif method == "ping":
                result = {}
            else:
                raise JsonRpcError(METHOD_NOT_FOUND, f"unknown method: {method}")
            _send(out_stream, make_response(id_, result))
        except JsonRpcError as e:
            _send(out_stream, make_error(id_, e.code, e.message, e.data))
        except Exception as e:
            _send(out_stream, make_error(id_, INTERNAL_ERROR, str(e)))


def _send(out_stream, msg: dict) -> None:
    out_stream.write(json.dumps(msg) + "\n")
    out_stream.flush()
