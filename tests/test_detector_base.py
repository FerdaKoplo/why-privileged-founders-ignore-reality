"""Unit tests for shared PatternRule and RuleBasedDetector base logic."""

import unittest

from reality_drift.detectors.base import PatternRule, RuleBasedDetector
from reality_drift.models import (
    ChatMessage,
    ChatThread,
    ClassificationAxis,
    SpeakerRole,
)


class TestDetectorBase(unittest.TestCase):
    """Verify regex matching, role filtering, span offsets, and score saturation."""

    def test_role_filtering_and_exact_span(self) -> None:
        rule = PatternRule(
            rule_id="demo_rule",
            axis=ClassificationAxis.PRIVILEGE_BUFFER,
            pattern=r"\bbridge round\b",
            weight=0.45,
            mechanism="Bridge capital insulation",
            vault_ref="Lit - Herzog et al. 2026 - Grow Fast Fail Slowly and Untrepreneurial Ecosystems",
            roles=frozenset({SpeakerRole.FOUNDER}),
        )
        detector = RuleBasedDetector(
            axis=ClassificationAxis.PRIVILEGE_BUFFER,
            rules=(rule, rule),
            saturation_cap=0.9,
        )
        thread = ChatThread(
            thread_id="t1",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="eng",
                    role=SpeakerRole.ENGINEER,
                    text="Should we worry about a bridge round?",
                ),
                ChatMessage(
                    id="m2",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="Our bridge round will cover everything.",
                ),
            ),
        )
        signals = detector.detect(thread)
        # m1 is engineer so skipped; m2 matches twice because rule duplicated intentionally
        self.assertEqual(len(signals), 2)
        self.assertEqual(signals[0].message_id, "m2")
        self.assertEqual(signals[0].matched_text, "bridge round")
        self.assertEqual(signals[0].span_start, 4)
        self.assertEqual(signals[0].span_end, 16)
        self.assertEqual(detector.score(signals), 1.0)

    def test_rejects_invalid_weight_or_cap(self) -> None:
        with self.assertRaises(ValueError):
            PatternRule(
                rule_id="bad",
                axis=ClassificationAxis.JUDGMENT_DISTORTION,
                pattern="test",
                weight=1.5,
                mechanism="x",
                vault_ref="y",
            )
        with self.assertRaises(ValueError):
            RuleBasedDetector(axis=ClassificationAxis.JUDGMENT_DISTORTION, rules=(), saturation_cap=0.0)


if __name__ == "__main__":
    unittest.main()
