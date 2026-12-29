# quantum-collapse — Repository Inventory

**Project:** quantum-collapse
**Version:** 0.2 (Phase 1 closed, Phase 2 complete)
**Status:** active
**Date:** 2026-12-29
**DOI (reserved):** [10.5281/zenodo.25736294](https://doi.org/10.5281/zenodo.25736294)

---

## Phases

| Phase | Status |
|---|---|
| Phase 1 — Baseline | ✅ CLOSED |
| Phase 2 — Symmetry breaking | ✅ COMPLETE |
| Phase 3 — Dephasing | ⏸️ NOT STARTED |
| Phase 4 — Paper | ⏸️ NOT STARTED |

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

## Key files

| Path | Description |
|---|---|
| `README.md` | Project overview, status, protocol summary |
| `PROJECT.md` | Project description, scope, principles |
| `PROTOCOL.md` | Frozen protocol (phases 1–2) |
| `CHANGELOG.md` | Version history |
| `LICENSE` | MIT license |
| `CITATION.cff` | Citation metadata (reserved DOI) |
| `main.py` | Core implementation |
| `tests/test_baseline.py` | Phase 1 tests (T0, T1, T2) |
| `tests/test_swap.py` | Phase 2 tests (U_H4, U_pal, U_nonpal) |
| `records/phase1_results.md` | Phase 1 results |
| `records/phase2_protocol.md` | Phase 2 freeze record |
| `records/phase2_results.md` | Phase 2 results |

---

## Dependencies

Python standard library only:
- `math`
- `cmath`

No external packages. No internet. No GPU.

---

## Status summary

- **Phase 1:** CLOSED — 8/8 tests passed
- **Phase 2:** COMPLETE — 3/3 protocols QUANTUM
- **Phase 3:** NOT STARTED — reserved
- **Phase 4:** NOT STARTED — reserved
