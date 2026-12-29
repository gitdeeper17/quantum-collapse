# quantum-collapse — Repository Inventory

**Project:** quantum-collapse
**Version:** 0.6.1 (Phases 1–4 closed; final paper PDF; PyPI upload)
**Status:** active — paper complete
**Date:** 2026-12-29
**DOI (reserved):** [10.5281/zenodo.25736294](https://doi.org/10.5281/zenodo.25736294)

---

## Phase 5 — Density Matrix + Per-Step Dephasing

**Status:** CLOSED (Test A PASS, Test B — order not stable)
**Frozen:** 2026-12-29
**Protocol:** `phase5/Phase5_preregistration.md`
**Code:** `phase5/main.py` (417 lines) + `phase5/test_phase5.py` (108 lines)
**Runner:** `python3 phase5/test_phase5.py` (not pytest)

### Test A — Density Matrix vs Monte Carlo

**15/15 PASS.** |alpha_DM - alpha_MC| <= 0.0116 (threshold: 0.02). Same classification.
**Conclusion:** Monte Carlo (Phase 3) is confirmed accurate.

### Test B — Per-step dephasing

**Order NOT stable.** `U_pal` is the lowest at every gamma. `U_H4` > `U_nonpal` at gamma = 0.05, 0.1, 0.2, 0.3. At gamma = 0.5, all three collapse to 0.5167.

### Correction to Phase 3

- **Still true:** `U_pal` is the most fragile protocol under dephasing.
- **No longer claimed:** the three-way order `U_pal < U_H4 < U_nonpal` is stable; `U_nonpal` resists dephasing.
- **Why:** conditional on the per-block application of dephasing.

---

## Phases

| Phase | Status | Key result |
|---|---|---|
| Phase 1 — Baseline | ✅ CLOSED | `α_H = 1.0144` (T0, T1, T2 pass) |
| Phase 2 — Symmetry breaking | ✅ CLOSED | `α_H4 = 1.0144`, `α_pal = 0.9527`, `α_nonpal = 1.0069` |
| Phase 3 — Dephasing (γ sweep) | ✅ CLOSED | `U_pal` reaches CLASSICAL at `γ = 0.3` (`α = 0.5126 ± 0.0061`) |
| Phase 4 — Paper | ✅ COMPLETE | `paper/QuantumCollapse_Paper.pdf` (33 pages, 16 figures, 25 refs) |

---

## Phase 1 results (summary)

| Test | Result |
|---|---|
| T0: probability conservation | `∑ p = 1.000000` ✅ |
| T1: classical walk | `α ≈ 0.5` ✅ |
| T2: Hadamard walk | `α = 1.0144` ✅ |

---

## Phase 2 results (summary)

| Protocol | α | Classification |
|---|---|---|
| `U_H4` | `1.0144` | QUANTUM (safety) |
| `U_pal` | `0.9527` | QUANTUM (H_pal SUPPORTED, near bound) |
| `U_nonpal` | `1.0069` | QUANTUM |

**Result:** All protocols remain in the QUANTUM regime.
Reordering alone does not collapse the walk to classical.

---

## Phase 3 results (summary)

**Mandatory check — `γ = 0`:** exact restoration of Phase 2.

| `γ` | `U_H4` | `U_pal` | `U_nonpal` |
|---|---|---|---|
| `0.05` | `0.9587` QUANTUM | `0.8140` TRANSITIONAL | `0.9522` QUANTUM |
| `0.1` | `0.8936` TRANSITIONAL | `0.7223` TRANSITIONAL | `0.9122` TRANSITIONAL |
| `0.2` | `0.7976` TRANSITIONAL | `0.5889` TRANSITIONAL | `0.8691` TRANSITIONAL |
| `0.3` | `0.7410` TRANSITIONAL | `0.5126` CLASSICAL | `0.8475` TRANSITIONAL |
| `0.5` | `0.7131` TRANSITIONAL | `0.4746` CLASSICAL | `0.8463` TRANSITIONAL |

**Result:** `U_pal` collapses to CLASSICAL at `γ = 0.3`. Collapse is gradual, not a sharp threshold. `U_nonpal` is the most resistant.

**Sensitivity (`U_pal`, `γ = 0.3`):**

| `N` | `mean(α)` | `std` | `CI95` |
|---|---|---|---|
| `200` | `0.5126` | `0.0054` | `±0.0133` |
| `500` | `0.5143` | `0.0064` | `±0.0159` |
| `1000` | `0.5175` | `0.0046` | `±0.0114` |

---

## Key files

| Path | Description |
|---|---|
| `README.md` | Project overview, status, 12 links, 15 badges, 16 figures |
| `PROJECT.md` | Project description, scope, principles |
| `PROTOCOL.md` | Frozen protocol (phases 1–3) |
| `CHANGELOG.md` | Version history (0.1 → 0.6.1) |
| `LICENSE` | MIT (code) + CC BY 4.0 (docs) |
| `CITATION.cff` | Citation metadata (version 0.6.1) |
| `OSF_REGISTRATION.md` | OSF preregistration record (DOI 10.17605/OSF.IO/VG2XD) |
| `INVENTORY.md` | This file |
| `AUTHORS.md` | Authors and contributors |
| `SECURITY.md` | Security policy |
| `ENVIRONMENT.md` | Environment requirements |
| `DEPLOY.md` | Deployment guide |
| `INSTALL.md` | Installation guide |
| `requirements.txt` | Python dependencies (none) |
| `pyproject.toml` | Package metadata (version 0.6.1) |
| `main.py` | Core implementation |
| `tests/test_baseline.py` | Phase 1 tests (T0, T1, T2) |
| `tests/test_swap.py` | Phase 2 tests (U_H4, U_pal, U_nonpal) |
| `tests/test_dephase.py` | Phase 3 tests (Monte Carlo dephasing) |
| `tests/test_sensitivity.py` | Sensitivity analysis (U_pal, γ = 0.3) |
| `tests/test_sensitivity_gamma.py` | γ sweep (N=200, 3 seeds, 5 γ values, 3 protocols) |
| `records/phase1_results.md` | Phase 1 results |
| `records/phase2_protocol.md` | Phase 2 freeze record |
| `records/phase2_results.md` | Phase 2 results |
| `records/phase3_gamma_sweep.md` | Phase 3 γ sweep results |
| `records/phase3_results.md` | Phase 3 results |
| `records/seed_log.csv` | Seed log |
| `paper/QuantumCollapse_Paper.pdf` | Final paper (33 pages, 16 figures, 25 refs) |
| `paper/md/` | Markdown source (s1.md – s11.md, appendix_a.md, refs.md) |
| `paper/before.tex`, `paper/header.tex` | LaTeX source |
| `paper/build.sh` | PDF build |
| `paper/figs.py` | Figure generator |
| `paper/sim.py`, `paper/mc.py`, `paper/extra.py`, `paper/cites.py` | Simulation + analysis scripts |
| `paper/extra.json`, `paper/mc_res.json` | Data artifacts |
| `docs/index.html`, `docs/dashboard.html`, `docs/documentation.html`, `docs/reports.html` | Project website |
| `docs/figures/` | 16 figures (F01–F16) + author.png |

---

## Dependencies

Python standard library only:
- `math`
- `cmath`
- `random`

No external packages for the walk simulations. Python 3.10+ recommended.

Optional (paper build):
- `pandoc` + `xelatex` (PDF build)
- `matplotlib` + `numpy` (figures)

---

## Status summary

- **Phase 1:** CLOSED — 3/3 tests passed (T0, T1, T2)
- **Phase 2:** CLOSED — 3/3 protocols QUANTUM
- **Phase 3:** CLOSED — `U_pal` CLASSICAL at `γ = 0.3`
- **Phase 4:** COMPLETE — `paper/QuantumCollapse_Paper.pdf` (33 pages)

---

## Published records

| Platform | Identifier | Date |
|---|---|---|
| Zenodo | [10.5281/zenodo.25736294](https://doi.org/10.5281/zenodo.25736294) | 2026-12-29 |
| Figshare | [10.6084/m9.figshare.35509600](https://doi.org/10.6084/m9.figshare.35509600) | 2026-12-29 |
| AsPredicted | [#334398](https://aspredicted.org/hh8zm9.pdf) | 2026-12-29 |
| OSF | [10.17605/OSF.IO/VG2XD](https://doi.org/10.17605/OSF.IO/VG2XD) | 2026-12-29 |
| PyPI | [quantum-collapse 0.6.1](https://pypi.org/project/quantum-collapse/0.6.1/) | 2026-12-29 |

---

## Repository links

| Platform | URL |
|---|---|
| GitHub | <https://github.com/gitdeeper17/quantum-collapse> |
| GitLab | <https://gitlab.com/gitdeeper17/quantum-collapse> |
| Gitea | <https://gitea.com/gitdeeper17/quantum-collapse> |
| Codeberg | <https://codeberg.org/gitdeeper17/quantum-collapse> |
| Bitbucket | <https://bitbucket.org/gitdeeper-17/quantum-collapse> |
| Website (primary) | <https://gitdeeper17.github.io/quantum-collapse/> |
| Website (backup) | <https://quantum-collapse.netlify.app/> |
