---
title: "Quantum Effects in Kaluza-Klein Theories"
authors: "T. Appelquist, A. Chodos"
year: 1983
arxiv: "doi:10.1103/PhysRevLett.50.141"
url: "https://doi.org/10.1103/PhysRevLett.50.141"
tracks: ["03-dynamical-compactification"]
methods: ["effective-potential", "one-loop-kk", "zeta-regularization"]
status: "read"
summary: "Establishes that one-loop quantum fluctuations of gravity on M^4 x S^1 generate an attractive Casimir potential driving the fifth dimension toward collapse unless counterbalanced by matter fields."
---

# Appelquist & Chodos (1983) — Quantum Effects in Kaluza–Klein Theories

- **Citation:** T. Appelquist and A. Chodos, *Phys. Rev. Lett.* **50**, 141 (1983) · [doi:10.1103/PhysRevLett.50.141](https://doi.org/10.1103/PhysRevLett.50.141)
- **Research Group / Formalism:** Yale University — one-loop effective potential in higher-dimensional Kaluza–Klein (KK) gravity.
- **Companion Foundations:**
  - **Rubin & Roth (1983)**, *Fermions and stability in five-dimensional Kaluza–Klein theory*, *Phys. Lett. B* **127**, 55–60 · [doi:10.1016/0370-2693(83)91626-2](https://doi.org/10.1016/0370-2693(83)91626-2) (and finite-temperature companion *Nucl. Phys. B* **226**, 444–454, [doi:10.1016/0550-3213(83)90111-9](https://doi.org/10.1016/0550-3213(83)90111-9)).
  - **Candelas & Weinberg (1984)**, *Calculation of gauge couplings and compact circumferences from self-consistent dimensional reduction*, *Nucl. Phys. B* **237**, 397–441 · [doi:10.1016/0550-3213(84)90001-4](https://doi.org/10.1016/0550-3213(84)90001-4).

## Physical Setup & Core Result

1. **5D pure KK gravity instability:** Computing the one-loop gravitational vacuum energy on $\mathcal{M}^4 \times S^1$ (circumference $L = 2\pi R$) yields a negative (attractive) Casimir potential scaling as $-c/L^5$ in 5D energy density (or $-c'/L^4$ integrated over $S^1$), causing the extra circle to contract rather than stabilize at a finite radius.
2. **Fermionic counter-balance (Rubin & Roth 1983):** Adding periodic bulk fermions supplies a positive Casimir energy (opposite sign to periodic bosons/gravitons), demonstrating that stabilization depends sensitively on both **spin statistics** and **boundary periodicity** around compact cycles.
3. **Self-consistent spherical compactification (Candelas & Weinberg 1984):** Replacing flat $S^1$ with curved spheres $S^p$ introduces classical internal curvature $R_p > 0$. Candelas & Weinberg showed that self-consistent stable compactifications exist in odd internal dimensions $p = 3 + 4k$ ($p = 3, 7, 11, \dots$) with appropriate scalar/spinor multiplicities, though obtaining weak 4D gauge couplings requires very large bulk matter multiplicities.

## Relevance to Project 03

- Defines the **runaway baseline** for massless fields on flat tori $T^p$ (verified symbolically in `code/03_dynamical_compactification_hessian.py`), clarifying why flat toroidal stabilization requires **either** massive fields (scale-breaking via $m b_i$), bulk/brane localized terms, **or** classical curvature / flux competition.
