"""Detector for Axis 2: Uncalibrated ambition & hubristic scaling (too_ambitious)."""

from __future__ import annotations

from reality_drift.detectors.base import PatternRule, RuleBasedDetector
from reality_drift.models import ClassificationAxis, SpeakerRole

_FOUNDER_ROLES = frozenset({SpeakerRole.FOUNDER, SpeakerRole.COFOUNDER})

AMBITION_RULES: tuple[PatternRule, ...] = (
    PatternRule(
        rule_id="amb_skip_validation_scale",
        axis=ClassificationAxis.UNCALIBRATED_AMBITION,
        pattern=r"\b(skip (?:customer discovery|interviews|validation|research)|don'?t need validation|scale (?:immediately|now|first) before (?:pmf|revenue|testing))\b",
        weight=0.5,
        mechanism="Hubris-driven growth aspiration skipping exhaustive market validation",
        vault_ref="Lit - Poblete 2022 - Hubris Growth Aspirations and Entrepreneurial Phases",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="amb_premature_headcount_spend",
        axis=ClassificationAxis.UNCALIBRATED_AMBITION,
        pattern=r"\b(hire (?:10|20|50|\d{2,}) (?:people|engineers|reps)|double (?:ad spend|headcount|burn)|hyper-?growth now|blitzscale)\b",
        weight=0.4,
        mechanism="Extrinsic scale expansion decoupled from validated innovation or demand",
        vault_ref="Lit - Hessels et al. 2008 - Entrepreneurial Aspirations Motivations and Drivers",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="amb_unbounded_unicorn_claim",
        axis=ClassificationAxis.UNCALIBRATED_AMBITION,
        pattern=r"\b(guaranteed unicorn|billion-?dollar (?:tam|company|exit)|100x growth|global domination|take over the entire market)\b",
        weight=0.35,
        mechanism="Projection bias inflating stated growth expectations far above execution reality",
        vault_ref="Lit - Kleinhempel & Estrin 2025 - Realizing High-Impact Expectations Across Countries",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="amb_ignore_rivals_capacity",
        axis=ClassificationAxis.UNCALIBRATED_AMBITION,
        pattern=r"\b(no real competitors|zero competition|we can build (?:all of|everything) ourselves|competitors? can'?t touch us)\b",
        weight=0.35,
        mechanism="Reference group neglect and inflated skill confidence driving uncalibrated forecasts",
        vault_ref="Lit - Szerb & Vörös 2021 - Changing Form of Overconfidence and Growth Expectations",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="amb_id_scale_without_proof",
        axis=ClassificationAxis.UNCALIBRATED_AMBITION,
        pattern=r"(?<!tidak )\b(langsung ekspansi besar|tanpa validasi|pasti unicorn|kuasai semua pasar)\b",
        weight=0.4,
        mechanism="Unvalidated scale aspiration bypassing staged validation",
        vault_ref="Lit - Poblete 2022 - Hubris Growth Aspirations and Entrepreneurial Phases",
        roles=_FOUNDER_ROLES,
    ),
)


class UncalibratedAmbitionDetector(RuleBasedDetector):
    """Detects hubristic scaling, skipped validation, and uncalibrated growth targets."""

    def __init__(self) -> None:
        super().__init__(
            axis=ClassificationAxis.UNCALIBRATED_AMBITION,
            rules=AMBITION_RULES,
            saturation_cap=1.0,
        )
