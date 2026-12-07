"""Unit tests for Kairos Timing Simulator & Gracian/Sun-Tzu/Machiavelli Oracle."""

from __future__ import annotations

from pathlib import Path

import pytest

from kairos_gracian_strategem_oracle.engine import (
    compute_canonical_receipt,
    consult_gracian_oracle,
    score_strategos_matrix,
    simulate_kairos_window,
    verify_canonical_receipt,
)
from kairos_gracian_strategem_oracle.license_guard import (
    LicenseError,
    check_license,
    require_license,
)
from kairos_gracian_strategem_oracle.models import StrategosOption


def test_kairos_two_way_vs_one_way_door() -> None:
    fast = simulate_kairos_window(window_decay=0.9, info_gain=0.2, reversibility=0.8)
    assert fast.door_type == "TWO_WAY_DOOR"
    assert fast.recommended_action == "ACT_NOW"

    cautious = simulate_kairos_window(window_decay=0.1, info_gain=0.9, reversibility=0.2)
    assert cautious.door_type == "ONE_WAY_DOOR"
    assert cautious.recommended_action == "WAIT_FOR_INFO"


def test_gracian_oracle_tag_matching() -> None:
    maxims = consult_gracian_oracle(("ASYMMETRY", "TIMING"), top_k=2)
    assert len(maxims) == 2
    assert any("ASYMMETRY" in m.tags for m in maxims)


def test_strategos_matrix_and_receipt() -> None:
    opts = (
        StrategosOption("O1", "Direct Assault", 10.0, 0.0, 8.0),
        StrategosOption("O2", "Flank Probe", 8.0, 6.0, 1.0),
    )
    rep = score_strategos_matrix(opts)
    assert rep.best_option_id == "O2"
    rcpt = compute_canonical_receipt(rep.to_dict())
    assert verify_canonical_receipt(rep.to_dict(), rcpt) is True


def test_license_guard_community_and_enforced(tmp_path: Path) -> None:
    assert check_license(enforce=False).authorized is True
    missing = tmp_path / "missing"
    assert check_license(enforce=True, license_key="bad", key_path=missing).authorized is False
    with pytest.raises(LicenseError):
        require_license(enforce=True, license_key="bad", key_path=missing)

    key_file = tmp_path / "license.key"
    key_file.write_text("kairos_oracle_live_token_123456", encoding="utf-8")
    status = require_license(enforce=True, key_path=key_file)
    assert status.authorized is True
    assert status.tier == "enterprise"
