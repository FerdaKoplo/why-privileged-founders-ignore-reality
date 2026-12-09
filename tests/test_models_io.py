"""Unit tests for domain models and JSON serialization/validation."""

import json
import tempfile
import unittest
from pathlib import Path

from reality_drift.io import (
    load_thread_json,
    parse_anonymized_message_list,
    parse_thread_dict,
    report_to_json,
)
from reality_drift.models import (
    ClassificationAxis,
    DiagnosticReport,
    SignalMatch,
    SpeakerRole,
    VentureStage,
    Verdict,
)


class TestModelsAndIO(unittest.TestCase):
    """Validate strict schema parsing, error paths, and JSON output."""

    def test_parse_valid_thread_dict(self) -> None:
        thread = parse_thread_dict(
            {
                "thread_id": "dummy-001",
                "stage": "seed",
                "messages": [
                    {
                        "id": "m1",
                        "speaker": "alex",
                        "role": "founder",
                        "text": "Let's ship the test first.",
                    },
                    {
                        "id": "m2",
                        "speaker": "sam",
                        "role": "unknown_role",
                        "text": "Sounds good.",
                    },
                ],
            }
        )
        self.assertEqual(thread.thread_id, "dummy-001")
        self.assertEqual(thread.stage, VentureStage.SEED)
        self.assertEqual(thread.messages[0].role, SpeakerRole.FOUNDER)
        self.assertEqual(thread.messages[1].role, SpeakerRole.OTHER)

    def test_rejects_duplicate_message_ids(self) -> None:
        with self.assertRaises(ValueError):
            parse_thread_dict(
                {
                    "thread_id": "dummy-dup",
                    "messages": [
                        {"id": "m1", "speaker": "a", "role": "founder", "text": "Hi"},
                        {"id": "m1", "speaker": "b", "role": "engineer", "text": "Hey"},
                    ],
                }
            )

    def test_rejects_empty_messages_and_bad_stage(self) -> None:
        with self.assertRaises(ValueError):
            parse_thread_dict({"thread_id": "empty", "messages": []})
        with self.assertRaises(ValueError):
            parse_thread_dict(
                {
                    "thread_id": "bad-stage",
                    "stage": "ipo_forever",
                    "messages": [
                        {"id": "m1", "speaker": "a", "role": "founder", "text": "Hi"}
                    ],
                }
            )

    def test_load_thread_json_and_serialize_report(self) -> None:
        payload = {
            "thread_id": "dummy-file",
            "stage": "nascent",
            "messages": [
                {"id": "m1", "speaker": "jo", "role": "engineer", "text": "Churn is up."}
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "thread.json"
            p.write_text(json.dumps(payload), encoding="utf-8")
            loaded = load_thread_json(p)
        self.assertEqual(loaded.thread_id, "dummy-file")
        self.assertEqual(loaded.stage, VentureStage.NASCENT)

        report = DiagnosticReport(
            thread_id=loaded.thread_id,
            stage=loaded.stage,
            verdict=Verdict.LOW_SIGNAL,
            axis_scores={ClassificationAxis.PRIVILEGE_BUFFER.value: 0.0},
            calibration_score=0.0,
            signals=(
                SignalMatch(
                    axis=ClassificationAxis.JUDGMENT_DISTORTION,
                    rule_id="test_rule",
                    message_id="m1",
                    speaker_role=SpeakerRole.ENGINEER,
                    matched_text="Churn",
                    span_start=0,
                    span_end=5,
                    weight=0.5,
                    mechanism="Test mechanism",
                    vault_ref="Lit - Test",
                ),
            ),
            recommended_antidotes=("Run a 14-day test.",),
        )
        encoded = json.loads(report_to_json(report))
        self.assertEqual(encoded["verdict"], "low_signal")
        self.assertEqual(encoded["signals"][0]["axis"], "judgment_distortion")

    def test_parse_anonymized_export_list_and_datasets(self) -> None:
        thread = parse_anonymized_message_list(
            [
                {"timestamp": "2026-05-19T16:40", "message": "Hello team"},
                {"timestamp": "2026-05-19T16:41", "message": "   "},
                {"timestamp": "2026-05-19T16:42", "message": "Next item"},
            ],
            thread_id="anon-test",
        )
        self.assertFalse(thread.attributed_speakers)
        self.assertEqual(len(thread.messages), 2)
        self.assertEqual(thread.messages[0].id, "msg-0001")
        self.assertEqual(thread.messages[1].id, "msg-0003")

        datasets_dir = Path(__file__).resolve().parent.parent / "data" / "datasets"
        bi_chat = load_thread_json(datasets_dir / "chat_03_decoupled_pitch_bilingual.json")
        noise_chat = load_thread_json(datasets_dir / "chat_05_casual_dev_ops_noise.json")
        self.assertFalse(bi_chat.attributed_speakers)
        self.assertEqual(bi_chat.thread_id, "chat_03_decoupled_pitch_bilingual")
        self.assertEqual(len(bi_chat.messages), 7)
        self.assertEqual(len(noise_chat.messages), 8)


if __name__ == "__main__":
    unittest.main()
