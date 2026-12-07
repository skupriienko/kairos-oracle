# kairos-gracian-strategem-oracle

Zero-dependency **Strategic Timing & Situational Decision Suite**:
1. **Kairos (#62)**: Opportune-window & irreversibility (`ONE_WAY_DOOR` vs `TWO_WAY_DOOR`) timing simulator.
2. **Oraculo / Gracian / Strategos (#175, #226, #291, #241)**: Deterministic Balthasar Gracian, Sun Tzu & Machiavelli situational decision matrix CLI/MCP.

## CLI Usage

```bash
kairos-gracian-strategem-oracle kairos --window-decay 0.2 --info-gain 0.7 --reversibility 0.8
kairos-gracian-strategem-oracle oracle --tags TIMING,ASYMMETRY --top-k 3
kairos-gracian-strategem-oracle-mcp
```

## Verification

```bash
PYTHONPATH=src pytest -W error
ruff check .
mypy --strict src
```
