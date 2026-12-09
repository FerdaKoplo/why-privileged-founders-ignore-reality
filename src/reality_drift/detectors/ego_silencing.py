"""Detector for Axis 5: Narcissistic ego defense & dissent silencing (narcissism_psychology)."""

from __future__ import annotations

from reality_drift.detectors.base import PatternRule, RuleBasedDetector
from reality_drift.models import ClassificationAxis, SpeakerRole

_FOUNDER_ROLES = frozenset({SpeakerRole.FOUNDER, SpeakerRole.COFOUNDER})

EGO_SILENCING_RULES: tuple[PatternRule, ...] = (
    PatternRule(
        rule_id="ego_dismiss_dissent",
        axis=ClassificationAxis.EGO_DEFENSIVE_SILENCING,
        pattern=r"\b(stop questioning|don'?t push back|i'?m the (?:ceo|founder) here|stay in your lane|if you don'?t believe leave)\b",
        weight=0.5,
        mechanism="Hostile suppression of team dissent and CEO power overriding feedback diversity",
        vault_ref="Lit - Lafuente et al. 2025 - Learning from Success and Failure in Entrepreneurship",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="ego_sycophant_alignment",
        axis=ClassificationAxis.EGO_DEFENSIVE_SILENCING,
        pattern=r"\b(only want believers|need loyalty|stop being negative|naysayers? out|get on board or leave)\b",
        weight=0.45,
        mechanism="Rewarding loyalists over competent critics inducing subordinate silence",
        vault_ref="Lit - OReilly & Chatman 2020 - Transformational Leader or Grandiose Narcissist",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="ego_grandiose_rules_exemption",
        axis=ClassificationAxis.EGO_DEFENSIVE_SILENCING,
        pattern=r"\b(rules don'?t apply to us|experts? are wrong|nobody else sees what i see|legacy thinking)\b",
        weight=0.4,
        mechanism="Grandiose self-view dismissing expert counsel and institutional constraints",
        vault_ref="Lit - Liu et al 2021 - Narcissism and Entrepreneurship Systematic Review",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="ego_team_withholding_symptom",
        axis=ClassificationAxis.EGO_DEFENSIVE_SILENCING,
        pattern=r"\b(stopped bringing (?:bugs|risks|bad news) up|afraid to tell (?:him|her|you|the founder)|nobody dares challenge)\b",
        weight=0.4,
        mechanism="Harmful social exchange and knowledge withholding inside new venture team",
        vault_ref="Lit - Brownell & Embry 2024 - Founder Personality and Harmful Social Exchanges",
        roles=None,
    ),
    PatternRule(
        rule_id="ego_id_impatient_authority",
        axis=ClassificationAxis.EGO_DEFENSIVE_SILENCING,
        pattern=r"\b(not a mind reader|just ignore its online|jangan banyak tanya|yang gak setuju keluar)\b",
        weight=0.35,
        mechanism="Impatient or punitive communication chilling open team feedback",
        vault_ref="Lit - Brownell & Embry 2024 - Founder Personality and Harmful Social Exchanges",
        roles=_FOUNDER_ROLES,
    ),
)


class EgoDefensiveSilencingDetector(RuleBasedDetector):
    """Detects narcissistic dissent suppression, sycophant preference, and team silence."""

    def __init__(self) -> None:
        super().__init__(
            axis=ClassificationAxis.EGO_DEFENSIVE_SILENCING,
            rules=EGO_SILENCING_RULES,
            saturation_cap=1.0,
        )
