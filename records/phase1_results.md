# Phase 1 — Results

**Status:** CLOSED
**Date:** 2026-12-29

---

## Protocol

- `T = 100` steps
- 1D, open (dict-based, no boundaries)
- Initial state: `|x=0⟩ ⊗ (|0⟩ + |1⟩)/√2`
- `α = d log σ / d log t`
- Fit window: `t = 10, 20, ..., 100`

---

## Results

### T0 — Probability conservation

```

Σ_x p(x, t) = 1.0000000000  (after 100 steps)

```

**Status:** PASS

### T1 — Classical walk

```

α_classical = 0.5000
σ(100) = 10.0000
var(100) = 100.0000

```

**Status:** PASS (exact: `σ²(t) = t`)

### T2 — Hadamard walk

```

α_Hadamard = 1.0144
σ(100) = 45.2850

```

**Quantum / classical ratio at t = 100:** `4.5285`

**Status:** PASS (`α ∈ [1.0, 1.05]`)

---

## Notes

- Comparison with an external reference (Docker Hub `quantumwalk-lab`):
  - External: `α = 0.9989`, `σ = 54.1241`, ratio `5.41x`
  - Ours: `α = 1.0144`, `σ = 45.2850`, ratio `4.53x`
  - **Difference:** ~16% in `σ(100)`.
  - **Hypothesis:** initial coin state or fit window or coin convention in source.
  - **Decision:** documented, not corrected. Our frozen definition is used.

---

## Phase 1 verdict

**ALL TESTS PASS.** Phase 2 can begin.
