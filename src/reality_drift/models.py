"""Core domain models for founder-chat reality-drift classification."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class ClassificationAxis(str, Enum):
    """Five research-backed reality-drift axes plus healthy calibration."""

    PRIVILEGE_BUFFER = "privilege_buffer"
    UNCALIBRATED_AMBITION = "uncalibrated_ambition"
    JUDGMENT_DISTORTION = "judgment_distortion"
    IDENTITY_LOCK_IN = "identity_lock_in"
    EGO_DEFENSIVE_SILENCING = "ego_defensive_silencing"
    HEALTHY_CALIBRATION = "healthy_calibration"


class SpeakerRole(str, Enum):
    """Standardized participant roles in a founder chat thread."""

    FOUNDER = "founder"
    COFOUNDER = "cofounder"
    ENGINEER = "engineer"
    PRODUCT = "product"
    INVESTOR = "investor"
    ADVISOR = "advisor"
    OTHER = "other"


class VentureStage(str, Enum):
    """Startup lifecycle stage for contextual calibration."""

    NASCENT = "nascent"
    SEED = "seed"
    SERIES_A = "series_a"
    GROWTH = "growth"
    UNKNOWN = "unknown"


class Verdict(str, Enum):
    """Overall thread-level diagnostic verdict."""

    HEALTHY_AMBITION = "healthy_ambition"
    EARLY_DRIFT = "early_drift"
    HIGH_REALITY_DRIFT = "high_reality_drift"
    LOW_SIGNAL = "low_signal"


@dataclass(frozen=True)
class ChatMessage:
    """Single message turn inside a synthetic or dummy founder chat."""

    id: str
    speaker: str
    role: SpeakerRole
    text: str
    timestamp: str | None = None

    def __post_init__(self) -> None:
        if not self.id.strip():
            raise ValueError("ChatMessage.id must be non-empty.")
        if not self.speaker.strip():
            raise ValueError("ChatMessage.speaker must be non-empty.")
        if not self.text.strip():
            raise ValueError("ChatMessage.text must be non-empty.")


@dataclass(frozen=True)
class ChatThread:
    """Thread of founder chat messages with optional stage metadata."""

    thread_id: str
    messages: tuple[ChatMessage, ...]
    stage: VentureStage = VentureStage.UNKNOWN
    is_synthetic_dummy: bool = True
    attributed_speakers: bool = True

    def __post_init__(self) -> None:
        if not self.thread_id.strip():
            raise ValueError("ChatThread.thread_id must be non-empty.")
        if not self.messages:
            raise ValueError("ChatThread.messages must contain at least one message.")


@dataclass(frozen=True)
class SignalMatch:
    """Evidence-backed signal triggered by a specific message span."""

    axis: ClassificationAxis
    rule_id: str
    message_id: str
    speaker_role: SpeakerRole
    matched_text: str
    span_start: int
    span_end: int
    weight: float
    mechanism: str
    vault_ref: str


@dataclass(frozen=True)
class DiagnosticReport:
    """Structured multi-axis classification output for a chat thread."""

    thread_id: str
    stage: VentureStage
    verdict: Verdict
    axis_scores: dict[str, float]
    calibration_score: float
    signals: tuple[SignalMatch, ...] = field(default_factory=tuple)
    recommended_antidotes: tuple[str, ...] = field(default_factory=tuple)

    def to_dict(self) -> dict[str, Any]:
        """Convert diagnostic report into JSON-serializable dictionary."""
        return {
            "thread_id": self.thread_id,
            "stage": self.stage.value,
            "verdict": self.verdict.value,
            "axis_scores": dict(self.axis_scores),
            "calibration_score": self.calibration_score,
            "signals": [
                {
                    **asdict(sig),
                    "axis": sig.axis.value,
                    "speaker_role": sig.speaker_role.value,
                }
                for sig in self.signals
            ],
            "recommended_antidotes": list(self.recommended_antidotes),
        }
