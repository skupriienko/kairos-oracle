# Architecture — `kairos-oracle` (`v0.1.1`)

`kairos-oracle` is a deterministic, zero-runtime-dependency Python `3.11+` local decision-timing and asymmetry-ranking engine. It combines three complementary primitives—a **Kairos opportune-window urgency simulator**, a **Gracian / Sun-Tzu / Machiavelli maxim oracle**, and a **Strategos asymmetry-risk ranker**—sealed with canonical SHA-256 receipts and exposed over CLI (`kairos-oracle`) and stdio MCP `2026-07-28` (`kairos-oracle-mcp`).

## Decision-Timing & Receipt Pipeline

```text
  Timing Inputs (window_decay, info_gain, reversibility) / Tags / Options
                                   |
                                   v
  +-------------------------------------------------------------------+
  |  src/kairos_oracle/engine.py (Pure Python 3.11+ Stdlib Core)      |
  |  1. simulate_kairos_window()   -> KairosSimulation                |
  |  2. consult_gracian_oracle()   -> tuple[StrategicMaxim, ...]      |
  |  3. score_strategos_matrix()   -> StrategosReport                 |
  +-------------------------------------------------------------------+
                                   |
                                   v
  +-------------------------------------------------------------------+
  |  Canonical Receipt Engine                                         |
  |  compute_canonical_receipt() / verify_canonical_receipt() SHA-256 |
  +-------------------------------------------------------------------+
                                   |
                                   v
  +-------------------------------------------------------------------+
  |  cli.py (kairos | oracle | strategos) | mcp_server.py (JSON-RPC)  |
  +-------------------------------------------------------------------+
```

## Module Breakdown (`src/kairos_oracle/`)

| Module | Primary Symbols | Responsibility |
| :--- | :--- | :--- |
| `src/kairos_oracle/engine.py` | `simulate_kairos_window`, `consult_gracian_oracle`, `score_strategos_matrix`, `compute_canonical_receipt`, `verify_canonical_receipt` | Deterministic timing simulation, maxim matching, asymmetry-risk ranking, and SHA-256 receipt sealing |
| `src/kairos_oracle/models.py` | `DoorType`, `TimingAction`, `KairosSimulation`, `StrategicMaxim`, `StrategosOption`, `StrategosReport` | Typed enums and dataclasses enforcing explicit schema contracts |
| `src/kairos_oracle/cli.py` | `kairos`, `oracle`, `strategos` | Command-line interface supporting scripted CI/local invocation |
| `src/kairos_oracle/mcp_server.py` | `kairos-oracle-mcp` | Stdio JSON-RPC 2.0 MCP server (`protocolVersion: 2026-07-28`) |

## Core Primitives

### 1. Kairos Opportune-Window Simulator (`simulate_kairos_window`)
Evaluates the tension between **`window_decay`** (cost of waiting), **`info_gain`** (value of gathering more information), and **`reversibility`** (`DoorType` classification inspired by one-way vs. two-way doors). Produces `KairosSimulation` with `net_action_score` and `recommended_action` (`TimingAction`).

### 2. Strategic Maxim Oracle (`consult_gracian_oracle`)
Performs deterministic tag matching (e.g., `("timing", "leverage")`) over curated Gracian, Sun-Tzu, and Machiavelli strategic maxims, returning up to `top_k` `StrategicMaxim` entries with zero LLM randomness.

### 3. Strategos Asymmetry-Risk Ranker (`score_strategos_matrix`)
Scores competing `StrategosOption` candidates across `payoff`, `asymmetry_bonus`, and `irreversibility_risk`. For example, a canary rollout (`payoff=8.0, asymmetry_bonus=3.0, irreversibility_risk=1.0`) deterministically outranks a big-bang cutover (`payoff=8.0, asymmetry_bonus=0.5, irreversibility_risk=7.0`), returning `best_option_id == "opt1"`.

### 4. Canonical SHA-256 Receipts
`compute_canonical_receipt()` and `verify_canonical_receipt()` seal decision outputs into reproducible SHA-256 digests so downstream review workflows can prove inputs and verdicts were not altered.

## Failure Modes & Effects Analysis (AIAG-VDA FMEA)

| ID | Failure Mode | Effect | S | O | D | AP | Mitigation |
| :--- | :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| KO-01 | Used for live financial option pricing | Mispriced derivatives / capital loss | 9 | 2 | 2 | High | Document explicit non-goal; use `QuantLib` for PDEs |
| KO-02 | Out-of-range timing parameters | Skewed `net_action_score` | 7 | 4 | 2 | Med | Typed inputs and deterministic validation in `engine.py` |
| KO-03 | Unmatched maxim tags | Empty `consult_gracian_oracle` result | 4 | 4 | 2 | Low | Return bounded tuple (`len <= top_k`) cleanly |
| KO-04 | Tampered decision receipt | Broken audit verification | 8 | 2 | 2 | Med | `verify_canonical_receipt()` checks SHA-256 digest |
| KO-05 | Irreversible option disguised as reversible | Premature high-risk commit | 9 | 3 | 3 | High | Explicit `reversibility` & `irreversibility_risk` scoring |
| KO-06 | Expected persistent audit-log storage | Missing historical records | 5 | 3 | 2 | Low | Clarify stateless design in README & ARCHITECTURE |

## Operational Runbook

```bash
# Editable install
pip install -e .

# Run bundled quickstart verification script
python examples/quickstart.py

# Inspect CLI subcommands: kairos, oracle, strategos
kairos-oracle --help
```

## Explicit Architectural Non-Goals

- **Not Financial Pricing Software:** Does not implement Black-Scholes PDEs, stochastic volatility models, or automated trading.
- **Not an LLM Advisor:** Uses deterministic tag matching and arithmetic scoring rather than generative prose.
- **Not a Persistent Database:** Stateless engine; callers archive returned SHA-256 receipts externally if long-term storage is required.

## Packaging & Security Posture

- Python `3.11+` with **zero external runtime dependencies**.
- Apache-2.0 licensed (`LICENSE`).
- Zero outbound network calls; runs safely in air-gapped CI environments.

## Example Integration

```python
from kairos_oracle import (
    StrategosOption,
    consult_gracian_oracle,
    score_strategos_matrix,
    simulate_kairos_window,
)

sim = simulate_kairos_window(window_decay=0.8, info_gain=0.2, reversibility=0.7)
maxims = consult_gracian_oracle(("timing", "leverage"), top_k=2)
rep = score_strategos_matrix((
    StrategosOption("opt1", "Canary rollout", payoff=8.0, asymmetry_bonus=3.0, irreversibility_risk=1.0),
    StrategosOption("opt2", "Big bang cutover", payoff=8.0, asymmetry_bonus=0.5, irreversibility_risk=7.0),
))
assert rep.best_option_id == "opt1"
```

## Related Documentation

- [README](../README.md)
- [Specification](spec.md)
- [Competitive Research](COMPETITIVE_RESEARCH.md)
- [Quickstart Example](../examples/quickstart.py)
- [License](../LICENSE)
