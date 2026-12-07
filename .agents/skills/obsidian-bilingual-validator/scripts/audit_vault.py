#!/usr/bin/env python3
"""Bilingual (EN + ID) audit pipeline for the Obsidian research vault."""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
from pathlib import Path
from typing import Any


UNTRANSLATED_ID_MARKERS = (
    "## Key Empirical Findings",
    "## Mechanisms Relevant to",
    "## Notable Quotes & Evidence",
    "## Cross-Links",
    "Parent Hub:",
    "Topic MOC:",
    "> [!abstract] Core Argument",
)

PLACEHOLDER_PATTERNS = (
    "{{title}}",
    "{{date}}",
    "[[Hub - ...]]",
    "[[pdf/...]]",
)


def parse_frontmatter(text: str) -> tuple[dict[str, Any] | None, str]:
    """Extract simple YAML frontmatter key-value pairs without external deps."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    raw = text[4:end]
    body = text[end + 5 :]
    data: dict[str, Any] = {}
    current_key: str | None = None
    for line in raw.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if re.match(r"^\s*-\s+", line) and current_key is not None:
            val = re.sub(r"^\s*-\s+", "", line).strip().strip('"').strip("'")
            if not isinstance(data.get(current_key), list):
                data[current_key] = []
            data[current_key].append(val)
            continue
        m = re.match(r"^([A-Za-z0-9_]+)\s*:\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            current_key = key
            if val == "[]":
                data[key] = []
            elif val == "":
                data[key] = ""
            else:
                data[key] = val.strip('"').strip("'")
    return data, body


def strip_fenced_code(text: str) -> str:
    """Remove fenced code blocks (including mermaid) before scanning wikilinks."""
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def extract_wikilinks(text: str) -> list[str]:
    """Return raw targets inside [[...]] outside code blocks."""
    cleaned = strip_fenced_code(text)
    targets = []
    for match in re.findall(r"\[\[([^\]]+)\]\]", cleaned):
        target = match.split("|")[0].split("#")[0].strip()
        if target:
            targets.append(target)
    return targets


def run_audit(root: Path) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    def add_err(check: str, file: str, detail: str) -> None:
        errors.append({"check": check, "file": file, "detail": detail})

    def add_warn(check: str, file: str, detail: str) -> None:
        warnings.append({"check": check, "file": file, "detail": detail})

    en_moc = root / "00_MOC - Why Privileged Founders Ignore Reality.md"
    id_moc = root / "00_MOC - Why Privileged Founders Ignore Reality (ID).md"
    if not en_moc.is_file():
        add_err("moc_missing", en_moc.name, "Missing English root MOC.")
    if not id_moc.is_file():
        add_err("moc_missing", id_moc.name, "Missing Indonesian root MOC.")

    en_notes = sorted(Path(p) for p in glob.glob(str(root / "notes" / "**" / "*.md"), recursive=True))
    id_notes = sorted(Path(p) for p in glob.glob(str(root / "notes_id" / "**" / "*.md"), recursive=True))

    all_md = [p for p in (en_moc, id_moc) if p.is_file()] + en_notes + id_notes
    note_stems = {p.stem for p in all_md}

    # 1. Bilingual file parity
    en_map: dict[str, Path] = {}
    for p in en_notes:
        rel = p.relative_to(root / "notes")
        en_map[str(rel.with_suffix(""))] = p
        expected_id = root / "notes_id" / rel.parent / f"{p.stem} (ID).md"
        if not expected_id.is_file():
            add_err(
                "missing_id_translation",
                str(p.relative_to(root)),
                f"Expected paired Indonesian note at {expected_id.relative_to(root)}",
            )

    for p in id_notes:
        rel = p.relative_to(root / "notes_id")
        if not p.stem.endswith(" (ID)"):
            add_warn("id_naming", str(p.relative_to(root)), "Indonesian note filename should end with ' (ID).md'")
            continue
        en_stem = p.stem[: -len(" (ID)")]
        en_key = str(rel.parent / en_stem)
        if en_key not in en_map:
            add_err(
                "orphan_id_translation",
                str(p.relative_to(root)),
                f"Missing paired English note at notes/{en_key}.md",
            )

    # 2. Frontmatter, links, placeholders, and language checks
    parsed_cache: dict[Path, tuple[dict[str, Any] | None, str]] = {}
    for md in all_md:
        rel = str(md.relative_to(root))
        text = md.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(text)
        parsed_cache[md] = (fm, body)

        if fm is None:
            add_err("missing_frontmatter", rel, "Missing or unclosed YAML frontmatter block.")
        else:
            for req in ("type", "classification", "status", "created", "tags") if md not in (en_moc, id_moc) else ("type", "status", "created", "tags"):
                if req not in fm or fm[req] == "":
                    add_err("missing_fm_field", rel, f"Missing required frontmatter field '{req}'.")

            if fm.get("type") == "literature":
                for lreq in ("authors", "year", "pdf"):
                    if lreq not in fm or fm[lreq] == "" or fm[lreq] == []:
                        add_warn("missing_lit_field", rel, f"Literature note missing '{lreq}'.")

            is_id = md == id_moc or str(md).startswith(str(root / "notes_id") + os.sep)
            if is_id:
                if fm.get("language") != "id":
                    add_err("id_language_tag", rel, "Indonesian note must set `language: id` in frontmatter.")
                if not fm.get("translation_of"):
                    add_err("missing_translation_of", rel, "Indonesian note must set `translation_of`.")
                tags = fm.get("tags") or []
                if isinstance(tags, list) and "lang-id" not in tags:
                    add_warn("missing_lang_id_tag", rel, "Indonesian note tags should include `lang-id`.")

        for ph in PLACEHOLDER_PATTERNS:
            if ph in text:
                add_err("template_placeholder", rel, f"Unresolved template placeholder '{ph}' found.")

        for target in extract_wikilinks(text):
            if target.startswith("pdf/"):
                if not (root / target).is_file():
                    add_err("broken_pdf_link", rel, f"Referenced PDF does not exist: {target}")
            elif target not in note_stems:
                add_err("broken_wikilink", rel, f"Broken internal wikilink: [[{target}]]")

        if md == id_moc or str(md).startswith(str(root / "notes_id") + os.sep):
            for marker in UNTRANSLATED_ID_MARKERS:
                if marker in body:
                    add_warn("untranslated_marker", rel, f"Untranslated English marker '{marker}' inside Indonesian note.")

    # 3. EN <-> ID frontmatter parity
    for key, en_path in en_map.items():
        rel_p = en_path.relative_to(root / "notes")
        id_path = root / "notes_id" / rel_p.parent / f"{en_path.stem} (ID).md"
        if not id_path.is_file():
            continue
        en_fm, _ = parsed_cache[en_path]
        id_fm, _ = parsed_cache[id_path]
        if en_fm and id_fm:
            for field in ("type", "classification", "year", "doi", "pdf"):
                if en_fm.get(field) != id_fm.get(field):
                    add_warn(
                        "metadata_mismatch",
                        str(id_path.relative_to(root)),
                        f"Field '{field}' differs from English note ({id_fm.get(field)!r} vs {en_fm.get(field)!r}).",
                    )

    # 4. Hub backlink checks (orphan detection)
    for base_dir, suffix in ((root / "notes", ""), (root / "notes_id", " (ID)")):
        for folder in sorted(
            p for p in base_dir.iterdir() if p.is_dir() and not p.name.startswith(".")
        ):
            hubs = [p for p in folder.glob("Hub - *.md")]
            if not hubs:
                add_err("missing_hub", str(folder.relative_to(root)), "Missing Hub note in classification folder.")
                continue
            hub = hubs[0]
            hub_links = set(extract_wikilinks(hub.read_text(encoding="utf-8")))
            for note in sorted(folder.glob("*.md")):
                if note == hub:
                    continue
                if note.stem not in hub_links:
                    add_err(
                        "orphan_note_not_in_hub",
                        str(note.relative_to(root)),
                        f"Note is not linked in {hub.relative_to(root)}",
                    )
            if suffix == " (ID)" and not hub.stem.endswith(" (ID)"):
                add_warn("hub_naming", str(hub.relative_to(root)), "Indonesian Hub should end with ' (ID).md'")

    return {
        "stats": {
            "total_markdown_files": len(all_md),
            "english_notes": len(en_notes),
            "indonesian_notes": len(id_notes),
            "errors": len(errors),
            "warnings": len(warnings),
        },
        "errors": errors,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit bilingual Obsidian vault.")
    parser.add_argument("--root", default=".", help="Vault root directory (default: .)")
    parser.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors.")
    parser.add_argument("--json", action="store_true", help="Output JSON report.")
    args = parser.parse_args()

    result = run_audit(Path(args.root).resolve())
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        s = result["stats"]
        print(
            f"Obsidian Bilingual Audit: {s['total_markdown_files']} files "
            f"({s['english_notes']} EN, {s['indonesian_notes']} ID) | "
            f"{s['errors']} errors, {s['warnings']} warnings"
        )
        for err in result["errors"]:
            print(f"  [ERROR] {err['check']} | {err['file']}: {err['detail']}")
        for warn in result["warnings"]:
            print(f"  [WARN]  {warn['check']} | {warn['file']}: {warn['detail']}")

    has_fail = result["stats"]["errors"] > 0 or (args.strict and result["stats"]["warnings"] > 0)
    return 1 if has_fail else 0


if __name__ == "__main__":
    sys.exit(main())
