"""JSON validation, loading, and serialization for dummy founder chat threads."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from reality_drift.models import (
    ChatMessage,
    ChatThread,
    DiagnosticReport,
    SpeakerRole,
    VentureStage,
)


def _parse_role(raw: Any) -> SpeakerRole:
    if isinstance(raw, SpeakerRole):
        return raw
    if not isinstance(raw, str):
        raise ValueError(f"Expected string role, got {type(raw).__name__}.")
    normalized = raw.strip().lower()
    try:
        return SpeakerRole(normalized)
    except ValueError:
        return SpeakerRole.OTHER


def _parse_stage(raw: Any) -> VentureStage:
    if raw is None:
        return VentureStage.UNKNOWN
    if isinstance(raw, VentureStage):
        return raw
    if not isinstance(raw, str):
        raise ValueError(f"Expected string stage, got {type(raw).__name__}.")
    normalized = raw.strip().lower()
    try:
        return VentureStage(normalized)
    except ValueError as exc:
        raise ValueError(f"Unsupported VentureStage: {raw!r}") from exc


def parse_thread_dict(payload: dict[str, Any]) -> ChatThread:
    """Validate and convert a raw JSON dictionary into a ChatThread."""
    if not isinstance(payload, dict):
        raise ValueError("Thread payload must be a JSON object.")

    thread_id = payload.get("thread_id")
    if not isinstance(thread_id, str):
        raise ValueError("Missing or non-string 'thread_id'.")

    raw_messages = payload.get("messages")
    if not isinstance(raw_messages, list):
        raise ValueError("Missing or non-list 'messages'.")

    messages: list[ChatMessage] = []
    seen_ids: set[str] = set()
    for idx, item in enumerate(raw_messages):
        if not isinstance(item, dict):
            raise ValueError(f"Message at index {idx} must be a JSON object.")
        msg_id = item.get("id")
        speaker = item.get("speaker")
        text = item.get("text")
        if not all(isinstance(v, str) for v in (msg_id, speaker, text)):
            raise ValueError(
                f"Message at index {idx} requires string 'id', 'speaker', and 'text'."
            )
        if msg_id in seen_ids:
            raise ValueError(f"Duplicate message id {msg_id!r} in thread {thread_id!r}.")
        seen_ids.add(msg_id)
        messages.append(
            ChatMessage(
                id=msg_id,
                speaker=speaker,
                role=_parse_role(item.get("role", "other")),
                text=text,
                timestamp=item.get("timestamp"),
            )
        )

    return ChatThread(
        thread_id=thread_id,
        messages=tuple(messages),
        stage=_parse_stage(payload.get("stage")),
        is_synthetic_dummy=bool(payload.get("is_synthetic_dummy", True)),
        attributed_speakers=bool(payload.get("attributed_speakers", True)),
    )


def parse_anonymized_message_list(
    items: list[dict[str, Any]],
    thread_id: str = "anonymized-export",
    stage: VentureStage = VentureStage.UNKNOWN,
) -> ChatThread:
    """Convert an unattributed [{timestamp, message}] export list into a ChatThread."""
    if not isinstance(items, list) or not items:
        raise ValueError("Anonymized export must be a non-empty JSON array.")

    messages: list[ChatMessage] = []
    for idx, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError(f"Export item at index {idx} must be a JSON object.")
        raw_text = item.get("message")
        if raw_text is None:
            raw_text = item.get("text")
        if not isinstance(raw_text, str):
            raise ValueError(
                f"Export item at index {idx} requires string 'message' (or 'text')."
            )
        if not raw_text.strip():
            continue
        ts = item.get("timestamp")
        messages.append(
            ChatMessage(
                id=f"msg-{idx + 1:04d}",
                speaker="unattributed",
                role=SpeakerRole.OTHER,
                text=raw_text,
                timestamp=ts if isinstance(ts, str) else None,
            )
        )

    if not messages:
        raise ValueError("Anonymized export contained no non-empty messages.")

    return ChatThread(
        thread_id=thread_id,
        messages=tuple(messages),
        stage=stage,
        is_synthetic_dummy=True,
        attributed_speakers=False,
    )


def parse_thread_payload(
    payload: Any,
    default_thread_id: str = "anonymized-export",
) -> ChatThread:
    """Parse either a structured thread object or a bare anonymized message list."""
    if isinstance(payload, list):
        return parse_anonymized_message_list(payload, thread_id=default_thread_id)
    if isinstance(payload, dict):
        return parse_thread_dict(payload)
    raise ValueError("Thread payload must be a JSON object or JSON array.")


def load_thread_json(path: str | Path) -> ChatThread:
    """Load and validate a single ChatThread from a JSON file."""
    file_path = Path(path)
    data = json.loads(file_path.read_text(encoding="utf-8"))
    return parse_thread_payload(data, default_thread_id=file_path.stem)


def report_to_json(report: DiagnosticReport, indent: int = 2) -> str:
    """Serialize a DiagnosticReport as formatted JSON."""
    return json.dumps(report.to_dict(), indent=indent, ensure_ascii=False)
