"""Shared pattern-matching base and scoring utilities for signal detectors."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Sequence

from reality_drift.models import (
    ChatMessage,
    ChatThread,
    ClassificationAxis,
    SignalMatch,
    SpeakerRole,
)


@dataclass(frozen=True)
class PatternRule:
    """Single regex-backed diagnostic rule tied to a research mechanism."""

    rule_id: str
    axis: ClassificationAxis
    pattern: str
    weight: float
    mechanism: str
    vault_ref: str
    roles: frozenset[SpeakerRole] | None = None
    _compiled: re.Pattern[str] = field(init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        if not 0.0 < self.weight <= 1.0:
            raise ValueError(f"PatternRule {self.rule_id!r} weight must be in (0, 1].")
        object.__setattr__(self, "_compiled", re.compile(self.pattern, re.IGNORECASE))

    def match_message(
        self,
        message: ChatMessage,
        allow_unattributed: bool = False,
    ) -> SignalMatch | None:
        """Return a SignalMatch if this rule matches the message text and role."""
        if self.roles is not None and message.role not in self.roles:
            if not (allow_unattributed and message.role == SpeakerRole.OTHER):
                return None
        found = self._compiled.search(message.text)
        if not found:
            return None
        return SignalMatch(
            axis=self.axis,
            rule_id=self.rule_id,
            message_id=message.id,
            speaker_role=message.role,
            matched_text=found.group(0),
            span_start=found.start(),
            span_end=found.end(),
            weight=self.weight,
            mechanism=self.mechanism,
            vault_ref=self.vault_ref,
        )


class RuleBasedDetector:
    """Base detector evaluating a table of PatternRules over a ChatThread."""

    def __init__(
        self,
        axis: ClassificationAxis,
        rules: Sequence[PatternRule],
        saturation_cap: float = 1.0,
    ) -> None:
        if saturation_cap <= 0.0:
            raise ValueError("saturation_cap must be positive.")
        self.axis = axis
        self.rules = tuple(rules)
        self.saturation_cap = saturation_cap

    def detect(self, thread: ChatThread) -> tuple[SignalMatch, ...]:
        """Scan all messages in the thread and collect matching signals."""
        allow_unattributed = not thread.attributed_speakers
        matches: list[SignalMatch] = []
        for message in thread.messages:
            for rule in self.rules:
                hit = rule.match_message(message, allow_unattributed=allow_unattributed)
                if hit is not None:
                    matches.append(hit)
        return tuple(matches)

    def score(self, signals: Sequence[SignalMatch]) -> float:
        """Compute normalized axis score in [0.0, 1.0] from matched signals."""
        total = sum(sig.weight for sig in signals if sig.axis == self.axis)
        return round(min(1.0, total / self.saturation_cap), 3)
