---
title: "05. Entanglement Harvesting in Compactified Rindler Spacetime"
track: "05-rindler-entanglement"
feasibility: "Medium"
potential: "Very High"
status: "survey-queued"
updated: 2026-12-24
summary: "Two Unruh–DeWitt detectors in toroidally compactified Rindler spacetime: how the topological Wightman function modulates harvested entanglement across vacua, acceleration, and separation."
---

# Project 05: Entanglement Harvesting in Compactified Rindler Spacetime

## Physical Setup

Consider two localized Unruh–DeWitt (UDW) particle detectors coupled to a quantum field (scalar or fermionic) in toroidally compactified locally flat Rindler spacetime ($\mathcal{M} = \text{Rindler}_{D-p} \times T^p$).

At leading order in the detector–field coupling $\lambda_D$, the joint two-detector density matrix $\rho_{AB}$ is determined entirely by:
- **Local excitation probabilities** $P_A, P_B$ (controlled by the pullback of the Wightman function $W(x, x')$ along each detector's worldline),
- **Nonlocal correlation term** $X$ (controlled by $W(x_A, x_B)$ between the two detectors).

Decomposing the Wightman function into its uncompactified and topological image-sum pieces,

$$W(x, x') = W_{\text{uncomp}}(x, x') + W_{\text{top}}(x, x'),$$

directly connects local topological vacuum polarization ($\langle \varphi^2 \rangle_{\text{top}}$, $\langle T_{\mu\nu} \rangle_{\text{top}}$) to operational quantum-information observables (concurrence, logarithmic negativity, mutual information).

## Specific Open Questions

1. **Enhancement vs. suppression:** In which regimes of compactification scale $\lambda_i = L_i/\xi$, detector separation, and switching profile does $W_{\text{top}}$ *enhance* vs. *suppress* harvested entanglement?
2. **Vacuum state dependence:** How does entanglement harvesting compare between the Fulling–Rindler vacuum $|0_R\rangle$, Minkowski vacuum $|0_M\rangle$, and thermal states?
3. **Correlation with Casimir energy sign:** Is there a direct operational relationship between sign reversals of $\langle T^0{}_0 \rangle_{\text{top}}$ (or twisted periodicity phases $\alpha_i$) and peaks/nulls in harvested concurrence?
4. **Fermionic UDW detectors:** Extending scalar entanglement harvesting to Dirac fields with generalized spin-structure phases $\alpha_i$.

## Survey Checklist (Task Q-005)

- [ ] Survey arXiv literature on entanglement harvesting in Rindler, AdS, cosmic-string, and toroidally compactified spacetimes (Martín-Martínez, Mann, Henderson, Tjoa, Saharian-adjacent work).
- [ ] Write down exact perturbative concurrence criteria $\mathcal{C}(\rho_{AB}) = 2\max(0, |X| - \sqrt{P_A P_B})$ with explicit topological contributions.
- [ ] Log 1–2 testable conjectures linking topological Casimir signatures to entanglement harvesting.
