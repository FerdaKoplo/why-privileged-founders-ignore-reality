---
name: obsidian-vault-writer
description: >-
  Obsidian vault formatter and persistence skill for the workspace root vault
  (why-privileged-founders-ignore-reality). Use whenever creating, updating, or
  linking literature notes, mechanism/claim notes, case studies, or synthesis
  notes inside notes/ and updating hub MOCs before finishing a research task.
---

# Obsidian Vault Writer

Persists research outputs into the Obsidian vault at the workspace root using
consistent frontmatter, `[[wikilinks]]`, PDF links, and hub indexing.

## Vault Layout

```text
.
├── 00_MOC - Why Privileged Founders Ignore Reality.md
├── pdf/
│   ├── knowing_the_person/
│   ├── too_ambitious/
│   ├── overconfidence/
│   ├── passion_identity/
│   └── narcissism_psychology/
├── notes/
│   ├── 00_synthesis/
│   ├── 01_knowing_the_person/
│   ├── 02_too_ambitious/
│   ├── 03_overconfidence/
│   ├── 04_passion_identity/
│   └── 05_narcissism_psychology/
├── notes_id/
│   ├── 00_synthesis/
│   ├── 01_knowing_the_person/
│   ├── 02_too_ambitious/
│   ├── 03_overconfidence/
│   ├── 04_passion_identity/
│   └── 05_narcissism_psychology/
└── templates/
    ├── Literature Note.md
    ├── Claim or Mechanism Note.md
    ├── Case Study Note.md
    └── Synthesis Note.md
```

## Required Conventions

1. **YAML Frontmatter** (required on every note in `notes/`):
   ```yaml
   ---
   type: literature | claim | case-study | synthesis
   classification: knowing-the-person | too-ambitious | overconfidence | passion-identity | narcissism-psychology | cross-cutting
   secondary_classifications: []
   status: seed | reading | synthesized
   created: YYYY-MM-DD
   authors: []
   year:
   doi: ""
   pdf: "[[pdf/...]]"
   tags:
     - why-privileged-founders-ignore-reality
   ---
   ```
2. **Naming**:
   - Literature notes: `Lit - <Short Author Year> - <Concise Title>.md`
   - Mechanism/Claim notes: `Claim - <Concise Mechanism>.md`
   - Case studies: `Case - <Founder or Company>.md`
   - Synthesis notes: `Synth - <Topic>.md`
3. **Graph Linking (No Orphan Notes)**:
   - Every note must link up to its classification hub (e.g., `[[Hub - Overconfidence and Distorted Judgment]]`) and `[[00_MOC - Why Privileged Founders Ignore Reality]]`.
   - Update the corresponding `Hub - *.md` file to include a link to the newly created note.
   - Link source PDFs with Obsidian wikilinks (`[[pdf/<folder>/<filename>.pdf]]`) matching exact filenames on disk.
4. **Obsidian Formatting**:
   - Use standard Obsidian callouts (`> [!abstract]`, `> [!important]`, `> [!warning]`, `> [!question]`).
   - Separate **Observed Empirical Findings** from **Theoretical Interpretations / Hypotheses** for the deaf-toned privileged founders thesis.

## Validation Checklist
Before finishing any write:
- [ ] File placed in the matching `notes/` subfolder (never at vault root unless updating `00_MOC`).
- [ ] Valid YAML frontmatter present.
- [ ] Referenced PDF filenames verified on disk under `pdf/`.
- [ ] Target `Hub - *.md` updated with a `[[wikilink]]` to the new note.
