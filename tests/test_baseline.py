"""
tests/test_baseline.py

Phase 1 tests only. No pytest required.
Run: python3 -m tests.test_baseline
Or:  python3 tests/test_baseline.py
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
    run_quantum,
    run_classical_binomial,
    classical_sigmas,
    fit_alpha,
    mean_and_sigma,
)

def check(name, cond, detail=""):
    status = "PASS" if cond else "FAIL"
    print(f"[{status}] {name} {detail}")
    return cond

def main():
    ok = True

    state = new_state()
    ok &= check("T0: initial state normalized",
                abs(total_probability(state) - 1.0) < 1e-12,
                f"total={total_probability(state):.12f}")

    sigmas, final = run_quantum(100)
    ok &= check("T0: probability after 100 steps",
                abs(total_probability(final) - 1.0) < 1e-9,
                f"total={total_probability(final):.10f}")

    prob_c = run_classical_binomial(100)
    ok &= check("T1: classical probability sum = 1",
                abs(sum(prob_c.values()) - 1.0) < 1e-12)
    _m, sigma_c100, var_c100 = mean_and_sigma(prob_c)
    ok &= check("T1: classical var = t",
                abs(var_c100 - 100.0) < 1e-9,
                f"var={var_c100:.6f}")
    ok &= check("T1: classical sigma = sqrt(t)",
                abs(sigma_c100 - 10.0) < 1e-9,
                f"sigma={sigma_c100:.6f}")

    sig_c = classical_sigmas(100)
    times = list(range(10, 101, 10))
    alpha_c = fit_alpha(times, [sig_c[t - 1] for t in times])
    ok &= check("T1: classical alpha ~= 0.5",
                abs(alpha_c - 0.5) < 0.02,
                f"alpha={alpha_c:.4f}")

    alpha_q = fit_alpha(times, [sigmas[t - 1] for t in times])
    ok &= check("T2: quantum alpha ~= 1.0",
                abs(alpha_q - 1.0) < 0.05,
                f"alpha={alpha_q:.4f}")
    ok &= check("T2: quantum spread wider than classical",
                sigmas[-1] > sig_c[-1] * 3.0,
                f"sigma_q={sigmas[-1]:.2f} sigma_c={sig_c[-1]:.2f} ratio={sigmas[-1]/sig_c[-1]:.2f}")

    print()
    print("Result:", "all tests passed - Phase 1 closed" if ok else "FAIL - do not proceed to Phase 2")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
