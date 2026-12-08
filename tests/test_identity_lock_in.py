"""Unit tests for IdentityLockInDetector."""

import unittest

from reality_drift.detectors.identity_lock_in import IdentityLockInDetector
from reality_drift.models import ChatMessage, ChatThread, SpeakerRole


class TestIdentityLockInDetector(unittest.TestCase):
    """Verify detection of identity-fused pivot refusal and burn glorification."""

    def setUp(self) -> None:
        self.detector = IdentityLockInDetector()

    def test_detects_identity_fusion_and_pivot_refusal(self) -> None:
        thread = ChatThread(
            thread_id="id-1",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="This product is who I am—we are never pivoting and we'll dive deep into the red to prove grit.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        rule_ids = {s.rule_id for s in signals}
        self.assertIn("id_value_prop_ego_fusion", rule_ids)
        self.assertIn("id_refuse_pivot_compulsion", rule_ids)
        self.assertIn("id_burn_and_overwork_virtue", rule_ids)
        self.assertEqual(self.detector.score(signals), 1.0)

    def test_harmonious_mission_adaptation_scores_zero(self) -> None:
        thread = ChatThread(
            thread_id="id-2",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="I care about solving workflow pain, so if users prefer the API product we should pivot cleanly.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        self.assertEqual(signals, ())


if __name__ == "__main__":
    unittest.main()
