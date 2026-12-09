"""Unit tests for TemporalContradictionDetector."""

import unittest

from reality_drift.detectors.temporal_contradiction import TemporalContradictionDetector
from reality_drift.models import ChatMessage, ChatThread, SpeakerRole


class TestTemporalContradictionDetector(unittest.TestCase):
    """Verify multi-turn pitch-vs-reality decoupling detection."""

    def setUp(self) -> None:
        self.detector = TemporalContradictionDetector()

    def test_detects_legal_entity_decoupling_across_turns(self) -> None:
        thread = ChatThread(
            thread_id="temp-1",
            attributed_speakers=False,
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="unattributed",
                    role=SpeakerRole.OTHER,
                    text="he kita belum badan usaha kan?",
                ),
                ChatMessage(
                    id="m2",
                    speaker="unattributed",
                    role=SpeakerRole.OTHER,
                    text="HerblocX telah memiliki prototype, badan usaha resmi, dan meraih Gold Medal.",
                ),
                ChatMessage(
                    id="m3",
                    speaker="unattributed",
                    role=SpeakerRole.OTHER,
                    text="Aku oke cuma mungkin badan usaha resmi diganti ?",
                ),
            ),
        )
        signals = self.detector.detect(thread)
        # m2 should be flagged; m3 (correction asking 'diganti') should not
        self.assertEqual(len(signals), 1)
        self.assertEqual(signals[0].rule_id, "temp_decouple_legal_entity")
        self.assertEqual(signals[0].message_id, "m2")
        self.assertEqual(signals[0].matched_text, "badan usaha resmi")

    def test_no_contradiction_when_internal_gap_absent(self) -> None:
        thread = ChatThread(
            thread_id="temp-2",
            attributed_speakers=False,
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="unattributed",
                    role=SpeakerRole.OTHER,
                    text="HerblocX telah memiliki badan usaha resmi dan NIB terbit.",
                ),
            ),
        )
        self.assertEqual(self.detector.detect(thread), ())


if __name__ == "__main__":
    unittest.main()
