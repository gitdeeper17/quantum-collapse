"""
symmetry-break-audit / main.py
مشروع مستقل تماما عن pwd.
المكتبة القياسية فقط: math + cmath + random.
لا numpy، لا scipy، لا Qiskit، لا انترنت.

النموذج:
  حالة = موضع x وعملة c في {0,1}
  خطوة واحدة: U = S . C
  C = Hadamard على العملة
  S: |x,0> -> |x-1,0> ، |x,1> -> |x+1,1>

البروتوكول المجمد للمرحلة 1:
  T0: حفظ الاحتمال = 1
  T1: مشي كلاسيكي، alpha ~= 0.5
  T2: مشي Hadamard، alpha ~= 1.0
"""

import math
import cmath
import random

SQRT2 = math.sqrt(2.0)


# ---------- أدوات أساسية ----------

def new_state():
    """الحالة الابتدائية: |x=0> مع عملة متناظرة."""
    return {(0, 0): 1.0 / SQRT2, (0, 1): 1.0 / SQRT2}


def probabilities(state):
    """p(x) = sum_c |psi(x,c)|^2"""
    out = {}
    for (x, _c), amp in state.items():
        out[x] = out.get(x, 0.0) + abs(amp) ** 2
    return out


def total_probability(state):
    return sum(abs(a) ** 2 for a in state.values())


def mean_and_sigma(prob):
    """المتوسط والانحراف المعياري للموضع."""
    mean = sum(x * p for x, p in prob.items())
    var = sum(((x - mean) ** 2) * p for x, p in prob.items())
    return mean, math.sqrt(var), var


def fit_alpha(times, sigmas):
    """انحدار خطي لـ log(sigma) على log(t) -> alpha."""
    xs = [math.log(t) for t in times]
    ys = [math.log(s) for s in sigmas]
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    if den == 0:
        return float("nan")
    return num / den


# ---------- المشي الكمومي ----------

def coin_hadamard(state):
    """C = H على العملة، لكل موضع x."""
    out = {}
    for (x, c), amp in state.items():
        if c == 0:
            out[(x, 0)] = out.get((x, 0), 0j) + amp / SQRT2
            out[(x, 1)] = out.get((x, 1), 0j) + amp / SQRT2
        else:
            out[(x, 0)] = out.get((x, 0), 0j) + amp / SQRT2
            out[(x, 1)] = out.get((x, 1), 0j) - amp / SQRT2
    return out


def shift(state):
    """S: coin 0 -> x-1 ، coin 1 -> x+1."""
    out = {}
    for (x, c), amp in state.items():
        nx = x - 1 if c == 0 else x + 1
        out[(nx, c)] = out.get((nx, c), 0j) + amp
    return out


def step_quantum(state):
    return shift(coin_hadamard(state))


def run_quantum(n_steps):
    """يعيد قائمة sigma(t) لكل t."""
    state = new_state()
    sigmas = []
    for _t in range(1, n_steps + 1):
        state = step_quantum(state)
        prob = probabilities(state)
        _mean, sigma, _var = mean_and_sigma(prob)
        sigmas.append(sigma)
    return sigmas, state


# ---------- المشي الكلاسيكي (مرجع تحليلي) ----------

def run_classical_binomial(n_steps):
    """توزيع ثنائي دقيق: p(x) بعد n خطوة، بدون محاكاة عشوائية."""
    # بعد n خطوة: x = -n, -n+2, ..., n
    prob = {}
    for k in range(n_steps + 1):
        # k خطوة يمين، n-k خطوة يسار
        x = 2 * k - n_steps
        comb = math.comb(n_steps, k)
        prob[x] = comb / (2.0 ** n_steps)
    return prob


def classical_sigmas(n_steps):
    """sigma(t) = sqrt(t) بالضبط للمشي الكلاسيكي المتناظر."""
    return [math.sqrt(t) for t in range(1, n_steps + 1)]


# ---------- الكسر 3: إزالة تماسك (محجوز للمرحلة 3، غير مستخدم في المرحلة 1 ولا 2) ----------

def dephase(state, gamma):
    """
    قناة إزالة طور مبسطة على العملة:
    نضرب التماسك بين فرعي العملة في (1-gamma).
    هذه نسخة تشخيصية فقط، وتستخدم في المرحلة 3.
    """
    # نعيد بناء الحالة من مصفوفة كثافة قطرية جزئيا بطريقة مبسطة:
    # نحتفظ بالاحتمالات كما هي، ونقلص التداخل عبر خلط طور عشوائي صغير.
    # ملاحظة: هذا ليس تنفيذ مصفوفة كثافة كامل، بل تقريب تشخيصي.
    # في المرحلة 3 سنقرر: إما مصفوفة كثافة كاملة، أو قناة قياس صريحة.
    raise NotImplementedError("dephase المباشر على حالة نقية غير معرف: استخدم run_block_dephased (مونت كارلو) في المرحلة 3")



# ============================================================
# المرحلة 2 — العوامل والكتل
# المواصفة المجمدة:
#   U1 = S . H
#   U2 = S . (H . Z)
#   U_H4 = U1^4
#   U_pal = U1 U2 U2 U1
#   U_nonpal = U1 U2 U1 U2
#   كتلة = 4 خطوات، T = 100 خطوة = 25 كتلة
#   الترتيب يقرأ من اليمين إلى اليسار: الأيمن يطبق أولا
# ============================================================

def coin_hz(state):
    """C2 = H . Z على العملة.
    Z أولا: |0> -> |0> ، |1> -> -|1>
    ثم H.
    """
    out = {}
    for (x, c), amp in state.items():
        z_amp = amp if c == 0 else -amp
        if c == 0:
            out[(x, 0)] = out.get((x, 0), 0j) + z_amp / SQRT2
            out[(x, 1)] = out.get((x, 1), 0j) + z_amp / SQRT2
        else:
            out[(x, 0)] = out.get((x, 0), 0j) + z_amp / SQRT2
            out[(x, 1)] = out.get((x, 1), 0j) - z_amp / SQRT2
    return out


def step_u1(state):
    """U1 = S . C1 = S . H"""
    return shift(coin_hadamard(state))


def step_u2(state):
    """U2 = S . C2 = S . (H . Z)"""
    return shift(coin_hz(state))


def step_block(state, sequence):
    """تطبيق تسلسل من U1/U2، من اليمين إلى اليسار.
    sequence مثال: ('u1','u2','u2','u1')
    """
    for label in reversed(sequence):
        if label == 'u1':
            state = step_u1(state)
        elif label == 'u2':
            state = step_u2(state)
        else:
            raise ValueError(f"Unknown label: {label}")
    return state


def run_block(n_blocks, sequence):
    """تشغيل n_blocks من التسلسل المعطى.
    تعيد قائمة sigma لكل كتلة، والحالة النهائية.
    """
    state = new_state()
    sigmas = []
    for _ in range(n_blocks):
        state = step_block(state, sequence)
        prob = probabilities(state)
        _mean, sigma, _var = mean_and_sigma(prob)
        sigmas.append(sigma)
    return sigmas, state


# ============================================================
# المرحلة 3 — إزالة الطور dephase
# المواصفة المجمدة:
#   الطريقة: مسارات مونت كارلو بقلبات طور عشوائية (لا تقريب تشخيصي)
#   في كل كتلة، بعد تطبيق الكتلة: باحتمال gamma نقلب إشارة فرع العملة |1>
#   لكل موضع x. هذا هو Z على العملة.
#   المتوسط على المسارات يحقق قناة إزالة الطور على العملة.
#   gamma ثابت خلال التشغيل الواحد.
#   عند gamma = 0 يجب استعادة أرقام المرحلة 2 بالضبط.
#   مقياس السعة: v = sigma(100) / 100 بجانب alpha.
# ============================================================

def amplitude_velocity(sigma_100, t_total=100):
    """v = sigma(T) / T — مقياس السعة بجانب alpha."""
    return sigma_100 / float(t_total)


def apply_phase_flip(state):
    """Z على العملة: (x,1) -> -(x,1) لكل x."""
    out = {}
    for (x, c), amp in state.items():
        out[(x, c)] = -amp if c == 1 else amp
    return out


def run_block_dephased(n_blocks, sequence, gamma, n_traj=200, seed=12345):
    """تشغيل n_blocks مع dephase بمونت كارلو.
    تعيد قائمة sigma(t) محسوبة من الاحتمالات المتوسطة على المسارات،
    والحالة لا تعاد (الحالة النهائية لمسار واحد غير ممثلة للمزيج).
    عند gamma=0: مسار واحد يكفي، والنتيجة مطابقة للمرحلة 2.
    """
    if gamma == 0:
        sigmas, _state = run_block(n_blocks, sequence)
        return sigmas
    # تجميع الاحتمالات المتوسطة لكل كتلة
    avg_probs = [dict() for _ in range(n_blocks)]
    for traj in range(n_traj):
        rng = random.Random(seed + traj)
        state = new_state()
        for b in range(n_blocks):
            state = step_block(state, sequence)
            if rng.random() < gamma:
                state = apply_phase_flip(state)
            prob = probabilities(state)
            acc = avg_probs[b]
            for x, p in prob.items():
                acc[x] = acc.get(x, 0.0) + p / float(n_traj)
    sigmas = []
    for prob in avg_probs:
        _mean, sigma, _var = mean_and_sigma(prob)
        sigmas.append(sigma)
    return sigmas


# ============================================================
# المرحلة 5 — مصفوفة الكثافة + dephase لكل خطوة
# التسجيل المسبق في Phase5_preregistration.md — مجمد قبل الكود.
# gamma = شدة تراكمية للكتلة. p_step مشتق: (1-2p)^4 = 1-2gamma.
# تمثيل rho: dict {(x,y): (a,b,c,d)} لكتلة 2x2:
#   a=rho[(x,0),(y,0)], b=rho[(x,0),(y,1)],
#   c=rho[(x,1),(y,0)], d=rho[(x,1),(y,1)]
# ============================================================

def gamma_to_p_step(gamma_block):
    """p_step من gamma_block التراكمي: (1-2p)^4 = 1-2gamma."""
    if gamma_block == 0:
        return 0.0
    return (1.0 - (1.0 - 2.0 * gamma_block) ** 0.25) / 2.0


def _coin_block(block):
    a, b, c, d = block
    # H rho H مع H = [[1,1],[1,-1]]/sqrt2
    na = 0.5 * (a + b + c + d)
    nb = 0.5 * (a - b + c - d)
    nc = 0.5 * (a + b - c - d)
    nd = 0.5 * (a - b - c + d)
    return (na, nb, nc, nd)


def _shift_rho(rho):
    out = {}
    for (x, y), (a, b, c, d) in rho.items():
        # (x,0)->x-1، (x,1)->x+1، وكذلك للعمود y
        # a: (0,0) -> (x-1,y-1)
        # b: (0,1) -> (x-1,y+1)
        # c: (1,0) -> (x+1,y-1)
        # d: (1,1) -> (x+1,y+1)
        for (nx, ny, val) in ((x - 1, y - 1, a), (x - 1, y + 1, b), (x + 1, y - 1, c), (x + 1, y + 1, d)):
            if val == 0:
                continue
            key = (nx, ny)
            old = out.get(key)
            if old is None:
                # نضع القيمة في موقعها الصحيح داخل الكتلة
                if (nx, ny) == (x - 1, y - 1):
                    out[key] = (val, 0j, 0j, 0j)
                elif (nx, ny) == (x - 1, y + 1):
                    out[key] = (0j, val, 0j, 0j)
                elif (nx, ny) == (x + 1, y - 1):
                    out[key] = (0j, 0j, val, 0j)
                else:
                    out[key] = (0j, 0j, 0j, val)
            else:
                oa, ob, oc, od = old
                if (nx, ny) == (x - 1, y - 1):
                    out[key] = (oa + val, ob, oc, od)
                elif (nx, ny) == (x - 1, y + 1):
                    out[key] = (oa, ob + val, oc, od)
                elif (nx, ny) == (x + 1, y - 1):
                    out[key] = (oa, ob, oc + val, od)
                else:
                    out[key] = (oa, ob, oc, od + val)
    return out


def _apply_dephase_rho(rho, g):
    if g == 0:
        return rho
    f = 1.0 - 2.0 * g
    out = {}
    for k, (a, b, c, d) in rho.items():
        out[k] = (a, b * f, c * f, d)
    return out


def _rho_probabilities(rho):
    prob = {}
    for (x, y), (a, b, c, d) in rho.items():
        if x == y:
            prob[x] = (a + d).real
    return prob


def run_density(n_blocks, sequence, gamma_block, mode='block', prune=1e-12):
    """تطور rho الكامل.
    mode='block': dephase مرة بعد كل كتلة بـ gamma_block.
    mode='step': dephase بعد كل خطوة بـ p_step المشتق.
    تعيد قائمة sigma لكل كتلة.
    """
    if mode not in ('block', 'step'):
        raise ValueError("mode must be 'block' or 'step'")
    p_step = gamma_to_p_step(gamma_block) if mode == 'step' else 0.0
    # الحالة الابتدائية: |0>⊗(|0>+|1>)/sqrt2 -> rho كتلة (0,0) كلها 0.5
    rho = {(0, 0): (0.5 + 0j, 0.5 + 0j, 0.5 + 0j, 0.5 + 0j)}
    sigmas = []
    for _b in range(n_blocks):
        for label in reversed(sequence):
            # العملة: هنا sequence كلها U1/U2، لكن مصفوفة الكثافة تحتاج C2 لـ U2.
            # نطبق العملة على مستوى الكتلة: U1 -> H، U2 -> H.Z.
            # H.Z = H @ diag(1,-1). نطبق Z أولا على rho: قلب إشارة الصف/العمود 1.
            if label == 'u2':
                rho = {k: (a, -b, -c, d) for k, (a, b, c, d) in rho.items()}
            rho = {k: _coin_block(v) for k, v in rho.items()}
            rho = _shift_rho(rho)
            if mode == 'step' and p_step:
                rho = _apply_dephase_rho(rho, p_step)
            if prune:
                rho = {k: v for k, v in rho.items() if max(abs(x) for x in v) >= prune}
        if mode == 'block' and gamma_block:
            rho = _apply_dephase_rho(rho, gamma_block)
        prob = _rho_probabilities(rho)
        _m, sigma, _v = mean_and_sigma(prob)
        sigmas.append(sigma)
    return sigmas

# ---------- تشغيل تشخيصي ----------

def main():
    print("== symmetry-break-audit / المرحلة 1 ==")
    print()

    # T0: حفظ الاحتمال
    sigmas_q, final_state = run_quantum(100)
    print(f"T0 حفظ الاحتمال بعد 100 خطوة: {total_probability(final_state):.10f}  (المطلوب 1.0)")

    # T1: كلاسيكي
    sig_c = classical_sigmas(100)
    times = list(range(10, 101, 10))
    alpha_c = fit_alpha(times, [sig_c[t - 1] for t in times])
    print(f"T1 كلاسيكي: alpha = {alpha_c:.4f}  (المطلوب ~= 0.5)")
    print(f"   sigma(100) كلاسيكي = {sig_c[-1]:.4f}")

    # T2: كمومي Hadamard
    alpha_q = fit_alpha(times, [sigmas_q[t - 1] for t in times])
    print(f"T2 كمومي Hadamard: alpha = {alpha_q:.4f}  (المطلوب ~= 1.0)")
    print(f"   sigma(100) كمومي = {sigmas_q[-1]:.4f}")
    print(f"   النسبة كمومي/كلاسيكي عند 100 = {sigmas_q[-1] / sig_c[-1]:.4f}")
    print()
    print("إذا كانت T0=1 و T1~=0.5 و T2~=1.0 -> المرحلة 1 ناجحة.")


if __name__ == "__main__":
    main()


def main_phase2():
    """تشخيص سريع للمرحلة 2 (الاختبار الكامل في tests/test_swap.py)."""
    seqs = {
        'U_H4': ('u1', 'u1', 'u1', 'u1'),
        'U_pal': ('u1', 'u2', 'u2', 'u1'),
        'U_nonpal': ('u1', 'u2', 'u1', 'u2'),
    }
    fit_block = [3, 5, 8, 10, 13, 15, 18, 20, 23, 25]
    fit_elem = [4 * t for t in fit_block]
    print("== symmetry-break-audit / المرحلة 2 ==")
    for name, seq in seqs.items():
        sigmas, final = run_block(25, seq)
        alpha = fit_alpha(fit_elem, [sigmas[t - 1] for t in fit_block])
        print(f"{name}: alpha = {alpha:.4f}  sigma(100) = {sigmas[-1]:.4f}  norm = {total_probability(final):.10f}")
