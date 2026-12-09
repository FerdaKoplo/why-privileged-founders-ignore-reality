"""Detector for Axis 1: Privilege & ecosystem buffer insulation (knowing_the_person)."""

from __future__ import annotations

from reality_drift.detectors.base import PatternRule, RuleBasedDetector
from reality_drift.models import ClassificationAxis, SpeakerRole

_FOUNDER_ROLES = frozenset({SpeakerRole.FOUNDER, SpeakerRole.COFOUNDER})

PRIVILEGE_RULES: tuple[PatternRule, ...] = (
    PatternRule(
        rule_id="priv_wealth_safety_net",
        axis=ClassificationAxis.PRIVILEGE_BUFFER,
        pattern=r"\b(family (?:money|fund|office|backing)|trust fund|personal wealth|fall back on|safety net|doesn'?t matter if we burn)\b",
        weight=0.45,
        mechanism="Family wealth or personal safety net buffering early failure discipline",
        vault_ref="Lit - Brandle et al 2025 - Social Class Origin and Entrepreneurship",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="priv_elite_investor_shield",
        axis=ClassificationAxis.PRIVILEGE_BUFFER,
        pattern=r"\b(my (?:stanford|harvard|mit|wharton|yc|tier-?1) (?:network|friends|angels|alumni)|warm intro|bridge round|investors? love the (?:deck|story|narrative))\b",
        weight=0.4,
        mechanism="Elite network access and investor narrative coupling substituting for PMF",
        vault_ref="Lit - Spivack et al 2025 - Hype Decoupling and Legitimacy",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="priv_ecosystem_grant_buffer",
        axis=ClassificationAxis.PRIVILEGE_BUFFER,
        pattern=r"\b(grant money|accelerator (?:stipend|demo day|extension)|subsidy|extend runway without revenue)\b",
        weight=0.35,
        mechanism="Ecosystem subsidies and incubator milestones delaying market selection",
        vault_ref="Lit - Herzog et al. 2026 - Grow Fast Fail Slowly and Untrepreneurial Ecosystems",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="priv_hype_status_shield",
        axis=ClassificationAxis.PRIVILEGE_BUFFER,
        pattern=r"\b(press coverage|forbes|techcrunch|valuation (?:hype|narrative)|ai hype)\b",
        weight=0.3,
        mechanism="Media/status hype inflating perceived legitimacy without operational proof",
        vault_ref="Lit - Garud et al 2026 - Hype in Entrepreneurial Settings",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="priv_retained_license_cushion",
        axis=ClassificationAxis.PRIVILEGE_BUFFER,
        pattern=r"\b(keep my (?:license|practice|consulting|tenure)|fallback career)\b",
        weight=0.3,
        mechanism="Retained professional credential cushioning negative market evaluation",
        vault_ref="Lit - Goto et al. 2025 - Professional Role Identity and Lawtech Founder Pivoting",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="priv_id_insider_family_buffer",
        axis=ClassificationAxis.PRIVILEGE_BUFFER,
        pattern=r"\b(ordal|orang dalam|proposal nak wong tuo|modal (?:orang tua|keluarga)|uang keluarga)\b",
        weight=0.35,
        mechanism="Family backing or insider connections substituting for external market scrutiny",
        vault_ref="Lit - Brandle et al 2025 - Social Class Origin and Entrepreneurship",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="priv_id_startup_guru_hype",
        axis=ClassificationAxis.PRIVILEGE_BUFFER,
        pattern=r"\b(zero to one|peter thiel|medali emas|gold medal)\b",
        weight=0.25,
        mechanism="Competition prestige or Silicon Valley guru framing reinforcing hype register",
        vault_ref="Lit - Kyprianou & Vedula 2025 - Cultural Perspective on How the Entrepreneurship Industry Reinforces Privilege",
        roles=_FOUNDER_ROLES,
    ),
)


class PrivilegeBufferDetector(RuleBasedDetector):
    """Detects structural privilege and ecosystem hype insulation in founder chats."""

    def __init__(self) -> None:
        super().__init__(
            axis=ClassificationAxis.PRIVILEGE_BUFFER,
            rules=PRIVILEGE_RULES,
            saturation_cap=1.0,
        )
