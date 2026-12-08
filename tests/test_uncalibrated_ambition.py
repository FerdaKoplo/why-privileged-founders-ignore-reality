"""Unit tests for UncalibratedAmbitionDetector."""

import unittest

from reality_drift.detectors.uncalibrated_ambition import UncalibratedAmbitionDetector
from reality_drift.models import ChatMessage, ChatThread, SpeakerRole


class TestUncalibratedAmbitionDetector(unittest.TestCase):
    """Ensure uncalibrated scaling flags without false-positiving calibrated goals."""

    def setUp(self) -> None:
        self.detector = UncalibratedAmbitionDetector()

    def test_detects_skip_validation_and_premature_scaling(self) -> None:
        thread = ChatThread(
            thread_id="amb-1",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="Let's skip customer discovery, double ad spend, and hire 20 reps—we have zero competition.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        rule_ids = {s.rule_id for s in signals}
        self.assertIn("amb_skip_validation_scale", rule_ids)
        self.assertIn("amb_premature_headcount_spend", rule_ids)
        self.assertIn("amb_ignore_rivals_capacity", rule_ids)
        self.assertEqual(self.detector.score(signals), 1.0)

    def test_does_not_flag_calibrated_ambitious_goal(self) -> None:
        thread = ChatThread(
            thread_id="amb-2",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="We aim to reach 50 paid teams this quarter if our 2-week onboarding experiment hits 40% retention.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        self.assertEqual(signals, ())
        self.assertEqual(self.detector.score(signals), 0.0)


if __name__ == "__main__":
    unittest.main()
