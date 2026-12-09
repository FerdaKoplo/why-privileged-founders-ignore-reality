"""Multi-axis founder-chat reality-drift classifier."""

from __future__ import annotations

from reality_drift.detectors.base import RuleBasedDetector
from reality_drift.detectors.calibration import CalibrationDetector
from reality_drift.detectors.ego_silencing import EgoDefensiveSilencingDetector
from reality_drift.detectors.identity_lock_in import IdentityLockInDetector
from reality_drift.detectors.judgment_distortion import JudgmentDistortionDetector
from reality_drift.detectors.privilege_buffer import PrivilegeBufferDetector
from reality_drift.detectors.temporal_contradiction import TemporalContradictionDetector
from reality_drift.detectors.uncalibrated_ambition import UncalibratedAmbitionDetector
from reality_drift.models import (
    ChatThread,
    ClassificationAxis,
    DiagnosticReport,
    SignalMatch,
    Verdict,
)

AXIS_ANTIDOTES: dict[ClassificationAxis, str] = {
    ClassificationAxis.PRIVILEGE_BUFFER: (
        "Separate investor/network validation from customer demand: require paid "
        "retention proof before counting bridge capital as validation (Spivack et al., 2025)."
    ),
    ClassificationAxis.UNCALIBRATED_AMBITION: (
        "Freeze headcount/spend expansion until a small-scale discovery test validates "
        "demand and unit economics (Poblete, 2022; Hessels et al., 2008)."
    ),
    ClassificationAxis.JUDGMENT_DISTORTION: (
        "Replace certainty claims with a falsifiable 14-day hypothesis test and formal "
        "forecast-vs-actual variance tracking (Yang et al., 2025; Invernizzi et al., 2017)."
    ),
    ClassificationAxis.IDENTITY_LOCK_IN: (
        "Decouple founder personal identity from the specific value proposition and review "
        "pivot options with an external mentor (Burnell et al., 2023)."
    ),
    ClassificationAxis.EGO_DEFENSIVE_SILENCING: (
        "Run anonymous pre-mortem / red-team critiques so engineers and co-founders can "
        "surface disconfirming risks safely (Boyle et al., 2025; Brownell & Embry, 2024)."
    ),
}


class RealityDriftClassifier:
    """Evaluates founder chat threads across five reality-drift axes and calibration."""

    def __init__(self) -> None:
        self._pathology_detectors: tuple[RuleBasedDetector, ...] = (
            PrivilegeBufferDetector(),
            UncalibratedAmbitionDetector(),
            JudgmentDistortionDetector(),
            IdentityLockInDetector(),
            EgoDefensiveSilencingDetector(),
        )
        self._calibration_detector = CalibrationDetector()
        self._temporal_detector = TemporalContradictionDetector()

    def classify(self, thread: ChatThread) -> DiagnosticReport:
        """Analyze a ChatThread and return a structured DiagnosticReport."""
        all_signals: list[SignalMatch] = []
        axis_scores: dict[str, float] = {}

        temporal_hits = self._temporal_detector.detect(thread)
        all_signals.extend(temporal_hits)

        for detector in self._pathology_detectors:
            hits = detector.detect(thread)
            all_signals.extend(hits)
            combined_axis_hits = [
                sig for sig in all_signals if sig.axis == detector.axis
            ]
            axis_scores[detector.axis.value] = detector.score(combined_axis_hits)

        cal_hits = self._calibration_detector.detect(thread)
        all_signals.extend(cal_hits)
        calibration_score = self._calibration_detector.score(cal_hits)

        verdict = self._determine_verdict(axis_scores, calibration_score)
        antidotes = self._select_antidotes(axis_scores)

        return DiagnosticReport(
            thread_id=thread.thread_id,
            stage=thread.stage,
            verdict=verdict,
            axis_scores=axis_scores,
            calibration_score=calibration_score,
            signals=tuple(all_signals),
            recommended_antidotes=antidotes,
        )

    @staticmethod
    def _determine_verdict(
        axis_scores: dict[str, float],
        calibration_score: float,
    ) -> Verdict:
        pathology_values = list(axis_scores.values())
        max_axis = max(pathology_values, default=0.0)
        total_pathology = sum(pathology_values)
        if total_pathology == 0.0 and calibration_score == 0.0:
            return Verdict.LOW_SIGNAL

        net_drift = total_pathology - (0.5 * calibration_score)
        if max_axis >= 0.45 or net_drift >= 0.75:
            return Verdict.HIGH_REALITY_DRIFT
        if net_drift > 0.2 or max_axis >= 0.3:
            return Verdict.EARLY_DRIFT
        return Verdict.HEALTHY_AMBITION

    @staticmethod
    def _select_antidotes(axis_scores: dict[str, float]) -> tuple[str, ...]:
        ranked = sorted(
            (
                (score, ClassificationAxis(axis_name))
                for axis_name, score in axis_scores.items()
                if score > 0.0
            ),
            key=lambda item: item[0],
            reverse=True,
        )
        return tuple(
            AXIS_ANTIDOTES[axis]
            for _, axis in ranked
            if axis in AXIS_ANTIDOTES
        )
