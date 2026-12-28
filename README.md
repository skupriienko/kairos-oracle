# kairos-oracle

[![CI](https://github.com/skupriienko/kairos-oracle/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/kairos-oracle/actions/workflows/ci.yml) ![Version v0.1.1](https://img.shields.io/badge/version-v0.1.1-blue.svg) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)


`kairos-oracle` is a deterministic, zero-runtime-dependency local verification engine with CLI and stdio MCP interfaces.

## The Problem: Premature Commits & Missed Timing Windows

Avoid irreversible premature commits or missed opportunity windows: Kairos opportune-window urgency simulator, Gracian/Sun-Tzu/Machiavelli maxim oracle, and Strategos asymmetry-risk ranker with SHA-256 receipts.

## Installation

```bash
pip install -e .
```

## Quickstart

Run the verified quickstart script:

```bash
python examples/quickstart.py
kairos-oracle --help
```

```python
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
```

## Technical Architecture & Specialist Reference

See [docs/spec.md](docs/spec.md) for the full specification.

| Component | Responsibility |
| :--- | :--- |
| `engine.py` | `simulate_kairos_window`, `consult_gracian_oracle`, `score_strategos_matrix`, `compute_canonical_receipt`, `verify_canonical_receipt`. |
| `models.py` | Typed enums and dataclasses (`DoorType`, `TimingAction`, `KairosSimulation`, `StrategicMaxim`, `StrategosOption`, `StrategosReport`). |
| `cli.py` & `mcp_server.py` | CLI (`kairos`, `oracle`, `strategos`) and MCP server. |

- **CLI subcommands:** `kairos`, `oracle`, `strategos`
- **MCP server:** `kairos-oracle-mcp` (stdio JSON-RPC 2.0)

## Competitive Comparison Matrix

| Capability | `kairos-oracle` | `QuantLib-Python` | `scipy.optimize` | `Statsmodels` / `Arch` |
| :--- | :---: | :---: | :---: | :---: |
| Deterministic Offline Execution | Yes (`stdlib`) | Yes (C++ bind) | Yes (NumPy/SciPy) | Yes (NumPy/SciPy) |
| Runtime Dependencies | Zero | Heavy C++ | NumPy + SciPy | NumPy + SciPy |
| Opportune-Window & Door Type | Yes (`kairos`) | American options | Custom DP | No |
| Maxim Oracle + Strategos Ranker | Yes (`oracle`, `strategos`) | No | No | No |
| Built-In Stdio MCP Server | Yes (`kairos-oracle-mcp`) | No | No | No |


## When NOT to Use

- You need real-time financial market pricing, real-options Black-Scholes PDEs, or automated trading.
- You want an LLM-based freeform advisor rather than deterministic maxim matching and scoring.
- You require persistent audit-log storage.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/
