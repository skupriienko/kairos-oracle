# kairos-gracian-strategem-oracle

[![CI](https://github.com/skupriienko/kairos-gracian-strategem-oracle/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/kairos-gracian-strategem-oracle/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-brightgreen.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

Zero-dependency strategic timing and decision suite: Kairos opportune-window simulator plus Gracian, Sun Tzu, and Machiavelli situational decision matrix oracle.

## Why It Exists

Sound strategies fail when executed at the wrong tempo or without asymmetric payoff modeling. `kairos-gracian-strategem-oracle` combines deterministic timing simulation with classical strategic maxims and cryptographic decision receipts.

## First-Principles Architecture

- **Kairos Opportune-Window Simulator (`engine.py`)**: Models readiness, competitive pressure, and window decay (`simulate_kairos_window`) to pinpoint optimal action windows (`KairosSimulation`).
- **Gracian / Sun Tzu / Machiavelli Oracle**: Queries a curated `MAXIMS_CORPUS` (`consult_gracian_oracle`) matched to situational parameters.
- **Strategos Decision Matrix Scorer**: Evaluates `StrategosOption` alternatives (`score_strategos_matrix`) and signs outputs with canonical SHA-256 receipts (`compute_canonical_receipt`, `verify_canonical_receipt`).

## Installation

```bash
pip install "git+https://github.com/skupriienko/kairos-gracian-strategem-oracle.git"
```

## CLI Quickstart

Available subcommands: `kairos`, `oracle`, `strategos`

```bash
kairos-gracian-strategem-oracle --help
kairos-gracian-strategem-oracle kairos --help
```

## Python API Quickstart

```python
from kairos_gracian_strategem_oracle import simulate_kairos_window, consult_gracian_oracle

sim = simulate_kairos_window(readiness=0.82, window_decay=0.15, horizon=10)
print(sim)
```

## MCP Server Configuration

Expose this toolkit over stdio JSON-RPC 2.0 (`MCP 2026-07-28`) via `kairos-gracian-strategem-oracle-mcp`.

Available MCP tools: `simulate_kairos_window`, `consult_gracian_oracle`, `score_strategos_matrix`, `verify_decision_receipt`

```json
{
  "mcpServers": {
    "kairos-gracian-strategem-oracle": {
      "command": "kairos-gracian-strategem-oracle-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **Apache-2.0** for open-source and Community Seed use (free for organizations with `<200` employees and `<$10M` annual revenue). See [LICENSE](LICENSE) and [LICENSE-COMMERCIAL.md](LICENSE-COMMERCIAL.md) for commercial SLA and enterprise licensing terms.
