"""Kairos Opportune-Window Simulator & Gracian/Sun-Tzu/Machiavelli Oracle Engine."""

from __future__ import annotations

import hashlib
import hmac
import json
from typing import Any

from kairos_gracian_strategem_oracle.models import (
    DoorType,
    KairosSimulation,
    StrategicMaxim,
    StrategosOption,
    StrategosReport,
    TimingAction,
)

ENGINE_VERSION = "0.1.0"

MAXIMS_CORPUS: tuple[StrategicMaxim, ...] = (
    StrategicMaxim(
        "GRACIAN-001",
        "Gracian",
        "Keep Matters in Suspense",
        "Never reveal the full hand early; preserve optionality until commitment is advantageous.",
        ("TIMING", "PATIENCE", "REPUTATION"),
    ),
    StrategicMaxim(
        "GRACIAN-020",
        "Gracian",
        "Know Your Fortunate Days",
        "Strike when momentum aligns; defer irreversible moves in headwinds.",
        ("TIMING", "ASYMMETRY"),
    ),
    StrategicMaxim(
        "GRACIAN-055",
        "Gracian",
        "Wait with Patience",
        "A mature decision needs time; hasty execution trades strategic leverage for speed.",
        ("PATIENCE", "TIMING"),
    ),
    StrategicMaxim(
        "GRACIAN-133",
        "Gracian",
        "Better Mad with the Rest Than Wise Alone",
        "Avoid needless friction over trivial norms; reserve contrarian capital for high stakes.",
        ("ALLIANCE", "REPUTATION"),
    ),
    StrategicMaxim(
        "GRACIAN-256",
        "Gracian",
        "Go Prepared Against Uncourteousness",
        "Anticipate adversarial behavior and design fallback exits before entering negotiations.",
        ("CONFLICT", "ASYMMETRY"),
    ),
    StrategicMaxim(
        "SUNTZU-001",
        "Sun Tzu",
        "Concentrate Force at the Decisive Point",
        "Avoid dispersed fronts; mass superior capability on the opponent's bottleneck.",
        ("CONCENTRATION", "ASYMMETRY", "CONFLICT"),
    ),
    StrategicMaxim(
        "SUNTZU-002",
        "Sun Tzu",
        "Subdue Without Fighting",
        "Shape incentives and terrain so the adversary concedes before kinetic escalation.",
        ("ALLIANCE", "CONFLICT", "DECEPTION"),
    ),
    StrategicMaxim(
        "SUNTZU-003",
        "Sun Tzu",
        "Strike the Empty, Avoid the Solid",
        "Do not assault entrenched positions head-on; flank undefended high-leverage gaps.",
        ("ASYMMETRY", "TIMING"),
    ),
    StrategicMaxim(
        "MACHIAVELLI-001",
        "Machiavelli",
        "Lion and Fox",
        "Combine visible strength with analytical foresight to recognize traps before commitment.",
        ("CONFLICT", "DECEPTION", "REPUTATION"),
    ),
    StrategicMaxim(
        "MACHIAVELLI-002",
        "Machiavelli",
        "Never Be Neutral in Decisive Alliances",
        "Fence-sitting invites contempt; commit cleanly when neutrality erodes trust.",
        ("ALLIANCE", "TIMING", "REPUTATION"),
    ),
)


def simulate_kairos_window(
    *,
    window_decay: float,
    info_gain: float,
    reversibility: float,
) -> KairosSimulation:
    """Simulate Kairos (#62) opportune-window urgency vs option value of waiting."""
    for name, val in (
        ("window_decay", window_decay),
        ("info_gain", info_gain),
        ("reversibility", reversibility),
    ):
        if not (0.0 <= val <= 1.0):
            raise ValueError(f"{name} must be in [0.0, 1.0].")

    door_type: DoorType = "TWO_WAY_DOOR" if reversibility >= 0.5 else "ONE_WAY_DOOR"
    urgency = round(window_decay * (0.6 + 0.4 * reversibility), 4)
    wait_value = round(info_gain * (1.0 - reversibility * 0.7), 4)
    net_score = round(urgency - wait_value, 4)

    action: TimingAction
    if door_type == "TWO_WAY_DOOR" and net_score >= -0.1:
        action = "ACT_NOW" if net_score >= 0.05 else "STAGE_PROBE"
    elif net_score >= 0.2:
        action = "ACT_NOW"
    elif net_score >= -0.1:
        action = "STAGE_PROBE"
    else:
        action = "WAIT_FOR_INFO"

    return KairosSimulation(
        door_type=door_type,
        recommended_action=action,
        kairos_urgency_index=urgency,
        option_value_of_waiting=wait_value,
        net_action_score=net_score,
    )


def consult_gracian_oracle(
    tags: tuple[str, ...],
    top_k: int = 3,
) -> tuple[StrategicMaxim, ...]:
    """Match situational tags against the Gracian, Sun Tzu & Machiavelli maxim corpus."""
    norm_tags = {t.strip().upper() for t in tags if t.strip()}
    if not norm_tags:
        return MAXIMS_CORPUS[: max(1, top_k)]

    scored: list[tuple[int, str, StrategicMaxim]] = []
    for m in MAXIMS_CORPUS:
        overlap = len(norm_tags & set(m.tags))
        if overlap > 0:
            scored.append((-overlap, m.maxim_id, m))

    scored.sort(key=lambda item: (item[0], item[1]))
    if not scored:
        return MAXIMS_CORPUS[: max(1, top_k)]
    return tuple(item[2] for item in scored[: max(1, top_k)])


def score_strategos_matrix(options: tuple[StrategosOption, ...]) -> StrategosReport:
    """Rank strategic options by payoff + asymmetry bonus minus irreversibility risk."""
    if not options:
        raise ValueError("options must not be empty.")

    ranked: list[tuple[float, str, dict[str, Any]]] = []
    for opt in options:
        score = round(opt.payoff + opt.asymmetry_bonus * 0.5 - opt.irreversibility_risk * 0.8, 4)
        ranked.append(
            (
                -score,
                opt.option_id,
                {
                    "option_id": opt.option_id,
                    "label": opt.label,
                    "composite_score": score,
                },
            )
        )
    ranked.sort(key=lambda x: (x[0], x[1]))
    ordered = tuple(item[2] for item in ranked)
    return StrategosReport(
        best_option_id=str(ordered[0]["option_id"]),
        ranked_options=ordered,
    )


def compute_canonical_receipt(payload: dict[str, Any]) -> str:
    """Compute deterministic canonical SHA-256 receipt."""
    encoded = json.dumps(
        {"engine_version": ENGINE_VERSION, "payload": payload},
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def verify_canonical_receipt(payload: dict[str, Any], expected_sha256: str) -> bool:
    """Verify canonical SHA-256 receipt."""
    return hmac.compare_digest(
        compute_canonical_receipt(payload), expected_sha256.strip().lower()
    )
