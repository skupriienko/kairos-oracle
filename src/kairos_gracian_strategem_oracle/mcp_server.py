"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for kairos-gracian-strategem-oracle."""

from __future__ import annotations

import json
import sys
from typing import Any, BinaryIO

from kairos_gracian_strategem_oracle.engine import (
    ENGINE_VERSION,
    compute_canonical_receipt,
    consult_gracian_oracle,
    score_strategos_matrix,
    simulate_kairos_window,
    verify_canonical_receipt,
)
from kairos_gracian_strategem_oracle.license_guard import LicenseError, require_license
from kairos_gracian_strategem_oracle.models import StrategosOption

MCP_PROTOCOL_VERSION = "2026-07-28"
MAX_MESSAGE_BYTES = 4 * 1024 * 1024  # 4 MiB frame guard

TOOLS_SPEC: list[dict[str, Any]] = [
    {
        "name": "simulate_kairos_window",
        "description": "Simulate Kairos opportune-window urgency and irreversibility door type.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "window_decay": {"type": "number"},
                "info_gain": {"type": "number"},
                "reversibility": {"type": "number"},
            },
            "required": ["window_decay", "info_gain", "reversibility"],
        },
    },
    {
        "name": "consult_gracian_oracle",
        "description": "Match situational tags against Gracian, Sun Tzu, and Machiavelli maxims.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "tags": {"type": "array", "items": {"type": "string"}},
                "top_k": {"type": "integer", "default": 3},
            },
            "required": ["tags"],
        },
    },
    {
        "name": "score_strategos_matrix",
        "description": "Rank strategic options by payoff, asymmetry bonus, and risk.",
        "inputSchema": {
            "type": "object",
            "properties": {"options": {"type": "array", "items": {"type": "object"}}},
            "required": ["options"],
        },
    },
    {
        "name": "verify_decision_receipt",
        "description": "Verify canonical SHA-256 receipt over a decision payload.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "payload": {"type": "object"},
                "expected_sha256": {"type": "string"},
            },
            "required": ["payload", "expected_sha256"],
        },
    },
]


def _call_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "simulate_kairos_window":
        out = simulate_kairos_window(
            window_decay=float(arguments["window_decay"]),
            info_gain=float(arguments["info_gain"]),
            reversibility=float(arguments["reversibility"]),
        ).to_dict()
        out["receipt_sha256"] = compute_canonical_receipt(out)
        return out

    if name == "consult_gracian_oracle":
        tags = tuple(str(t) for t in arguments["tags"])
        maxims = consult_gracian_oracle(tags, top_k=int(arguments.get("top_k", 3)))
        return {"count": len(maxims), "maxims": [m.to_dict() for m in maxims]}

    if name == "score_strategos_matrix":
        options = tuple(
            StrategosOption(
                option_id=str(o["option_id"]),
                label=str(o.get("label", o["option_id"])),
                payoff=float(o["payoff"]),
                asymmetry_bonus=float(o.get("asymmetry_bonus", 0.0)),
                irreversibility_risk=float(o.get("irreversibility_risk", 0.0)),
            )
            for o in arguments["options"]
        )
        strat_out = score_strategos_matrix(options).to_dict()
        strat_out["receipt_sha256"] = compute_canonical_receipt(strat_out)
        return strat_out

    if name == "verify_decision_receipt":
        payload = arguments["payload"]
        if not isinstance(payload, dict):
            raise ValueError("payload must be an object.")
        verified = verify_canonical_receipt(payload, str(arguments["expected_sha256"]))
        return {"verified": verified}

    raise KeyError(f"Unknown tool: {name}")


def handle_jsonrpc_request(request: dict[str, Any]) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request and return a response dict (or None for notify)."""
    req_id = request.get("id")
    method = request.get("method")
    params = request.get("params") or {}

    if not isinstance(method, str):
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32600, "message": "Invalid Request: missing method."},
        }

    if method == "notifications/initialized":
        return None

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {
                    "name": "kairos-gracian-strategem-oracle-mcp",
                    "version": ENGINE_VERSION,
                },
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS_SPEC}}

    if method == "tools/call":
        try:
            require_license()
        except LicenseError as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32002, "message": str(exc)},
            }
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": "Invalid tools/call parameters."},
            }
        try:
            result = _call_tool(tool_name, arguments)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(result)}],
                    "isError": False,
                },
            }
        except KeyError as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": str(exc)},
            }
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                    "isError": True,
                },
            }

    if req_id is None:
        return None
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def _read_framed_message(stream: BinaryIO) -> bytes | None:
    """Read either a Content-Length framed or newline-delimited message with 4 MiB guard."""
    first_line = stream.readline(MAX_MESSAGE_BYTES + 1)
    if not first_line:
        return None
    if len(first_line) > MAX_MESSAGE_BYTES:
        raise ValueError("Payload exceeds 4 MiB maximum message size.")

    stripped = first_line.strip()
    if not stripped:
        return b""

    if stripped.lower().startswith(b"content-length:"):
        _, _, len_val = stripped.partition(b":")
        content_length = int(len_val.strip())
        if content_length < 0 or content_length > MAX_MESSAGE_BYTES:
            raise ValueError(f"Content-Length {content_length} exceeds 4 MiB guard.")
        while True:
            hdr = stream.readline(MAX_MESSAGE_BYTES + 1)
            if not hdr or hdr in {b"\r\n", b"\n"}:
                break
        body = stream.read(content_length)
        if len(body) != content_length:
            raise ValueError("Truncated Content-Length body.")
        return body

    return stripped


def serve_stdio(
    stdin: BinaryIO | None = None,
    stdout: BinaryIO | None = None,
) -> int:
    """Run the MCP 2026-07-28 stdio JSON-RPC 2.0 loop."""
    in_stream = stdin or sys.stdin.buffer
    out_stream = stdout or sys.stdout.buffer

    while True:
        try:
            raw = _read_framed_message(in_stream)
        except ValueError as exc:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": str(exc)},
            }
            out_stream.write((json.dumps(err_resp) + "\n").encode("utf-8"))
            out_stream.flush()
            continue

        if raw is None:
            break
        if not raw:
            continue

        try:
            req = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"},
            }
            out_stream.write((json.dumps(err_resp) + "\n").encode("utf-8"))
            out_stream.flush()
            continue

        if not isinstance(req, dict):
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Invalid Request: expected JSON object."},
            }
            out_stream.write((json.dumps(err_resp) + "\n").encode("utf-8"))
            out_stream.flush()
            continue

        resp = handle_jsonrpc_request(req)
        if resp is not None:
            out_stream.write((json.dumps(resp) + "\n").encode("utf-8"))
            out_stream.flush()

    return 0


def main() -> int:
    """MCP server CLI entrypoint."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
