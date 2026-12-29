"""
quantum-collapse / main.py

Standalone audit of symmetry-breaking effects in discrete-time quantum walks.
Python standard library only: math, cmath, random.

Phase 1: T0 (norm), T1 (classical α≈0.5), T2 (Hadamard α≈1.0)
Phase 2: U_H4, U_pal, U_nonpal — 4-step blocks, T=100 = 25 blocks
Phase 3: dephasing via Monte Carlo trajectories
"""

import math
import cmath
import random

SQRT2 = math.sqrt(2.0)


# ============================================================
# Basic utilities
# ============================================================

def new_state():
    """Initial state: |x=0> with symmetric coin."""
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
    """Mean and standard deviation of position."""
    mean = sum(x * p for x, p in prob.items())
    var = sum(((x - mean) ** 2) * p for x, p in prob.items())
    return mean, math.sqrt(var), var


def fit_alpha(times, sigmas):
    """Linear regression of log(sigma) on log(t) -> alpha."""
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


# ============================================================
# Phase 1: single-step quantum walk (U = S . H)
# ============================================================

def coin_hadamard(state):
    """C = H on coin, for each position x."""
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
    """S: coin 0 -> x-1, coin 1 -> x+1."""
    out = {}
    for (x, c), amp in state.items():
        nx = x - 1 if c == 0 else x + 1
        out[(nx, c)] = out.get((nx, c), 0j) + amp
    return out


def step_quantum(state):
    return shift(coin_hadamard(state))


def run_quantum(n_steps):
    """Returns list of sigma(t) for t = 1..n_steps."""
    state = new_state()
    sigmas = []
    for _t in range(1, n_steps + 1):
        state = step_quantum(state)
        prob = probabilities(state)
        _mean, sigma, _var = mean_and_sigma(prob)
        sigmas.append(sigma)
    return sigmas, state


# ============================================================
# Classical walk (analytic reference)
# ============================================================

def run_classical_binomial(n_steps):
    """Exact binomial: p(x) after n steps."""
    prob = {}
    for k in range(n_steps + 1):
        x = 2 * k - n_steps
        comb = math.comb(n_steps, k)
        prob[x] = comb / (2.0 ** n_steps)
    return prob


def classical_sigmas(n_steps):
    """sigma(t) = sqrt(t) exactly for the symmetric classical walk."""
    return [math.sqrt(t) for t in range(1, n_steps + 1)]


# ============================================================
# Phase 2: operators and blocks
# ============================================================

def coin_hz(state):
    """C_2 = H . Z on coin.
    Z: |0> -> |0>, |1> -> -|1>
    Then H.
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
    """U_1 = S . C_1 = S . H"""
    return shift(coin_hadamard(state))


def step_u2(state):
    """U_2 = S . C_2 = S . (H . Z)"""
    return shift(coin_hz(state))


def step_block(state, sequence):
    """Apply sequence of U_1/U_2 (right-to-left)."""
    for label in reversed(sequence):
        if label == 'u1':
            state = step_u1(state)
        elif label == 'u2':
            state = step_u2(state)
        else:
            raise ValueError(f"Unknown label: {label}")
    return state


def run_block(n_blocks, sequence):
    """Run n_blocks of the given sequence. Returns (sigmas, final_state)."""
    state = new_state()
    sigmas = []
    for _ in range(n_blocks):
        state = step_block(state, sequence)
        prob = probabilities(state)
        _mean, sigma, _var = mean_and_sigma(prob)
        sigmas.append(sigma)
    return sigmas, state


# ============================================================
# Phase 3: dephasing via Monte Carlo trajectories
# ============================================================

def amplitude_velocity(sigma_100, t_total=100):
    """v = sigma(T) / T — amplitude measure alongside alpha."""
    return sigma_100 / float(t_total)


def apply_phase_flip(state):
    """Z on coin: (x,1) -> -(x,1) for all x."""
    out = {}
    for (x, c), amp in state.items():
        out[(x, c)] = -amp if c == 1 else amp
    return out


def run_block_dephased(n_blocks, sequence, gamma, n_traj=200, seed=12345):
    """Run n_blocks with dephasing via Monte Carlo.

    Each trajectory: after each block, with probability gamma, apply Z on coin.
    sigma(t) is computed from the average probability distribution over trajectories.
    gamma = 0: single trajectory, exact match to Phase 2.
    """
    if gamma == 0:
        sigmas, _state = run_block(n_blocks, sequence)
        return sigmas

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


def dephase(state, gamma):
    """Deprecated stub — Phase 3 uses run_block_dephased (Monte Carlo)."""
    raise NotImplementedError(
        "dephase on a pure state is not defined. "
        "Use run_block_dephased (Monte Carlo) for Phase 3."
    )


# ============================================================
# Diagnostic run
# ============================================================

def main():
    print("== quantum-collapse / Phase 1 ==")
    print()

    sigmas_q, final_state = run_quantum(100)
    print(f"T0 probability after 100 steps: {total_probability(final_state):.10f}  (required 1.0)")

    sig_c = classical_sigmas(100)
    times = list(range(10, 101, 10))
    alpha_c = fit_alpha(times, [sig_c[t - 1] for t in times])
    print(f"T1 classical: alpha = {alpha_c:.4f}  (required ~= 0.5)")
    print(f"   sigma(100) classical = {sig_c[-1]:.4f}")

    alpha_q = fit_alpha(times, [sigmas_q[t - 1] for t in times])
    print(f"T2 Hadamard: alpha = {alpha_q:.4f}  (required ~= 1.0)")
    print(f"   sigma(100) quantum = {sigmas_q[-1]:.4f}")
    print(f"   quantum/classical ratio at 100 = {sigmas_q[-1] / sig_c[-1]:.4f}")


def main_phase2():
    """Quick diagnostic for Phase 2."""
    seqs = {
        'U_H4': ('u1', 'u1', 'u1', 'u1'),
        'U_pal': ('u1', 'u2', 'u2', 'u1'),
        'U_nonpal': ('u1', 'u2', 'u1', 'u2'),
    }
    fit_block = [3, 5, 8, 10, 13, 15, 18, 20, 23, 25]
    fit_elem = [4 * t for t in fit_block]
    print("== quantum-collapse / Phase 2 ==")
    for name, seq in seqs.items():
        sigmas, final = run_block(25, seq)
        alpha = fit_alpha(fit_elem, [sigmas[t - 1] for t in fit_block])
        print(f"{name}: alpha = {alpha:.4f}  sigma(100) = {sigmas[-1]:.4f}  norm = {total_probability(final):.10f}")


if __name__ == "__main__":
    main()
