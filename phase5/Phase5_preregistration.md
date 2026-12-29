# Phase 5 — Density Matrix + Per-Step Dephasing

**Status:** FROZEN — 2026-12-29
**Scope:** Independent Phase 5. Phases 1, 2, 3 remain frozen.

---

## 1. Scope boundary

- Phases 1, 2, 3: **fully frozen**. No modification to results, files, or conclusions.
- Phase 5: **independent** phase with its own pre-registered protocol.
- Directions 2 (extended physics) and 3 (theoretical explanation) are **not opened** in Phase 5.

---

## 2. Tests

### Test A — Density Matrix vs Monte Carlo

- Implement full density matrix evolution.
- Compare with Phase 3 Monte Carlo at the same dephasing strength.
- Same initial conditions, same parameters.
- Measure numerical difference between the two methods.
- **Pre-specified agreement criterion:** `|α_DM − α_MC| ≤ 0.02` in every cell + same classification (QUANTUM / TRANSITIONAL / CLASSICAL).
- Any single-cell failure = review, not "partial agreement".

### Test B — Per-step dephasing

- Re-run with dephasing applied **after each step** (instead of once per block).
- **Central question:** does `U_pal < U_H4 < U_nonpal` remain stable at every `γ ∈ [0.05, 0.5]`, in both per-block and per-step variants?
- Measure the **magnitude** of differences, not just the order.

---

## 3. Frozen γ definition

- `γ_block` = cumulative per-block dephasing strength.
- `p_step = (1 − (1 − 2·γ_block)^(1/4)) / 2` — per-step probability.
- **Using `p_step = γ_block` directly is forbidden** (would 4× the strength).

**Example:** `γ_block = 0.3` → `p_step ≈ 0.108`.

---

## 4. Judgment rules

| Result | Decision |
|---|---|
| DM + MC agree + order stable | Stronger support for the headline |
| DM + MC agree + order changes | Result depends on dephasing location |
| DM ≠ MC | Review implementation or model assumptions |
| Order unstable across runs | No stable order claimed |

No result is treated as a project failure; it is information about the validity of the previous result.

---

## 5. Cross-checks

- Phase 3 frozen Monte Carlo values are the reference for Test A.
- Phase 2 frozen thresholds (QUANTUM [0.95, 1.05], TRANSITIONAL (0.55, 0.95), CLASSICAL [0.45, 0.55]) are the classification reference.

---

## 6. Status

- **Phase 5 scope:** approved.
- **Phase 5 execution:** not started.
- **Phase 5 code:** not written.
- **Phase 5 preregistration:** this file.
