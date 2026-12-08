# kairos-oracle Technical Specification

**Version:** `0.1.1`  
**License:** `Apache-2.0`  
**Package:** `kairos_oracle`

## 1. Problem & Scope

Avoid irreversible premature commits or missed opportunity windows: Kairos opportune-window urgency simulator, Gracian/Sun-Tzu/Machiavelli maxim oracle, and Strategos asymmetry-risk ranker with SHA-256 receipts.

## 2. Module Architecture

- **`engine.py`**: `simulate_kairos_window`, `consult_gracian_oracle`, `score_strategos_matrix`, `compute_canonical_receipt`, `verify_canonical_receipt`.
- **`models.py`**: Typed enums and dataclasses (`DoorType`, `TimingAction`, `KairosSimulation`, `StrategicMaxim`, `StrategosOption`, `StrategosReport`).
- **`cli.py` & `mcp_server.py`**: CLI (`kairos`, `oracle`, `strategos`) and MCP server.

## 3. CLI & MCP Interface

- **CLI binary:** `kairos-oracle` (subcommands: `kairos`, `oracle`, `strategos`)
- **MCP server:** `kairos-oracle-mcp` (stdio JSON-RPC 2.0, protocol `2026-07-28`)

## 4. Invariants

- Zero third-party runtime dependencies (`dependencies = []`).
- Deterministic outputs for identical inputs.
- Strict type checking (`mypy --strict`) and zero-warning test suite (`pytest -q`).
