# Phase 5 — Results

**Status:** CLOSED (Test A PASS, Test B — order not stable)
**Frozen:** 2026-12-29
**Protocol:** [`phase5/Phase5_preregistration.md`](../phase5/Phase5_preregistration.md)
**Code:** `phase5/main.py` (417 lines), `phase5/test_phase5.py` (108 lines)
**Runner:** `python3 phase5/test_phase5.py` (not pytest; the script prints PASS/FAIL and exits 1 if any check fails)

---

## Test A — Density Matrix vs Monte Carlo (per block)

**Threshold:** `|alpha_DM - alpha_MC| <= 0.02` in every cell and same classification.

| gamma | U_H4 DM | U_H4 MC | diff | U_pal DM | U_pal MC | diff | U_nonpal DM | U_nonpal MC | diff |
|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.9643 | 0.9587 | 0.0056 | 0.8257 | 0.8140 | 0.0116 | 0.9578 | 0.9522 | 0.0056 |
| 0.1 | 0.8999 | 0.8936 | 0.0063 | 0.7260 | 0.7223 | 0.0036 | 0.9144 | 0.9122 | 0.0023 |
| 0.2 | 0.7974 | 0.7976 | 0.0002 | 0.5920 | 0.5889 | 0.0031 | 0.8671 | 0.8691 | 0.0020 |
| 0.3 | 0.7383 | 0.7410 | 0.0028 | 0.5155 | 0.5126 | 0.0029 | 0.8473 | 0.8475 | 0.0002 |
| 0.5 | 0.7118 | 0.7131 | 0.0013 | 0.4729 | 0.4746 | 0.0017 | 0.8454 | 0.8463 | 0.0009 |

**Result: 15/15 PASS.** Maximum difference `0.0116` (threshold `0.02`). Same classification in every cell.

**Conclusion:** Monte Carlo (Phase 3) is confirmed accurate. The two independent methods agree.

---

## Test B — Per-step dephasing

### Per-step alpha values

| gamma_block | U_H4 step | U_H4 block | U_pal step | U_pal block | U_nonpal step | U_nonpal block |
|---|---|---|---|---|---|---|
| 0.05 | 0.9610 | 0.9643 | 0.8195 | 0.8257 | 0.9334 | 0.9578 |
| 0.1 | 0.8882 | 0.8999 | 0.7162 | 0.7260 | 0.8606 | 0.9144 |
| 0.2 | 0.7618 | 0.7974 | 0.5833 | 0.5920 | 0.7384 | 0.8671 |
| 0.3 | 0.6688 | 0.7383 | 0.5182 | 0.5155 | 0.6471 | 0.8473 |
| 0.5 | 0.5167 | 0.7118 | 0.5167 | 0.4729 | 0.5167 | 0.8454 |

### Order stability

**Threshold:** `U_pal < U_H4 < U_nonpal` at every gamma in `[0.05, 0.5]`, in both per-block and per-step variants.

| gamma | Order in block | Order in step | Stable? |
|---|---|---|---|
| 0.05 | `U_pal < U_nonpal < U_H4` | `U_pal < U_nonpal < U_H4` | ❌ No (U_H4 > U_nonpal) |
| 0.1 | `U_pal < U_H4 < U_nonpal` | `U_pal < U_nonpal < U_H4` | ❌ No (block OK, step reversed) |
| 0.2 | `U_pal < U_H4 < U_nonpal` | `U_pal < U_nonpal < U_H4` | ❌ No (block OK, step reversed) |
| 0.3 | `U_pal < U_H4 < U_nonpal` | `U_pal < U_nonpal < U_H4` | ❌ No (block OK, step reversed) |
| 0.5 | `U_pal < U_H4 < U_nonpal` | `U_pal = U_H4 = U_nonpal = 0.5167` | ❌ No (tie) |

**Result: 5/5 FAIL.** The three-way order `U_pal < U_H4 < U_nonpal` is **not** stable in the per-step variant.

**What remains true:**

- `U_pal` is the lowest at every gamma, in both per-block and per-step variants.
- At `gamma_block = 0.5`, all three protocols collapse to `0.5167` (analytic check: `p_step = 0.5` kills coherence after every step).

**What is not true (correction to Phase 3):**

- `U_nonpal` resistance was specific to the per-block variant, not a protocol property.
- The three-way order `U_pal < U_H4 < U_nonpal` is not a stable claim.

---

## Correction to Phase 3

**Recorded in the frozen protocol (judgment rules):**

| Result | Decision |
|---|---|
| DM + MC agree + order stable | Stronger support |
| DM + MC agree + order changes | Result depends on dephasing location |
| DM != MC | Review implementation or model assumptions |
| Order unstable across runs | No stable order claimed |

**Phase 5 outcome:** DM + MC agree (Test A 15/15). Order changes (Test B 5/5 FAIL). → **"Result depends on dephasing location."**

**Implications:**

- **Still true:** `U_pal` is the most fragile protocol under dephasing, in every variant.
- **No longer claimed:** the three-way order `U_pal < U_H4 < U_nonpal` is stable; `U_nonpal` resists dephasing.
- **Why:** both are conditional on the per-block application of dephasing.

**This is not a project failure.** According to the frozen judgment rules, it is information about the validity of the Phase 3 claim. The Phase 3 paper (v0.6) is not modified.

---

## Runner output

```

$ cd /storage/emulated/0/Download/quantum-collapse
$ python3 phase5/test_phase5.py
...
[PASS] A gamma=0.05 U_H4: DM vs MC alpha_DM=0.9643 alpha_MC=0.9587 diff=0.0056 class=QUANTUM
...
[PASS] A gamma=0.5 U_nonpal: DM vs MC alpha_DM=0.8454 alpha_MC=0.8463 diff=0.0009 class=TRANSITIONAL

=== Phase 5 — Test B: dephase per step vs per block (density matrix) ===
...
=== Order stability in Test B ===
[FAIL] B gamma=0.05: order stable in both variants block=[...] step=[...]
...
[FAIL] B gamma=0.5: order stable in both variants block=[...] step=[0.5167, 0.5167, 0.5167]

Result: failure found — see details (judgment rules in the preregistration)
exit code: 1

```

---

## Files

| File | Purpose |
|---|---|
| `phase5/Phase5_preregistration.md` | Frozen protocol (2,349 bytes) |
| `phase5/main.py` | Density Matrix + per-step dephasing (417 lines) |
| `phase5/test_phase5.py` | Runner — not pytest (108 lines) |
| `phase5/__init__.py` | Package marker |
| `records/phase5_results.md` | This file |

---

## What is not changed

- Phases 1, 2, 3: fully frozen. No modification to results, files, or conclusions.
- `paper/QuantumCollapse_Paper.pdf` (v0.6): not modified.
- Zenodo DOI 10.5281/zenodo.25736294: not modified.
- Figshare DOI 10.6084/m9.figshare.35509600: not modified.
- OSF DOI 10.17605/OSF.IO/VG2XD: not modified.
- AsPredicted #334398: not modified.
- PyPI 0.6.1: not modified.

---

## Next steps

- [ ] Git commit (local): `CHANGELOG.md`, `INVENTORY.md`, `README.md`, `records/phase5_results.md`, `phase5/`
- [ ] Git push to GitHub
- [ ] Decide: v0.7.0 release (Zenodo / Figshare / PyPI) — separate from the v0.6 paper
- [ ] Optional: standalone Phase 5 report (not a modification of the v0.6 paper)

---

*Recorded: 2026-12-29*
