# quantum-collapse — Protocol

**Status:** ACTIVE
**Version:** 0.2
**Date:** 2026-12-29

---

## Phase 1 — Baseline

### T0 — Probability conservation

`Σ_x p(x,t) = 1.000000` at every step.

### T1 — Classical walk

`α ≈ 0.5`, `σ²(t) = t` (exact).

### T2 — Hadamard walk

`α ≈ 1.0`.

**Gate:** All three tests must pass. Otherwise Phase 1 fails and Phase 2 does not begin.

---

## Phase 2 — Symmetry breaking

### Definitions

- `U_1 = S · H`
- `U_2 = S · (H · Z)`
- `U_H4 = U_1^4` (4-step block; safety check)
- `U_pal = U_1 U_2 U_2 U_1` (palindromic)
- `U_nonpal = U_1 U_2 U_1 U_2` (non-palindromic reordering)

Where:
- `H` = Hadamard coin `(1/√2)[[1,1],[1,-1]]`
- `Z` = Pauli Z on coin `diag(1, -1)`
- `S` = shift: `|x, 0⟩ → |x-1, 0⟩`, `|x, 1⟩ → |x+1, 1⟩`

### Parameters

| Parameter | Value |
|---|---|
| `T` (total elementary steps) | 100 |
| Block length | 4 |
| Number of blocks | 25 |
| Initial state | `|x=0⟩ ⊗ (|0⟩ + |1⟩)/√2` |
| Fit window | `t_block ∈ [3, 5, 8, 10, 13, 15, 18, 20, 23, 25]` |
| Fit `t_elem` | `4 × t_block = [12, 20, ..., 100]` |
| `α` definition | `d log σ / d log t_elem` |
| `σ` definition | `sqrt(var)`, `var = Σ (x-mean)² p(x)` |

### Hypotheses

**H_pal:** `α_pal ∈ [0.95, 1.05]`
→ Palindromic block preserves ballistic spread.

**U_nonpal classification:**

| `α_nonpal` | Interpretation |
|---|---|
| `[0.95, 1.05]` | Reordering alone does not break protection |
| `[0.45, 0.55]` | Reordering alone collapses to classical |
| `(0.55, 0.95)` | Transitional regime |

### Safety check (mandatory)

`α_H4 ∈ [0.95, 1.05]`

If this fails, the problem is in the implementation, not a scientific result.
No interpretation of `α_pal` or `α_nonpal` is performed if the safety check fails.

---

## Phase 3 — Dephasing (NOT STARTED)

Reserved. Requires explicit decision:
- Full density matrix, or
- Explicit measurement channel.

Not part of Phase 2.

---

## Amendments

None yet.
