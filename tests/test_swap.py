"""
tests/test_swap.py

Phase 2: symmetry-breaking audit — U_H4, U_pal, U_nonpal.

Run: python3 -m tests.test_swap
"""

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import (
    new_state,
    total_probability,
    probabilities,
    mean_and_sigma,
    fit_alpha,
    run_block,
    classical_sigmas,
)

# ============================================================
# Frozen protocol — Phase 2
# ============================================================

T_TOTAL = 100                  # total elementary steps
BLOCK_LEN = 4                  # each block has 4 elementary steps
N_BLOCKS = T_TOTAL // BLOCK_LEN  # 25 blocks

# Fit window: 10 blocks (same count as Phase 1)
FIT_WINDOW_BLOCK = [3, 5, 8, 10, 13, 15, 18, 20, 23, 25]
FIT_WINDOW_ELEM = [4 * t for t in FIT_WINDOW_BLOCK]

# Symmetry-breaking protocols
SEQ_H4     = ('u1', 'u1', 'u1', 'u1')   # U_H4 = U_1^4
SEQ_PAL    = ('u1', 'u2', 'u2', 'u1')   # U_pal = U_1 U_2 U_2 U_1
SEQ_NONPAL = ('u1', 'u2', 'u1', 'u2')   # U_nonpal = U_1 U_2 U_1 U_2

# Classification thresholds (frozen before run)
ALPHA_QUANTUM_LOW = 0.95
ALPHA_QUANTUM_HIGH = 1.05
ALPHA_CLASSICAL_LOW = 0.45
ALPHA_CLASSICAL_HIGH = 0.55

def classify(alpha):
    if ALPHA_QUANTUM_LOW <= alpha <= ALPHA_QUANTUM_HIGH:
        return "QUANTUM"
    if ALPHA_CLASSICAL_LOW <= alpha <= ALPHA_CLASSICAL_HIGH:
        return "CLASSICAL"
    return "TRANSITIONAL"

def check(name, cond, detail=""):
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {name} {detail}")
    return cond

def main():
    ok = True

    # ---- T0: norm preservation ----
    state = new_state()
    ok &= check("T0: initial norm = 1",
                abs(total_probability(state) - 1.0) < 1e-12,
                f"norm={total_probability(state):.12f}")

    # ---- U_H4: safety check ----
    print()
    print("=== U_H4 (U_1^4) — safety check ===")
    sigmas_h4, final_h4 = run_block(N_BLOCKS, SEQ_H4)
    ok &= check("T0: U_H4 norm after 25 blocks",
                abs(total_probability(final_h4) - 1.0) < 1e-9,
                f"norm={total_probability(final_h4):.10f}")

    alpha_h4 = fit_alpha(FIT_WINDOW_ELEM, [sigmas_h4[t - 1] for t in FIT_WINDOW_BLOCK])
    ok &= check("U_H4: alpha in [0.95, 1.05]",
                ALPHA_QUANTUM_LOW <= alpha_h4 <= ALPHA_QUANTUM_HIGH,
                f"alpha={alpha_h4:.4f}")

    # ---- U_pal: H_pal test ----
    print()
    print("=== U_pal (U_1 U_2 U_2 U_1) — H_pal test ===")
    sigmas_pal, final_pal = run_block(N_BLOCKS, SEQ_PAL)
    ok &= check("T0: U_pal norm after 25 blocks",
                abs(total_probability(final_pal) - 1.0) < 1e-9,
                f"norm={total_probability(final_pal):.10f}")

    alpha_pal = fit_alpha(FIT_WINDOW_ELEM, [sigmas_pal[t - 1] for t in FIT_WINDOW_BLOCK])
    h_pal_holds = ALPHA_QUANTUM_LOW <= alpha_pal <= ALPHA_QUANTUM_HIGH
    ok &= check("H_pal: alpha_pal in [0.95, 1.05]",
                h_pal_holds,
                f"alpha={alpha_pal:.4f}")
    print(f"    H_pal: {'SUPPORTED' if h_pal_holds else 'NOT SUPPORTED'}")

    # ---- U_nonpal: discrimination test ----
    print()
    print("=== U_nonpal (U_1 U_2 U_1 U_2) — discrimination test ===")
    sigmas_nonpal, final_nonpal = run_block(N_BLOCKS, SEQ_NONPAL)
    ok &= check("T0: U_nonpal norm after 25 blocks",
                abs(total_probability(final_nonpal) - 1.0) < 1e-9,
                f"norm={total_probability(final_nonpal):.10f}")

    alpha_nonpal = fit_alpha(FIT_WINDOW_ELEM, [sigmas_nonpal[t - 1] for t in FIT_WINDOW_BLOCK])
    classification = classify(alpha_nonpal)
    print(f"    alpha_nonpal = {alpha_nonpal:.4f}")
    print(f"    classification = {classification}")

    # ---- Summary ----
    print()
    print("=== SUMMARY ===")
    print(f"alpha_H4      = {alpha_h4:.4f}  (safety check)")
    print(f"alpha_pal     = {alpha_pal:.4f}  (H_pal)")
    print(f"alpha_nonpal  = {alpha_nonpal:.4f}  ({classification})")

    # ---- Gate: if U_H4 fails, no interpretation ----
    if not (ALPHA_QUANTUM_LOW <= alpha_h4 <= ALPHA_QUANTUM_HIGH):
        print()
        print("[STOP] U_H4 safety check failed. Implementation problem, not a result.")
        return 1

    print()
    if ok:
        print("Result: Phase 2 complete - all checks passed")
    else:
        print("Result: FAIL - review details")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
