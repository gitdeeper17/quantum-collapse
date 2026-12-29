<div align="center">

# quantum-collapse

### When does symmetry breaking collapse a quantum walk to classical?

*A standalone numerical audit of symmetry-breaking effects in discrete-time quantum walks, with frozen protocols, hash-verified artifacts and two-part (Part A / Part B) verdict classification.*

[![Version](https://img.shields.io/badge/Version-v0.7.0-brightgreen)](CHANGELOG.md)
[![Status](https://img.shields.io/badge/Status-Phase%201%20%2B%20Phase%202%20%2B%20Phase%203%20closed-brightgreen)](PROJECT.md)
[![Paper](https://img.shields.io/badge/paper-33%20pages%20%C2%B7%2016%20figures%20%C2%B7%2025%20refs-red)](paper/QuantumCollapse_Paper.pdf)
[![Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.25736294-brightgreen)](https://doi.org/10.5281/zenodo.25736294)
[![Figshare DOI](https://img.shields.io/badge/Figshare-10.6084%2Fm9.figshare.35509600-blue)](https://doi.org/10.6084/m9.figshare.35509600)
[![AsPredicted](https://img.shields.io/badge/AsPredicted-334398-blueviolet)](https://aspredicted.org/hh8zm9.pdf)
[![OSF](https://img.shields.io/badge/OSF-10.17605%2FOSF.IO%2FVG2XD-teal)](https://doi.org/10.17605/OSF.IO/VG2XD)
[![License: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![License: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--8903--0029-a6ce39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-8903-0029)
[![Figures](https://img.shields.io/badge/figures-16-blue)](#figures)
[![Acceptance tests](https://img.shields.io/badge/tests-5%20suites-brightgreen)](#acceptance-tests)
[![PDF](https://img.shields.io/badge/paper-33%20pages-red)](paper/QuantumCollapse_Paper.pdf)
[![PyPI version](https://img.shields.io/pypi/v/quantum-collapse?color=blue&logo=pypi&logoColor=white)](https://pypi.org/project/quantum-collapse/)
[![PyPI downloads](https://img.shields.io/pypi/dm/quantum-collapse?color=blue&logo=pypi&logoColor=white)](https://pypi.org/project/quantum-collapse/)
[![PyPI Python versions](https://img.shields.io/pypi/pyversions/quantum-collapse?color=blue&logo=python&logoColor=white)](https://pypi.org/project/quantum-collapse/)
[![Website](https://img.shields.io/badge/website-gitdeeper17.github.io%2Fquantum--collapse-blue?logo=githubpages&logoColor=white)](https://gitdeeper17.github.io/quantum-collapse/)
[![Website backup](https://img.shields.io/badge/website-quantum--collapse.netlify.app-teal?logo=netlify&logoColor=white)](https://quantum-collapse.netlify.app/)

</div>

---

> [!IMPORTANT]
> **Status (v0.7.0): Phase 1, Phase 2, Phase 3 and Phase 5 are closed; Phase 4 (paper) is complete.**
>
> - **Phase 1** (baseline): three tests, probability conservation (T0), classical walk (T1) and Hadamard walk (T2). All pass. `α_H = 1.0144`.
> - **Phase 2** (symmetry breaking): three block protocols (`U_H4`, `U_pal`, `U_nonpal`) on 25 blocks. All three are classified QUANTUM: `α_H4 = 1.0144`, `α_pal = 0.9527`, `α_nonpal = 1.0069`. Reordering alone does **not** collapse the walk.
> - **Phase 3** (dephasing): Monte Carlo phase flips at rate `γ` per block, `N = 200` trajectories, 3 seeds, `γ ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.5}`. `U_pal` reaches CLASSICAL at `γ = 0.3` (`α = 0.5126 ± 0.0061`); `U_H4` and `U_nonpal` remain TRANSITIONAL.
> - **Phase 4** (paper): [`paper/QuantumCollapse_Paper.pdf`](paper/QuantumCollapse_Paper.pdf), 33 pages, 16 figures, 25 references.
> - **Phase 5** (density matrix + per-step dephasing): independent phase; Test A 15/15 PASS; Test B order not stable. See [records/phase5_results.md](records/phase5_results.md).
>
> **Scientific result of Phase 2: strong negative.** Reordering alone (palindromic to non-palindromic) does not collapse the walk. All three protocols stay QUANTUM.
>
> **Scientific result of Phase 3: positive for `U_pal`.** Dephasing makes `U_pal` the most fragile protocol; it reaches CLASSICAL at `γ = 0.3`.
>
> **What does not exist yet:** a theoretical explanation of the differential fragility; any result beyond the frozen protocol; any claim about the Dirac-walk theorem of the primary reference (motivation only).
>
> **Scope:** the Phase 1 conclusions apply to the baseline tests. The Phase 2 conclusions apply to the three block protocols at `γ = 0`. The Phase 3 conclusions apply to the `γ` sweep under the frozen protocol. None of them generalises beyond its stated scope. See the paper, Section 9 ("Non-Claims, Limitations and Open Questions").

## Contents

- [Overview](#overview)
- [Central question](#central-question)
- [Version history](#version-history)
- [Phase 1: Baseline](#phase-1-baseline)
- [Phase 2: Symmetry breaking](#phase-2-symmetry-breaking)
- [Phase 3: Dephasing](#phase-3-dephasing)
- [Phase 5: Density Matrix + Per-Step Dephasing](#phase-5-density-matrix)
- [Derived analyses and consistency checks](#derived-analyses-and-consistency-checks)
- [Evidentiary discipline](#evidentiary-discipline)
- [Scope](#scope)
- [What is measured vs. what is claimed](#what-is-measured-vs-what-is-claimed)
- [Key findings](#key-findings)
- [Results](#results)
- [Figures](#figures)
- [Acceptance tests](#acceptance-tests)
- [Gates](#gates)
- [Artifacts](#artifacts)
- [Methodological choices](#methodological-choices)
- [Open questions](#open-questions)
- [Manuscript](#manuscript)
- [Installation and reproduction](#installation-and-reproduction)
- [Repository structure](#repository-structure)
- [Repositories](#repositories)
- [What this project does not claim](#what-this-project-does-not-claim)
- [Limitations](#limitations)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

---

## Overview

**quantum-collapse** tests whether **breaking the palindromic ordering of a four-step block, or adding controlled dephasing, moves the position spread `σ(t) ∼ t^α` of a 1D discrete-time quantum walk from the ballistic regime (`α ≈ 1`) to the classical one (`α ≈ 0.5`)**, under explicitly frozen protocols and pre-specified classification thresholds. The repository contains three closed phases and one completed paper:

| Phase | Focus |
|---|---|
| **Phase 1** | Baseline tests (T0, T1, T2) |
| **Phase 2** | Symmetry breaking: three four-step block protocols |
| **Phase 3** | Dephasing: `γ` sweep with Monte Carlo phase flips |
| **Phase 4** | Paper: [`paper/QuantumCollapse_Paper.pdf`](paper/QuantumCollapse_Paper.pdf) |

Phase 2 combines three components:

- **L1:** exact reference for T1 and T2 (binomial distribution for T1, Hadamard walk for T2).
- **T3:** frozen block protocol `U_H4` / `U_pal` / `U_nonpal` with a linear-probe exponent `α`.
- **`derive_verdict`:** the final classification from `α` against the frozen thresholds.

It answers one precise question:

> In a one-dimensional discrete-time quantum walk, does breaking the palindromic ordering of a four-step block cause the walk to collapse from ballistic (`α ≈ 1`) to classical (`α ≈ 0.5`) propagation?

The framework separates three verdict classes:

- **QUANTUM:** `α ∈ [0.95, 1.05]`.
- **TRANSITIONAL:** `α ∈ (0.55, 0.95)`.
- **CLASSICAL:** `α ∈ [0.45, 0.55]`.

It uses a **two-part verdict** (Part A: no dephasing; Part B: with dephasing), applied to **three block protocols** (`U_H4`, `U_pal`, `U_nonpal`) and **six values of `γ`**. A frozen protocol and an acceptance-test suite pin the walk's behavior.

## Central question

> In a one-dimensional discrete-time quantum walk, does breaking the palindromic ordering of a four-step block cause the walk to collapse from ballistic (`α ≈ 1`) to classical (`α ≈ 0.5`) propagation?

**Core contribution:** *a bounded internal-extrapolation framework for symmetry-breaking effects in discrete-time quantum walks, with frozen protocols, hash-verified artifacts and two-part verdict classification (Part A + Part B).*

- A naive check asks: *does `U_pal` behave like `U_H4`?*
- **quantum-collapse** asks: *does the exponent `α` change classification under reordering, or under dephasing, with pre-registered thresholds?*

## Version history

| Version | Adds | Status | DOI |
|---|---|---|---|
| **v0.1** | Initial protocol and frozen thresholds | Previous | n/a |
| **v0.2** | Phase 1 baseline (T0, T1, T2) | Previous | n/a |
| **v0.3** | Phase 2 symmetry breaking | Previous | n/a |
| **v0.4** | Phase 3 dephasing and sensitivity (`N ∈ {200, 500, 1000}`) | Previous | n/a |
| **v0.5** | Derived analyses and appendices (`paper/md/s7.md`, `paper/md/appendix_a.md`) | Previous | n/a |
| **v0.6.1** | **Final paper PDF** (v0.6) — external author image, PyPI citation, OSF link | **Previous** | [10.5281/zenodo.25736294](https://doi.org/10.5281/zenodo.25736294) |
| **v0.7.0** | **Phase 5**: density matrix + per-step dephasing (Test A 15/15 PASS, Test B order not stable) | **Current** | **TBD (new DOI)** |

---

## Phase 1: Baseline

**Status:** closed. Three tests, all pass.

**Design:** three baseline checks before any symmetry-breaking experiment. If any fails, Phase 2 does not begin.

**Tests**

| Test | Unit | Expected | Result | Status |
|---|---|---|---|---|
| T0 | Probability conservation | `∑ p = 1.000000` | `∑ p = 1.000000` | ✅ PASS |
| T1 | Classical walk | `α ≈ 0.5` | `α ≈ 0.5` | ✅ PASS |
| T2 | Hadamard walk | `α ≈ 1.0` | `α = 1.0144` | ✅ PASS |

**Key findings (Phase 1)**

| # | Observation | Evidence |
|:-:|---|---|
| O1 | Probability conservation is exact to machine precision | T0 |
| O2 | The classical walk gives `α ≈ 0.5` | T1 |
| O3 | The Hadamard walk gives `α = 1.0144` | T2 |
| O4 | All three gates pass; Phase 2 begins | `records/phase1_results.md` |

---

## Phase 2: Symmetry breaking

**Status:** closed. Three block protocols, all classified QUANTUM.

**Design:** three four-step block protocols built from two elementary steps, `U_1 = S · H` and `U_2 = S · (H · Z)`. Total `T = 100` elementary steps = 25 blocks. Fit window: `t = 10, 20, ..., 100`.

**Protocols**

| Protocol | Block | Role | `α` | Classification |
|---|---|---|---|---|
| `U_H4` | `U_1^4` | Safety check (must give `α ≈ 1.0`) | `1.0144` | QUANTUM |
| `U_pal` | `U_1 U_2 U_2 U_1` | Palindromic | `0.9527` | QUANTUM |
| `U_nonpal` | `U_1 U_2 U_1 U_2` | Non-palindromic reordering | `1.0069` | QUANTUM |

**Frozen classification thresholds**

| `α` range | Classification |
|---|---|
| `[0.95, 1.05]` | QUANTUM |
| `(0.55, 0.95)` | TRANSITIONAL |
| `[0.45, 0.55]` | CLASSICAL |

**Key findings (Phase 2)**

| # | Observation | Evidence |
|:-:|---|---|
| O1 | `U_H4` gives `α = 1.0144` (safety check passes) | `records/phase2_results.md` |
| O2 | `U_pal` gives `α = 0.9527` (0.0027 above the lower bound) | `records/phase2_results.md` |
| O3 | `U_nonpal` gives `α = 1.0069` | `records/phase2_results.md` |
| O4 | All three protocols are classified QUANTUM | All three |
| O5 | Reordering alone does **not** collapse the walk | Strong negative |

**Result:** reordering alone does **not** collapse the walk. All three protocols stay QUANTUM.

---

## Phase 3: Dephasing

**Status:** closed. `U_pal` reaches CLASSICAL at `γ = 0.3`.

**Design:** Monte Carlo trajectories with random phase flips. After each block, with probability `γ`, the operator `Z` is applied to the coin. `N = 200` trajectories, seeds `{12345, 54321, 99999}`, `γ ∈ {0, 0.05, 0.1, 0.2, 0.3, 0.5}`.

**Pipeline**

| Step | Unit | Output | Status |
|---|---|---|---|
| P3-1 | `sim.py` | Deterministic walk | ✅ Done |
| P3-2 | `mc.py` | Monte Carlo trajectories | ✅ Done |
| P3-3 | `extra.py` | Derived analyses | ✅ Done |
| P3-4 | `cites.py` | Bibliography | ✅ Done |
| P3-5 | `figs.py` | 16 figures | ✅ Done |
| P3-6 | `build.sh` | PDF build | ✅ Done |

**Key findings (Phase 3)**

| # | Observation | Evidence |
|:-:|---|---|
| O1 | `U_pal` reaches CLASSICAL at `γ = 0.3` | `α = 0.5126 ± 0.0061` |
| O2 | `U_H4` and `U_nonpal` remain TRANSITIONAL | `α > 0.55` |
| O3 | The collapse is gradual, not a sharp threshold | `α(γ)` curve |
| O4 | The amplitude `v = σ(100)/100` separates the protocols | Figure 09 |
| O5 | An independent re-implementation reproduces the Phase 1 and Phase 2 scalars exactly | `paper/md/s7.md` |

**Mandatory check:** `γ = 0` restores the Phase 2 numbers exactly (`α_H4 = 1.0144`, `α_pal = 0.9527`, `α_nonpal = 1.0069`).

---

---

<a id="phase-5-density-matrix"></a>

## Phase 5: Density Matrix + Per-Step Dephasing

**Status:** closed (Test A PASS; Test B — order not stable). **Frozen:** 2026-12-29. **Protocol:** [`phase5/Phase5_preregistration.md`](phase5/Phase5_preregistration.md). **Runner:** `python3 phase5/test_phase5.py` (not pytest; the script prints PASS/FAIL and exits 1 if any check fails). **Results:** [`records/phase5_results.md`](records/phase5_results.md).

**Design:** an independent Phase 5 with its own frozen protocol. Phases 1–3 remain frozen; no modification to their results, files, or conclusions.

**Test A — Density Matrix vs Monte Carlo (per block):** 15 / 15 PASS. `|alpha_DM - alpha_MC| <= 0.0116` in every cell (threshold `0.02`); same classification in every cell. **Conclusion:** Monte Carlo (Phase 3) is confirmed accurate.

**Test B — Per-step dephasing:** the three-way order `U_pal < U_H4 < U_nonpal` is **not** stable.

- `U_pal` remains the lowest at every gamma in `[0.05, 0.5]`, in both per-block and per-step variants.
- `U_H4` > `U_nonpal` at gamma = 0.05, 0.1, 0.2, 0.3 (opposite to the claimed order).
- At gamma = 0.5, all three protocols collapse to `0.5167` (analytic check: `p_step = 0.5` kills coherence).

**Correction to Phase 3:** `U_nonpal` resistance was specific to the per-block variant, not a protocol property. The v0.6 paper is not modified; Phase 5 has its own record.

**Frozen gamma definition:** `p_step = (1 - (1 - 2*gamma_block)^(1/4)) / 2`. Using `p_step = gamma_block` directly is forbidden.

---

## Derived analyses and consistency checks

**Status:** not part of the frozen protocol. Labelled *derived* throughout. None changes a frozen classification, a threshold or a reported number.

**Derived checks (Section 7 of the paper)**

| ID | Description | Effect |
|---|---|---|
| D1 | Independent re-implementation | Reproduces Phase 1 and Phase 2 scalars exactly; Phase 3 within 0.02 |
| D2 | The stated ordering `U_pal < U_H4 < U_nonpal` | Fails at `γ = 0.05` |
| D3 | Confidence-interval conventions | Two conventions are mixed (`1.96` vs. `t`-distribution) |
| D4 | Spread against the classical value | Collapsed `U_pal` has a spread **below** the classical value |
| D5 | Number of flips per run | Expected `25γ`; derived probability of no flip `(1-γ)^25` |
| D6 | Growth of the spread without dephasing | `σ(t)` at `γ = 0` |
| D7 | Fit-window sensitivity | `α_pal` depends on the fit window (`0.86` to `0.997`) |
| D8 | Band structure and spread rate at `γ = 0` | Band structure of the walk |
| D9 | Averaged distributions at `γ = 0.3` | Averaged distributions |
| D10 | Summary of the derived checks | All derived checks |

## Evidentiary discipline

**Verdict classes (Phase 2 and Phase 3)**

| Class | Meaning | `α` range |
|---|---|---|
| **QUANTUM** | Ballistic regime | `[0.95, 1.05]` |
| **TRANSITIONAL** | Intermediate regime | `(0.55, 0.95)` |
| **CLASSICAL** | Diffusive regime | `[0.45, 0.55]` |

**Rules**

- A TRANSITIONAL verdict is a class of abstention, not a model error.
- Thresholds are frozen in advance. No post-hoc threshold adjustment is performed.
- The three block protocols are never re-generated under any later analysis.

## Scope

**In scope**

- Phase 1: three baseline tests (T0, T1, T2).
- Phase 2: three block protocols (`U_H4`, `U_pal`, `U_nonpal`).
- Phase 3: six values of `γ`, `N = 200` trajectories, 3 seeds.
- Frozen protocols, hash-verified artifacts and an acceptance-test suite (5 suites).
- Data figures and a final PDF manuscript (Phase 4).
- A reproducible pipeline (`python3 main.py`).

**Out of scope**

- Any claim about representation-learning quality in general.
- Generalisation beyond the datasets of each phase.
- Any claim about the Dirac-walk theorem of the primary reference (motivation only).

**Deferred to future work**

- `N = 16` and `N = 20` (higher-dimensional walks).
- Multi-architecture comparison.
- Other coins, other block structures, continuous-time walks.
- A theoretical explanation of the differential fragility.

## What is measured vs. what is claimed

**Documented**

- Phase 1: three tests (T0, T1, T2), all pass.
- Phase 2: three block protocols (`U_H4`, `U_pal`, `U_nonpal`), all classified QUANTUM.
- Phase 3: six values of `γ`, `N = 200` trajectories, 3 seeds.
- Phase 1 result: `α_H = 1.0144`.
- Phase 2 result: `α_H4 = 1.0144`, `α_pal = 0.9527`, `α_nonpal = 1.0069`.
- Phase 3 result: `U_pal` reaches CLASSICAL at `γ = 0.3` (`α = 0.5126 ± 0.0061`).

**Analytical (computed, not measured)**

- Phase 2: `α` per protocol, per block, per arm.
- Phase 3: `α(γ)` curve, amplitude `v`, confidence intervals.
- Derived checks: independent re-implementation, fit-window sensitivity, band structure.

**Not claimed**

- A theoretical explanation of why `U_pal` is the most fragile.
- Equivalence of all three protocols at every `γ`.
- Long-run stability beyond the tested window.
- Any result beyond the frozen protocol.
- Any claim about the Dirac-walk theorem of the primary reference.

## Key findings

| # | Observation | Evidence |
|:-:|---|---|
| O1 | Phase 1: T0, T1 and T2 all pass | `records/phase1_results.md` |
| O2 | Phase 2: `α_H4 = 1.0144`, `α_pal = 0.9527`, `α_nonpal = 1.0069` | `records/phase2_results.md` |
| O3 | Phase 2: all three protocols are QUANTUM | Strong negative |
| O4 | Phase 3: `U_pal` reaches CLASSICAL at `γ = 0.3` | `α = 0.5126 ± 0.0061` |
| O5 | Phase 3: `U_H4` and `U_nonpal` remain TRANSITIONAL | `α > 0.55` |
| O6 | The collapse is gradual, not a sharp threshold | `α(γ)` curve |
| O7 | An independent re-implementation reproduces the Phase 1 and Phase 2 scalars exactly | `paper/md/s7.md` |

## Results

| Phase | Protocols | Verdict |
|---|---|---|
| **Phase 1** | 3 tests | ✅ **PASS** |
| **Phase 2** | 3 block protocols | ✅ **QUANTUM** (all three) |
| **Phase 3** | 3 block protocols × 6 `γ` | ✅ **CLASSICAL** for `U_pal` at `γ = 0.3` |
| **Phase 4** | Paper | ✅ **COMPLETE** |
| **Phase 5** | Density Matrix + per-step dephasing | ✅ **CLOSED** (Test A PASS; Test B order not stable) |

**Phase 2 collapse rate: 0 / 3 (0%).** Reordering alone does **not** collapse the walk. This is a scientific verdict, not a software defect.

**Phase 3 collapse rate: 1 / 3 (33%).** `U_pal` reaches CLASSICAL at `γ = 0.3`. `U_H4` and `U_nonpal` remain TRANSITIONAL.

---

## Figures

The manuscript contains **16 figures**, stored in `docs/figures/`.

### Figure 01: Protocols

<p align="center">
  <img src="docs/figures/F01_Protocols.png" alt="Figure 01: Protocols" width="900">
</p>

> **Figure 01.** The three four-step block protocols (`U_H4`, `U_pal`, `U_nonpal`). Dephasing acts between blocks.

### Figure 02: Study design

<p align="center">
  <img src="docs/figures/F02_Design.png" alt="Figure 02: Study design" width="900">
</p>

> **Figure 02.** Study design: three phases separated by two gates, followed by two sensitivity checks.

### Figure 03: Dephasing events

<p align="center">
  <img src="docs/figures/F03_DephasingEvents.png" alt="Figure 03: Dephasing events" width="900">
</p>

> **Figure 03.** Dephasing events: illustrative draw of `Z` insertions, derived expected flips `25γ`, and derived probability `(1-γ)^25` of no flip.

### Figure 04: Thresholds

<p align="center">
  <img src="docs/figures/F04_Thresholds.png" alt="Figure 04: Thresholds" width="900">
</p>

> **Figure 04.** Frozen classification thresholds and the three Phase 2 exponents.

### Figure 05: Phase 1

<p align="center">
  <img src="docs/figures/F05_Phase1.png" alt="Figure 05: Phase 1" width="900">
</p>

> **Figure 05.** Phase 1 baseline: probability conservation (T0), classical walk (T1), Hadamard walk (T2).

### Figure 06: Phase 2 distributions

<p align="center">
  <img src="docs/figures/F06_Phase2Distributions.png" alt="Figure 06: Phase 2 distributions" width="900">
</p>

> **Figure 06.** Phase 2: position distributions for the three protocols at `γ = 0`.

### Figure 07: Phase 2 alpha

<p align="center">
  <img src="docs/figures/F07_Phase2Alpha.png" alt="Figure 07: Phase 2 alpha" width="900">
</p>

> **Figure 07.** Phase 2: exponent `α` for the three protocols against the frozen thresholds.

### Figure 08: Alpha vs. gamma

<p align="center">
  <img src="docs/figures/F08_AlphaVsGamma.png" alt="Figure 08: Alpha vs. gamma" width="900">
</p>

> **Figure 08.** Phase 3: exponent `α` vs. dephasing rate `γ` for the three protocols.

### Figure 09: Amplitude vs. gamma

<p align="center">
  <img src="docs/figures/F09_AmplitudeVsGamma.png" alt="Figure 09: Amplitude vs. gamma" width="900">
</p>

> **Figure 09.** Phase 3: amplitude `v = σ(100)/100` vs. `γ`.

### Figure 10: Sigma vs. classical

<p align="center">
  <img src="docs/figures/F10_SigmaVsClassical.png" alt="Figure 10: Sigma vs. classical" width="900">
</p>

> **Figure 10.** Phase 3: spread `σ(100)` vs. the classical value.

### Figure 11: N sweep

<p align="center">
  <img src="docs/figures/F11_NSweep.png" alt="Figure 11: N sweep" width="900">
</p>

> **Figure 11.** Sensitivity 1: `N ∈ {200, 500, 1000}` for `U_pal` at `γ = 0.3`.

### Figure 12: Reproduction

<p align="center">
  <img src="docs/figures/F12_Reproduction.png" alt="Figure 12: Reproduction" width="900">
</p>

> **Figure 12.** Independent re-implementation: reproduction of the Phase 1 and Phase 2 scalars, and of the Phase 3 cells.

### Figure 13: Sigma of t

<p align="center">
  <img src="docs/figures/F13_SigmaOfT.png" alt="Figure 13: Sigma of t" width="900">
</p>

> **Figure 13.** Growth of the spread `σ(t)` without dephasing (`γ = 0`).

### Figure 14: Window sensitivity

<p align="center">
  <img src="docs/figures/F14_WindowSensitivity.png" alt="Figure 14: Window sensitivity" width="900">
</p>

> **Figure 14.** Fit-window sensitivity of `α_pal` (`0.86` to `0.997`).

### Figure 15: Bands

<p align="center">
  <img src="docs/figures/F15_Bands.png" alt="Figure 15: Bands" width="900">
</p>

> **Figure 15.** Band structure and spread rate at `γ = 0`.

### Figure 16: Phase 3 distributions

<p align="center">
  <img src="docs/figures/F16_Phase3Distributions.png" alt="Figure 16: Phase 3 distributions" width="900">
</p>

> **Figure 16.** Phase 3: averaged distributions at `γ = 0.3`.

---

## Acceptance tests

The walk's behavior is pinned by pytest suites in `tests/`.

| Suite | Test files | Status |
|---|---|---|
| Baseline, swap, dephase and sensitivity | 5 | ✅ PASS |
| **Total** | **5** | ✅ **PASS** |

## Gates

**Phase 1 gates**

| Gate | Items | Status |
|---|---|---|
| T0: probability conservation | 1 / 1 | ✅ PASS |
| T1: classical walk | 1 / 1 | ✅ PASS |
| T2: Hadamard walk | 1 / 1 | ✅ PASS |
| **Total** | **3 / 3** | ✅ **PASS** |

**Phase 2 gates**

| Gate | Items | Status |
|---|---|---|
| `U_H4` safety check | 1 / 1 | ✅ PASS |
| `U_pal` classification | 1 / 1 | ✅ PASS |
| `U_nonpal` classification | 1 / 1 | ✅ PASS |
| **Total** | **3 / 3** | ✅ **PASS** |

**Phase 3 gates**

| Gate | Items | Status |
|---|---|---|
| `γ = 0` mandatory check | 1 / 1 | ✅ PASS |
| `U_pal` at `γ = 0.3` | 1 / 1 | ✅ PASS |
| Sensitivity 1 (`N`) | 1 / 1 | ✅ PASS |
| Sensitivity 2 (`γ`) | 1 / 1 | ✅ PASS |
| **Total** | **4 / 4** | ✅ **PASS** |

## Artifacts

**Paper.** The 33-page PDF at [`paper/QuantumCollapse_Paper.pdf`](paper/QuantumCollapse_Paper.pdf) is the authoritative document. It contains:

- Abstract, contents, 11 sections and 25 references.
- 16 figures (`docs/figures/F01` to `F16`).
- 9 appendices (`appendix_a` to `appendix_i`).

**Paper source.** Under `paper/md/`:

- `s1.md` to `s11.md`: sections 1 to 11.
- `appendix_a.md`: symbols.
- `refs.md`: bibliography.

**Records.** Under `records/`:

- `phase1_results.md`: Phase 1 results.
- `phase2_protocol.md`: Phase 2 protocol.
- `phase2_results.md`: Phase 2 results.
- `phase3_gamma_sweep.md`: Phase 3 `γ` sweep.
- `phase3_results.md`: Phase 3 results.
- `seed_log.csv`: seed log.

**Docs.** Under `docs/`:

- `index.html`, `dashboard.html`, `documentation.html`, `reports.html`: project website.
- `project.json`, `robots.txt`, `sitemap.xml`: site metadata.
- `figures/`: 16 PNG files and `author.png`.

## Methodological choices

**Model**

| Parameter | Value |
|---|---|
| Lattice | 1D, open (dict-based state, no boundaries) |
| Coin | 2D Hadamard (`H`) or `H·Z` |
| Step | `U = S · C` (shift after coin) |
| Initial state | `\|x=0⟩ ⊗ (\|0⟩ + \|1⟩)/√2` |
| Observable | `σ(t)`, the standard deviation of position |
| Exponent | `α = d log σ / d log t` |
| Fit window | `t = 10, 20, ..., 100` |
| Dephasing | `Z` on the coin with probability `γ` per block |
| Trajectories | `N = 200` (primary), `N ∈ {200, 500, 1000}` (sensitivity) |
| Seeds | `{12345, 54321, 99999}` |
| Dependencies | Python standard library only |

**Evaluation protocol**

| Step | Method |
|---|---|
| Phases | Phase 1, Phase 2, Phase 3 |
| Frozen methodology | `paper/md/` and `records/` |
| Acceptance tests | pytest suite (5 suites) |
| Comparative synthesis | `α` per protocol and per `γ` |
| Hypotheses | Part A and Part B are stated; descriptive only |
| Reproducibility | `main.py`, 5 test suites, 16 figures, 33-page PDF |

## Open questions

The following are **independent research opportunities**, not commitments.

| ID | Question | Status |
|---|---|---|
| **OQ-01** | Higher-dimensional walks (`N = 16`, `N = 20`) | Open (future) |
| **OQ-02** | Other coins | Open (future) |
| **OQ-03** | Other block structures | Open (future) |
| **OQ-04** | Continuous-time walks | Open (future) |
| **OQ-05** | Multi-architecture comparison | Open (future) |
| **OQ-06** | Theoretical explanation of the differential fragility | Open (future) |
| **OQ-07** | Generalisation beyond 1D and a 2-state coin | Open (future) |
| **OQ-08** | Relation to the Dirac-walk theorem | Motivation only |

## Manuscript

A manuscript is included in `paper/`:

| File | Description |
|---|---|
| [`paper/QuantumCollapse_Paper.pdf`](paper/QuantumCollapse_Paper.pdf) | Final PDF, 33 pages, 16 figures, 25 refs |
| `paper/md/` | Markdown source (`s1.md` to `s11.md`, `appendix_a.md`, `refs.md`) |
| `paper/before.tex`, `paper/header.tex` | LaTeX source |
| `paper/build.sh` | PDF build |
| `paper/figs.py`, `paper/autowidth.py`, `paper/bg.py` | Figure build helpers |
| `paper/sim.py`, `paper/mc.py`, `paper/extra.py`, `paper/cites.py` | Simulation and analysis scripts |
| `paper/extra.json`, `paper/mc_res.json` | Data artifacts |

## Installation and reproduction

```bash
pip install quantum-collapse
```

To reproduce the results from the frozen protocol:

```bash
cd quantum-collapse
python3 main.py                              # expected: 3/3 gates (Phase 1)
python3 -m tests.test_baseline               # expected: 3/3 pass
python3 -m tests.test_swap                   # expected: 3/3 pass
python3 -m tests.test_dephase                # expected: 4/4 pass
python3 -m tests.test_sensitivity            # expected: pass
python3 -m tests.test_sensitivity_gamma      # expected: pass
```

The Phase 3 pipeline units are listed in the [Phase 3](#phase-3-dephasing) section above. See `records/` for the phase results and the seed log.

---

## Repository structure

```text
quantum-collapse/
├── README.md                              # this file
├── PROJECT.md                             # full project charter
├── CHANGELOG.md                           # version history (v0.6.1 current)
├── INVENTORY.md                           # artifact inventory
├── OSF_REGISTRATION.md                    # pre-registration
├── CITATION.cff                           # CFF 1.2.0
├── AUTHORS.md                             # authors and contributors
├── LICENSE                                # MIT (code) + CC BY 4.0 (docs)
├── SECURITY.md
├── ENVIRONMENT.md
├── DEPLOY.md
├── INSTALL.md
├── requirements.txt
├── main.py                                # main pipeline
│
├── docs/                                  # public documentation (site, guides)
│   ├── index.html
│   ├── dashboard.html
│   ├── documentation.html
│   ├── reports.html
│   ├── project.json
│   ├── robots.txt
│   ├── sitemap.xml
│   └── figures/                           # F01 ... F16 (PNG) + author.png
│
├── paper/
│   ├── QuantumCollapse_Paper.pdf          # final manuscript (33 pages)
│   ├── README.md
│   ├── before.tex, header.tex             # LaTeX source
│   ├── build.sh                           # PDF build
│   ├── figs.py, autowidth.py, bg.py       # figure build
│   ├── sim.py, mc.py, extra.py, cites.py  # simulation and analysis
│   ├── extra.json, mc_res.json            # data artifacts
│   ├── refs.md                            # bibliography
│   └── md/                                # Markdown chapters
│       ├── s1.md ... s11.md
│       ├── appendix_a.md
│       └── refs.md
│
├── records/                               # phase results
│   ├── phase1_results.md
│   ├── phase2_protocol.md
│   ├── phase2_results.md
│   ├── phase3_gamma_sweep.md
│   ├── phase3_results.md
│   └── seed_log.csv
│
└── tests/                                 # pytest suites
    ├── test_baseline.py
    ├── test_swap.py
    ├── test_dephase.py
    ├── test_sensitivity.py
    └── test_sensitivity_gamma.py
```

---

## Repositories

| Platform | URL |
|---|---|
| GitHub | <https://github.com/gitdeeper17/quantum-collapse> |
| GitLab | <https://gitlab.com/gitdeeper17/quantum-collapse> |
| Gitea | <https://gitea.com/gitdeeper17/quantum-collapse> |
| Codeberg | <https://codeberg.org/gitdeeper17/quantum-collapse> |
| Bitbucket | <https://bitbucket.org/gitdeeper-17/quantum-collapse> |
| PyPI | <https://pypi.org/project/quantum-collapse/> |
| Website (primary) | <https://gitdeeper17.github.io/quantum-collapse/> |
| Website (backup) | <https://quantum-collapse.netlify.app/> |
| Zenodo (DOI) | <https://doi.org/10.5281/zenodo.25736294> |
| Figshare | <https://doi.org/10.6084/m9.figshare.35509600> |
| OSF pre-registration | <https://doi.org/10.17605/OSF.IO/VG2XD> |
| AsPredicted | <https://aspredicted.org/hh8zm9.pdf> |

---

## What this project does not claim

- ✖ A theoretical explanation of the differential fragility.
- ✖ Equivalence of all three protocols at every `γ`.
- ✖ Long-run stability beyond the tested window.
- ✖ Any result beyond the frozen protocol.
- ✖ Any claim about the Dirac-walk theorem of the primary reference (motivation only).
- ✖ That a TRANSITIONAL verdict indicates a model error.
- ✖ That the three block protocols are re-generated under any later analysis.

## Limitations

| # | Phase | Limitation | Description |
|:-:|:-:|---|---|
| L1 | Phase 2 | Scope boundary | The analysis is bounded by the three block protocols under the frozen protocol. |
| L2 | Phase 2 | Single architecture | One coin, one lattice, one block size. |
| L3 | Phase 2 | Negative result | A negative result under this protocol does not establish that no reordering collapses the walk. |
| L4 | Phase 2 | Sample size | Three block protocols: descriptive, not statistically powered. |
| L5 | Phase 3 | `γ` sweep | Six values of `γ`, three seeds, `N = 200` trajectories. |
| L6 | Phase 3 | Gradual collapse | The collapse is gradual, not a sharp threshold. |
| L7 | Phase 3 | `U_pal` most fragile | `U_pal` is the most fragile protocol. |
| L8 | Phase 4 | No theoretical explanation | There is no theoretical explanation of the differential fragility. |
| L9 | Derived | Fit-window sensitivity | `α_pal` depends on the fit window (`0.86` to `0.997`). |
| L10 | Derived | Stated ordering fails | `U_pal < U_H4 < U_nonpal` fails at `γ = 0.05`. |
| L11 | Derived | CI conventions | Two confidence-interval conventions are mixed. |
| L12 | Derived | Spread below classical | Collapsed `U_pal` has a spread below the classical value. |

> **Methodological note.** The Phase 2 value `α_pal = 0.9527` is only `0.0027` above the lower bound of the QUANTUM interval, and it is sensitive to the fit window. See Section 7 of the paper for details.

## Citation

If you use quantum-collapse in your research, please cite:

**APA (current release, v0.6.1)**

> Baladi, S. (2026). *When Does Symmetry Breaking Collapse a Quantum Walk? Palindromic Ordering, Dephasing, and the Ballistic-to-Classical Crossover in a One-Dimensional Discrete-Time Walk* [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25736294

**Alternative archive**

> Figshare: <https://doi.org/10.6084/m9.figshare.35509600>

**PyPI package**

> Baladi, S. (2026). *quantum-collapse* (Version 0.6) [Computer software]. PyPI. https://pypi.org/project/quantum-collapse/

<details>
<summary><b>BibTeX (PyPI)</b></summary>

```bibtex
@software{baladi2026quantumcollapse_pypi,
  author    = {Baladi, Samir},
  title     = {quantum-collapse},
  year      = {2026},
  version   = {0.6},
  publisher = {PyPI},
  url       = {https://pypi.org/project/quantum-collapse/}
}
```

</details>

**Zenodo record**

<https://doi.org/10.5281/zenodo.25736294>

<details>
<summary><b>BibTeX (Zenodo)</b></summary>

```bibtex
@misc{baladi2026quantumcollapse,
  author    = {Baladi, Samir},
  title     = {When Does Symmetry Breaking Collapse a Quantum Walk? Palindromic Ordering, Dephasing, and the Ballistic-to-Classical Crossover in a One-Dimensional Discrete-Time Walk},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25736294},
  url       = {https://doi.org/10.5281/zenodo.25736294}
}
```

</details>

**Pre-registration**

- AsPredicted 334398: <https://aspredicted.org/hh8zm9.pdf>
- OSF: <https://doi.org/10.17605/OSF.IO/VG2XD>

## Author

<p align="center">
  <img src="https://raw.githubusercontent.com/gitdeeper17/quantum-collapse/main/docs/figures/author.png" alt="Samir Baladi" width="480" />
</p>

## License

- **Documentation and manuscript:** CC BY 4.0 (see [LICENSE](LICENSE)).
- **Code (analysis modules, tests):** MIT.

---

<div align="center">

**quantum-collapse** · v0.6.1 · final paper PDF

© 2026 Samir Baladi · Ronin Institute / Rite of Renaissance


</div>
