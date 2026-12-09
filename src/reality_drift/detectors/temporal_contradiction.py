"""Temporal detector for pitch-vs-reality decoupling across chat turns."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Sequence

from reality_drift.models import (
    ChatThread,
    ClassificationAxis,
    SignalMatch,
)


@dataclass(frozen=True)
class DecouplingRule:
    """Pair of patterns detecting mismatch between internal reality and pitch claims."""

    rule_id: str
    axis: ClassificationAxis
    reality_gap_pattern: str
    inflated_claim_pattern: str
    weight: float
    mechanism: str
    vault_ref: str
    _gap_re: re.Pattern[str] = field(init=False, repr=False, compare=False)
    _claim_re: re.Pattern[str] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "_gap_re", re.compile(self.reality_gap_pattern, re.IGNORECASE))
        object.__setattr__(self, "_claim_re", re.compile(self.inflated_claim_pattern, re.IGNORECASE))


DECOUPLING_RULES: tuple[DecouplingRule, ...] = (
    DecouplingRule(
        rule_id="temp_decouple_legal_entity",
        axis=ClassificationAxis.PRIVILEGE_BUFFER,
        reality_gap_pattern=r"\b(belum badan usaha|no legal entity|not incorporated yet|notaris e sek mingdep)\b",
        inflated_claim_pattern=r"\b(badan usaha resmi|official legal entity|fully incorporated)\b",
        weight=0.45,
        mechanism="Narrative decoupling: claiming formal legal entity while internal chat admits registration is pending",
        vault_ref="Lit - Spivack et al 2025 - Hype Decoupling and Legitimacy",
    ),
    DecouplingRule(
        rule_id="temp_decouple_traction_readiness",
        axis=ClassificationAxis.JUDGMENT_DISTORTION,
        reality_gap_pattern=r"\b(prototype not ready|no paying users|zero revenue|no traction yet|belum ada transaksi)\b",
        inflated_claim_pattern=r"\b(proven traction|product-?market fit achieved|scale ready|traksi terbukti)\b",
        weight=0.45,
        mechanism="Narrative decoupling: projecting proven traction externally despite internal admission of zero traction",
        vault_ref="Lit - Spivack et al 2025 - Hype Decoupling and Legitimacy",
    ),
)


class TemporalContradictionDetector:
    """Detects multi-turn decoupling between internal status admissions and pitch claims."""

    def __init__(
        self,
        rules: Sequence[DecouplingRule] = DECOUPLING_RULES,
    ) -> None:
        self.rules = tuple(rules)

    def detect(self, thread: ChatThread) -> tuple[SignalMatch, ...]:
        """Scan thread chronologically for reality-gap vs. inflated-claim pairs."""
        matches: list[SignalMatch] = []
        for rule in self.rules:
            gap_indices = [
                idx
                for idx, msg in enumerate(thread.messages)
                if rule._gap_re.search(msg.text)
            ]
            if not gap_indices:
                continue
            for msg in thread.messages:
                claim_hit = rule._claim_re.search(msg.text)
                if claim_hit is None:
                    continue
                # Skip self-correction comments explicitly questioning/removing the claim.
                if re.search(r"\b(diganti|replace|remove|not accurate)\b", msg.text, re.IGNORECASE):
                    continue
                matches.append(
                    SignalMatch(
                        axis=rule.axis,
                        rule_id=rule.rule_id,
                        message_id=msg.id,
                        speaker_role=msg.role,
                        matched_text=claim_hit.group(0),
                        span_start=claim_hit.start(),
                        span_end=claim_hit.end(),
                        weight=rule.weight,
                        mechanism=rule.mechanism,
                        vault_ref=rule.vault_ref,
                    )
                )
        return tuple(matches)
