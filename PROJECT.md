# quantum-collapse — Project Description

## Purpose

Standalone audit of symmetry-breaking effects in discrete-time quantum walks.
Not a continuation of any prior project. No external dependencies.

## Note on the name

"quantum-collapse" refers to the *research question*, not to an established
result. The name is a question, not a conclusion.

## Central question

Does breaking the palindromic ordering of a single quantum-walk step
cause the walk to collapse from ballistic (`α ≈ 1.0`) to classical
(`α ≈ 0.5`) propagation?

## Scope

**In scope:**
- 1D discrete-time quantum walk
- 2D coin (Hadamard, H·Z)
- Three symmetry-breaking variants:
  - `U_pal` (palindromic)
  - `U_nonpal` (non-palindromic reordering)
  - `U_H4` (safety check)
- Observable: position spread `σ(t)`
- Exponent `α = d log σ / d log t`

**Out of scope:**
- 2D/3D lattices
- Noise channels (Phase 3, later)
- Hardware implementation
- Multi-particle
- Physical interpretation beyond `α` classification

## Phases

See `README.md` and `PROTOCOL.md`.

## Not claimed

- Continuation of any prior project
- Physical or scientific conclusion before Phase 2 completes
- Generalization to 2D/3D or noisy channels
- Equivalence with any published result

## Dependencies

Python standard library only: `math`, `cmath`, `random`.
No NumPy, no SciPy, no Qiskit, no internet.

## Design principles

1. **Protocol** before execution
2. **One variable at a time** — never combine two symmetry breaks
3. **Numerical reference** for every test
4. **Fail loudly** — if a safety check fails, stop
5. **No post-hoc threshold changes**

## DOI

Reserved: [10.5281/zenodo.25736294](https://doi.org/10.5281/zenodo.25736294)

## Author

Samir Baladi
