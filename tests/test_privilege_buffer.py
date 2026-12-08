"""Unit tests for PrivilegeBufferDetector."""

import unittest

from reality_drift.detectors.privilege_buffer import PrivilegeBufferDetector
from reality_drift.models import ChatMessage, ChatThread, SpeakerRole


class TestPrivilegeBufferDetector(unittest.TestCase):
    """Verify detection of wealth, elite-network, and hype buffers."""

    def setUp(self) -> None:
        self.detector = PrivilegeBufferDetector()

    def test_detects_elite_network_and_wealth_buffer(self) -> None:
        thread = ChatThread(
            thread_id="priv-1",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="alex",
                    role=SpeakerRole.FOUNDER,
                    text="Investors love the narrative and my Stanford angels will do a bridge round; we have family money as a safety net.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        rule_ids = {s.rule_id for s in signals}
        self.assertIn("priv_wealth_safety_net", rule_ids)
        self.assertIn("priv_elite_investor_shield", rule_ids)
        self.assertGreaterEqual(self.detector.score(signals), 0.8)

    def test_ignores_engineer_discussing_customer_churn(self) -> None:
        thread = ChatThread(
            thread_id="priv-2",
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="eng",
                    role=SpeakerRole.ENGINEER,
                    text="Investors love the narrative, maybe, but onboarding drops 80%.",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        self.assertEqual(signals, ())
        self.assertEqual(self.detector.score(signals), 0.0)


if __name__ == "__main__":
    unittest.main()
