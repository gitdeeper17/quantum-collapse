# Changelog — quantum-collapse

All notable changes are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning: semantic (0.x.y during draft).

---

## [0.7.0-rc1] — 2026-12-29 — Phase 5 (Density Matrix + Per-Step Dephasing)

### Added
- `phase5/Phase5_preregistration.md` — frozen protocol
- `phase5/main.py` — Density Matrix + per-step dephasing implementation (417 lines)
- `phase5/test_phase5.py` — runner (not pytest; run with `python3 phase5/test_phase5.py`)
- `phase5/__init__.py` — package marker

### Test A — Density Matrix vs Monte Carlo: **15/15 PASS**
- |alpha_DM - alpha_MC| <= 0.0116 in every cell (threshold: 0.02)
- Same classification in every cell
- **Conclusion:** Monte Carlo (Phase 3) is confirmed accurate.

### Test B — Per-step dephasing: **order NOT stable**
- `U_pal` remains the most fragile at every gamma in [0.05, 0.5] (both per-block and per-step)
- `U_H4` > `U_nonpal` at gamma = 0.05, 0.1, 0.2, 0.3 (opposite to the claimed order)
- At gamma = 0.5, all three protocols collapse to 0.5167 (analytic check: p_step = 0.5 kills coherence)
- **Conclusion:** the three-way order `U_pal < U_H4 < U_nonpal` is **not** stable.
- **Correction to Phase 3:** `U_nonpal` resistance was specific to the per-block variant, not a protocol property.

### Correction to Phase 3 (recorded in the frozen protocol)
- **Still true:** `U_pal` is the most fragile protocol under dephasing, in every variant.
- **No longer claimed:** the three-way order `U_pal < U_H4 < U_nonpal` is stable; `U_nonpal` resists dephasing.
- **Why:** both are conditional on the per-block application of dephasing.
- **Not a failure:** the frozen judgment rules treat this as information about the validity of the Phase 3 claim.

### Not changed
- Phases 1, 2, 3: fully frozen. No modification to results, files, or conclusions.
- `paper/QuantumCollapse_Paper.pdf` — not modified.
- Zenodo / Figshare / OSF / AsPredicted / PyPI — not modified.

---

## [0.6.1] — 2026-12-29 — PyPI upload

### Changed
- README.md: external author image URL (raw.githubusercontent.com)
- README.md: PyPI citation added
- README.md: OSF registration link added
- README.md: author section replaced with image only
- pyproject.toml: version bumped to 0.6.1
- CITATION.cff: version bumped to 0.6.1
- upload_quantum_collapse.py: version bumped to 0.6.1

### Published
- PyPI: https://pypi.org/project/quantum-collapse/0.6.1/
- Zenodo: https://doi.org/10.5281/zenodo.25736294
- Figshare: https://doi.org/10.6084/m9.figshare.35509600
- OSF: https://doi.org/10.17605/OSF.IO/VG2XD
- AsPredicted: https://aspredicted.org/hh8zm9.pdf (#334398)

---

## [0.6] — 2026-12-29 — Final paper PDF

### Added
- paper/QuantumCollapse_Paper.pdf — 33 pages, 16 figures, 25 references
- paper/md/ — 12 sections + appendix
- docs/figures/ — 16 figures (F01–F16) + author.png

### Published
- Zenodo: https://doi.org/10.5281/zenodo.25736294
- Figshare: https://doi.org/10.6084/m9.figshare.35509600

---

## [0.5] — 2026-12-29 — Derived analyses

### Added
- paper/md/s7.md — Derived Analyses and Consistency Checks
- paper/md/appendix_a.md — Symbols
- Derived checks: independent re-implementation, fit-window sensitivity, band structure

---

## [0.4] — 2026-12-29 — Phase 3 γ-sweep complete

### Added

- `tests/test_sensitivity_gamma.py` — γ sweep (N=200, 3 seeds, 5 γ values, 3 protocols)
- `records/phase3_gamma_sweep.md` — γ sweep results

### γ sweep results (α mean across 3 seeds)

| `γ` | `U_H4` | `U_pal` | `U_nonpal` |
|---|---|---|---|
| `0.05` | `0.9587` QUANTUM | `0.8140` TRANSITIONAL | `0.9522` QUANTUM |
| `0.1` | `0.8936` TRANSITIONAL | `0.7223` TRANSITIONAL | `0.9122` TRANSITIONAL |
| `0.2` | `0.7976` TRANSITIONAL | `0.5889` TRANSITIONAL | `0.8691` TRANSITIONAL |
| `0.3` | `0.7410` TRANSITIONAL | `0.5126` CLASSICAL | `0.8475` TRANSITIONAL |
| `0.5` | `0.7131` TRANSITIONAL | `0.4746` CLASSICAL | `0.8463` TRANSITIONAL |

**CI95:** all within `±0.005–0.020`.

### Observations

- Gradual collapse — `U_pal` starts degrading at `γ = 0.05`.
- Consistent ordering: `U_pal < U_H4 < U_nonpal` at every `γ`.
- `U_nonpal` approximately saturates at `~0.85`. `U_H4` at `~0.71` (still decreasing). `U_pal` collapses to classical at `γ = 0.3`.
- Amplitude `v = σ(100)/100` reveals differences that `α` alone hides.

### Verdict

`U_pal` collapses to classical at `γ = 0.3`. Collapse is gradual, not a sharp threshold. `U_nonpal` is the most resistant.

---

## [0.3] — 2026-12-29 — Phase 3 complete

### Added

- `tests/test_dephase.py` — Phase 3 tests (Monte Carlo dephasing)
- `tests/test_sensitivity.py` — sensitivity analysis (U_pal, γ = 0.3)
- `records/phase3_results.md` — Phase 3 results

### Phase 3 results

**Mandatory check — `γ = 0`:** exact restoration of Phase 2
- `U_H4 = 1.0144`, `U_pal = 0.9527`, `U_nonpal = 1.0069` ✅

**Initial results (`N = 200`, `seed = 12345`):**

| Protocol | `γ = 0.1` | `γ = 0.3` |
|---|---|---|
| `U_H4` | `0.8946` | `0.7341` |
| `U_pal` | `0.7194` | `0.5103` |
| `U_nonpal` | `0.9149` | `0.8486` |

**Sensitivity analysis — `U_pal`, `γ = 0.3`:**

| `N` | `mean(α)` | `std` | `CI95` |
|---|---|---|---|
| `200` | `0.5126` | `0.0054` | `±0.0133` |
| `500` | `0.5143` | `0.0064` | `±0.0159` |
| `1000` | `0.5175` | `0.0046` | `±0.0114` |

**Result:** `α` stable across `N` and `seed`. All `CI95` within classical range `[0.45, 0.55]`.

**Conclusion:** At `γ = 0.3` (dephase per block), `U_pal` collapses to classical behavior.

---

## [0.2] — 2026-12-29 — Phase 2 complete

### Added

- `tests/test_swap.py` — Phase 2 tests (U_H4, U_pal, U_nonpal)
- `records/phase2_protocol.md` — Phase 2 protocol
- `records/phase2_results.md` — Phase 2 results

### Changed

- Protocol status: ACTIVE
- `records/phase2_freeze.md` → `records/phase2_protocol.md`

### Phase 2 results

| Protocol | `α` | Classification |
|---|---|---|
| `U_H4` | `1.0144` | QUANTUM (safety) |
| `U_pal` | `0.9527` | QUANTUM (H_pal SUPPORTED) |
| `U_nonpal` | `1.0069` | QUANTUM |

**Result:** All protocols remain QUANTUM. Reordering alone does not collapse the walk.

---

## [0.1] — 2026-12-29 — Phase 1 closed

### Added

- `main.py` — core implementation
- `tests/test_baseline.py` — Phase 1 tests
- `README.md`, `PROJECT.md`, `PROTOCOL.md`, `INVENTORY.md`
- `CITATION.cff` — reserved DOI `10.5281/zenodo.25736294`

### Phase 1 results

- **T0:** norm = `1.0000000000`
- **T1:** `α_classical = 0.5000`, `σ(100) = 10.0000`
- **T2:** `α_Hadamard = 1.0144`, `σ(100) = 45.2850`

---

## [Unreleased] — Phase 4

### Planned

- Paper (to be written after Phase 3 closure)
