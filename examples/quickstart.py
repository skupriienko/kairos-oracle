"""Quickstart example for kairos-oracle."""

from kairos_oracle import (
    StrategosOption,
    consult_gracian_oracle,
    score_strategos_matrix,
    simulate_kairos_window,
)

sim = simulate_kairos_window(window_decay=0.8, info_gain=0.2, reversibility=0.7)
assert sim.net_action_score is not None

maxims = consult_gracian_oracle(("timing", "leverage"), top_k=2)
assert len(maxims) <= 2

rep = score_strategos_matrix(
    (
        StrategosOption(
            "opt1", "Canary rollout", payoff=8.0, asymmetry_bonus=3.0, irreversibility_risk=1.0
        ),
        StrategosOption(
            "opt2", "Big bang cutover", payoff=8.0, asymmetry_bonus=0.5, irreversibility_risk=7.0
        ),
    )
)
assert rep.best_option_id == "opt1"
print("kairos-oracle quickstart OK:", sim.recommended_action, rep.best_option_id)
