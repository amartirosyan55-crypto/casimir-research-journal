---
title: "Conjecture Registry"
updated: 2026-12-29
summary: "Living tracker of theoretical hypotheses, conjectures, analytical derivation status, and numerical or experimental falsification tests."
---

# Conjecture & Hypothesis Registry

Every candidate theoretical result or testable prediction discovered during literature synthesis, derivation, or numerical exploration is logged here with explicit **falsification criteria** and **verification status**.

## Status Lifecycle

`idea` → `formulated` → `numerically-tested` → `analytically-derived` → `literature-checked` (or `refuted` — refuted conjectures are kept transparently as negative results!)

## Active Registry

| ID | Track | Status | Conjecture Summary | Link |
|---|---|---|---|---|
| **C001** | `01-rindler-dirac` | `formulated` | Critical phase-and-acceleration surface $\alpha_c(\lambda, mL)$ separating negative and positive $\langle T^0{}_0\rangle_{\text{top}}$ for massive Dirac fields in compactified Rindler spacetime (flat $\lambda \to 0$ anchor verified in Python) | [C001](/conjectures/c001-rindler-dirac-sign-reversal) |
| **C002** | `01-rindler-dirac` | `formulated` | Near-horizon suppression vs. far-horizon domination in compactified Rindler (opposite to compactified AdS), implying a finite crossover radius $\xi_*(m, L, \alpha)$ where total $\langle T^0{}_0\rangle_{\text{ren}}$ flips sign | [C002](/conjectures/c002-rindler-vs-ads-near-horizon-dichotomy) |
| **C003** | `02-topological-ads-bh` | `formulated` | Exact radial ratio $L_i(r)T_{\text{loc}}(r) = T_H L_{\text{bdy},i}/\sqrt{1-r_h^3/r^3}$ implies Kruskal-finite topological stress-energy in Hartle–Hawking vs. $-\xi^{-D}$ uncompactified domination in Boulware on toroidal AdS BHs | [C003](/conjectures/c003-toroidal-ads-bh-horizon-hierarchy) |
| **C004** | `02-topological-ads-bh` | `formulated` | Spin structures $\alpha_1 \neq \pi$ topologically exclude the Horowitz–Myers AdS soliton; at $(\alpha_\tau, \alpha_1) = (\pi, \pi)$ exact $\mathbb{Z}_2$ Euclidean duality protects $T_c L_1 = 1$ while transverse twists $\alpha_2$ shift the latent heat | [C004](/conjectures/c004-toroidal-ads-bh-spin-structure-duality) |
| **C005** | `03-dynamical-compactification` | `formulated` | On flat $M^4 \times T^p$ with massive periodic Dirac + massless scalar + $\Lambda_D > 0$, the untwisted Minkowski minimum is volume- and shape-stable, while an asymmetric twist $\alpha_j$ creates a flux-free anisotropic AdS$_4$ rectangle and triggers pinch collapse above $\alpha_c^{(D)}(r) < \alpha_c^{(D)} < \pi/2$ | [C005](/conjectures/c005-anisotropic-torus-twist-bifurcation) |
| **C006** | `03-dynamical-compactification` | `formulated` | Unbroken $(t,z)$ boost invariance enforces $T_{kk}^{\parallel} = \rho + p_z = 0$ on any uniform ultrastatic throat regardless of transverse manifold or twist; strict static Casimir wormholes require longitudinal boost breaking (short curved throat, longitudinal BCs, or $\xi \neq \xi_c$) | [C006](/conjectures/c006-casimir-wormhole-boost-obstruction) |
| **C007** | `04-modified-gravity-fR` | `formulated` | Non-vanishing vacuum scalaron Ricci scalar $R_{f(R)}(r) = -(GM/(3\alpha r))e^{-r/\sqrt{6\alpha}}$ induces a first-order $\mathcal{O}(\xi R L_p^2)$ topological Casimir shift for non-conformal scalars that vanishes at leading order for massless 4D Dirac and EM fields | [C007](/conjectures/c007-fr-spin-selective-scalaron-casimir) |
| **C008** | `04-modified-gravity-fR` | `formulated` | Under Eöt-Wash bounds ($\lambda_s \le 50\,\mu\text{m}$), Earth-field Yukawa shifts suffer $e^{-R_\oplus/\lambda_s} < 10^{-10^6}$ suppression; nontrivial topology enhances $\alpha$-sensitivity in curved/cosmological $f(R)$ backgrounds rather than terrestrial weak-field cavities | [C008](/conjectures/c008-fr-yukawa-barrier-vs-cosmological-topology) |
