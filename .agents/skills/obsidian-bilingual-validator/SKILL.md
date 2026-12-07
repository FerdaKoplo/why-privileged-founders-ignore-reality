---
name: obsidian-bilingual-validator
description: >-
  Runs a bilingual (English + Bahasa Indonesia) validation and audit pipeline
  over the Obsidian vault (notes/, notes_id/, and root MOCs). Use to verify
  EN/ID note parity, YAML frontmatter consistency, PDF attachment links,
  internal [[wikilinks]], hub backlinks (orphan detection), and Indonesian
  translation completeness before committing or finishing research updates.
---

# Obsidian Bilingual Validator

Audits the bilingual Obsidian vault (`notes/` in English and `notes_id/` in
Bahasa Indonesia, plus root `00_MOC` files) to ensure structural integrity,
metadata parity, graph completeness, and translation quality.

## Validation Pipeline Stages

1. **Bilingual File Parity**:
   - Every note under `notes/<folder>/<Name>.md` must have a paired
     `notes_id/<folder>/<Name> (ID).md` (and no orphan `notes_id/` files without
     an English source).
   - Both `00_MOC - Why Privileged Founders Ignore Reality.md` and
     `00_MOC - Why Privileged Founders Ignore Reality (ID).md` must exist.
2. **YAML Frontmatter & Metadata Sync**:
   - All notes must start with valid YAML frontmatter (`type`, `classification`,
     `status`, `created`, `tags`).
   - Literature notes (`type: literature`) must define `authors`, `year`, and `pdf`.
   - Indonesian `(ID)` notes must specify `language: id`, `translation_of`, and
     `lang-id` in `tags`, and match the English note's `classification`,
     `year`, `doi`, and `pdf`.
3. **Graph & Attachment Integrity**:
   - Every `[[pdf/...]]` link must resolve to an existing file on disk.
   - Every internal `[[wikilink]]` (outside fenced code/mermaid blocks) must
     resolve to an existing `.md` note in the vault.
   - Every note in `notes/<folder>/` and `notes_id/<folder>/` must be linked by
     its corresponding `Hub - *.md` or `Hub - * (ID).md` (zero orphan notes).
   - Indonesian notes must link to `(ID)` hubs/MOCs rather than accidentally
     pointing `Parent Hub` / `Induk` only to English hubs.
4. **Translation Completeness & Hygiene**:
   - No unresolved template placeholders (`{{title}}`, `{{date}}`, `[[Hub - ...]]`, `[[pdf/...]]`).
   - No untranslated English section headers (`## Key Empirical Findings`,
     `## Notable Quotes & Evidence`, `Parent Hub:`) inside `notes_id/`.

## Running the Audit Script

Run from the workspace root:

```bash
python3 .agents/skills/obsidian-bilingual-validator/scripts/audit_vault.py
```

Optional flags:
- `--strict`: Treat warnings (e.g., minor metadata mismatches) as failures (non-zero exit).
- `--json`: Output machine-readable JSON findings alongside exit code (`0` = pass, `1` = errors found).

## Remediation Workflow

If the audit reports any errors or warnings:
1. Fix missing `(ID)` translations with `indonesian-note-translator`.
2. Fix missing frontmatter, broken `[[wikilinks]]`, or unindexed hub entries with `obsidian-vault-writer`.
3. Re-run `audit_vault.py` until errors drop to `0`.
