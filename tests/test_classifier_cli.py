"""End-to-end integration tests for RealityDriftClassifier and CLI."""

import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from reality_drift import RealityDriftClassifier
from reality_drift.cli import main as cli_main
from reality_drift.io import load_thread_json
from reality_drift.models import Verdict

FIXTURES_DIR = Path(__file__).resolve().parent.parent / "data" / "dummy_chats"


class TestClassifierAndCLI(unittest.TestCase):
    """Validate multi-axis aggregation, verdict separation, and CLI output."""

    def setUp(self) -> None:
        self.classifier = RealityDriftClassifier()

    def test_privileged_hype_dummy_triggers_high_reality_drift(self) -> None:
        thread = load_thread_json(FIXTURES_DIR / "01_privileged_hype_drift.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertGreater(report.axis_scores["privilege_buffer"], 0.0)
        self.assertGreater(report.axis_scores["uncalibrated_ambition"], 0.5)
        self.assertGreater(report.axis_scores["judgment_distortion"], 0.5)
        self.assertGreater(report.axis_scores["identity_lock_in"], 0.4)
        self.assertGreaterEqual(len(report.recommended_antidotes), 4)

    def test_healthy_ambitious_dummy_yields_healthy_ambition(self) -> None:
        thread = load_thread_json(FIXTURES_DIR / "02_healthy_ambitious_builder.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HEALTHY_AMBITION)
        self.assertEqual(report.calibration_score, 1.0)
        self.assertEqual(report.recommended_antidotes, ())

    def test_narcissistic_silencing_dummy_triggers_ego_axis(self) -> None:
        thread = load_thread_json(FIXTURES_DIR / "03_narcissistic_silencing.json")
        report = self.classifier.classify(thread)
        self.assertEqual(report.verdict, Verdict.HIGH_REALITY_DRIFT)
        self.assertEqual(report.axis_scores["ego_defensive_silencing"], 1.0)

    def test_cli_outputs_valid_json_report(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            exit_code = cli_main([str(FIXTURES_DIR / "01_privileged_hype_drift.json")])
        self.assertEqual(exit_code, 0)
        parsed = json.loads(buf.getvalue())
        self.assertEqual(parsed["thread_id"], "dummy-001-privileged-hype")
        self.assertEqual(parsed["verdict"], "high_reality_drift")


if __name__ == "__main__":
    unittest.main()
