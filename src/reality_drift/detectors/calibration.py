"""Counterbalance detector for healthy reality-calibration behaviors."""

from __future__ import annotations

from reality_drift.detectors.base import PatternRule, RuleBasedDetector
from reality_drift.models import ClassificationAxis, SpeakerRole

_FOUNDER_ROLES = frozenset({SpeakerRole.FOUNDER, SpeakerRole.COFOUNDER})

CALIBRATION_RULES: tuple[PatternRule, ...] = (
    PatternRule(
        rule_id="cal_falsifiable_hypothesis_test",
        axis=ClassificationAxis.HEALTHY_CALIBRATION,
        pattern=r"\b(falsifiable|test the hypothesis|kill criteria|what would prove (?:us|me) wrong|run a \d+-?(?:day|week) (?:test|experiment)|a/b test)\b",
        weight=0.45,
        mechanism="Empirical hypothesis testing cutting overoptimism bias",
        vault_ref="Lit - Yang et al 2025 - Why Entrepreneurial Overconfidence Persists",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="cal_feedback_and_pivot_openness",
        axis=ClassificationAxis.HEALTHY_CALIBRATION,
        pattern=r"\b(interview \d+ (?:users?|customers?)|churned users?|mentor feedback|ready to pivot|pivot (?:if|to)|listen to customer)\b",
        weight=0.4,
        mechanism="External feedback-seeking and mentoring unlocking component pivoting",
        vault_ref="Lit - Burnell et al 2023 - Business Model Experimentation and Pivoting",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="cal_budget_variance_discipline",
        axis=ClassificationAxis.HEALTHY_CALIBRATION,
        pattern=r"\b(forecast vs\.? actual|budget variance|freeze (?:ad )?spend|unit economics check|cac payback)\b",
        weight=0.35,
        mechanism="Formal accounting and variance tracking curbing forecast overconfidence",
        vault_ref="Lit - Invernizzi et al. 2017 - Entrepreneurial Overconfidence and Its Impact Upon Performance",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="cal_invite_dissent",
        axis=ClassificationAxis.HEALTHY_CALIBRATION,
        pattern=r"\b(challenge my assumptions|red-?team|devil'?s advocate|what am i missing|push back)\b",
        weight=0.35,
        mechanism="Structured dissent advocacy countering predecisional information distortion",
        vault_ref="Lit - Boyle et al. 2025 - When Deciding Creates Overconfidence",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="cal_id_risk_mitigation",
        axis=ClassificationAxis.HEALTHY_CALIBRATION,
        pattern=r"\b(daripada (?:kita )?gambling|tidak langsung melakukan ekspansi besar|pilot transactions|model yang sudah tervalidasi|verified sellers)\b",
        weight=0.4,
        mechanism="Staged risk mitigation and transaction validation curbing hubristic scaling",
        vault_ref="Lit - Yang et al 2025 - Why Entrepreneurial Overconfidence Persists",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="cal_id_planning_grounded",
        axis=ClassificationAxis.HEALTHY_CALIBRATION,
        pattern=r"\b(buat estimasi sama planning|grounded to audience)\b",
        weight=0.3,
        mechanism="Formal estimation and audience-grounded feedback discipline",
        vault_ref="Lit - Invernizzi et al. 2017 - Entrepreneurial Overconfidence and Its Impact Upon Performance",
        roles=_FOUNDER_ROLES,
    ),
)


class CalibrationDetector(RuleBasedDetector):
    """Detects grounded calibration practices that offset founder reality drift."""

    def __init__(self) -> None:
        super().__init__(
            axis=ClassificationAxis.HEALTHY_CALIBRATION,
            rules=CALIBRATION_RULES,
            saturation_cap=1.0,
        )
