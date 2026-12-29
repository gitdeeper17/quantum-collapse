# Phase 2 — Protocol

**Status:** ACTIVE
**Date:** 2026-12-29

---

## Definitions

- `U_1 = S · H`
- `U_2 = S · (H · Z)`
- `U_H4 = U_1^4`
- `U_pal = U_1 U_2 U_2 U_1`
- `U_nonpal = U_1 U_2 U_1 U_2`

## Parameters

| Parameter | Value |
|---|---|
| `T` | 100 |
| Block length | 4 |
| Blocks | 25 |
| Initial state | `|x=0⟩ ⊗ (|0⟩ + |1⟩)/√2` |
| Fit window (blocks) | `[3, 5, 8, 10, 13, 15, 18, 20, 23, 25]` |
| Fit `t_elem` | `4 × t_block` |

## Hypotheses

- **H_pal:** `α_pal ∈ [0.95, 1.05]`
- **Safety:** `α_H4 ∈ [0.95, 1.05]` (mandatory; if fails, no interpretation)
- **U_nonpal classification:**
  - `[0.95, 1.05]` → reordering alone does not break protection
  - `[0.45, 0.55]` → reordering alone collapses to classical
  - `(0.55, 0.95)` → transitional regime
