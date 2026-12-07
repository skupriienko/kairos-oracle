"""Command-line interface for kairos-gracian-strategem-oracle."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from kairos_gracian_strategem_oracle.engine import (
    ENGINE_VERSION,
    compute_canonical_receipt,
    consult_gracian_oracle,
    score_strategos_matrix,
    simulate_kairos_window,
)
from kairos_gracian_strategem_oracle.license_guard import LicenseError, require_license
from kairos_gracian_strategem_oracle.models import StrategosOption


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="kairos-gracian-strategem-oracle",
        description="Kairos Timing Simulator & Gracian/Sun-Tzu/Machiavelli Oracle",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {ENGINE_VERSION}")

    sub = parser.add_subparsers(dest="command", required=True)

    p_k = sub.add_parser("kairos", help="Simulate Kairos opportune-window timing.")
    p_k.add_argument("--window-decay", type=float, required=True)
    p_k.add_argument("--info-gain", type=float, required=True)
    p_k.add_argument("--reversibility", type=float, required=True)

    p_o = sub.add_parser("oracle", help="Consult Gracian/Sun-Tzu/Machiavelli maxims.")
    p_o.add_argument("--tags", default="", help="Comma-separated situational tags.")
    p_o.add_argument("--top-k", type=int, default=3)

    p_s = sub.add_parser("strategos", help="Score strategic options from JSON matrix.")
    p_s.add_argument("file", type=Path, help="Path to options JSON file.")

    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        require_license()
    except LicenseError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2

    if args.command == "kairos":
        try:
            sim = simulate_kairos_window(
                window_decay=args.window_decay,
                info_gain=args.info_gain,
                reversibility=args.reversibility,
            )
        except ValueError as exc:
            print(json.dumps({"error": str(exc)}))
            return 1
        out = sim.to_dict()
        out["receipt_sha256"] = compute_canonical_receipt(out)
        print(json.dumps(out, indent=2))
        return 0

    if args.command == "oracle":
        tags = tuple(t.strip() for t in args.tags.split(",") if t.strip())
        maxims = consult_gracian_oracle(tags, top_k=args.top_k)
        out = {"count": len(maxims), "maxims": [m.to_dict() for m in maxims]}
        print(json.dumps(out, indent=2))
        return 0

    if args.command == "strategos":
        try:
            data = json.loads(args.file.read_text(encoding="utf-8"))
            options = tuple(
                StrategosOption(
                    option_id=str(o["option_id"]),
                    label=str(o.get("label", o["option_id"])),
                    payoff=float(o["payoff"]),
                    asymmetry_bonus=float(o.get("asymmetry_bonus", 0.0)),
                    irreversibility_risk=float(o.get("irreversibility_risk", 0.0)),
                )
                for o in data.get("options", [])
            )
            rep = score_strategos_matrix(options)
        except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
            print(json.dumps({"error": str(exc)}))
            return 1
        strat_out = rep.to_dict()
        strat_out["receipt_sha256"] = compute_canonical_receipt(strat_out)
        print(json.dumps(strat_out, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
