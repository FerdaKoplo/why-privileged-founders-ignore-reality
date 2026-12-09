"""End-to-end tests running the classifier and CLI on real anonymized datasets."""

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


class TestAnonymizedDatasetsE2E(unittest.TestCase):
    """Validate signal extraction and false-positive control on real-style exports."""

    def setUp(self) -> None:
        self.classifier = RealityDriftClassifier()

    def test_gc_01_captures_decoupling_hype_and_calibration(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "anonymized_gc_01.json")
        report = self.classifier.classify(thread)
        rule_ids = {s.rule_id for s in report.signals}

        self.assertIn("temp_decouple_legal_entity", rule_ids)
        self.assertIn("priv_id_insider_family_buffer", rule_ids)
        self.assertIn("priv_id_startup_guru_hype", rule_ids)
        self.assertIn("cal_id_risk_mitigation", rule_ids)
        self.assertGreater(report.axis_scores["privilege_buffer"], 0.5)
        self.assertGreater(report.calibration_score, 0.5)
        self.assertEqual(report.axis_scores["uncalibrated_ambition"], 0.0)

    def test_gc_02_casual_chat_does_not_trigger_high_drift(self) -> None:
        thread = load_thread_json(DATASETS_DIR / "anonymized_gc_02.json")
        report = self.classifier.classify(thread)
        self.assertNotEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertLessEqual(report.axis_scores["uncalibrated_ambition"], 0.1)

    def test_cli_runs_directly_on_anonymized_export_array(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli_main([str(DATASETS_DIR / "anonymized_gc_01.json")])
        self.assertEqual(code, 0)
        parsed = json.loads(buf.getvalue())
        self.assertEqual(parsed["thread_id"], "anonymized_gc_01")
        self.assertGreater(len(parsed["signals"]), 0)


if __name__ == "__main__":
    unittest.main()
