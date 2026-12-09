"""Detector for Axis 4: Identity fusion & obsessive persistence (passion_identity)."""

from __future__ import annotations

from reality_drift.detectors.base import PatternRule, RuleBasedDetector
from reality_drift.models import ClassificationAxis, SpeakerRole

_FOUNDER_ROLES = frozenset({SpeakerRole.FOUNDER, SpeakerRole.COFOUNDER})

IDENTITY_RULES: tuple[PatternRule, ...] = (
    PatternRule(
        rule_id="id_value_prop_ego_fusion",
        axis=ClassificationAxis.IDENTITY_LOCK_IN,
        pattern=r"\b(this product is (?:who i am|my baby|my identity|me)|attacking my vision|betraying our core mission|if we pivot we lose ourselves)\b",
        weight=0.5,
        mechanism="Value proposition fused with personal founder identity blocking pivots",
        vault_ref="Lit - Burnell et al 2023 - Business Model Experimentation and Pivoting",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="id_refuse_pivot_compulsion",
        axis=ClassificationAxis.IDENTITY_LOCK_IN,
        pattern=r"\b(never pivoting|refuse to pivot|not changing direction|double down no matter what|we die on this hill)\b",
        weight=0.45,
        mechanism="Obsessive/compulsive persistence resisting business-model adaptation",
        vault_ref="Lit - Feng and Chen 2020 - Entrepreneurial Passion Psychology and Behavior",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="id_burn_and_overwork_virtue",
        axis=ClassificationAxis.IDENTITY_LOCK_IN,
        pattern=r"\b(dive deep into the red|work 100 hours|sleep is optional|suffering proves commitment|burnout is just grit)\b",
        weight=0.35,
        mechanism="Compulsive workaholism and startup identity scripts reframing burn as virtue",
        vault_ref="Lit - Ziemiański 2026 - Coping, Identity Work and the Dark Sides of Entrepreneurship",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="id_cant_step_back",
        axis=ClassificationAxis.IDENTITY_LOCK_IN,
        pattern=r"\b(can'?t stop thinking about it|too much self-?worth invested|if this fails i'?m nothing)\b",
        weight=0.4,
        mechanism="Ego-contingent obsessive passion preventing psychological detachment",
        vault_ref="Lit - Curran et al 2015 - The Psychology of Passion Meta-Analysis",
        roles=_FOUNDER_ROLES,
    ),
    PatternRule(
        rule_id="id_id_rigid_ego_persistence",
        axis=ClassificationAxis.IDENTITY_LOCK_IN,
        pattern=r"\b(pantang pivot|harga mati|ini jati diri kami|bakar uang demi visi)\b",
        weight=0.45,
        mechanism="Identity-fused refusal to adapt core venture direction",
        vault_ref="Lit - Burnell et al 2023 - Business Model Experimentation and Pivoting",
        roles=_FOUNDER_ROLES,
    ),
)


class IdentityLockInDetector(RuleBasedDetector):
    """Detects identity fusion, pivot refusal, and obsessive burn glorification."""

    def __init__(self) -> None:
        super().__init__(
            axis=ClassificationAxis.IDENTITY_LOCK_IN,
            rules=IDENTITY_RULES,
            saturation_cap=1.0,
        )
