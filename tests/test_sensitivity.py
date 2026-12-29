"""
tests/test_sensitivity.py

Phase 3 — sensitivity analysis for U_pal at gamma = 0.3.

Measures alpha across:
  - N in {200, 500, 1000} (trajectories)
  - seeds in {12345, 54321, 99999}

Reports mean ± std across seeds for each N, and 95% CI.

Run: python3 -m tests.test_sensitivity
"""

import sys
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import (
    run_block_dephased,
    fit_alpha,
)

T_TOTAL = 100
BLOCK_LEN = 4
N_BLOCKS = T_TOTAL // BLOCK_LEN
FIT_WINDOW_BLOCK = [3, 5, 8, 10, 13, 15, 18, 20, 23, 25]
FIT_WINDOW_ELEM = [4 * t for t in FIT_WINDOW_BLOCK]

SEQ_PAL = ('u1', 'u2', 'u2', 'u1')

GAMMA = 0.3
N_VALUES = [200, 500, 1000]
SEEDS = [12345, 54321, 99999]


def alpha_of(sigmas):
    return fit_alpha(FIT_WINDOW_ELEM, [sigmas[t - 1] for t in FIT_WINDOW_BLOCK])


def mean_std(values):
    """Mean and sample standard deviation (ddof=1)."""
    n = len(values)
    mean = sum(values) / n
    if n < 2:
        return mean, float('nan')
    var = sum((v - mean) ** 2 for v in values) / (n - 1)
    return mean, math.sqrt(var)


def ci95(mean, std, n):
    """95% CI half-width (t-distribution approximation for small n)."""
    if n < 2:
        return float('nan')
    t_values = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776, 6: 2.571,
                7: 2.447, 8: 2.365, 9: 2.306, 10: 2.262}
    t = t_values.get(n, 1.96)
    return t * std / math.sqrt(n)


def main():
    print(f"=== Sensitivity analysis — U_pal at gamma = {GAMMA} ===")
    print(f"    N values: {N_VALUES}")
    print(f"    Seeds: {SEEDS}")
    print()

    results = {}

    for N in N_VALUES:
        print(f"--- N = {N} ---")
        alphas = []
        for seed in SEEDS:
            sig = run_block_dephased(N_BLOCKS, SEQ_PAL, gamma=GAMMA,
                                     n_traj=N, seed=seed)
            a = alpha_of(sig)
            alphas.append(a)
            print(f"    seed={seed}: alpha={a:.4f}")
        mean, std = mean_std(alphas)
        ci = ci95(mean, std, len(alphas))
        results[N] = (mean, std, ci, alphas)
        print(f"    mean={mean:.4f}  std={std:.4f}  CI95=±{ci:.4f}")
        print()

    print("=== Summary ===")
    print(f"{'N':>6} | {'mean':>8} | {'std':>8} | {'CI95':>10} | {'classification':>16}")
    print("-" * 60)
    for N in N_VALUES:
        mean, std, ci, _ = results[N]
        if abs(mean - 0.5) < 0.05:
            cls = "classical (≈0.5)"
        elif abs(mean - 1.0) < 0.05:
            cls = "quantum (≈1.0)"
        else:
            cls = "transitional"
        print(f"{N:>6} | {mean:>8.4f} | {std:>8.4f} | {ci:>10.4f} | {cls:>16}")

    print()
    print("Note: small N may give unstable estimates.")
    print("      Check whether CI is narrow enough to support a conclusion.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
