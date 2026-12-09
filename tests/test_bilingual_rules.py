"""Unit tests for unattributed-thread matching and bilingual EN/ID signal rules."""

import unittest

from reality_drift import RealityDriftClassifier
from reality_drift.detectors.uncalibrated_ambition import UncalibratedAmbitionDetector
from reality_drift.models import ChatMessage, ChatThread, SpeakerRole


class TestBilingualAndUnattributedRules(unittest.TestCase):
    """Verify bilingual Indonesian/slang matching and unattributed-speaker mode."""

    def test_unattributed_thread_matches_bilingual_privilege_and_hype(self) -> None:
        thread = ChatThread(
            thread_id="bi-1",
            attributed_speakers=False,
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="unattributed",
                    role=SpeakerRole.OTHER,
                    text="Ordal a iki? Coba pahamin konsep Zero to One e Peter Thiel dan gold medal.",
                ),
            ),
        )
        report = RealityDriftClassifier().classify(thread)
        rule_ids = {s.rule_id for s in report.signals}
        self.assertIn("priv_id_insider_family_buffer", rule_ids)
        self.assertIn("priv_id_startup_guru_hype", rule_ids)
        self.assertGreaterEqual(report.axis_scores["privilege_buffer"], 0.6)

    def test_negated_ekspansi_triggers_calibration_not_uncalibrated_ambition(self) -> None:
        thread = ChatThread(
            thread_id="bi-2",
            attributed_speakers=False,
            messages=(
                ChatMessage(
                    id="m1",
                    speaker="unattributed",
                    role=SpeakerRole.OTHER,
                    text="Untuk memitigasi risiko, kami tidak langsung melakukan ekspansi besar. Kami mulai dari verified sellers dan pilot transactions.",
                ),
            ),
        )
        amb_signals = UncalibratedAmbitionDetector().detect(thread)
        self.assertEqual(amb_signals, ())

        report = RealityDriftClassifier().classify(thread)
        self.assertEqual(report.axis_scores["uncalibrated_ambition"], 0.0)
        self.assertGreater(report.calibration_score, 0.0)


if __name__ == "__main__":
    unittest.main()
