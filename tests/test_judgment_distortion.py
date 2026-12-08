"""Unit tests for JudgmentDistortionDetector."""

import unittest

from reality_drift.detectors.judgment_distortion import JudgmentDistortionDetector
from reality_drift.models import ChatMessage, ChatThread, SpeakerRole


class TestJudgmentDistortionDetector(unittest.TestCase):
    """Verify overprecision, self-exempting risk, and blame-shifting detection."""

    def setUp(self) -> None:
        self.detector = JudgmentDistortionDetector()

    def test_detects_overprecision_and_external_blame(self) -> None:
        thread = ChatThread(
            thread_id="judg-1",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="Base rates don't apply here—I'm 100% sure it converts and users just don't get it yet.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        rule_ids = {s.rule_id for s in signals}
        self.assertIn("judg_overprecision_certainty", rule_ids)
        self.assertIn("judg_self_exempting_risk", rule_ids)
        self.assertIn("judg_external_misattribution", rule_ids)
        self.assertEqual(self.detector.score(signals), 1.0)

    def test_neutral_uncertainty_discussion_scores_zero(self) -> None:
        thread = ChatThread(
            thread_id="judg-2",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="Our retention forecast missed by 15%, so let's inspect onboarding drop-offs.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        self.assertEqual(signals, ())


if __name__ == "__main__":
    unittest.main()
