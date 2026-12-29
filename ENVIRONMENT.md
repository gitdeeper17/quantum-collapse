# Environment

**Project:** quantum-collapse
**Version:** 0.2

## Python

Python >= 3.10 (tested on 3.13 in Termux).

## Dependencies

Python standard library only:
- `math`
- `cmath`

No external packages. No NumPy, no SciPy, no Qiskit, no internet.

## Frozen protocol constants

### Phase 1

- Lattice: 1D, open (dict-based, no boundaries)
- `T = 100` steps
- Initial state: `|x=0⟩ ⊗ (|0⟩ + |1⟩)/√2`
- `α = d log σ / d log t`
- Fit window: `t = 10, 20, ..., 100`

### Phase 2

- Lattice: 1D, open (dict-based, no boundaries)
- `T = 100` elementary steps = 25 blocks of 4
- Initial state: `|x=0⟩ ⊗ (|0⟩ + |1⟩)/√2`
- `α = d log σ / d log t_elem`
- Fit window (blocks): `[3, 5, 8, 10, 13, 15, 18, 20, 23, 25]`

## Special notes

- Phase 1: CLOSED — 8/8 tests passed
- Phase 2: COMPLETE — 3/3 protocols QUANTUM
- Phase 3: NOT STARTED — reserved (dephase)
- Phase 4: NOT STARTED — reserved (paper)
