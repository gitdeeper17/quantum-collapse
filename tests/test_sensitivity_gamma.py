"""
tests/test_sensitivity_gamma.py
فحص حساسية ثان: مسح gamma للبروتوكولات الثلاثة.
تشغيل: python3 -m tests.test_sensitivity_gamma
مواصفة مجمدة:
  - dephase لكل كتلة، مونت كارلو
  - N = 200 مسار لكل تشغيل، 3 بذور: [12345, 54321, 99999]
  - gamma في [0.05, 0.1, 0.2, 0.3, 0.5]
  - التصنيف بنفس معايير المرحلة 2: QUANTUM [0.95,1.05]، CLASSICAL [0.45,0.55]، وإلا TRANSITIONAL
"""

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import run_block_dephased, fit_alpha, amplitude_velocity

N_BLOCKS = 25
FIT_BLOCK = [3, 5, 8, 10, 13, 15, 18, 20, 23, 25]
FIT_ELEM = [4 * t for t in FIT_BLOCK]
SEQS = {
    'U_H4': ('u1', 'u1', 'u1', 'u1'),
    'U_pal': ('u1', 'u2', 'u2', 'u1'),
    'U_nonpal': ('u1', 'u2', 'u1', 'u2'),
}
GAMMAS = [0.05, 0.1, 0.2, 0.3, 0.5]
SEEDS = [12345, 54321, 99999]
N_TRAJ = 200


def alpha_of(sigmas):
    return fit_alpha(FIT_ELEM, [sigmas[t - 1] for t in FIT_BLOCK])


def classify(a):
    if 0.95 <= a <= 1.05:
        return "QUANTUM"
    if 0.45 <= a <= 0.55:
        return "CLASSICAL"
    return "TRANSITIONAL"


def mean_std(xs):
    m = sum(xs) / len(xs)
    var = sum((x - m) ** 2 for x in xs) / max(1, len(xs) - 1)
    return m, math.sqrt(var)


def main():
    print("=== Sensitivity 2 — مسح gamma ===")
    print(f"N = {N_TRAJ} لكل تشغيل، بذور = {SEEDS}")
    print()
    results = {}
    for gamma in GAMMAS:
        print(f"--- gamma = {gamma} ---")
        for name, seq in SEQS.items():
            alphas = []
            sigmas_last = []
            for seed in SEEDS:
                sig = run_block_dephased(N_BLOCKS, seq, gamma=gamma, n_traj=N_TRAJ, seed=seed)
                alphas.append(alpha_of(sig))
                sigmas_last.append(sig[-1])
            m, s = mean_std(alphas)
            ci = 1.96 * s / math.sqrt(len(alphas)) if len(alphas) > 1 else 0.0
            v = amplitude_velocity(sum(sigmas_last) / len(sigmas_last), 100)
            results[(gamma, name)] = (m, s, ci)
            print(f"    {name}: mean alpha={m:.4f}  std={s:.4f}  CI95=±{ci:.4f}  v={v:.4f}  {classify(m)}")
        print()
    print("=== ملخص: alpha المتوسط ===")
    print(f"{'gamma':>6} | {'U_H4':>7} | {'U_pal':>7} | {'U_nonpal':>8}")
    print("-" * 40)
    for gamma in GAMMAS:
        row = [results[(gamma, n)][0] for n in ('U_H4', 'U_pal', 'U_nonpal')]
        print(f"{gamma:>6} | {row[0]:>7.4f} | {row[1]:>7.4f} | {row[2]:>8.4f}")
    print()
    print("ملاحظة: الانحراف المعياري هنا هو التباين بين البذور، وليس خطأ مونت كارلو داخل التشغيل الواحد.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
