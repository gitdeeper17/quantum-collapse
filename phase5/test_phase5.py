"""
tests/test_phase5.py
المرحلة 5: مصفوفة الكثافة مقابل Monte Carlo + dephase لكل خطوة.
التسجيل المسبق في Phase5_preregistration.md — مجمد قبل الكود.
تشغيل: python3 -m tests.test_phase5
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from phase5.main import (
    run_block_dephased,
    run_density,
    fit_alpha,
    amplitude_velocity,
    gamma_to_p_step,
)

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


def check(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {detail}")
    return cond


def main():
    ok = True
    print("=== Phase 5 — Test A: مصفوفة الكثافة مقابل Monte Carlo (لكل كتلة) ===")
    dm_block = {}
    for gamma in GAMMAS:
        print(f"--- gamma_block = {gamma} (p_step المرجعي = {gamma_to_p_step(gamma):.4f}) ---")
        for name, seq in SEQS.items():
            sig_dm = run_density(N_BLOCKS, seq, gamma, mode='block')
            a_dm = alpha_of(sig_dm)
            # متوسط Monte Carlo على البذور الثلاث
            a_mcs = []
            for seed in SEEDS:
                sig_mc = run_block_dephased(N_BLOCKS, seq, gamma=gamma, n_traj=N_TRAJ, seed=seed)
                a_mcs.append(alpha_of(sig_mc))
            a_mc = sum(a_mcs) / len(a_mcs)
            diff = abs(a_dm - a_mc)
            agree = diff <= 0.02 and classify(a_dm) == classify(a_mc)
            dm_block[(gamma, name)] = a_dm
            ok &= check(f"A gamma={gamma} {name}: DM مقابل MC",
                        agree,
                        f"alpha_DM={a_dm:.4f} alpha_MC={a_mc:.4f} diff={diff:.4f} class={classify(a_dm)}")

    print()
    print("=== Phase 5 — Test B: dephase لكل خطوة مقابل لكل كتلة (مصفوفة كثافة) ===")
    dm_step = {}
    for gamma in GAMMAS:
        print(f"--- gamma_block = {gamma} ---")
        for name, seq in SEQS.items():
            sig_step = run_density(N_BLOCKS, seq, gamma, mode='step')
            a_step = alpha_of(sig_step)
            dm_step[(gamma, name)] = a_step
            print(f"    {name}: alpha_step={a_step:.4f} alpha_block={dm_block[(gamma, name)]:.4f} class={classify(a_step)}")

    print()
    print("=== ثبات الترتيب في الاختبار B ===")
    for gamma in GAMMAS:
        vals_block = [dm_block[(gamma, n)] for n in ('U_pal', 'U_H4', 'U_nonpal')]
        vals_step = [dm_step[(gamma, n)] for n in ('U_pal', 'U_H4', 'U_nonpal')]
        ord_block = vals_block[0] < vals_block[1] < vals_block[2]
        ord_step = vals_step[0] < vals_step[1] < vals_step[2]
        ok &= check(f"B gamma={gamma}: الترتيب ثابت في النسختين",
                    ord_block and ord_step,
                    f"block={vals_block} step={vals_step}")

    print()
    print("=== ملخص alpha — مصفوفة الكثافة ===")
    print(f"{'gamma':>6} | {'block U_H4':>10} | {'block U_pal':>10} | {'block U_nonpal':>13} | {'step U_pal':>9}")
    for gamma in GAMMAS:
        print(f"{gamma:>6} | {dm_block[(gamma,'U_H4')]:>10.4f} | {dm_block[(gamma,'U_pal')]:>10.4f} | {dm_block[(gamma,'U_nonpal')]:>13.4f} | {dm_step[(gamma,'U_pal')]:>9.4f}")

    print()
    print("النتيجة: المرحلة 5 مكتملة - كل الفحوصات ناجحة" if ok else "النتيجة: يوجد فشل - راجع التفاصيل (انظر قواعد الحكم في التسجيل المسبق)")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
