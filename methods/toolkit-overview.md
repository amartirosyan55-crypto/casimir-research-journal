---
title: "Analytical & Computational Toolkit Overview"
updated: 2026-12-24
summary: "Reference map of the 8 core QFT-in-curved-spacetime analytical methods from Section 1.17 paired with Python symbolic and high-precision numerical verification workflows."
---

# Analytical & Computational Toolkit

Section 1.17 of `ProblemsActual2.pdf` identifies eight complementary analytical techniques that recur across all five flagship projects. Every derivation in this repository aims to pair these analytical methods with **reproducible Python verification scripts** (`SymPy`, `mpmath`, `SciPy`) stored in `code/`.

## The Eight Core Analytical Methods

| Method | Primary Role in This Program | Flagship Tracks |
|---|---|---|
| **Abel–Plana summation formula** | Extracts finite topological contributions $\langle \cdots \rangle_{\text{top}}$ from discrete momentum sums over compact dimensions $T^p$, including generalized twisted-phase forms ($\alpha_i \neq 0$) | `01`, `05`, `06` |
| **Generalized zeta-function regularization** | Computes renormalized global Casimir energies and effective potentials $V_{\text{eff}}(b_1,\dots,b_p)$ in curved and toroidal geometries | `03`, `04` |
| **Heat-kernel expansion** | Isolates UV divergences and local Schwinger–DeWitt curvature corrections (essential in $f(R)$ and curved compactified backgrounds) | `02`, `03`, `04` |
| **Point-splitting renormalization** | Evaluates local vacuum expectation values $\langle\varphi^2(x)\rangle_{\text{ren}}$ and $\langle T_{\mu\nu}(x)\rangle_{\text{ren}}$ via Hadamard subtraction | `01`, `02`, `04` |
| **Wightman-function method** | Direct bridge from mode sums to local vacuum polarization and Unruh–DeWitt particle detector response / entanglement harvesting | `01`, `02`, `05` |
| **Uniform asymptotic expansions** | Controls Bessel/Macdonald functions $K_{i\omega}(\gamma\xi)$ in near-horizon ($\xi \to 0$) and large-mass ($mL \gg 1$) regimes | `01`, `02`, `05` |
| **Green-function decomposition** | Splits propagators into uncompactified + topological image/contour pieces *before* renormalization | `01`–`06` |
| **Semiclassical Einstein equations** | Couples $\langle T_{\mu\nu}\rangle_{\text{ren}}$ back onto geometry for radion stabilization, cosmology, and wormholes | `03`, `04` |

## Standard Conventions Used Across This Knowledge Base

Unless explicitly stated otherwise in a specific note:

- **Metric signature:** Mostly minus, $(+, -, -, \dots, -)$, matching `ProblemsActual2.pdf`.
- **Units:** Natural units $\hbar = c = k_B = 1$ (restored explicitly when computing numerical constraints on $\alpha$ or graphene observables).
- **Topological subtraction:** Always express observables as
  $$\langle \mathcal{O} \rangle_{\text{ren}} = \langle \mathcal{O} \rangle_{\text{uncomp}} + \langle \mathcal{O} \rangle_{\text{top}},$$
  and verify that $\langle \mathcal{O} \rangle_{\text{top}} \to 0$ smoothly in the decompactification limit $L_i \to \infty$ (and matches flat-space Minkowski Casimir benchmarks as curvature/acceleration $\to 0$).
