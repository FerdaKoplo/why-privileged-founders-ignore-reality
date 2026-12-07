# Classification Routing Matrix

Use this rubric to dispatch papers, claims, questions, and case studies into the five classifications under `why-privileged-founders-ignore-reality`.

## Quick Routing Table

| Signal / Keywords in Input | Primary Classification | Common Secondary Co-Tags |
| :--- | :--- | :--- |
| Elite access, family wealth, inequality of opportunity, privilege, social networks, immigrant/class constraints, hype ecosystems, strategic pivoting, hybrid social identity | `classify-knowing-the-person` | `classify-overconfidence-judgment`, `classify-too-ambitious` |
| Growth aspirations, high-impact expectations, hyper-growth, premature scaling, hubris + growth phases, early-stage discontinuance, overambition | `classify-too-ambitious` | `classify-overconfidence-judgment`, `classify-narcissism-psychology` |
| Overestimation, overplacement, overprecision, illusion of control, optimism bias, positive illusions, miscalibration, biased interpretation of feedback | `classify-overconfidence-judgment` | `classify-too-ambitious`, `classify-narcissism-psychology` |
| Harmonious vs. obsessive passion, identity centrality, role identity transitions, role overload, burnout, rigid persistence when passion turns controlling | `classify-passion-identity` | `classify-knowing-the-person`, `classify-too-ambitious` |
| Narcissism (grandiose/vulnerable), Dark Triad (Machiavellianism, psychopathy), entitlement, admiration seeking, dismissing dissent, toxic founding teams | `classify-narcissism-psychology` | `classify-overconfidence-judgment`, `classify-passion-identity` |

## Disambiguation Rules

1. **Privilege vs. Psychology**:
   - If the mechanism explains *structural insulation* (safety nets, elite networks, hype capital, status buffers that delay market correction), route primarily to `classify-knowing-the-person`.
   - If it explains *internal cognitive distortion* (ignoring base rates, misreading feedback, overplacement), route primarily to `classify-overconfidence-judgment`.
2. **Ambition vs. Obsession**:
   - *Goal magnitude & scaling expectations* → `classify-too-ambitious`.
   - *Emotional attachment, identity fusion, and inability to disengage* → `classify-passion-identity`.
3. **Overconfidence vs. Narcissism**:
   - *General cognitive miscalibration* (affecting founders broadly) → `classify-overconfidence-judgment`.
   - *Self-aggrandizement, entitlement, status craving, and interpersonal hostility toward critics* → `classify-narcissism-psychology`.
4. **Adding a New Classification**:
   - Only propose a new classification folder under `pdf/` and `notes/` if an emerging cluster of >= 3 papers cannot be cleanly represented by combining 1–2 existing classifications (e.g., *Echo Chambers & Investor Hype* or *Organizational Governance Failures*).
