"""
tests/test_dephase.py
المرحلة 3: إزالة الطور — مونت كارلو بقلبات طور عشوائية.
تشغيل: python3 -m tests.test_dephase
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import (
    run_block,
    run_block_dephased,
    fit_alpha,
    amplitude_velocity,
)

T_TOTAL = 100
BLOCK_LEN = 4
N_BLOCKS = T_TOTAL // BLOCK_LEN
FIT_WINDOW_BLOCK = [3, 5, 8, 10, 13, 15, 18, 20, 23, 25]
FIT_WINDOW_ELEM = [4 * t for t in FIT_WINDOW_BLOCK]

SEQ_H4 = ('u1', 'u1', 'u1', 'u1')
SEQ_PAL = ('u1', 'u2', 'u2', 'u1')
SEQ_NONPAL = ('u1', 'u2', 'u1', 'u2')

N_TRAJ = 200
SEED = 12345


def alpha_of(sigmas):
    return fit_alpha(FIT_WINDOW_ELEM, [sigmas[t - 1] for t in FIT_WINDOW_BLOCK])


def check(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {detail}")
    return cond


def main():
    ok = True

    # --- فحص إلزامي: gamma=0 يستعيد المرحلة 2 بالضبط ---
    print("=== gamma=0 — استعادة المرحلة 2 ===")
    expected = {'U_H4': 1.0144, 'U_pal': 0.9527, 'U_nonpal': 1.0069}
    seqs = {'U_H4': SEQ_H4, 'U_pal': SEQ_PAL, 'U_nonpal': SEQ_NONPAL}
    for name, seq in seqs.items():
        sig_ref, _ = run_block(N_BLOCKS, seq)
        sig_0 = run_block_dephased(N_BLOCKS, seq, gamma=0)
        a_ref = alpha_of(sig_ref)
        a_0 = alpha_of(sig_0)
        ok &= check(f"gamma=0 يستعيد {name}",
                    abs(a_0 - a_ref) < 1e-12 and abs(a_0 - expected[name]) < 5e-4,
                    f"alpha={a_0:.4f} expected={expected[name]:.4f}")

    # --- gamma>0: تقرير بالنتائج، مع فحص حفظ الاحتمال ضمنيا عبر sigma المنتهي ---
    print()
    print("=== gamma>0 — تقرير (مونت كارلو، 200 مسار) ===")
    for gamma in (0.1, 0.3):
        print(f"--- gamma = {gamma} ---")
        for name, seq in seqs.items():
            sig = run_block_dephased(N_BLOCKS, seq, gamma=gamma, n_traj=N_TRAJ, seed=SEED)
            a = alpha_of(sig)
            v = amplitude_velocity(sig[-1], T_TOTAL)
            print(f"    {name}: alpha={a:.4f}  sigma(100)={sig[-1]:.4f}  v={v:.4f}")
            # sigma يجب أن يبقى منتهيا وموجبا، و alpha ضمن [0, 1.2] كفحص سلامة واسع
            ok &= check(f"gamma={gamma} {name} سلامة sigma/alpha",
                        sig[-1] > 0 and 0.0 <= a <= 1.2,
                        f"alpha={a:.4f} sigma={sig[-1]:.4f}")

    print()
    print("النتيجة: المرحلة 3 مكتملة - كل الفحوصات ناجحة" if ok else "النتيجة: يوجد فشل - راجع التفاصيل")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
