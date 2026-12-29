# Phase 2 — Results

**Status:** COMPLETE
**Date:** 2026-12-29

---

## Protocol

- `T = 100` elementary steps = 25 blocks of 4
- 1D, open (dict-based, no boundaries)
- Initial state: `|x=0⟩ ⊗ (|0⟩ + |1⟩)/√2`
- `α = d log σ / d log t_elem`
- Fit window (blocks): `[3, 5, 8, 10, 13, 15, 18, 20, 23, 25]`

---

## Results

### U_H4 — Safety check

```

α_H4 = 1.0144

```

**Classification:** QUANTUM ✅
**Safety check:** PASS (`α_H4 ∈ [0.95, 1.05]`)

### U_pal — H_pal test

```

α_pal = 0.9527

```

**Classification:** QUANTUM (near lower bound)
**H_pal:** SUPPORTED ✅ (`α_pal ∈ [0.95, 1.05]`)

**Note:** `α_pal = 0.9527` is within the frozen bound [0.95, 1.05]
but close to the lower edge. This is documented as-is; no post-hoc
threshold adjustment is made.

### U_nonpal — Discrimination test

```

α_nonpal = 1.0069

```

**Classification:** QUANTUM ✅

**Interpretation (frozen):** Reordering alone does not break protection.

---

## Summary

| Protocol | α | Classification |
|---|---|---|
| `U_H4` | `1.0144` | QUANTUM (safety) |
| `U_pal` | `0.9527` | QUANTUM (H_pal SUPPORTED) |
| `U_nonpal` | `1.0069` | QUANTUM |

**Result:** All protocols remain in the QUANTUM regime.
Reordering alone does not collapse the walk to classical.

---

## Observations

- `α_pal = 0.9527` is near the lower bound of the QUANTUM interval.
- `α_nonpal = 1.0069` is slightly above `α_pal`, but both are in the
  QUANTUM regime.
- The difference between `α_pal` and `α_nonpal` is ~0.054, which is
  within the frozen tolerance (±0.05 from 1.0).

**No claim beyond the frozen protocol is made.**
