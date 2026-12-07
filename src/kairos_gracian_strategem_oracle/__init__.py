"""Kairos Strategic Timing & Gracian/Sun-Tzu/Machiavelli Decision Oracle."""

from kairos_gracian_strategem_oracle.engine import (
    ENGINE_VERSION,
    MAXIMS_CORPUS,
    compute_canonical_receipt,
    consult_gracian_oracle,
    score_strategos_matrix,
    simulate_kairos_window,
    verify_canonical_receipt,
)
from kairos_gracian_strategem_oracle.license_guard import (
    LicenseError,
    LicenseStatus,
    check_license,
    require_license,
)
from kairos_gracian_strategem_oracle.models import (
    DoorType,
    KairosSimulation,
    StrategicMaxim,
    StrategosOption,
    StrategosReport,
    TimingAction,
)

__all__ = [
    "ENGINE_VERSION",
    "MAXIMS_CORPUS",
    "DoorType",
    "KairosSimulation",
    "LicenseError",
    "LicenseStatus",
    "StrategicMaxim",
    "StrategosOption",
    "StrategosReport",
    "TimingAction",
    "check_license",
    "compute_canonical_receipt",
    "consult_gracian_oracle",
    "require_license",
    "score_strategos_matrix",
    "simulate_kairos_window",
    "verify_canonical_receipt",
]
