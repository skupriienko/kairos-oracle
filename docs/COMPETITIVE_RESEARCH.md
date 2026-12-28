# Competitive Research — `kairos-oracle` (`v0.1.1`)

## Executive Summary

`kairos-oracle` addresses **deterministic decision-timing, reversibility classification, and asymmetry-risk ranking** for software engineering and strategic choices—without requiring `NumPy`, `SciPy`, `QuantLib`, or an LLM API. In quantitative and algorithmic domains, optimal-stopping and real-options problems are solved using **`QuantLib-Python`**, **`scipy.optimize`**, **`Statsmodels`/`Arch`**, or reinforcement-learning environments (**`Gymnasium`**). Those tools excel at continuous-time derivatives, stochastic processes, and Monte Carlo simulation, but none package Amazon-style **One-Way / Two-Way Door** timing heuristics, deterministic strategic maxims (Gracian/Sun-Tzu/Machiavelli), and SHA-256 receipts inside a zero-dependency stdio MCP server.

## Key Research Findings

1. **One-Way vs. Two-Way Doors Anchor Reversibility-First Timing:** Introduced in Jeff Bezos's 2015 Amazon Shareholder Letter (and paired with the **70% information rule** in 2016), sorting choices by **reversibility** (`ONE_WAY_DOOR` vs. `TWO_WAY_DOOR`) prevents organizations from stalling reversible experiments with heavy bureaucracy while still protecting against fatal irreversible bets.
2. **Real Options Generalize the Discrete Secretary Problem:** Optimal stopping theory bridges discrete ordinal search (the classic `1/e ≈ 37%` secretary threshold rule) and continuous-time real options (exercising vs. delaying an investment under stochastic cash flows). Both yield threshold stopping rules Balancing waiting cost (`window_decay`) against information gain (`info_gain`).
3. **`QuantLib-Python` Is the Derivatives Standard, Not a Lightweight Strategy Gate:** Backed by the open-source QuantLib community (`https://github.com/lballabio/QuantLib`), `QuantLib-Python` models American/Bermudan options (mathematically analogous to optimal stopping) via finite differences and Monte Carlo. It carries a heavy C++ compilation footprint and steep learning curve.
4. **`NumPy` / `SciPy` Power Custom Dynamic Programming & LSM Simulators:** Teams modeling real options with Least Squares Monte Carlo (Longstaff-Schwartz) typically build custom backward-induction loops in `scipy.optimize` (`https://github.com/scipy/scipy`). This offers full numerical control but requires maintaining bespoke code and scientific dependencies.
5. **`Statsmodels` & `Arch` Model Underlying Stochastic Processes:** Econometric libraries (`https://github.com/statsmodels/statsmodels`, `https://github.com/bashtage/arch`) fit Geometric Brownian Motion and volatility forecasts feeding real-options models, yet do not solve stopping boundaries or rank asymmetric engineering rollouts.
6. **Canonical Receipts Prevent Post-Hoc Rationalization:** Sealing timing simulations and `StrategosReport` rankings with SHA-256 digests (`compute_canonical_receipt()`) provides deterministic tamper evidence for ADR reviews without requiring a database.

## Competitor Profiles

### 1. `QuantLib-Python` (`lballabio/QuantLib`)
- **URL:** `https://github.com/lballabio/QuantLib`
- **Strengths:** Industry-standard C++/Python quantitative finance library for American/Bermudan option pricing, term structures, and stochastic volatility.
- **Limitations vs `kairos-oracle`:** Massive dependency and steep learning curve; built for financial derivatives rather than lightweight engineering timing or MCP agent workflows.

### 2. `SciPy` (`scipy/scipy`)
- **URL:** `https://github.com/scipy/scipy`
- **Strengths:** Flexible numerical optimization, root finding, and Monte Carlo integration for custom backward-induction and Least Squares Monte Carlo models.
- **Limitations vs `kairos-oracle`:** General math library with no built-in `DoorType` semantics, strategic maxim oracle, or canonical SHA-256 receipt interface.

### 3. `Statsmodels` & `Arch`
- **URLs:** `https://github.com/statsmodels/statsmodels`, `https://github.com/bashtage/arch`
- **Strengths:** Mature time-series econometrics, GARCH volatility forecasting, and statistical hypothesis testing.
- **Limitations vs `kairos-oracle`:** Estimate stochastic inputs rather than making reversible/irreversible timing recommendations.

### 4. `Gymnasium` (`Farama-Foundation/Gymnasium`)
- **URL:** `https://github.com/Farama-Foundation/Gymnasium`
- **Strengths:** Standard Markov Decision Process (MDP) environment interface for training RL agents on sequential stopping problems.
- **Limitations vs `kairos-oracle`:** Requires training loops, compute budgets, and non-deterministic policies—overkill for deterministic pre-commit gating.

## Multi-Dimensional Comparison Matrix

| Dimension | `kairos-oracle` | `QuantLib-Python` | `scipy.optimize` | `Statsmodels` / `Arch` | `Gymnasium` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Zero External Runtime Deps** | Yes (`stdlib`) | No (C++) | No (NumPy/SciPy) | No (NumPy/SciPy) | No (NumPy) |
| **Deterministic Timing Heuristics** | Yes (`kairos`) | No | Custom | No | No |
| **One-Way / Two-Way Door Model** | Yes (`DoorType`) | No | No | No | No |
| **Asymmetry-Risk Option Ranker** | Yes (`strategos`) | Financial payoff | Custom | No | Policy |
| **Curated Strategic Maxim Oracle** | Yes (`oracle`) | No | No | No | No |
| **Canonical SHA-256 Receipts** | Yes | No | No | No | No |
| **Built-In Stdio MCP Server** | Yes (`2026-07-28`) | No | No | No | No |
| **Black-Scholes / American Option PDEs** | No | Yes | Custom | No | No |
| **GARCH / Time-Series Forecasting** | No | No | Limited | Yes | No |
| **RL / MDP Policy Training** | No | No | No | No | Yes |

## When Competitors Are Strictly Superior

- **Choose `QuantLib-Python`** when pricing real-world financial options, credit derivatives, or interest-rate curves using validated C++ quantitative models.
- **Choose `SciPy` (`scipy.optimize`)** when implementing custom Least Squares Monte Carlo (LSM) real-options solvers or continuous backward-induction PDEs.
- **Choose `Statsmodels` / `Arch`** when fitting historical return distributions, GARCH volatility models, or econometric forecasts.
- **Choose `Gymnasium`** when formulating large-scale sequential stopping as an MDP and training reinforcement-learning policies.

## Decision Summary

| Primary Goal | Recommended Tool | Why |
| :--- | :--- | :--- |
| Fast engineering timing & asymmetry-risk gate via CLI/MCP | `kairos-oracle` (`v0.1.1`) | Zero runtime deps, SHA-256 receipts, `DoorType` semantics |
| Financial derivatives & American option pricing | `QuantLib-Python` | Validated quantitative finance library |
| Custom numerical real-options simulation (LSM) | `SciPy` / `NumPy` | Flexible array-based scientific stack |
| Volatility forecasting & econometric modeling | `Statsmodels` / `Arch` | Purpose-built time-series toolkits |
| RL-based optimal stopping policies | `Gymnasium` | Standard MDP simulation interface |

## Frequently Asked Questions

- **Does `kairos-oracle` price financial options or execute trades?** No. It uses deterministic urgency, information-gain, reversibility, and asymmetry heuristics for engineering and strategic decisions.
- **Why include a deterministic maxim oracle (`consult_gracian_oracle`)?** Tag-based retrieval guarantees repeatable results with zero LLM latency, cost, or hallucination.
- **Are results persisted to disk?** No. `kairos-oracle` is stateless; archive the emitted SHA-256 receipts externally if long-term retention is needed.

## Primary Sources

- `lballabio/QuantLib`: https://github.com/lballabio/QuantLib
- `scipy/scipy`: https://github.com/scipy/scipy
- `statsmodels/statsmodels`: https://github.com/statsmodels/statsmodels
- `bashtage/arch`: https://github.com/bashtage/arch
- `Farama-Foundation/Gymnasium`: https://github.com/Farama-Foundation/Gymnasium
- Amazon 2015/2016 Shareholder Letters (One-Way / Two-Way Doors, 70% Rule context): https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders

## Research Methodology

- Optimal-stopping, real-options, and reversibility frameworks were verified via targeted web searches.
- All `kairos-oracle` symbols (`simulate_kairos_window`, `consult_gracian_oracle`, `score_strategos_matrix`, `compute_canonical_receipt`, `verify_canonical_receipt`, `DoorType`, `TimingAction`, `KairosSimulation`, `StrategicMaxim`, `StrategosOption`, `StrategosReport`) reflect the repository's `README.md`.
- Zero unverified benchmark figures or synthetic speedups are claimed in this document.

## Layer-by-Layer Positioning

| Layer | `kairos-oracle` Role | Complementary Tool |
| :--- | :--- | :--- |
| Reversibility & Timing Heuristic | Core strength (`kairos`, `strategos`) | `kairos-oracle-mcp` in agent loops |
| Historical Volatility Inputs | Out of scope | `Statsmodels` / `Arch` |
| Numerical Real-Options PDEs | Out of scope | `QuantLib-Python` / `SciPy` |
| Sequential RL Stopping | Out of scope | `Gymnasium` |

## Related Documentation

- [README](../README.md)
- [Architecture](ARCHITECTURE.md)
- [Specification](spec.md)
- [Quickstart Example](../examples/quickstart.py)
- [License](../LICENSE)

## Glossary of Timing & Asymmetry Terms

- **Kairos Window:** Opportune timing window modeled by `window_decay`, `info_gain`, and `reversibility`.
- **One-Way Door (Type 1):** Irreversible or prohibitively costly decision requiring deliberate review.
- **Two-Way Door (Type 2):** Reversible experimental decision suited for rapid execution (~70% info rule).
- **Secretary Problem:** Classic discrete optimal-stopping problem solved by the `1/e ≈ 37%` observation threshold.
- **Real Option:** Right—without obligation—to delay, expand, or abandon a project under uncertainty.
- **Asymmetry Bonus:** Skewed payoff profile where capped downside unlocks disproportionate upside.
- **Canonical Receipt:** Deterministic SHA-256 digest produced by `compute_canonical_receipt()` and verified via `verify_canonical_receipt()`.

## Adoption Checklist

1. Run `python examples/quickstart.py` to confirm `simulate_kairos_window`, `consult_gracian_oracle`, and `score_strategos_matrix` pass offline.
2. Classify every candidate decision's `reversibility` before running `kairos-oracle`.
3. Archive emitted SHA-256 receipts in your ADR or PR ledger when auditing consequential commitments.
4. Escalate quantitative financial option pricing directly to `QuantLib-Python` or custom `SciPy` LSM models.

## Maintenance & Re-Audit Cadence

- Re-check `QuantLib-Python`, `SciPy`, `Statsmodels`, `Arch`, and `Gymnasium` ecosystem notes annually.
- Verify `kairos-oracle` maintains zero external runtime dependencies on Python `3.11+` stdlib.
- Keep `kairos-oracle-mcp` compliant with stdio JSON-RPC 2.0 (`protocolVersion: 2026-07-28`).

## Comparison Summary: Decision Scope

| Scope | Recommended Tool | Notes |
| :--- | :--- | :--- |
| Engineering timing & canary vs. cutover ranking | `kairos-oracle` | Zero deps, SHA-256 receipts, MCP |
| Financial derivatives & American options | `QuantLib-Python` | Validated C++ quantitative finance |
| Custom numerical LSM real-options PDEs | `SciPy` / `NumPy` | Flexible array-based modeling |
| Time-series volatility forecasting | `Statsmodels` / `Arch` | Econometric GARCH/ARIMA tools |
