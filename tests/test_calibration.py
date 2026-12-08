"""Unit tests for CalibrationDetector."""

import unittest

from reality_drift.detectors.calibration import CalibrationDetector
from reality_drift.models import ChatMessage, ChatThread, SpeakerRole


class TestCalibrationDetector(unittest.TestCase):
    """Verify healthy hypothesis testing, feedback seeking, and dissent invitation."""

    def setUp(self) -> None:
        self.detector = CalibrationDetector()

    def test_detects_hypothesis_testing_and_dissent_invitation(self) -> None:
        thread = ChatThread(
            thread_id="cal-1",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="Let's freeze spend, interview 10 churned users, and set kill criteria—please challenge my assumptions.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        rule_ids = {s.rule_id for s in signals}
        self.assertIn("cal_falsifiable_hypothesis_test", rule_ids)
        self.assertIn("cal_feedback_and_pivot_openness", rule_ids)
        self.assertIn("cal_budget_variance_discipline", rule_ids)
        self.assertIn("cal_invite_dissent", rule_ids)
        self.assertEqual(self.detector.score(signals), 1.0)


if __name__ == "__main__":
    unittest.main()
