"""Unit tests for EgoDefensiveSilencingDetector."""

import unittest

from reality_drift.detectors.ego_silencing import EgoDefensiveSilencingDetector
from reality_drift.models import ChatMessage, ChatThread, SpeakerRole


class TestEgoDefensiveSilencingDetector(unittest.TestCase):
    """Verify detection of founder dissent suppression and team silencing."""

    def setUp(self) -> None:
        self.detector = EgoDefensiveSilencingDetector()

    def test_detects_founder_silencing_and_team_withholding(self) -> None:
        thread = ChatThread(
            thread_id="ego-1",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="eng",
                    role=SpeakerRole.ENGINEER,
                    text="Honestly, the QA team stopped bringing risks up last sprint.",
                ),
                ChatMessage(
                    id="m2",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="Stop questioning my call—I only want believers here and rules don't apply to us.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        rule_ids = {s.rule_id for s in signals}
        self.assertIn("ego_team_withholding_symptom", rule_ids)
        self.assertIn("ego_dismiss_dissent", rule_ids)
        self.assertIn("ego_sycophant_alignment", rule_ids)
        self.assertIn("ego_grandiose_rules_exemption", rule_ids)
        self.assertEqual(self.detector.score(signals), 1.0)

    def test_welcoming_critique_scores_zero(self) -> None:
        thread = ChatThread(
            thread_id="ego-2",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="Please challenge my assumptions—what risks am I missing on enterprise onboarding?",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        self.assertEqual(signals, ())


if __name__ == "__main__":
    unittest.main()
