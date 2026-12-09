# 40-Iteration Engineering Roadmap: Founder Reality-Drift Classifier

An iterative, test-driven software engineering roadmap turning the research findings from `notes/` into a transparent, modular classifier for synthetic/dummy founder-chat JSON.

## Phase 1 — Core Schema, Rule Signals & 5-Axis Classifier (Iterations 1–10, Today)
1. **Iter 01:** Package scaffold (`pyproject.toml`, `src/reality_drift/`, `tests/`, `docs/ROADMAP_40.md`) and smoke test.
2. **Iter 02:** Core domain models (`ClassificationAxis`, `SpeakerRole`, `VentureStage`, `ChatMessage`, `ChatThread`, `SignalMatch`, `DiagnosticReport`) and strict JSON loader/serializer.
3. **Iter 03:** Shared pattern-matching base (`PatternRule`, `RuleBasedDetector`, regex/span extraction without duplicated matcher logic).
4. **Iter 04:** Axis 1 detector — `PrivilegeBufferDetector` (`knowing_the_person`: wealth/network insulation, VC hype reliance).
5. **Iter 05:** Axis 2 detector — `UncalibratedAmbitionDetector` (`too_ambitious`: growth-without-validation, premature scaling).
6. **Iter 06:** Axis 3 detector — `JudgmentDistortionDetector` (`overconfidence`: overprecision, self-exempting risk, external blame).
7. **Iter 07:** Axis 4 detector — `IdentityLockInDetector` (`passion_identity`: ego-fused product defense, burn glorification, pivot refusal).
8. **Iter 08:** Axis 5 detector — `EgoDefensiveSilencingDetector` (`narcissism_psychology`: dismissing dissent, superiority, sycophant preference).
9. **Iter 09:** Healthy counterbalance detector — `CalibrationDetector` (falsifiable hypothesis testing, user-evidence seeking, kill criteria).
10. **Iter 10:** `RealityDriftClassifier` aggregator, CLI (`python3 -m reality_drift`), curated synthetic dummy JSON fixtures (`data/dummy_chats/`), and end-to-end tests.

## Phase 2 — Time-Series Drift & Dissent-Silencing Graph (Iterations 11–20)
11. **Iter 11 (Done):** Anonymized `[{timestamp, message}]` export adapter (`parse_anonymized_message_list`) + dataset ingestion (`data/datasets/`).
12. **Iter 12 (Done):** Unattributed-speaker detector mode + bilingual EN/ID/slang signal & calibration rules.
13. **Iter 13 (Done):** `TemporalContradictionDetector` for multi-turn pitch-vs-reality decoupling (`Spivack et al., 2025`).
14. **Iter 14 (Done):** Classifier integration, real-style dataset E2E tests, and false-positive checks.
15. Speaker role-pair interaction graph (`engineer -> founder`, `cofounder -> founder`).
16. Dissent-silencing / withdrawal detector (`Brownell & Embry, 2024`; `Lafuente et al., 2025`).
17. Turning-point locator (identifying exact message ID where drift begins).
18. Thread summary statistics (speaker dominance, pushback survival rate).
19. Markdown timeline report formatter for Obsidian embedding.
20. Phase 2 regression & edge-case test suite.

## Phase 3 — Vault-Grounded Citations, Antidotes & Synthetic Benchmark (Iterations 21–30)
21. Obsidian vault note index parser (`notes/*/Lit - *.md` metadata & `[[wikilinks]]`).
22. Dynamic citation linker matching triggered mechanisms to exact vault notes.
23. Falsification & antidote prompt generator (`Yang et al., 2025`; `Burnell et al., 2023`).
24. Component-isolation & formal variance check prompts (`Invernizzi et al., 2017`).
25. Synthetic dummy-chat generator for 5 founder archetypes (zero real chats).
26. Ground-truth labeled synthetic benchmark dataset (`data/benchmark/`).
27. Evaluation harness (per-axis precision, recall, F1, confusion matrix).
28. False-positive audit on healthy high-ambition dummy threads.
29. Threshold & weight calibration utilities.
30. Benchmark CLI command & report artifact output.

## Phase 4 — Pluggable LLM Backend, API & CI Hardening (Iterations 31–40)
31. Abstract `ClassifierBackend` protocol (`RuleBackend` vs `LLMBackend`).
32. Strict JSON-schema validator for external/LLM classification responses.
33. Non-sycophantic red-team prompt templates grounded in vault mechanisms.
34. Hybrid ensemble combiner (deterministic span rules + semantic backend).
35. Batch JSONL/directory processor for synthetic datasets.
36. Lightweight stdlib HTTP JSON endpoint (`POST /classify`) with health check.
37. Rate-limit, input-size guard, and privacy sanitizer (rejecting PII-like fields).
38. Obsidian Case Study exporter (auto-drafting EN + ID notes via vault templates).
39. GitHub Actions CI workflow (`unittest` + `audit_vault.py --strict`).
40. Documentation polish, examples, and `v1.0.0` release verification.
