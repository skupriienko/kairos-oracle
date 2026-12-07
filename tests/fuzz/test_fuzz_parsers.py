"""Fuzz tests for Kairos bounds, Strategos empty options, and MCP 4 MiB guard."""

from __future__ import annotations

import io

import pytest

from kairos_gracian_strategem_oracle.engine import (
    score_strategos_matrix,
    simulate_kairos_window,
)
from kairos_gracian_strategem_oracle.mcp_server import MAX_MESSAGE_BYTES, serve_stdio


def test_fuzz_kairos_out_of_bounds_raises_value_error() -> None:
    with pytest.raises(ValueError):
        simulate_kairos_window(window_decay=-0.1, info_gain=0.5, reversibility=0.5)
    with pytest.raises(ValueError):
        simulate_kairos_window(window_decay=0.5, info_gain=1.2, reversibility=0.5)


def test_fuzz_strategos_empty_options_raises_value_error() -> None:
    with pytest.raises(ValueError):
        score_strategos_matrix(())


def test_fuzz_mcp_oversized_frame_rejected() -> None:
    oversized = b"{" + b"x" * (MAX_MESSAGE_BYTES + 16) + b"\n"
    in_buf = io.BytesIO(oversized)
    out_buf = io.BytesIO()
    serve_stdio(stdin=in_buf, stdout=out_buf)
    output = out_buf.getvalue().decode("utf-8")
    assert '"error"' in output
    assert "4 MiB" in output
