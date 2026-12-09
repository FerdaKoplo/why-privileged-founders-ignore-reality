"""End-to-end tests running the classifier and CLI across synthetic chat datasets."""

import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from reality_drift import RealityDriftClassifier
from reality_drift.cli import main as cli_main
from reality_drift.io import load_thread_json
from reality_drift.models import Verdict

DATASETS_DIR = Path(__file__).resolve().parent.parent / "data" / "datasets"


class TestChatDatasetsE2E(unittest.TestCase):
    """Validate all 5 synthetic chat-like datasets across EN, ID, and noise cases."""

    def setUp(self) -> None:
        self.classifier = RealityDriftClassifier()

    def test_chat_01_privileged_hype_pivot_refusal(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_01_privileged_hype_pivot_refusal.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertGreater(report.axis_scores["privilege_buffer"], 0.3)
        self.assertGreater(report.axis_scores["uncalibrated_ambition"], 0.8)
        self.assertGreater(report.axis_scores["judgment_distortion"], 0.8)
        self.assertGreater(report.axis_scores["identity_lock_in"], 0.8)

    def test_chat_02_healthy_ambitious_calibration(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_02_healthy_ambitious_calibration.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HEALTHY_AMBITION)
        self.assertEqual(report.calibration_score, 1.0)
        self.assertEqual(report.recommended_antidotes, ())

    def test_chat_03_bilingual_decoupled_pitch(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_03_decoupled_pitch_bilingual.json")
        report = self.classifier.classify(thread)
        rule_ids = {s.rule_id for s in report.signals}
        self.assertEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertIn("temp_decouple_legal_entity", rule_ids)
        self.assertIn("temp_decouple_traction_readiness", rule_ids)
        self.assertIn("priv_id_insider_family_buffer", rule_ids)
        self.assertIn("priv_id_startup_guru_hype", rule_ids)
        self.assertIn("amb_id_scale_without_proof", rule_ids)
        self.assertIn("cal_id_risk_mitigation", rule_ids)

    def test_chat_04_narcissistic_team_silencing(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_04_narcissistic_team_silencing.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertEqual(report.axis_scores["ego_defensive_silencing"], 1.0)

    def test_chat_05_casual_dev_ops_noise_is_low_signal(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_05_casual_dev_ops_noise.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.LOW_SIGNAL)
        self.assertEqual(report.signals, ())

    def test_cli_runs_on_bilingual_chat_dataset(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli_main([str(DATASETS_DIR / "chat_03_decoupled_pitch_bilingual.json")])
        self.assertEqual(code, 0)
        parsed = json.loads(buf.getvalue())
        self.assertEqual(parsed["thread_id"], "chat_03_decoupled_pitch_bilingual")
        self.assertEqual(parsed["verdict"], "high_reality_drift")


if __name__ == "__main__":
    unittest.main()
