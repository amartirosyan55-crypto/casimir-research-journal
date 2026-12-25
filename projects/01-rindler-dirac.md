---
title: "01. Topological Casimir Effect for Massive Dirac Fields in Rindler Spacetime"
track: "01-rindler-dirac"
feasibility: "High"
potential: "Very High"
status: "survey-queued"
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

$$\langle \bar{\psi}\psi \rangle_{\text{ren}} = \langle \bar{\psi}\psi \rangle_{\text{uncompactified}} + \langle \bar{\psi}\psi \rangle_{\text{top}},$$

$$\langle T_{\mu\nu} \rangle_{\text{ren}} = \langle T_{\mu\nu} \rangle_{\text{uncompactified}} + \langle T_{\mu\nu} \rangle_{\text{top}},$$

comparing:
1. **Fulling–Rindler vacuum** $|0_R\rangle$,
2. **Minkowski vacuum** $|0_M\rangle$,
3. **Thermal Rindler state** (distinguishing thermal equilibrium in Rindler time $\tau$ vs. local proper time via Tolman's relation),
4. **Nonzero chemical potential** $\mu \neq 0$ (extension).

## Specific Open Questions

- Explicit integral/series representations for the complete $\langle T_{\mu\nu}\rangle_{\text{top}}$ for massive Dirac fields with arbitrary phases $\alpha_i$ in both $|0_R\rangle$ and $|0_M\rangle$.
- Asymptotic behavior in the **near-horizon / high-acceleration regime** ($\lambda_i \gg 1$, i.e. $\xi \ll L_i$) vs. **weak-acceleration / small-compactification regime** ($\lambda_i \ll 1$, i.e. $\xi \gg L_i$).
- Exact parameter regions where $\langle T^0{}_0 \rangle_{\text{top}}$ **vanishes or changes sign** as a function of $(m, L_i, \alpha_i, \xi, p)$ and vacuum choice.
- Comparison against the 2025 compactified-AdS fermionic condensate benchmark cited in `ProblemsActual2.pdf`.

## Survey Checklist (Task Q-001)

- [ ] Identify existing papers by Saharian, Bellucci, Bezerra de Mello, and collaborators on Rindler and AdS compactified fermionic/scalar vacua.
- [ ] Verify what is already solved for scalar vs. massless Dirac vs. massive Dirac in compactified Rindler spacetime.
- [ ] Record exact mode functions (Macdonald functions $K_{i\omega}(\gamma \xi)$) and Abel–Plana summation conventions.
- [ ] Refine Conjecture `C001` with sharp analytical predictions and numerical test targets.
