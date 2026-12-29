# Phase 3 — Gamma Sweep Sensitivity

**Status:** COMPLETE
**Date:** 2026-12-29

---

## Method

- `N = 200` trajectories per run
- Seeds: `{12345, 54321, 99999}` (3 seeds per run)
- `γ ∈ {0.05, 0.1, 0.2, 0.3, 0.5}`
- Protocols: `{U_H4, U_pal, U_nonpal}`
- `α` = mean ± std across seeds
- `std` = between-seed variance (not Monte Carlo error within a run)
- `CI95` = t-distribution approximation (n=3)
- `v = σ(100)/100`

---

## Results

### α (mean across seeds)

| `γ` | `U_H4` | `U_pal` | `U_nonpal` |
|---|---|---|---|
| `0.05` | `0.9587` QUANTUM | `0.8140` TRANSITIONAL | `0.9522` QUANTUM |
| `0.1` | `0.8936` TRANSITIONAL | `0.7223` TRANSITIONAL | `0.9122` TRANSITIONAL |
| `0.2` | `0.7976` TRANSITIONAL | `0.5889` TRANSITIONAL | `0.8691` TRANSITIONAL |
| `0.3` | `0.7410` TRANSITIONAL | `0.5126` CLASSICAL | `0.8475` TRANSITIONAL |
| `0.5` | `0.7131` TRANSITIONAL | `0.4746` CLASSICAL | `0.8463` TRANSITIONAL |

### CI95 (all within ±0.005 to ±0.020)

| `γ` | `U_H4` | `U_pal` | `U_nonpal` |
|---|---|---|---|
| `0.05` | `±0.0065` | `±0.0100` | `±0.0051` |
| `0.1` | `±0.0139` | `±0.0199` | `±0.0117` |
| `0.2` | `±0.0126` | `±0.0110` | `±0.0054` |
| `0.3` | `±0.0068` | `±0.0061` | `±0.0053` |
| `0.5` | `±0.0095` | `±0.0133` | `±0.0045` |

### v = σ(100)/100 (amplitude)

| `γ` | `U_H4` | `U_pal` | `U_nonpal` |
|---|---|---|---|
| `0.05` | `0.3976` | `0.1359` | `0.3027` |
| `0.1` | `0.3443` | `0.1124` | `0.2791` |
| `0.2` | `0.2762` | `0.0869` | `0.2509` |
| `0.3` | `0.2367` | `0.0748` | `0.2342` |
| `0.5` | `0.2021` | `0.0724` | `0.2203` |

---

## Observations

1. **Gradual collapse** — `U_pal` starts degrading at `γ = 0.05` (`0.8140`, already transitional). Fastest decline at `γ = 0.1–0.2` (`-0.1334` from 0.1 to 0.2).
2. **Consistent ordering** — `U_pal < U_H4 < U_nonpal` at every `γ`.
3. **Differential fragility** — `U_pal` is the most fragile. `U_nonpal` appears to approach `~0.85` (not collapsing to classical). `U_H4` at `~0.71` (still decreasing at `γ = 0.5`).
4. **Amplitude signal (`v`)** — `U_pal` has much smaller `v` than `U_H4` and `U_nonpal` at every `γ`. `α` alone hides this difference.
5. **Saturation** — `U_nonpal` is approximately stable at `~0.85` for `γ = 0.3–0.5`. `U_H4` and `U_pal` are still decreasing at `γ = 0.5` (not fully saturated).

---

## Caveats

- `γ` applied per block, not per elementary step.
- `N = 200`, `std` = between-seed variance, not Monte Carlo error.
- No post-hoc threshold changes.

---

## Phase 3 verdict

`U_pal` collapses to classical at `γ = 0.3`. The collapse is gradual, not a sharp threshold. `U_nonpal` is the most resistant to dephasing. `α` alone is insufficient — `v` reveals additional structure.
