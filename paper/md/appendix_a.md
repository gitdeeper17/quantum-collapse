# Appendices {-}

## Appendix A: Symbols {-}

**Table S1.** Symbols used in the paper.

| Symbol | Meaning |
|---|---|
| $x$, $c$ | position on $\mathbb{Z}$ and coin value in $\{0,1\}$ |
| $H$, $Z$ | Hadamard coin and coin phase flip $\mathrm{diag}(1,-1)$ |
| $S$ | conditional shift, coin 0 to $x-1$, coin 1 to $x+1$ |
| $U_1$, $U_2$ | elementary steps $S\cdot H$ and $S\cdot(H\cdot Z)$ |
| $U_{H4}$, $U_{\mathrm{pal}}$, $U_{\mathrm{nonpal}}$ | four-step blocks of Table 1 |
| $T$ | total elementary steps, 100 (25 blocks) |
| $\sigma(t)$ | standard deviation of position at step $t$ |
| $\alpha$ | exponent in $\sigma\propto t^{\alpha}$ |
| $v$ | amplitude measure $\sigma(100)/100$ |
| $\gamma$ | dephasing probability per block |
| $N$ | number of Monte Carlo trajectories |
| $B(k)$, $\theta_\pm(k)$ | block unitary in momentum space and its eigenphases |

## Appendix B: Complete reported numbers {-}

**Table S2.** Exponent, half-width of the reported interval (normal approximation) and amplitude in each Phase 3 cell.

| $\gamma$ | Protocol | $\alpha$ | CI95 (reported) | $v$ |
|---|---|---|---|---|
| 0.05 | $U_{H4}$ | 0.9587 | $\pm0.0065$ | 0.3976 |
| 0.05 | $U_{\mathrm{pal}}$ | 0.8140 | $\pm0.0100$ | 0.1359 |
| 0.05 | $U_{\mathrm{nonpal}}$ | 0.9522 | $\pm0.0051$ | 0.3027 |
| 0.1 | $U_{H4}$ | 0.8936 | $\pm0.0139$ | 0.3443 |
| 0.1 | $U_{\mathrm{pal}}$ | 0.7223 | $\pm0.0199$ | 0.1124 |
| 0.1 | $U_{\mathrm{nonpal}}$ | 0.9122 | $\pm0.0117$ | 0.2791 |
| 0.2 | $U_{H4}$ | 0.7976 | $\pm0.0126$ | 0.2762 |
| 0.2 | $U_{\mathrm{pal}}$ | 0.5889 | $\pm0.0110$ | 0.0869 |
| 0.2 | $U_{\mathrm{nonpal}}$ | 0.8691 | $\pm0.0054$ | 0.2509 |
| 0.3 | $U_{H4}$ | 0.7410 | $\pm0.0068$ | 0.2367 |
| 0.3 | $U_{\mathrm{pal}}$ | 0.5126 | $\pm0.0061$ | 0.0748 |
| 0.3 | $U_{\mathrm{nonpal}}$ | 0.8475 | $\pm0.0053$ | 0.2342 |
| 0.5 | $U_{H4}$ | 0.7131 | $\pm0.0095$ | 0.2021 |
| 0.5 | $U_{\mathrm{pal}}$ | 0.4746 | $\pm0.0133$ | 0.0724 |
| 0.5 | $U_{\mathrm{nonpal}}$ | 0.8463 | $\pm0.0045$ | 0.2203 |

**Table S3.** Differences between consecutive $\gamma$ values for $U_{\mathrm{pal}}$ (derived from the reported exponents).

| Interval | $\Delta\alpha$ |
|---|---|
| $\gamma=0\to0.05$ | $-0.1387$ |
| $0.05\to0.1$ | $-0.0917$ |
| $0.1\to0.2$ | $-0.1334$ |
| $0.2\to0.3$ | $-0.0763$ |
| $0.3\to0.5$ | $-0.0380$ |

The decline per unit of $\gamma$ is largest at the weakest dephasing: $-2.77$ per unit between $\gamma=0$ and $0.05$, $-1.83$ between $0.05$ and $0.1$, $-1.33$ between $0.1$ and $0.2$, $-0.76$ between $0.2$ and $0.3$, and $-0.19$ between $0.3$ and $0.5$ (derived). The curve is convex, with no sign of a sharp threshold. The largest drop per interval is the first, $-0.1387$ over only $0.05$ in $\gamma$; the drop of $-0.1334$ between $0.1$ and $0.2$, which the source reports as the fastest, is the second largest and spans an interval twice as wide as the first two.

## Appendix C: Outline of the re-implementation {-}

The following outline defines the independent re-implementation used in Section 7. It uses array arithmetic and is given to make the derived checks reproducible.

```
state psi[traj, coin, site]   # sites -T-1 .. T+1
psi[:, 0, 0] = psi[:, 1, 0] = 1/sqrt(2)
H(p):  a = (p0 + p1)/sqrt(2);  b = (p0 - p1)/sqrt(2)
Z(p):  p1 = -p1
S(p):  new0[x] = p0[x+1];  new1[x] = p1[x-1]
U1 = S o H            # H first, then shift
U2 = S o H o Z        # Z first, then H, then shift
block(seq):  apply the factors of the product from right to left
after each block:  flip = (rand(traj) < gamma);  p1[flip] *= -1
sigma(b) = std of mean_traj |psi|^2 summed over coin, after block b
alpha = slope of log sigma versus log(4 b) over b in {3,5,8,10,13,15,18,20,23,25}
```

## Appendix D: The two readings of $U_2$ {-}

The product $H\cdot Z$ can be read with $Z$ acting first or $H$ acting first. The Phase 2 exponent of the palindromic block distinguishes them: $0.9527$ when $Z$ acts first (the reading that reproduces the reported value) and $0.9478$ when $H$ acts first (derived). The Hadamard block does not contain $U_2$ and is unaffected, and the non-palindromic block gives $1.0069$ in both readings. The protocol text should therefore state the order explicitly. The effect is small, and it is the only detail of the written definitions that changed a reported digit.

## Appendix E: Closing checklist {-}

**Table S4.** Checklist of the mandatory elements of the protocol.

| Element | Status |
|---|---|
| Thresholds fixed before execution | yes |
| Safety check $\alpha_{H4}\in[0.95,1.05]$ | passed (1.0144) |
| $\gamma=0$ restores Phase 2 | passed, exact |
| Seeds fixed | 12345, 54321, 99999 |
| No post hoc threshold change | none made |
| Derived analyses separated from frozen results | yes (Section 7) |

## Appendix F: Spread at every block, $\gamma=0$ {-}

**Table S5.** Position spread $\sigma$ after each block for the three protocols at $\gamma=0$ (derived, independent re-implementation; the entries at $t=100$ are the Phase 2 values).

| Block | Steps $t$ | $U_{H4}$ | $U_{\mathrm{pal}}$ | $U_{\mathrm{nonpal}}$ |
|---|---|---|---|---|
| 1 | 4 | 1.658 | 1.658 | 1.658 |
| 2 | 8 | 3.450 | 1.694 | 2.726 |
| 3 | 12 | 5.259 | 2.433 | 4.014 |
| 4 | 16 | 7.074 | 3.086 | 5.476 |
| 5 | 20 | 8.891 | 3.853 | 6.725 |
| 6 | 24 | 10.708 | 4.395 | 8.082 |
| 7 | 28 | 12.527 | 5.242 | 9.516 |
| 8 | 32 | 14.346 | 5.891 | 10.794 |
| 9 | 36 | 16.165 | 6.594 | 12.162 |
| 10 | 40 | 17.985 | 7.328 | 13.582 |
| 11 | 44 | 19.804 | 8.072 | 14.874 |
| 12 | 48 | 21.624 | 8.723 | 16.246 |
| 13 | 52 | 23.444 | 9.507 | 17.658 |
| 14 | 56 | 25.264 | 10.206 | 18.958 |
| 15 | 60 | 27.084 | 10.911 | 20.331 |
| 16 | 64 | 28.904 | 11.650 | 21.738 |
| 17 | 68 | 30.724 | 12.388 | 23.044 |
| 18 | 72 | 32.544 | 13.065 | 24.416 |
| 19 | 76 | 34.364 | 13.830 | 25.820 |
| 20 | 80 | 36.184 | 14.543 | 27.130 |
| 21 | 84 | 38.004 | 15.249 | 28.503 |
| 22 | 88 | 39.824 | 15.988 | 29.903 |
| 23 | 92 | 41.645 | 16.724 | 31.217 |
| 24 | 96 | 43.465 | 17.413 | 32.589 |
| 25 | 100 | 45.285 | 18.169 | 33.987 |

The table makes the early transient of the palindromic block visible. Its spread is nearly unchanged between the first and second block ($1.658$ to $1.694$) and then grows at the ballistic rate. The three protocols have the same spread after the first block ($1.658$) and separate afterwards.

## Appendix G: Band-structure construction {-}

For $\gamma=0$ each elementary step is translation invariant. In momentum space the shift is $S(k)=\mathrm{diag}(e^{-ik},e^{ik})$, so that $U_1(k)=S(k)H$ and $U_2(k)=S(k)HZ$. A block is the ordered product $B(k)=\prod_j U_{s_j}(k)$ over its sequence $s$, with the rightmost factor acting first. $B(k)$ is a $2\times2$ unitary with eigenphases $\theta_\pm(k)$ and eigenvectors $\phi_\pm(k)$. For a nondegenerate band the group velocity per block is $u_\pm(k)=i\langle\phi_\pm|B^\dagger\partial_kB|\phi_\pm\rangle=-\theta_\pm'(k)$ with the Fourier sign used here. For an initial state localized at the origin with coin state $\chi=(|0\rangle+|1\rangle)/\sqrt2$, the weight of band $\pm$ at wave number $k$ is $w_\pm(k)=|\langle\phi_\pm(k)|\chi\rangle|^2$, and the long-time moments per elementary step are
$$\mu=\frac14\int\frac{dk}{2\pi}\sum_\pm w_\pm u_\pm,\qquad \frac{\sigma_\infty^2}{t^2}=\frac1{16}\int\frac{dk}{2\pi}\sum_\pm w_\pm u_\pm^2-\mu^2 .$$
The factor $1/4$ converts from blocks to elementary steps. The values in Table 18 were obtained by evaluating these integrals on a grid of 20000 wave numbers. For the Hadamard block the drift is $1-1/\sqrt2=0.2929$, the known first moment of the Hadamard walk for this initial state.

The nondegeneracy assumption fails at isolated wave numbers where $\theta_+=\theta_-$ (the crossings visible in Figure 15 for the Hadamard and non-palindromic blocks). These points have measure zero and do not affect the integrals.

## Appendix H: Between-seed spread of the re-computed exponents {-}

**Table S6.** Standard deviation over the three frozen seeds of the re-computed exponent in each cell (derived; compare with the reported half-widths of Table 9).

| Protocol | $\gamma=0.05$ | $0.1$ | $0.2$ | $0.3$ | $0.5$ |
|---|---|---|---|---|---|
| $U_{H4}$ | 0.0020 | 0.0132 | 0.0056 | 0.0043 | 0.0101 |
| $U_{\mathrm{pal}}$ | 0.0029 | 0.0183 | 0.0049 | 0.0067 | 0.0107 |
| $U_{\mathrm{nonpal}}$ | 0.0033 | 0.0070 | 0.0040 | 0.0017 | 0.0019 |

The between-seed spread of the re-computed values is of the same order as that implied by the reported half-widths (for example $0.0067$ for $U_{\mathrm{pal}}$ at $\gamma=0.3$ against $0.0054$ in the source), which supports the view that the Monte Carlo cells are statistically consistent with one another.

## Appendix I: Glossary {-}

**Table S7.** Terms used in the paper.

| Term | Meaning in this paper |
|---|---|
| Ballistic | spread $\sigma\propto t$, exponent $\alpha\approx1$ |
| Diffusive, classical | spread $\sigma\propto t^{1/2}$, exponent $\alpha\approx0.5$ |
| QUANTUM, TRANSITIONAL, CLASSICAL | labels of the frozen exponent intervals $[0.95,1.05]$, $(0.55,0.95)$, $[0.45,0.55]$ |
| Palindromic | a block whose factor sequence is unchanged by reversal |
| Block | four consecutive elementary steps; the unit at which dephasing is applied |
| Dephasing event | application of $Z$ to the coin, uniformly in position, after a block, with probability $\gamma$ |
| Trajectory | one coherent run with its own random sequence of dephasing events |
| Trajectory-averaged distribution | mean over trajectories of the position probabilities |
| Amplitude $v$ | $\sigma(100)/100$, a diagnostic without thresholds |
| Frozen | fixed before execution and not changed afterwards |
| Derived | computed after the frozen runs, from the reported tables or an independent re-implementation |
| Window | the set of block values used in the log-log regression for $\alpha$ |

The terms QUANTUM and CLASSICAL are labels for exponent intervals. They are not statements about the physical origin of the propagation, and CLASSICAL does not imply equality with the unbiased classical walk (Section 7.4).
