"""Typed domain models for Kairos Timing & Gracian/Sun-Tzu/Machiavelli Oracle."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

DoorType = Literal["ONE_WAY_DOOR", "TWO_WAY_DOOR"]
TimingAction = Literal["ACT_NOW", "STAGE_PROBE", "WAIT_FOR_INFO"]


@dataclass(frozen=True, slots=True)
class KairosSimulation:
    """Kairos (#62) opportune-window & irreversibility simulation output."""

    door_type: DoorType
    recommended_action: TimingAction
    kairos_urgency_index: float
    option_value_of_waiting: float
    net_action_score: float

    def to_dict(self) -> dict[str, Any]:
        """Serialize simulation to a JSON-compatible dictionary."""
        return {
            "door_type": self.door_type,
            "recommended_action": self.recommended_action,
            "kairos_urgency_index": self.kairos_urgency_index,
            "option_value_of_waiting": self.option_value_of_waiting,
            "net_action_score": self.net_action_score,
        }


@dataclass(frozen=True, slots=True)
class StrategicMaxim:
    """Structured maxim from Gracian, Sun Tzu, or Machiavelli."""

    maxim_id: str
    tradition: str
    title: str
    counsel: str
    tags: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        """Serialize maxim to a JSON-compatible dictionary."""
        return {
            "maxim_id": self.maxim_id,
            "tradition": self.tradition,
            "title": self.title,
            "counsel": self.counsel,
            "tags": list(self.tags),
        }


@dataclass(frozen=True, slots=True)
class StrategosOption:
    """Single strategic option for multi-criteria decision matrix."""

    option_id: str
    label: str
    payoff: float
    asymmetry_bonus: float
    irreversibility_risk: float


@dataclass(frozen=True, slots=True)
class StrategosReport:
    """Strategos (#241) decision matrix ranking output."""

    best_option_id: str
    ranked_options: tuple[dict[str, Any], ...]

    def to_dict(self) -> dict[str, Any]:
        """Serialize report to a JSON-compatible dictionary."""
        return {
            "best_option_id": self.best_option_id,
            "ranked_options": list(self.ranked_options),
        }
