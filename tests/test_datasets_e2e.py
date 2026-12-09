"""End-to-end tests running the classifier and CLI on synthetic chat-like datasets."""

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
    """Validate multi-turn chat datasets across all five drift profiles."""

    def setUp(self) -> None:
        self.classifier = RealityDriftClassifier()

    def test_chat_01_bilingual_hype_decoupling(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_01_bilingual_hype_decoupling.json")
        report = self.classifier.classify(thread)
        rule_ids = {s.rule_id for s in report.signals}

        self.assertEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertIn("temp_decouple_legal_entity", rule_ids)
        self.assertIn("priv_id_insider_family_buffer", rule_ids)
        self.assertIn("priv_id_startup_guru_hype", rule_ids)
        self.assertIn("amb_id_scale_without_proof", rule_ids)
        self.assertIn("judg_id_overprecision_blame", rule_ids)
        self.assertIn("ego_id_impatient_authority", rule_ids)

    def test_chat_02_seed_privilege_burn(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_02_seed_privilege_burn.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertGreaterEqual(report.axis_scores["privilege_buffer"], 0.8)
        self.assertGreaterEqual(report.axis_scores["uncalibrated_ambition"], 0.8)
        self.assertGreaterEqual(report.axis_scores["judgment_distortion"], 0.8)

    def test_chat_03_obsessive_pivot_refusal(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_03_obsessive_pivot_refusal.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertEqual(report.axis_scores["identity_lock_in"], 1.0)
        self.assertGreater(report.axis_scores["judgment_distortion"], 0.0)

    def test_chat_04_narcissistic_team_silencing(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_04_narcissistic_team_silencing.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertEqual(report.axis_scores["ego_defensive_silencing"], 1.0)

    def test_chat_05_calibrated_bilingual_founders(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "chat_05_calibrated_bilingual_founders.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HEALTHY_AMBITION)
        self.assertEqual(report.calibration_score, 1.0)
        self.assertEqual(report.recommended_antidotes, ())

    def test_cli_runs_on_bilingual_chat_export(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli_main([str(DATASETS_DIR / "chat_01_bilingual_hype_decoupling.json")])
        self.assertEqual(code, 0)
        parsed = json.loads(buf.getvalue())
        self.assertEqual(parsed["thread_id"], "chat_01_bilingual_hype_decoupling")
        self.assertEqual(parsed["verdict"], "high_reality_drift")


if __name__ == "__main__":
    unittest.main()
