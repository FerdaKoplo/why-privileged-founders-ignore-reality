"""Detector for Axis 3: Overconfidence & distorted judgment (overconfidence)."""

from __future__ import annotations

from reality_drift.detectors.base import PatternRule, RuleBasedDetector
from reality_drift.models import ClassificationAxis, SpeakerRole

_FOUNDER_ROLES = frozenset({SpeakerRole.FOUNDER, SpeakerRole.COFOUNDER})

JUDGMENT_RULES: tuple[PatternRule, ...] = (
    PatternRule(
        rule_id="judg_overprecision_certainty",
        axis=ClassificationAxis.JUDGMENT_DISTORTION,
        pattern=r"\b(100% (?:sure|certain|confident)|zero risk|cannot fail|guaranteed to (?:work|convert|win)|no doubt at all)\b",
        weight=0.45,
        mechanism="Overprecision treating uncertain market forecasts as zero-variance certainty",
        vault_ref="Lit - Moore & Healy 2008 - The Trouble with Overconfidence",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="judg_self_exempting_risk",
        axis=ClassificationAxis.JUDGMENT_DISTORTION,
        pattern=r"\b(other startups fail|that applies to (?:normal|other) founders|base rates don'?t apply|we'?re different)\b",
        weight=0.45,
        mechanism="Self-exempting unrealistic optimism acknowledging general risk while exempting own venture",
        vault_ref="Lit - Hilton et al. 2011 - Do Positive Illusions Predict Overconfidence in Judgment",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="judg_external_misattribution",
        axis=ClassificationAxis.JUDGMENT_DISTORTION,
        pattern=r"\b(users? (?:just )?don'?t get it|customers? are too slow|bad luck|macro fluke|once they understand)\b",
        weight=0.4,
        mechanism="External causal misattribution protecting overoptimism after forecast misses",
        vault_ref="Lit - Yang et al 2025 - Why Entrepreneurial Overconfidence Persists",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="judg_heuristic_budget_denial",
        axis=ClassificationAxis.JUDGMENT_DISTORTION,
        pattern=r"\b(unit economics later|forecasts? are conservative|ignore the burn rate|numbers will catch up)\b",
        weight=0.35,
        mechanism="Heuristic financial over-forecasting decoupled from formal budgetary controls",
        vault_ref="Lit - Invernizzi et al. 2017 - Entrepreneurial Overconfidence and Its Impact Upon Performance",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="judg_id_overprecision_blame",
        axis=ClassificationAxis.JUDGMENT_DISTORTION,
        pattern=r"\b(pasti laku|100% berhasil|pasar (?:belum|gak) siap|user (?:belum|gak) paham)\b",
        weight=0.4,
        mechanism="Bilingual overprecision and external user/market misattribution",
        vault_ref="Lit - Yang et al 2025 - Why Entrepreneurial Overconfidence Persists",
        roles=_FOUNDER_ROLES,
    ),
)


class JudgmentDistortionDetector(RuleBasedDetector):
    """Detects overprecision, self-exempting risk denial, and external blame."""

    def __init__(self) -> None:
        super().__init__(
            axis=ClassificationAxis.JUDGMENT_DISTORTION,
            rules=JUDGMENT_RULES,
            saturation_cap=1.0,
        )
