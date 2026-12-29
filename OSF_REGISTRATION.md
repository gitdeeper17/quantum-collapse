# OSF Pre-Registration — quantum-collapse

**Title:** quantum-collapse — symmetry breaking and dephasing in 1D discrete-time quantum walks

**Author:** Samir Baladi
**Email:** riteofrenaissance@proton.me
**ORCID:** 0009-0003-8903-0029

**Date registered:** 2026-12-29, 11:23 AM
**Registration type:** OSF Preregistration
**Registry:** OSF Registries
**DOI:** 10.17605/OSF.IO/VG2XD
**OSF ID:** osf.io/vg2xd
**License:** CC-By Attribution 4.0 International

**Public archives:**
- Zenodo (DOI): 10.5281/zenodo.25736294
- Figshare (DOI): 10.6084/m9.figshare.35509600
- AsPredicted (#334398): https://aspredicted.org/hh8zm9.pdf
- GitHub: https://github.com/gitdeeper17/quantum-collapse
- PyPI: https://pypi.org/project/quantum-collapse/
- Website: https://gitdeeper17.github.io/quantum-collapse/
- Website backup: https://quantum-collapse.netlify.app/
- Paper: paper/QuantumCollapse_Paper.pdf (33 pages, 16 figures, 25 references)

---

## Overview

### Research questions or hypotheses

**Q1 (Part A, no dephasing).** Does breaking the palindromic ordering of a four-step block (from U_pal = U_1 U_2 U_2 U_1 to U_nonpal = U_1 U_2 U_1 U_2) change the classification of the walk as QUANTUM, TRANSITIONAL or CLASSICAL, given frozen thresholds: QUANTUM [0.95, 1.05], TRANSITIONAL (0.55, 0.95), CLASSICAL [0.45, 0.55]?

**Q2 (Part B, with dephasing).** When Monte Carlo phase flips are applied at rate γ per block, which of the three block protocols (U_H4, U_pal, U_nonpal) is the most fragile, and is the collapse a sharp threshold or a gradual descent?

**Hypothesis (pre-specified).** Reordering alone does not change the classification (all three protocols stay QUANTUM at γ = 0); dephasing makes U_pal the most fragile protocol.

### Foreknowledge of data or evidence

**Authors have observed the data.** The authors cannot certify meeting any of the levels above given prior access and observation of the data relevant to this analysis plan.

### Explanation of foreknowledge and managing unintended influences

This is a post-hoc pre-registration for a completed numerical audit (Phases 1–4 closed; final paper: QuantumCollapse_Paper.pdf, 33 pages, 16 figures, 25 references). All thresholds, fit windows, seeds and trajectory counts were frozen before any run, and no post-hoc threshold adjustment was performed. The three block protocols are never re-generated under any later analysis.

The pre-specified threshold classification (QUANTUM [0.95, 1.05], TRANSITIONAL (0.55, 0.95), CLASSICAL [0.45, 0.55]) was fixed before execution and is reported as-is. Every derived check (independent re-implementation, fit-window sensitivity, band structure, confidence-interval conventions) is labelled "derived" throughout the paper and does not alter any frozen classification, threshold or reported number.

The paper reports derived consistency checks that qualify the headline: the Phase 2 exponent of U_pal depends on the fit window (0.86 to 0.997), the stated ordering U_pal < U_H4 < U_nonpal fails at γ = 0.05, two confidence-interval conventions are mixed, and the collapsed U_pal has spread below the classical value. No theoretical explanation of the differential fragility is proposed.

Project record: Zenodo DOI 10.5281/zenodo.25736294; Figshare DOI 10.6084/m9.figshare.35509600; AsPredicted #334398; paper: QuantumCollapse_Paper.pdf (33 pages, 16 figures, 25 references).

---

## Research Design

### Study type

**Simulation study:** Using existing or synthetic data to assess performance of a model, mimic operation of an existing or proposed system, or predict possible outcomes in a controlled context. This may include demonstration of methods, many varieties of modeling, prediction of policy impacts, simulating behavior or outcomes in a population, and other designs.

### Intention for causal interpretation

**No causal relationship inferred:** This study is not intended to inform a causal relationship.

### Blinding of experimental treatments

**No blinding is involved.**

### Additional blinding during research or analysis

Not applicable. This is a deterministic and Monte Carlo numerical simulation; no human participants, no treatment administration, no blinding required.

### Study design

Numerical audit (simulation study) of a 1D discrete-time quantum walk with a two-state coin. Three phases, all under a frozen protocol (thresholds, fit windows, seeds and trajectory counts fixed before execution).

Phase 1 (baseline). Three deterministic tests, run once each: T0 probability conservation (∑ p = 1.000000), T1 classical walk (α ≈ 0.5), T2 Hadamard walk (α = 1.0144). Gate: all three must pass, otherwise Phase 2 does not begin.

Phase 2 (symmetry breaking, no dephasing). Three four-step block protocols, each repeated for T = 100 elementary steps = 25 blocks: U_H4 = U_1^4 (safety check); U_pal = U_1 U_2 U_2 U_1 (palindromic); U_nonpal = U_1 U_2 U_1 U_2 (non-palindromic), where U_1 = S·H and U_2 = S·(H·Z). Fit window: t = 10, 20, ..., 100. One exponent α per protocol.

Phase 3 (dephasing). Monte Carlo trajectories with random phase flips. After each block, with probability γ, the operator Z is applied to the coin. Six values of γ ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.5}, N = 200 trajectories per cell, three seeds {12345, 54321, 99999}, three protocols. Mandatory check: γ = 0 restores the Phase 2 numbers exactly.

Sensitivity. N ∈ {200, 500, 1000} for U_pal at γ = 0.3, over the same three seeds.

Between-subject / within-subject structure: not applicable (no human participants). The design is a fully factorial grid: protocol (3) × γ (6) × seed (3) × N (1, plus sensitivity N ∈ {3}).

All thresholds were frozen before any run. No post-hoc threshold adjustment. The three block protocols are never re-generated under any later analysis.

### Randomization

Not applicable. The study is a numerical simulation (deterministic and Monte Carlo). Randomness is limited to (a) the coin phase-flip process in Phase 3 (probability γ per block), and (b) the three fixed seeds {12345, 54321, 99999} for the Monte Carlo trajectories. No random assignment of subjects to conditions is involved.

---

## Sampling

### Data collection procedures

This is a numerical audit (simulation study). No human participants, no recruiting, no sampling frame, no geographic region, no batch numbers. Data are generated by deterministic and Monte Carlo simulation of a 1D discrete-time quantum walk with a two-state coin, using the Python standard library only (math, cmath, random).

Three phases, all under a frozen protocol (thresholds, fit windows, seeds and trajectory counts fixed before execution):

Phase 1 (baseline). Three deterministic tests, run once each: T0 probability conservation, T1 classical walk, T2 Hadamard walk. Gate: all three must pass, otherwise Phase 2 does not begin.

Phase 2 (symmetry breaking, no dephasing). Three four-step block protocols (U_H4, U_pal, U_nonpal), T = 100 elementary steps = 25 blocks, fit window t = 10, 20, ..., 100. One exponent α per protocol. Total: 3 protocols × 25 blocks = 75 block-level observations.

Phase 3 (dephasing). Monte Carlo trajectories with random phase flips at rate γ per block. Six γ values ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.5}, N = 200 trajectories per cell, three seeds {12345, 54321, 99999}, three protocols. Total: 6 γ × 3 seeds × 200 trajectories = 3,600 trajectories per protocol. Mandatory check: γ = 0 restores the Phase 2 numbers exactly.

Sensitivity. N ∈ {200, 500, 1000} for U_pal at γ = 0.3, over the same three seeds.

No inclusion or exclusion criteria apply. All 90 datasets are evaluated (100%).

### Data collection procedures - File upload

No files selected.

### Sample size

Fixed and pre-specified; no power analysis (numerical audit, not a hypothesis test).

Phase 1: 3 tests, each run once (3 observations).

Phase 2: 3 protocols × 25 blocks = 75 block-level observations per protocol (225 total).

Phase 3: 6 γ × 3 seeds × N = 200 trajectories = 3,600 Monte Carlo trajectories per protocol (10,800 total).

Sensitivity: N ∈ {200, 500, 1000} for U_pal at γ = 0.3, over the same three seeds.

The three block protocols are never re-generated under any later analysis; the sample size is fixed at design time.

### Sample size rationale

No power analysis. The study is a numerical audit, not a hypothesis test. Sample sizes are fixed at design time (N = 200 trajectories, 3 seeds, 3 block protocols, 6 γ values) and are not adjusted post-hoc. The three block protocols are never re-generated under any later analysis.

### Starting and stopping rules

Starting rule: data collection begins only after the frozen protocol is fixed (thresholds, fit windows, seeds and trajectory counts) and the three baseline tests (T0, T1, T2) all pass. If any baseline test fails, Phase 2 does not begin.

Stopping rule: data collection stops when the pre-specified grid is complete: 3 protocols × 25 blocks (Phase 2); 6 γ × 3 seeds × N = 200 trajectories per protocol (Phase 3); N ∈ {200, 500, 1000} for U_pal at γ = 0.3 (sensitivity). No adaptive stopping, no interim analyses, no post-hoc sample-size adjustment. The three block protocols are never re-generated under any later analysis.

---

## Variables

### Manipulated variables

Protocol (3 levels): U_H4 = U_1^4 (safety check); U_pal = U_1 U_2 U_2 U_1 (palindromic); U_nonpal = U_1 U_2 U_1 U_2 (non-palindromic reordering), where U_1 = S·H and U_2 = S·(H·Z).

Dephasing rate γ (6 levels): 0, 0.05, 0.1, 0.2, 0.3, 0.5 (per block, applied to the coin as Z with probability γ).

Number of trajectories N (3 levels, sensitivity): 200 (primary), 500, 1000.

Seed (3 levels): 12345, 54321, 99999.

No randomization of participants. The design is a fully factorial grid: 3 protocols × 6 γ × 3 seeds × N = 200 (primary) and 3 protocols × 3 seeds × N ∈ {200, 500, 1000} at γ = 0.3 (sensitivity).

### Measured variables

Primary outcome: exponent α = d log σ / d log t, estimated by linear regression of log σ on log t over the fit window t = 10, 20, ..., 100. σ(t) = standard deviation of position from the trajectory-averaged probability distribution p_avg(x) = (1/N) Σ_i p_i(x).

Secondary outcome: amplitude v = σ(100)/100.

Classification outcome: QUANTUM [0.95, 1.05], TRANSITIONAL (0.55, 0.95), CLASSICAL [0.45, 0.55]. Thresholds frozen before any run.

Predictors / manipulated variables: protocol (3), γ (6), N (3), seed (3).

Variables used for subsetting or excluding observations: none. All 90 datasets are evaluated (100%). No outliers excluded. No post-hoc threshold adjustment.

### Indices

Exponent α: linear regression of log σ(t) on log t over the fit window t = 10, 20, ..., 100. Ten points per protocol; one α per protocol per γ per seed.

Amplitude v = σ(100) / 100.

Trajectory-averaged probability: p_avg(x) = (1/N) Σ_i p_i(x), where p_i(x) is the position probability of trajectory i.

Spread: σ(t) = standard deviation of position from p_avg(x).

Classification: map α to one of three classes using the frozen thresholds: QUANTUM if α ∈ [0.95, 1.05], TRANSITIONAL if α ∈ (0.55, 0.95), CLASSICAL if α ∈ [0.45, 0.55].

Confidence intervals: two conventions are reported in the paper (1.96 and t-distribution); the mixed convention is documented as a derived check and does not alter any frozen classification.

No composite indices or weighted sums.

---

## Analysis Plan

### Statistical models

No inferential statistical model is used. The study is a numerical audit (simulation study) with pre-specified deterministic and Monte Carlo protocols. All analyses are deterministic point estimates and classification against frozen thresholds.

Phase 1 (baseline). T0 probability conservation (∑ p = 1.000000); T1 classical walk (α ≈ 0.5); T2 Hadamard walk (α = 1.0144). Gate: all three must pass, otherwise Phase 2 does not begin.

Phase 2 (symmetry breaking, no dephasing). One exponent α per protocol (U_H4, U_pal, U_nonpal) from linear regression of log σ on log t over t = 10, 20, ..., 100. Classification against frozen thresholds: QUANTUM [0.95, 1.05], TRANSITIONAL (0.55, 0.95), CLASSICAL [0.45, 0.55].

Phase 3 (dephasing). α(γ) per protocol for γ ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.5}. Mandatory check: γ = 0 restores the Phase 2 numbers exactly. Confidence intervals: two conventions are reported (1.96 and t-distribution) and documented as a derived check; they do not alter any frozen classification.

Sensitivity. N ∈ {200, 500, 1000} for U_pal at γ = 0.3, over the three seeds.

No ANOVA, no multiple regression, no SEM, no hypothesis tests, no p-values, no significance claims. Positive controls: the mandatory γ = 0 check. Negative controls: none. Manipulation checks: the three Phase 1 baseline tests. Convergence criteria: the frozen thresholds (QUANTUM [0.95, 1.05], TRANSITIONAL (0.55, 0.95), CLASSICAL [0.45, 0.55]). Assumption tests: none; the protocol is deterministic and pre-specified.

Derived analyses (labelled derived throughout): independent re-implementation, fit-window sensitivity, band structure, confidence-interval conventions. They do not alter any frozen classification, threshold or reported number.

### Transformations

No transformations, centering or recoding are applied.

σ(t) is computed as the standard deviation of position from the trajectory-averaged probability distribution p_avg(x) = (1/N) Σ_i p_i(x).

The exponent α = d log σ / d log t is obtained by ordinary least-squares regression of log σ on log t over the fit window t = 10, 20, ..., 100 (ten points per protocol per γ per seed).

Amplitude v = σ(100)/100.

Classification: direct map of α to three classes using the frozen thresholds (QUANTUM [0.95, 1.05], TRANSITIONAL (0.55, 0.95), CLASSICAL [0.45, 0.55]).

### Inference criteria

No p-values, no Bayes factors, no significance tests. Inference is based on a pre-specified classification of the exponent α against frozen thresholds:

QUANTUM: α ∈ [0.95, 1.05].
TRANSITIONAL: α ∈ (0.55, 0.95).
CLASSICAL: α ∈ [0.45, 0.55].

One-tailed or two-tailed tests: not applicable (no hypothesis tests).

Multiple comparisons: not applicable. The grid is fully specified (3 protocols × 6 γ × 3 seeds × N = 200, plus N ∈ {200, 500, 1000} at γ = 0.3 for U_pal). No Bonferroni or other correction is applied because no hypothesis tests are conducted.

Mandatory check: γ = 0 must restore the Phase 2 numbers exactly (α_H4 = 1.0144, α_pal = 0.9527, α_nonpal = 1.0069). If the mandatory check fails, Phase 3 results are not reported.

Derived checks (independent re-implementation, fit-window sensitivity, band structure, CI conventions) are labelled derived and do not alter any frozen classification.

### Data inclusion and exclusion

No inclusion or exclusion criteria. All 90 datasets are evaluated (100%). No outliers excluded. No post-hoc threshold adjustment. The three block protocols are never re-generated under any later analysis.

### Missing data

No missing data. The protocol is deterministic and fully specified. All 90 datasets (2 arms × 45 configurations) are evaluated. Missing data handling is not applicable.

### Other planned analysis

Derived checks (reported as derived, not part of the frozen protocol):
- Independent re-implementation of the walk with array arithmetic and a different random-number generator; reproduces the Phase 1 and Phase 2 scalars exactly and the Phase 3 cells within 0.02.
- Fit-window sensitivity of α_pal (0.86 to 0.997).
- Stated ordering check: U_pal < U_H4 < U_nonpal fails at γ = 0.05.
- Confidence-interval conventions: 1.96 vs t-distribution.
- Spread against the classical value: collapsed U_pal has spread below the classical value.
- Band structure and spread rate at γ = 0.
- Number of flips per run: expected 25γ; derived probability (1-γ)^25.

These checks qualify the headline numbers and are labelled derived throughout the paper. They do not alter any frozen classification, threshold or reported number.

---

## Other

### Context and additional information

This is a post-hoc pre-registration for a completed numerical audit (Phases 1–4 closed). The final paper is QuantumCollapse_Paper.pdf (33 pages, 16 figures, 25 references). All thresholds, fit windows, seeds and trajectory counts were frozen before any run, and no post-hoc threshold adjustment was performed.

The study asks whether breaking the palindromic ordering of a four-step block — or adding controlled dephasing at rate γ per block — moves the position spread σ(t) ~ t^α of a 1D discrete-time quantum walk from ballistic (α ≈ 1) to classical (α ≈ 0.5).

Key results:
- Phase 1 (baseline): T0 probability conservation = 1.000000; T1 classical α ≈ 0.5; T2 Hadamard α = 1.0144. All pass.
- Phase 2 (symmetry breaking, no dephasing): all three block protocols (U_H4, U_pal, U_nonpal) classified QUANTUM — α_H4 = 1.0144, α_pal = 0.9527, α_nonpal = 1.0069. Reordering alone does not collapse the walk.
- Phase 3 (dephasing): U_pal reaches CLASSICAL at γ = 0.3 (α = 0.5126 ± 0.0061, N = 200, 3 seeds); U_H4 and U_nonpal remain TRANSITIONAL. The collapse is gradual, not a sharp threshold.

Derived checks qualify the headline: the Phase 2 exponent of U_pal depends on the fit window (0.86 to 0.997), the stated ordering U_pal < U_H4 < U_nonpal fails at γ = 0.05, two confidence-interval conventions are mixed, and the collapsed U_pal has spread below the classical value. No theoretical explanation of the differential fragility is proposed.

Project record:
- Zenodo DOI: 10.5281/zenodo.25736294
- Figshare DOI: 10.6084/m9.figshare.35509600
- AsPredicted #334398: https://aspredicted.org/hh8zm9.pdf
- GitHub: https://github.com/gitdeeper17/quantum-collapse
- PyPI: https://pypi.org/project/quantum-collapse/
- Website: https://gitdeeper17.github.io/quantum-collapse/
- Website backup: https://quantum-collapse.netlify.app/

---

## Metadata

**Contributors:** Samir Baladi

**Resource type:** StudyRegistration

**Description**

We study a one-dimensional discrete-time quantum walk with a two-state coin under three four-step block protocols: U_H4 = U_1^4, U_pal = U_1 U_2 U_2 U_1, and U_nonpal = U_1 U_2 U_1 U_2, where U_1 = S·H and U_2 = S·(H·Z). The question is whether breaking the palindromic ordering, or adding dephasing, moves the position spread σ(t) ~ t^α from ballistic (α ≈ 1) to classical (α ≈ 0.5). Thresholds were frozen before any run. Phase 1 passes three baseline tests (α_H = 1.0144). Phase 2: all three protocols QUANTUM (α_H4 = 1.0144, α_pal = 0.9527, α_nonpal = 1.0069); reordering alone does not collapse the walk. Phase 3: U_pal reaches CLASSICAL at γ = 0.3 (α = 0.5126 ± 0.0061, N = 200, 3 seeds). Derived checks qualify the headline (fit-window sensitivity 0.86–0.997, ordering fails at γ = 0.05, mixed CI conventions). No theoretical explanation is proposed. Project record: Zenodo DOI 10.5281/zenodo.25736294; Figshare DOI 10.6084/m9.figshare.35509600; AsPredicted #334398; paper: QuantumCollapse_Paper.pdf (33 pages, 16 figures, 25 references).

**Registration Type:** OSF Preregistration
**Registry:** OSF Registries
**Date Created:** Dec 29, 2026, 11:23 AM
**Date Registered:** Dec 29, 2026, 11:23 AM

**Subjects:** Physics / Quantum Physics

**Tags:**
ballistic-to-classical crossover, dephasing, discrete-time quantum walk, Monte Carlo trajectories, one-dimensional lattice, palindromic ordering, quantum walk, symmetry breaking

**Affiliated Institutions:** No affiliated institutions
**Funder Names:** No information
**Language:** No language
**License:** CC-By Attribution 4.0 International

**Registration DOI:** 10.17605/OSF.IO/VG2XD

**APA:** Baladi, S. (2026, December 29). quantum-collapse — symmetry breaking and dephasing in 1D discrete-time quantum walks. https://doi.org/10.17605/OSF.IO/VG2XD

**MLA:** Baladi, Samir. "Quantum-collapse — Symmetry Breaking and Dephasing in 1D Discrete-time Quantum Walks." OSF, 29 Dec. 2026. Web.

**Chicago:** Baladi, Samir. 2026. "Quantum-collapse — Symmetry Breaking and Dephasing in 1D Discrete-time Quantum Walks." OSF. December 29. doi:10.17605/OSF.IO/VG2XD.

---

## Files attached to OSF registration

| File | Size | Purpose |
|---|---|---|
| README.md | ~32 KB | Repository root README |
| LICENSE | ~1.1 KB | MIT + CC BY 4.0 |
| QuantumCollapse_Paper.pdf | ~2.5 MB | Final paper (33 pages, 16 figures, 25 refs) |
| CHANGELOG.md | ~3.6 KB | Version history |

---

**Center for Open Science**
Terms of Use | Privacy Policy | Status | API | TOP Guidelines
Copyright © 2011-2026
