---
title: "Flagship Projects & Survey Plan"
updated: 2026-12-24
summary: "Comparative roadmap for the five priority paper projects (Section 1.16) plus the experimental analogue bridge (Section 1.13)."
---

# Five Flagship Research Projects (+ Experimental Bridge)

Section 1.16 of `ProblemsActual2.pdf` selects five high-priority projects suitable for original theoretical physics papers. In **Phase 1**, we survey all five evenly (plus Section 1.13 for experimental analogues) before committing to 1–2 primary deep-dive tracks.

## Summary Matrix

| Track | Flagship Project | Primary Methods | Key Open Questions | Link |
|---|---|---|---|---|
| **01** | Massive Dirac field in compactified Rindler spacetime | Abel–Plana, Wightman/Green decomposition, uniform asymptotics | Full $\langle T_{\mu\nu}\rangle_{\text{top}}$ vs. $\alpha_i$, Fulling–Rindler vs. Minkowski, $\lambda_i = L_i/\xi \ll 1$ and $\gg 1$ regimes, sign reversals | [Project 01](/projects/01-rindler-dirac) |
| **02** | Vacuum polarization around topological AdS black holes | Point-splitting, Green-function decomposition, thermal modes | Toroidal vs. planar/spherical horizons, Boulware/HH/Unruh differences, freely falling near-horizon finiteness, AdS thermodynamics | [Project 02](/projects/02-topological-ads-bh) |
| **03** | Dynamical stabilization of extra dimensions | Zeta regularization, heat-kernel, semiclassical Einstein eqs | Stable minima of $V_{\text{eff}}(b_1,\dots,b_p)$ with positive-definite Hessian, anisotropic $T^p$, cosmological backreaction & wormhole stability | [Project 03](/projects/03-dynamical-compactification) |
| **04** | Topological Casimir effect in $f(R) = R + \alpha R^2$ gravity | Heat-kernel expansion, perturbative curvature corrections | Lower-order $\alpha$ corrections vs. GR, scalar vs. Dirac sensitivity, topology-amplified bounds on $\alpha$ | [Project 04](/projects/04-modified-gravity-fR) |
| **05** | Entanglement harvesting in compactified Rindler spacetime | Wightman function, Unruh–DeWitt perturbative density matrix | How $\Delta W_{\text{top}}$ enhances/suppresses harvested negativity across vacua and $\lambda_i = L_i/\xi$ | [Project 05](/projects/05-rindler-entanglement) |
| **06** | Analogue gravitational systems (Graphene / 2D Dirac) | Effective curved Dirac equations, magnetic flux phases | Strain-induced Rindler analogues, persistent currents in nanotubes/nanoribbons, separating topological vs. band-structure finite-size effects | [Project 06](/projects/06-analogue-experiments) |

## Natural Synergies Across Tracks

- **Track 01 ↔ Track 05:** Both rely on the exact topological Wightman function in compactified locally flat Rindler spacetime. Solving Track 01's mode sums feeds directly into Track 05's Unruh–DeWitt detector matrix elements.
- **Track 01 ↔ Track 06:** Quasi-periodic Dirac boundary conditions $\psi(x_i + L_i) = e^{i\alpha_i}\psi(x_i)$ map directly onto Aharonov–Bohm flux and chiral boundary phases in carbon nanotubes and strained graphene.
- **Track 02 ↔ Track 03:** Near-horizon and AdS topological vacuum stresses inform semiclassical backreaction and black-hole / extra-dimensional stability.

## Phase 1 Evaluation Criteria (Used in Q-007)

After completing the 6-step survey rotation (`Q-001` through `Q-006`), we will rank every track on five criteria:
1. **Unresolved novelty** (verified gaps in 2020–2026 arXiv literature).
2. **Analytical tractability** (existence of clean closed-form or integral representations).
3. **Computational verifiability** (ability to independently test derivations numerically in Python).
4. **Conjecture richness** (sharp, falsifiable theoretical hypotheses).
5. **Experimental or observational touchpoints** (graphene analogues, gravity bounds, or quantum-info observables).
