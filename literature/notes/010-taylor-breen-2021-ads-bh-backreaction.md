---
title: "Semi-Classical Backreaction on Asymptotically Anti-de Sitter Black Holes"
authors: "P. Taylor, C. Breen"
year: 2021
arxiv: "2007.09405"
url: "https://arxiv.org/abs/2007.09405"
tracks: ["02-topological-ads-bh", "04-modified-gravity-fR"]
methods: ["semiclassical-einstein", "dewitt-schwinger", "page-approximation"]
status: "read"
summary: "Solves the reduced-order semiclassical Einstein equations at O(hbar) for asymptotically AdS black holes using Page and modified DeWitt-Schwinger approximations, shifting horizon radius, surface gravity, and minimum temperature."
---

# Taylor & Breen (2021) — Semi-Classical Backreaction on Asymptotically AdS Black Holes

- **Citation:** P. Taylor and C. Breen, *Phys. Rev. D* **103**, 025006 (2021) · [arXiv:2007.09405](https://arxiv.org/abs/2007.09405)
- **Research Group / Formalism:** Dublin QFTCS group (Taylor, Breen, Ottewill) — reduced-order semiclassical Einstein equations sourced by analytical RSET approximations (Page for massless conformal scalars; modified DeWitt–Schwinger for massive scalars).
- **Relevance:** Provides the backreaction workflow needed to turn $\langle T_{\mu\nu}\rangle_{\text{ren}}$ into $\mathcal{O}(\hbar)$ corrections to black-hole thermodynamics, surface gravity, and phase structure in Project 02.

## Physical Setup

- Quantum scalar field on classical asymptotically AdS black hole backgrounds, solving the reduced-order semiclassical Einstein equations at first order in $\hbar$.
- Companion methodology papers from the same group extend exact numerical RSET calculations via mode-sum / extended-coordinate prescriptions to black holes across Hartle–Hawking, Boulware, and Unruh states: Taylor, Breen & Ottewill, *Phys. Rev. D* **106**, 065023 (2022), [arXiv:2201.05174](https://arxiv.org/abs/2201.05174), and Arrechea, Breen, Ottewill & Taylor, *Phys. Rev. D* **108**, 125004 (2023), [arXiv:2307.10307](https://arxiv.org/abs/2307.10307).

## Verified Key Findings (from verified abstract)

1. **Consistent renormalization freedom:** The standard DeWitt–Schwinger approximation for massive fields must be **modified** to carry the proper renormalization freedom required for consistency of the semiclassical Einstein equations.
2. **Thermodynamic & geometric shifts:** Integrates the reduced-order field equations to obtain $\mathcal{O}(\hbar)$ metric corrections, shifts in the event horizon radius, surface gravity, minimum Hawking temperature (for spherical AdS BHs), photon sphere, and quadratic curvature invariants.
3. **Qualitative temperature-profile changes:** Highlights qualitative deviations in the semiclassical black-hole temperature profile relative to classical SAdS.

## Open Gaps Relevant to Project 02

- Uses **local** (Page / DeWitt–Schwinger) approximations that **miss nonlocal topological Casimir contributions** on compactified toroidal horizons ($T^{D-2}$), since local curvature invariants are identical for planar $\mathbb{R}^{D-2}$ and toroidal $T^{D-2}$ horizons!
- Covers **scalar fields** only; massive **Dirac** backreaction (including spin-structure dependence) remains open.
