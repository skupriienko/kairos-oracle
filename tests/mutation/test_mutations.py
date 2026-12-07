"""Mutation tests verifying single-parameter perturbations alter decisions."""

from __future__ import annotations

from kairos_gracian_strategem_oracle.engine import (
    compute_canonical_receipt,
    score_strategos_matrix,
    simulate_kairos_window,
)
from kairos_gracian_strategem_oracle.models import StrategosOption


def test_mutation_reversibility_flip_changes_door_type() -> None:
    s1 = simulate_kairos_window(window_decay=0.5, info_gain=0.5, reversibility=0.49)
    s2 = simulate_kairos_window(window_decay=0.5, info_gain=0.5, reversibility=0.50)
    assert s1.door_type == "ONE_WAY_DOOR"
    assert s2.door_type == "TWO_WAY_DOOR"


def test_mutation_risk_increase_flips_best_option() -> None:
    o1 = StrategosOption("A", "A", 10.0, 0.0, 0.0)
    o2 = StrategosOption("B", "B", 9.0, 0.0, 0.0)
    assert score_strategos_matrix((o1, o2)).best_option_id == "A"
    o1_risky = StrategosOption("A", "A", 10.0, 0.0, 5.0)
    assert score_strategos_matrix((o1_risky, o2)).best_option_id == "B"


def test_mutation_receipt_changes_on_edit() -> None:
    assert compute_canonical_receipt({"a": 1}) != compute_canonical_receipt({"a": 2})
