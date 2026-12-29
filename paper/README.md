# Paper — quantum-collapse

**Status:** IN PROGRESS
**Date:** 2026-12-29

---

## Structure

```

paper/
├── PAPER.md                    # Main draft (overview + summary)
├── README.md                   # This file
├── refs.md                     # References
└── sections/
├── s1_question.md          # Central question
├── s2_protocol.md          # Protocol (Phase 1–3)
├── s3_phase1.md            # Phase 1 results
├── s4_phase2.md            # Phase 2 results
├── s5_phase3.md            # Phase 3 results (γ sweep)
├── s6_discussion.md        # Discussion
└── s7_conclusion.md        # Conclusion + limitations

```

---

## Reading order

1. `PAPER.md` — overview and summary
2. `sections/s1_question.md` → `s7_conclusion.md` — full content
3. `refs.md` — references

---

## Status

| Section | Status |
|---|---|
| Abstract | ⏸️ TO WRITE |
| s1_question | ⏸️ TO WRITE |
| s2_protocol | ⏸️ TO WRITE |
| s3_phase1 | ⏸️ TO WRITE |
| s4_phase2 | ⏸️ TO WRITE |
| s5_phase3 | ⏸️ TO WRITE |
| s6_discussion | ⏸️ TO WRITE |
| s7_conclusion | ⏸️ TO WRITE |
| refs | ⏸️ TO WRITE |

---

## Principles

1. **Results first, interpretation second.**
2. **No claim beyond the frozen protocol.**
3. **Caveats stated explicitly.**
4. **No post-hoc threshold changes.**
5. **Reproducible: all numbers from `tests/` runs.**

---

## Data sources

All numbers in the paper come from:

- `tests/test_baseline.py` — Phase 1
- `tests/test_swap.py` — Phase 2
- `tests/test_dephase.py` — Phase 3 (initial)
- `tests/test_sensitivity.py` — Sensitivity 1 (N & seeds)
- `tests/test_sensitivity_gamma.py` — Sensitivity 2 (γ sweep)

**Records:**
- `records/phase1_results.md`
- `records/phase2_results.md`
- `records/phase3_results.md`
- `records/phase3_gamma_sweep.md`
