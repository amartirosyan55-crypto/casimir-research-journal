---
title: "Phase Transitions for Flat AdS Black Holes"
authors: "S. Surya, K. Schleich, D. M. Witt"
year: 2001
arxiv: "hep-th/0101134"
url: "https://arxiv.org/abs/hep-th/0101134"
tracks: ["02-topological-ads-bh"]
methods: ["euclidean-action", "black-hole-thermodynamics"]
status: "read"
summary: "Demonstrates a Hawking-Page-like first-order phase transition between Ricci-flat (toroidal) AdS black holes and the thermal AdS soliton, dual to confinement-deconfinement in the boundary gauge theory."
---

# Surya, Schleich & Witt (2001) — Phase Transitions for Flat AdS Black Holes

- **Citation:** S. Surya, K. Schleich, and D. M. Witt, *Phys. Rev. Lett.* **86**, 5231 (2001) · [arXiv:hep-th/0101134](https://arxiv.org/abs/hep-th/0101134)
- **Research Group / Formalism:** UBC / Euclidean quantum gravity — gravitational free-energy comparison of competing asymptotically locally AdS saddle points.
- **Relevance:** Establishes the classical thermodynamic phase transition between the **toroidal AdS black hole** ($k=0$) and the **Horowitz–Myers AdS soliton** (`Note 013`), directly framing Open Question 3 of Project 02.

## Physical Setup

- Ricci-flat (planar/toroidal) asymptotically AdS black holes in equilibrium at temperature $T$ with compactified spatial torus $T^{D-2}$, compared in the canonical ensemble against the thermal **AdS soliton** (`arXiv:hep-th/9808079`) sharing the same conformal boundary geometry.

## Verified Key Findings (from verified abstract & metadata)

1. **Thermal background role:** Identifies the Horowitz–Myers AdS soliton—rather than global or Poincaré AdS—as the proper ground-state thermal background for flat/toroidal AdS black holes.
2. **Horizon-area-dependent transition:** Shows that flat (toroidal) AdS black holes undergo a **Hawking–Page-like phase transition** governed jointly by temperature $T$ and the compactification scale (horizon area parameter).
3. **Holographic interpretation:** Via AdS/CFT, the transition between the toroidal black hole and the AdS soliton corresponds to a **confinement–deconfinement phase transition** in the dual large-$N$ gauge theory.

## Connection to Project 02 (`code/02_toroidal_ads_bh_analysis.py`)

- In our Python verification script (`code/02_toroidal_ads_bh_analysis.py`), we confirm explicitly that for $D = 4, 5, 6$ the classical transition occurs at $T_c L_1 = 1$ (where $L_1$ is the smallest boundary circle circumference), and verify the exact $D=5$ strong-vs-weak coupling factor of $3/4$ against free $\mathcal{N}=4$ SYM on $S^1_{L_1}$.
- **Open quantum question:** How do bulk **topological Casimir energies** (especially for massive Dirac fields with twisted phases $\alpha_i$ on the non-contractible cycles) modify the latent heat, susceptibility, and existence of this transition?
