"""End-to-end integration tests for CLI and MCP 2026-07-28 stdio server."""

from __future__ import annotations

import io
import json
from pathlib import Path

from kairos_gracian_strategem_oracle.cli import main as cli_main
from kairos_gracian_strategem_oracle.mcp_server import MCP_PROTOCOL_VERSION, serve_stdio


def test_integration_cli_kairos_oracle_and_strategos(tmp_path: Path, capsys: object) -> None:
    assert (
        cli_main(
            [
                "kairos",
                "--window-decay",
                "0.8",
                "--info-gain",
                "0.2",
                "--reversibility",
                "0.9",
            ]
        )
        == 0
    )
    out_k = json.loads(capsys.readouterr().out)  # type: ignore[attr-defined]
    assert out_k["recommended_action"] == "ACT_NOW"

    assert cli_main(["oracle", "--tags", "TIMING,ASYMMETRY", "--top-k", "2"]) == 0
    out_o = json.loads(capsys.readouterr().out)  # type: ignore[attr-defined]
    assert out_o["count"] == 2

    matrix_file = tmp_path / "matrix.json"
    matrix_file.write_text(
        json.dumps(
            {
                "options": [
                    {
                        "option_id": "X",
                        "payoff": 5.0,
                        "asymmetry_bonus": 4.0,
                        "irreversibility_risk": 1.0,
                    },
                    {
                        "option_id": "Y",
                        "payoff": 6.0,
                        "asymmetry_bonus": 0.0,
                        "irreversibility_risk": 4.0,
                    },
                ]
            }
        ),
        encoding="utf-8",
    )
    assert cli_main(["strategos", str(matrix_file)]) == 0
    out_s = json.loads(capsys.readouterr().out)  # type: ignore[attr-defined]
    assert out_s["best_option_id"] == "X"


def test_integration_mcp_stdio_protocol_2026_07_28() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "simulate_kairos_window",
                "arguments": {"window_decay": 0.8, "info_gain": 0.2, "reversibility": 0.9},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "consult_gracian_oracle",
                "arguments": {"tags": ["TIMING"], "top_k": 2},
            },
        },
    ]
    raw_in = "\n".join(json.dumps(r) for r in requests) + "\n"
    in_buf = io.BytesIO(raw_in.encode("utf-8"))
    out_buf = io.BytesIO()
    assert serve_stdio(stdin=in_buf, stdout=out_buf) == 0

    lines = [json.loads(line) for line in out_buf.getvalue().decode("utf-8").splitlines() if line]
    assert len(lines) == 5
    assert lines[0]["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION
    assert lines[1]["result"] == {}
    assert len(lines[2]["result"]["tools"]) >= 4

    kairos_res = json.loads(lines[3]["result"]["content"][0]["text"])
    assert kairos_res["door_type"] == "TWO_WAY_DOOR"
    oracle_res = json.loads(lines[4]["result"]["content"][0]["text"])
    assert oracle_res["count"] == 2
