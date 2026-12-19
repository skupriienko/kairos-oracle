"""Property-based tests for Kairos timing bounds, oracle top-k, and receipts."""

from __future__ import annotations

import random

from kairos_oracle.engine import (
    compute_canonical_receipt,
    consult_gracian_oracle,
    simulate_kairos_window,
)


def test_property_kairos_net_score_equals_urgency_minus_wait() -> None:
    rng = random.Random(33)
    for _ in range(40):
        sim = simulate_kairos_window(
            window_decay=rng.uniform(0.0, 1.0),
            info_gain=rng.uniform(0.0, 1.0),
            reversibility=rng.uniform(0.0, 1.0),
        )
        assert (
            abs(
                sim.net_action_score
                - round(sim.kairos_urgency_index - sim.option_value_of_waiting, 4)
            )
            <= 1e-4
        )


def test_property_oracle_respects_top_k() -> None:
    for k in (1, 2, 3, 5):
        res = consult_gracian_oracle(("TIMING",), top_k=k)
        assert 1 <= len(res) <= k


def test_property_receipt_deterministic() -> None:
    p = {"k": "v", "n": 42}
    assert compute_canonical_receipt(p) == compute_canonical_receipt(p)
