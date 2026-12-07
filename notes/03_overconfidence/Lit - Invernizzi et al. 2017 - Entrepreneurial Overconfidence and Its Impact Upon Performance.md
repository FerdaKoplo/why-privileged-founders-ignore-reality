---
type: literature
classification: overconfidence
secondary_classifications:
  - too-ambitious
status: reading
created: 2026-12-07
authors:
  - Anna C. Invernizzi
  - Anna Menozzi
  - Diana Anna Passarani
  - Dean Patton
  - Giampaolo Viglia
year: 2017
doi: "10.1177/0266242616678445"
pdf: "[[pdf/overconfidence/Entrepreneurial overconfidence and its impact upon performance.pdf]]"
tags:
  - literature
  - overconfidence
  - overestimation
  - financial-forecasting
  - firm-failure
  - why-privileged-founders-ignore-reality
---

# Lit - Invernizzi et al. 2017 - Entrepreneurial Overconfidence and Its Impact Upon Performance

Parent Hub: [[Hub - Overconfidence and Distorted Judgment]] | Topic MOC: [[00_MOC - Why Privileged Founders Ignore Reality]]

> [!abstract] Core Argument & Sample
> **Invernizzi, Menozzi, Passarani, Patton, & Viglia (2017)** (*International Small Business Journal*, 35(6), 709–728; PDF is the October 2016 accepted manuscript) introduce an objective, within-firm behavioral measure of **entrepreneurial overconfidence**—the percentage gap between budget forecasts and actual year-end balance-sheet outcomes for **EBITDA**, **owners' equity**, and **borrowing costs**—across **N = 203 micro and small non-financial firms** in Piedmont, North West Italy (fiscal year 2012, via three chartered accounting firms; mean age 16.32 years, range 2–45; mean 6.37 employees, range 1–26). They find that **over 85% of entrepreneurs over-forecasted financial performance**, and that **overconfidence in EBITDA and equity directly increases the likelihood of subsequent firm failure** (tracked through April 2014), whereas **higher education**, **formal accounting/budgetary control systems**, and **female leadership** significantly curb overconfident forecasting.

## Analytical Breakdown (`classify-overconfidence-judgment` Lenses)

> [!important] Sub-types, Calibration, Causality & Feedback
> 1. **Sub-type Measured:** *Overestimation* (and operationalized financial *overoptimism*)—systematic upward bias in firm-level forecasts for EBITDA (`diffebitda`, mean $+11.6\%$) and owners' equity (`diffequity`, mean $+8.5\%$), plus downward bias in expected borrowing costs (`diffbcosts`, mean $+9.1\%$ percentage variance).
> 2. **Optimism vs. Miscalibration:** Replaces self-reported attitudinal/cognitive trait scales with archival *ex-ante* budget vs. *ex-post* balance-sheet deviations ($D_i = (F_i - A_i)/A_i$), isolating economic forecasting distortion from survey self-presentation.
> 3. **Causal Direction & Persistence:** Demonstrates that overconfidence is not merely a transient startup trait: in established firms averaging 16 years old (minimum 2 years), over 85% still over-forecast, and `firmage` has zero mitigating effect on forecast error ($\beta = -0.000, ns$), showing hubris persists over time unless checked by formal controls.
> 4. **Feedback Resistance:** Entrepreneurs lacking integrated accounting/budgetary control systems (75.9% of the sample) rely on informal heuristics, sustaining chronic forecast errors that leave firms undercapitalized and prone to financial distress.

## Key Empirical Findings
- **Pervasiveness of Forecasting Overconfidence:** Over **85%** of sampled entrepreneurs produced budget estimates for EBITDA, equity, and borrowing costs better than actual realized balance-sheet figures (mean percentage differences: `diffebitda` $= 0.116$, `diffequity` $= 0.085$, `diffbcosts` $= 0.091$).
- **Direct Link to Firm Failure (Table 5 Probit):** By April 2014, **17.2%** of sampled firms (`failure` mean $= 0.172$) had ceased operations due to financial distress. Stepwise probit models (controlling for firm age, education, and sector) show that overconfidence in **EBITDA** (`diffebitda`: $\beta = 2.530, SE = 1.383, p < 0.10$) and **owners' equity** (`diffequity`: $\beta = 3.866, SE = 1.511, p < 0.05$) significantly predict firm failure, while older firm age (`firmage`: $\beta = -0.036\text{ to }-0.037, p < 0.01$) and higher education (`highedu`: $\beta = -0.411\text{ to }-0.418, p < 0.10$) reduce failure risk.
- **Mitigating Role of Formal Systems & Education (Table 4 OLS):** Using an integrated accounting or budgetary control system (`sys`, present in only 49 of 203 firms / 24.1%) strongly reduces forecast error across all three indicators: EBITDA ($\beta = -0.045, p < 0.01$), equity ($\beta = -0.028, p < 0.05$), and borrowing costs ($\beta = -0.042, p < 0.01$). Having a university/graduate degree (`highedu`, 30.0% of sample) likewise reduces overconfidence across EBITDA ($\beta = -0.041, p < 0.01$), equity ($\beta = -0.026, p < 0.05$), and borrowing costs ($\beta = -0.032, p < 0.01$).
- **Gender, Age & Solo-Founder Effects:** Female entrepreneurs (30.5% of sample) display significantly lower forecast overconfidence across all three metrics ($\beta = -0.032$ to $-0.035, p < 0.01$). Continuous entrepreneur age (`agedm`, mean 45.2) has no effect, though entrepreneurs under 35 (`young`) overestimate equity more ($\beta = 0.026\text{ to }0.030, p < 0.10 / < 0.05$). Sole-founder firms (`entralone`, 50.2%) show higher borrowing-cost forecast error ($\beta = 0.025, p < 0.05$), though this attenuates when founder tenure is controlled (fn. 3), and multi-shareholder teams do not eliminate EBITDA or equity overconfidence.

## Mechanisms Relevant to Deaf-Toned Privileged Founders
- **How privilege or psychology distorts reality:**
  - *Heuristic budgeting without governance:* When founders bypass formal accounting and budgetary control systems (75.9% of sample), subjective heuristics replace structured variance analysis—and even founder *teams* fail to debias EBITDA and equity budgets when they share the same optimistic mental schema.
  - *Experience without structured feedback fails to teach:* Firm age and tenure do not reduce forecast overconfidence; longevity alone does not cure hubris if entrepreneurs selectively ignore budget-to-actual gaps.
- **What feedback signals get ignored:**
  - *Chronic budget-to-actual variances:* Entrepreneurs systematically underestimate borrowing costs (overdraft/debt renegotiation shocks) and overestimate operating cash flow (`EBITDA`) and net worth (`equity`), eroding capital buffers until insolvency (`failure`).
  - *External accountant advice without internal discipline:* Even when all 203 firms used external chartered accountants for compliance, external reporting did not prevent forecast bias unless the firm actively operated an internal budgetary control system (`sys`).
- **Boundary conditions / moderators:**
  - *Formal budgetary control systems (`sys`):* Most powerful institutional check on heuristic forecast distortion.
  - *Educational attainment (`highedu`):* Correlates positively with adopting budgetary systems ($r = .16, p < .05$) and reduces heuristic reliance.
  - *Sample scope:* Excludes firms younger than 2 years (where "liability of adolescence" and acute startup hubris may be even more severe) and focuses on Piedmont, Italy post-2008.

## Notable Quotes & Evidence
> "...approximately 85% of entrepreneurs sampled provided financial estimates that were better than those actually attained. Hubris is therefore embedded in the overwhelming majority of the sample population. More so, it is embedded in entrepreneurial firms that are more than two years old and, on average, have been in business for sixteen years; this suggests that such attitudes hold over time." (p. 33)

> "It is possible to decrease entrepreneurial overconfidence by increasing the levels of educational attainment achieved by entrepreneurs and through the use of accounting or budgetary control systems. ... education helps to raise entrepreneurial awareness of the limitations of heuristics and encourages the effective utilisation of accounting or budgetary control systems curbing the natural hubris of the entrepreneur." (pp. 31, 33)

## Cross-Links
- Provides firm-level balance-sheet evidence for the financial optimism documented at the individual level in [[Lit - Dawson et al. 2014 - Entrepreneurship Cause and Consequence of Financial Optimism]].
- Connects to [[Hub - Too Ambitious Founders]] (overambitious resource commitments and insolvency risk) and [[Hub - Knowing the Person]] (education and governance checks).
