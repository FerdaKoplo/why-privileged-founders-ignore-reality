---
name: privileged-founders-orchestrator
description: >-
  Primary research orchestrator for the topic "In Search of Reasons Beneath
  Deaf-Toned Privileged Founders" (why-privileged-founders-ignore-reality).
  Use this skill whenever the user asks to classify, investigate, synthesize,
  or ingest papers, claims, research questions, or founder case studies under
  this research project, or wants outputs dispatched into classifications and
  written into the Obsidian vault.
---

# Privileged Founders Research Orchestrator

Coordinates research under the overarching inquiry:
**"In Search of Reasons Beneath Deaf-Toned Privileged Founders"**
(`why-privileged-founders-ignore-reality`).

Core thesis being investigated: why founders—especially privileged, well-resourced,
or insulated founders—ignore disconfirming market signals, customer feedback,
advisors, and base-rate reality.

## Classification Map

Every research input is dispatched into one or more of the five active
classifications (see [Classification Routing Matrix](./references/classification-routing-matrix.md)
for edge cases and multi-label rules):

| Classification Skill | PDF Corpus | Vault Notes Folder | Core Focus |
| :--- | :--- | :--- | :--- |
| `classify-knowing-the-person` | `pdf/knowing_the_person/` | `notes/01_knowing_the_person/` | Privilege, elite access, inequality of opportunity, social capital, identity, hype, pivoting |
| `classify-too-ambitious` | `pdf/too_ambitious/` | `notes/02_too_ambitious/` | Outsized growth aspirations, hubris, ambition–reality gaps, early discontinuance |
| `classify-overconfidence-judgment` | `pdf/overconfidence/` | `notes/03_overconfidence/` | Overestimation/overplacement/overprecision, optimism, illusion of control, distorted risk |
| `classify-passion-identity` | `pdf/passion_identity/` | `notes/04_passion_identity/` | Harmonious vs. obsessive passion, identity centrality, role overload, rigid persistence |
| `classify-narcissism-psychology` | `pdf/narcissism_psychology/` | `notes/05_narcissism_psychology/` | Grandiose/vulnerable narcissism, Dark Triad, toxic team dynamics, reality-distortion leadership |

Cross-cutting notes spanning three or more classifications or synthesizing
mechanisms belong in `notes/00_synthesis/` and link back to
`00_MOC - Why Privileged Founders Ignore Reality.md`.

## Orchestration Workflow

### 1. Intake & Intent Triage
Determine the request mode:
- **Classify & Ingest**: User provides a PDF, DOI, citation, article, or excerpt.
- **Research Question**: User asks why a phenomenon happens (e.g., *"Why do elite founders keep scaling failing products?"*).
- **Case Diagnosis**: User describes a real or hypothetical founder/company behavior to analyze psychologically and structurally.
- **Synthesis**: User asks to connect mechanisms across multiple classifications.

### 2. Dispatch to Classification Skills
1. Score the input against the 5 classifications using [Classification Routing Matrix](./references/classification-routing-matrix.md).
2. Select **1 primary classification** and up to **2 secondary classifications** when mechanisms overlap (e.g., privilege shielding feedback + overconfidence).
3. Load and follow the matching `classify-*` skill(s) in `.agents/skills/`:
   - For a **single classification**: activate that classification skill directly and follow its analysis rubric.
   - For **multi-classification** queries or **bulk PDF analysis**: spawn parallel subagents (e.g., `research` for read-only PDF extraction, or `self` when each branch also writes notes), assigning one classification skill per subagent.

### 3. Persist to Obsidian Vault First (English + Indonesian)
Before delivering a long-form answer in chat:
1. Activate `obsidian-vault-writer` to create or update the English note(s) in `notes/<classification>/` (or `notes/00_synthesis/`) using `templates/`.
2. Activate `indonesian-note-translator` to generate the paired Bahasa Indonesia note(s) in `notes_id/<classification>/` (or `notes_id/00_synthesis/`) with `translation_of` backlinks.
3. Update both the English `Hub - *.md` and Indonesian `Hub - * (ID).md` files so no note is orphaned.

### 4. Validate Before Replying
Activate `obsidian-bilingual-validator` and run the bilingual vault audit:
```bash
python3 .agents/skills/obsidian-bilingual-validator/scripts/audit_vault.py
```
Verify:
- Zero errors across EN/ID note parity, YAML frontmatter, `[[pdf/...]]` links, internal `[[wikilinks]]`, and hub backlinks.
- Every created/updated English note in `notes/` has a paired `(ID)` translation in `notes_id/`.
- Report the clickable `file://` links to the vault notes created/updated alongside a concise synthesis.
