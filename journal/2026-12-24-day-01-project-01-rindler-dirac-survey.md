---
title: "Day 01: Project 01 Baseline Survey — Massive Dirac Fields in Compactified Rindler Spacetime"
date: 2026-12-24
summary: "Triangulated four verified arXiv papers bracketing Project 01 (including the exact 2025 compactified-AdS benchmark arXiv:2502.01114), confirmed the core open gap, verified the 4D flat-space Dirac sign-reversal anchor in Python, and formulated Conjecture C002."
track: "01-rindler-dirac"
tags: ["rindler", "dirac", "ads", "literature", "benchmark", "conjectures"]
---

# Day 01: Project 01 Survey — Massive Dirac Fields in Compactified Rindler Spacetime

Completed **Task `Q-001`**, opening our balanced Phase 1 survey across the five flagship projects.

## 1. Literature Triangulation (4 Verified Papers)

Searching arXiv identified the exact 2025 benchmark mentioned on page 2 of `ProblemsActual2.pdf` alongside three closely linked papers by the Saharian–Bellucci–Kotanjyan–Setare lineage:

1. **Petrosyan, Grigoryan & Saharian (2025)** — [arXiv:2502.01114](https://arxiv.org/abs/2502.01114) (*EPL* 149, 64001): Exact 2025 compactified-AdS fermionic condensate paper. Proves $\langle\bar\psi\psi\rangle_{\text{top}}$ vanishes on the AdS boundary, **dominates near the AdS horizon**, is periodic in magnetic flux, and decays as a power law (even for $m > 0$) at large proper compactification lengths. ([Reading Note 001](/literature/001-petrosyan-grigoryan-saharian-2025-ads-fc))
2. **Bellucci, Kotanjyan & Saharian (2023)** — [arXiv:2307.12809](https://arxiv.org/abs/2307.12809) (*PRD* 108, 085016): Solves the **uncompactified** Fulling–Rindler massive Dirac vacuum. Key finding: $\langle\bar\psi\psi\rangle$, energy density, and pressures are **all strictly negative and isotropic** for $m > 0$. ([Reading Note 002](/literature/002-bellucci-kotanjyan-saharian-2023-rindler-dirac))
3. **Kotanjyan, Saharian & Setare (2022)** — [arXiv:2109.01140](https://arxiv.org/abs/2109.01140) (*NPB* 980, 115838): Solves partially compactified Rindler spacetime for **charged scalar vacuum currents** only. Shows currents vanish on the Rindler horizon and maps compactified Rindler directly onto the **near-horizon limit of cylindrical/toroidal black holes**. ([Reading Note 003](/literature/003-kotanjyan-saharian-setare-2022-compactified-rindler-currents))
4. **Saharian, Grigoryan & Kotanjyan (2025/2026)** — [arXiv:2511.04547](https://arxiv.org/abs/2511.04547) (*PRD* 113, 085014): Solves the **boundary** (accelerating MIT-bag mirror) counterpart for massive Dirac fields in Fulling–Rindler. Boundary-induced energy density is positive in RL, negative in RR, and **subdominant to the uncompactified Rindler term near the horizon**. ([Reading Note 004](/literature/004-saharian-grigoryan-kotanjyan-2025-rindler-mirror-dirac))

### Independent Non-Saharian Cross-Check References

To cross-check across independent formalisms and research communities, we also added three references outside the Saharian lineage:

5. **Ambruș & Winstanley (2017)** — [arXiv:1704.00614](https://arxiv.org/abs/1704.00614) (*CQG* 34, 145010): Position-space covariant bispinor-of-parallel-transport derivation of vacuum and thermal Dirac condensates and $\langle T_{\mu\nu}\rangle$ on AdS without explicit mode summation. ([Reading Note 005](/literature/005-ambrus-winstanley-2017-ads-fermions))
6. **Prokhorov, Teryaev & Zakharov (2019)** — [arXiv:1903.09697](https://arxiv.org/abs/1903.09697) (*PRD* 99, 071901): Independent quantum-statistical derivation of accelerated Dirac $\langle T_{\mu\nu}\rangle$ via the relativistic Zubarev density operator, proving exact cancellation at $T = T_U = |a|/(2\pi)$. ([Reading Note 006](/literature/006-prokhorov-teryaev-zakharov-2019-zubarev-unruh-fermions))
7. **Beenakker (2024)** — [arXiv:2402.02477](https://arxiv.org/abs/2402.02477) (*PRR* 6, 023058): Disorder-robust, topologically protected Casimir force for unpaired lattice Dirac cones using Euclidean-action discretization (bridging Track 01 and Track 06). ([Reading Note 007](/literature/007-beenakker-2024-topological-lattice-fermion-casimir))

### Confirmed Open Gap

None of these papers computes the **complete topological fermionic condensate $\langle\bar\psi\psi\rangle_{\text{top}}$ and energy-momentum tensor $\langle T_{\mu\nu}\rangle_{\text{top}}$ for a massive Dirac field in toroidally compactified Rindler spacetime** with general quasi-periodicity phases $\alpha_i$, comparing Fulling–Rindler vs. Minkowski vacua.

## 2. Numerical Benchmark Verified (`code/01_flat_dirac_casimir_benchmark.py`)

To anchor Conjecture `C001` in the zero-acceleration limit ($\lambda = L/\xi \to 0$), we wrote and ran a reproducible `mpmath` verification script for the 4D Minkowski massive Dirac topological energy density on $\mathbb{R}^{1,2}\times S^1$:

$$\langle T^0{}_0 \rangle_{\text{top}}^{(M)}(m, L, \alpha) = \frac{2 m^2}{\pi^2 L^2} \sum_{n=1}^{\infty} \frac{\cos(n\alpha)}{n^2} K_2(n m L).$$

All benchmark assertions passed:
- Exact massless limits verified: $+2\pi^2/(45 L^4) \approx +0.438649/L^4$ (periodic, $\alpha=0$) and $-7\pi^2/(180 L^4) \approx -0.383818/L^4$ (antiperiodic, $\alpha=\pi$).
- Exact massless critical sign-reversal phase: $\alpha_c^{(M)}(0) = \pi\left(1 - \sqrt{1 - 4/\sqrt{30}}\right) \approx 0.480670\pi$, drifting monotonically to $\pi/2$ as $mL \to \infty$ (e.g. $0.487660\pi$ at $mL = 1$, $0.499153\pi$ at $mL = 4$).

## 3. New Conjecture Logged: `C002`

Triangulating `arXiv:2502.01114` (AdS topological domination near horizon) against `arXiv:2109.01140` and `arXiv:2511.04547` (Rindler horizon suppression) yielded **[Conjecture C002](/conjectures/c002-rindler-vs-ads-near-horizon-dichotomy)**: because the proper transverse compactification length $L$ remains constant at the Rindler horizon (unlike AdS where $L_{\text{prop}} \to 0$), $\langle T_{\mu\nu}\rangle_{\text{top}}$ should be **subdominant** near $\xi \to 0$ yet **dominant** at large $\xi \gg L$, predicting a finite **sign-reversal crossover radius $\xi_*(m, L, \alpha)$** for periodic/weakly twisted Dirac phases ($\alpha < \alpha_c$).

## Up Next (Task `Q-002`)

Proceed evenly across the Phase 1 survey to **Project 02: Vacuum polarization around topological AdS black holes**—which now connects directly back to Project 01 via the near-horizon cylindrical black-hole bridge in `arXiv:2109.01140`.
