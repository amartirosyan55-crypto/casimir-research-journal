---
title: "Casimir Energy and Radius Stabilization in Five and Six Dimensional Orbifolds"
authors: "E. Pontón, E. Poppitz"
year: 2001
arxiv: "hep-ph/0105021"
url: "https://arxiv.org/abs/hep-ph/0105021"
tracks: ["03-dynamical-compactification"]
methods: ["effective-potential", "orbifold-casimir", "radion-stabilization"]
status: "read"
summary: "Shows that combinations of massless and massive bulk fields on 5D S^1/Z_2 and 6D T^2/Z_k orbifolds generate Casimir effective potentials that stabilize both radius and shape moduli with vanishing 4D cosmological constant."
---

# Pontón & Poppitz (2001) — Casimir Stabilization on 5D and 6D Orbifolds

- **Citation:** E. Pontón and E. Poppitz, *JHEP* **06** (2001) 019 · [arXiv:hep-ph/0105021](https://arxiv.org/abs/hep-ph/0105021)
- **Research Group / Formalism:** Yale / University of Toronto — one-loop Casimir effective potentials on higher-dimensional orbifolds with bulk gravity, massive/massless matter, and brane-localized kinetic terms.

## Key Verified Findings

1. **Moduli stabilization from mass hierarchy:** On $S^1/\mathbb{Z}_2$ (5D) and $T^2/\mathbb{Z}_k$ (6D), combining **massless and massive bulk fields** with appropriate periodicities/parities breaks scale invariance in the one-loop Casimir energy, producing effective potentials with local minima stabilizing both the **volume (radius)** and **shape modulus** of the extra dimensions, tunable to zero 4D cosmological constant.
2. **Brane-localized kinetic terms:** In 5D orbifolds, kinetic terms localized at the fixed points materially modify the KK spectrum and play an important role in radius stabilization whenever they are not small.
3. **Phenomenological trade-off:** Applying the mechanism to a 5D supersymmetric electroweak symmetry-breaking model yields a repulsive Casimir energy from minimal matter content; achieving a stable radius with $\Lambda_4 = 0$ then requires a positive bulk cosmological constant $\Lambda_D > 0$ plus negative brane-tension counterterms.

## Relevance to Project 03

- Directly motivates our Python test in `code/03_dynamical_compactification_hessian.py`: checking how mixing **massive vs. massless** fields of opposite Casimir signs creates stationary points on $S^1$ and anisotropic $T^2$, and testing whether the **shape modulus** of an un-orbifolded flat $T^2$ remains stable (positive Hessian) or develops a saddle instability.
