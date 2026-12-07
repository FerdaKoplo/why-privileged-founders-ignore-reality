---
name: indonesian-note-translator
description: >-
  Generates natural, academically accurate Indonesian translations of Obsidian
  research notes (literature notes, mechanism/claim notes, case studies,
  synthesis notes, and hubs) under why-privileged-founders-ignore-reality. Use
  whenever translating notes into Indonesian under notes_id/ and keeping
  bidirectional [[wikilinks]] intact.
---

# Indonesian Note Translator

Produces high-quality Bahasa Indonesia translations of Obsidian vault notes
while preserving academic rigor, YAML metadata, and bidirectional graph links.

## Output Locations & Naming

Mirror the English `notes/` hierarchy under `notes_id/`:

| English Source | Indonesian Translation |
| :--- | :--- |
| `00_MOC - Why Privileged Founders Ignore Reality.md` | `00_MOC - Why Privileged Founders Ignore Reality (ID).md` |
| `notes/00_synthesis/<Note>.md` | `notes_id/00_synthesis/<Note> (ID).md` |
| `notes/01_knowing_the_person/<Note>.md` | `notes_id/01_knowing_the_person/<Note> (ID).md` |
| `notes/02_too_ambitious/<Note>.md` | `notes_id/02_too_ambitious/<Note> (ID).md` |
| `notes/03_overconfidence/<Note>.md` | `notes_id/03_overconfidence/<Note> (ID).md` |
| `notes/04_passion_identity/<Note>.md` | `notes_id/04_passion_identity/<Note> (ID).md` |
| `notes/05_narcissism_psychology/<Note>.md` | `notes_id/05_narcissism_psychology/<Note> (ID).md` |

## Translation Rules

1. **Frontmatter & Links**:
   - Set `language: id` and `translation_of: "[[<English Note Name>]]"`.
   - Keep `type`, `classification`, `secondary_classifications`, `status`, `created`, `authors`, `year`, `doi`, and `pdf` (`[[pdf/...]]`) identical to the English note.
   - Add `lang-id` to `tags`.
   - Point hub/MOC links to the `(ID)` hub equivalents (e.g., `[[Hub - Overconfidence and Distorted Judgment (ID)]]`, `[[00_MOC - Why Privileged Founders Ignore Reality (ID)]]`), plus a top link back to the English original (`English: [[<English Note Name>]]`).
2. **Terminology Discipline**:
   - Write fluid, natural Bahasa Indonesia (KBBI / academic Indonesian).
   - Keep specialized constructs paired with their English term on first mention, e.g., *kepercayaan diri berlebih* (*overconfidence*), *ilusi kendali* (*illusion of control*), *obsesi gairah* (*obsessive passion*), *keangkuhan* (*hubris*), *Bias Optimisme* (*optimism bias*), *sentralitas identitas* (*identity centrality*).
   - Never translate author names, journal names, paper titles inside citations, DOIs, or PDF filenames.
3. **Structure & Callouts**:
   - Preserve the exact section structure and Obsidian callouts (`> [!abstract]`, `> [!important]`, `> [!warning]`), translating callout titles cleanly (e.g., `> [!abstract] Ringkasan Argumen & Sampel`).
4. **Hub Synchronization**:
   - Ensure the matching `Hub - ... (ID).md` lists every translated note under `notes_id/<classification>/`.

## Validation Checklist
- [ ] Translation saved under `notes_id/<classification>/<Note> (ID).md`.
- [ ] `translation_of` links back to the exact English note name.
- [ ] `pdf:` wikilink matches an existing file in `pdf/`.
- [ ] Corresponding `Hub - ... (ID).md` links to the translated note.
