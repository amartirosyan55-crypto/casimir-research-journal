---
title: "01. Topological Casimir Effect for Massive Dirac Fields in Rindler Spacetime"
track: "01-rindler-dirac"
feasibility: "High"
potential: "Very High"
status: "surveying"
updated: 2026-12-24
summary: "Massive Dirac field in locally flat toroidally compactified Rindler spacetime: arbitrary periodicity phases, Fulling–Rindler vs. Minkowski vacua, near-horizon behavior, and energy-density sign reversals."
---

# Project 01: Massive Dirac Fields in Compactified Rindler Spacetime

## Geometry & Setup

Consider the $D$-dimensional locally flat Rindler metric with $p$ spatial coordinates compactified on a torus $T^p$:

$$ds^2 = \xi^2 d\tau^2 - d\xi^2 - \sum_{i=1}^{D-2} dx_i^2, \qquad x_i \sim x_i + L_i \;\;(i = 1, \dots, p).$$

For a massive Dirac field of mass $m$, impose generalized quasi-periodic boundary conditions (spin structures / Aharonov–Bohm phases):

$$\psi(x_i + L_i) = e^{i \alpha_i} \psi(x_i), \qquad \alpha_i \in [0, 2\pi).$$

The natural dimensionless control parameter comparing the compactification scale to the local Rindler acceleration horizon distance $\xi = a^{-1}$ is:

$$\lambda_i = \frac{L_i}{\xi}.$$

## Target Observables

We decompose the renormalized fermionic condensate and energy-momentum tensor as:

$$\langle \bar{\psi}\psi \rangle_{\text{ren}} = \langle \bar{\psi}\psi \rangle_{\text{uncomp}} + \langle \bar{\psi}\psi \rangle_{\text{top}},$$

$$\langle T_{\mu\nu} \rangle_{\text{ren}} = \langle T_{\mu\nu} \rangle_{\text{uncomp}} + \langle T_{\mu\nu} \rangle_{\text{top}},$$

comparing the **Fulling–Rindler vacuum** $|0_R\rangle$, **Minkowski vacuum** $|0_M\rangle$, and thermal Rindler states.

## Phase 1 Literature Baseline (Verified 2026-12-24)

Our Day 01 survey synthesized seven published papers spanning mode-sum/Abel–Plana methods, covariant position-space Green functions, relativistic quantum statistical mechanics, and condensed-matter Dirac analogues to bracket Project 01 and confirm its core open gap:

| Solved Adjacent Problem | Reference | Key Result | What Remains Open for Project 01 |
|---|---|---|---|
| Uncompactified Fulling–Rindler massive Dirac $\langle\bar\psi\psi\rangle$ & $\langle T_{\mu\nu}\rangle$ | Bellucci, Kotanjyan & Saharian, *PRD* 108, 085016 (2023) ([arXiv:2307.12809](https://arxiv.org/abs/2307.12809)) | Stresses are **isotropic**; condensate, energy density, and pressures are all **strictly negative** for $m>0$ | Adding toroidal compactification $T^p$ & twisted phases $\alpha_i$ |
| Accelerating MIT-bag mirror in Fulling–Rindler massive Dirac | Saharian, Grigoryan & Kotanjyan, *PRD* 113, 085014 (2026) ([arXiv:2511.04547](https://arxiv.org/abs/2511.04547)) | Boundary term is positive in RL, negative in RR; **subdominant to uncompactified Rindler term near the horizon** | Replacing physical mirror with global toroidal topology |
| Partially compactified Rindler charged **scalar** vacuum currents | Kotanjyan, Saharian & Setare, *NPB* 980, 115838 (2022) ([arXiv:2109.01140](https://arxiv.org/abs/2109.01140)) | Scalar current periodic in flux, **vanishes on Rindler horizon**, models near-horizon cylindrical BHs | Massive **Dirac** field, fermionic condensate, and full $\langle T_{\mu\nu}\rangle_{\text{top}}$ |
| Compactified locally **AdS** massive Dirac fermionic condensate | Petrosyan, Grigoryan & Saharian, *EPL* 149, 64001 (2025) ([arXiv:2502.01114](https://arxiv.org/abs/2502.01114)) | Topological FC **dominates near the AdS horizon** and decays as a power law for large proper lengths | Locally flat **Rindler** geometry and full $\langle T_{\mu\nu}\rangle_{\text{top}}$ |
| Covariant thermal Dirac $\langle\bar\psi\psi\rangle$ & $\langle T_{\mu\nu}\rangle$ on AdS | Ambruș & Winstanley, *CQG* 34, 145010 (2017) ([arXiv:1704.00614](https://arxiv.org/abs/1704.00614)) | Closed-form bispinor of parallel transport + imaginary-time anti-periodicity (independent of mode sums) | Extending covariant position-space image sums to spatial $T^p$ in Rindler |
| Accelerated Dirac $\langle T_{\mu\nu}\rangle$ via Zubarev density operator | Prokhorov, Teryaev & Zakharov, *PRD* 99, 071901 (2019) ([arXiv:1903.09697](https://arxiv.org/abs/1903.09697)) | Fourth-order acceleration terms cancel thermal energy density identically at $T = T_U = |a|/(2\pi)$ | How spatial compactification $L_i$ & phases $\alpha_i$ deform Unruh cancellation |
| Topologically protected lattice-fermion Casimir effect | Beenakker, *PRR* 6, 023058 (2024) ([arXiv:2402.02477](https://arxiv.org/abs/2402.02477)) | Unpaired Dirac-cone Casimir force survives disorder; Euclidean-action discretization avoids doubling gaps | Connecting continuum topological Dirac Casimir physics to lab/lattice systems |

## Key Strategic Takeaways

1. **Pure topological anisotropy signal:** Because the uncompactified Fulling–Rindler massive Dirac stress tensor is strictly negative and isotropic (`2307.12809`), *any* positive energy density or stress anisotropy in compactified Rindler spacetime is a clean, unambiguous topological effect.
2. **Horizon tension between AdS and Rindler (`C002`):** In compactified AdS (`2502.01114`), the topological fermionic condensate *dominates* near the horizon, whereas in Rindler spacetime both scalar currents (`2109.01140`) and accelerating-mirror boundary terms (`2511.04547`) are suppressed or vanish at $\xi \to 0$. Resolving the near-horizon scaling of $\langle\bar\psi\psi\rangle_{\text{top}}$ and $\langle T_{\mu\nu}\rangle_{\text{top}}$ in compactified Rindler spacetime directly tests whether horizon dominance is a curvature/AdS feature or a universal topological phenomenon.
3. **Direct bridge to Project 02:** Per `arXiv:2109.01140`, partially compactified Rindler spacetime is the exact near-horizon limit of cylindrical/toroidal black holes.

## Survey Checklist (Task Q-001)

- [x] Survey key papers across multiple research groups and formalisms (mode-sum/Abel–Plana, covariant Green functions, Zubarev density operator, and topological lattice fermions).
- [x] Verify what is already solved vs. open for massive Dirac in compactified Rindler spacetime.
- [x] Verify exact 4D Minkowski ($\lambda \to 0$) massive Dirac sign-reversal benchmark in Python (`code/01_flat_dirac_casimir_benchmark.py`).
- [x] Refine Conjecture `C001` and log Conjecture `C002`.
