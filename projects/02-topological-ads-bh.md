---
title: "02. Vacuum Polarization Around Topological AdS Black Holes"
track: "02-topological-ads-bh"
feasibility: "Medium"
potential: "Very High"
status: "baseline-complete"
updated: 2026-12-25
summary: "Baseline survey complete: 7 papers synthesized across Hadamard mode-sum, Euclidean Robin-BC, semiclassical backreaction, Schwinger-DeWitt black-string spinor, AQFT/BTZ, and AdS-soliton formalisms; geometry and Z_2 duality checks verified in Python; Conjectures C003 and C004 formulated."
---

# Project 02: Vacuum Polarization Around Topological AdS Black Holes

## Geometry & Setup

Consider a static $D$-dimensional topological Schwarzschild–AdS black hole (signature $(+,-,-,\dots,-)$, $\hbar = c = k_B = 1$) with metric:

$$ds^2 = f_k(r)\,dt^2 - \frac{dr^2}{f_k(r)} - r^2 d\Sigma_k^2, \qquad f_k(r) = k - \frac{2M}{r^{D-3}} + \frac{r^2}{\ell^2},$$

where $k \in \{+1, 0, -1\}$ labels spherical, planar/toroidal, and hyperbolic horizon cross-sections. For the **toroidal ($k = 0$) horizon**, $d\Sigma_0^2 = \sum_{i=1}^{D-2} d\phi_i^2$ with $\phi_i \sim \phi_i + \Phi_i$ and boundary circle circumferences $L_{\text{bdy},i} = \ell \Phi_i$.

In $D = 4$:
- Horizon at $2M = r_h^3/\ell^2$, surface gravity $\kappa = \frac{3 r_h}{2\ell^2}$, Hawking temperature $T_H = \frac{3 r_h}{4\pi\ell^2}$.
- Kretschmann scalar $K = \frac{24}{\ell^4} + \frac{48 M^2}{r^6}$, giving $K(r_h) = \frac{36}{\ell^4}$ (independent of $r_h$!), and positive specific heat $C = 2S > 0$ (no minimum temperature, unlike $k=+1$ where $T_{\min} = \sqrt{3}/(2\pi\ell)$ at $r_h = \ell/\sqrt{3}$).
- Near-horizon proper distance $\xi \approx \sqrt{2(r-r_h)/\kappa}$ maps directly to **locally flat compactified Rindler** (Project 01) with finite horizon torus lengths $L_i(r_h) = r_h \Phi_i$.

## Verified Literature Baseline (9 Cross-Linked Papers Across 6 Formalisms)

| Formalism / Group | Key Paper(s) | Contribution & What Is Solved |
|---|---|---|
| Mode-sum Hadamard (Sheffield/Dublin) | Morley, Taylor & Winstanley 2018 ([Note 008](/literature/008-morley-taylor-winstanley-2018-topological-bh-vp)) | $\langle\phi^2\rangle_{\text{ren}}$ for massless conformal scalar on 4D $k=+1,0,-1$ SAdS (Hartle–Hawking) |
| Euclidean Robin BCs (Sheffield/Dublin) | Morley, Taylor & Winstanley 2021 ([Note 009](/literature/009-morley-taylor-winstanley-2021-topological-bh-robin)) | Hartle–Hawking $\langle\phi^2\rangle_{\text{ren}}$ with Robin BCs; finite boundary limit universal for all non-Dirichlet BCs |
| Semiclassical backreaction (Dublin) | Taylor & Breen 2021 ([Note 010](/literature/010-taylor-breen-2021-ads-bh-backreaction)); Taylor, Breen & Ottewill 2022 (`2201.05174`); Arrechea et al. 2023 (`2307.10307`) | $\mathcal{O}(\hbar)$ backreaction via Page / modified DeWitt–Schwinger; extended-coordinate RSET across HH, Boulware & Unruh states |
| Schwinger–DeWitt spinors (Havana) | Fernández Piedra & Cabo Montes de Oca 2008 ([Note 011](/literature/011-fernandez-piedra-cabo-2008-black-string-spinor)); scalar companion `0707.0706` | Local $\mathcal{O}(m^{-2})$ massive **Dirac** & scalar $\langle T_{\mu\nu}\rangle_{\text{ren}}$ on static Lemos AdS black strings |
| Algebraic QFT / BTZ (Pavia/Lisbon/Prague) | Bussola, Dappiaggi, Ferreira & Khavkine 2017 ([Note 012](/literature/012-bussola-dappiaggi-ferreira-khavkine-2017-btz-robin)) | Classifies Robin BCs on BTZ; proves bound states obstruct local Hadamard ground states |
| AdS/CFT & Euclidean saddles (UCSB/McGill/UBC) | Horowitz & Myers 1998 ([Note 013](/literature/013-horowitz-myers-1998-ads-soliton-casimir)); Surya, Schleich & Witt 2001 ([Note 014](/literature/014-surya-schleich-witt-2001-flat-ads-phase-transition)) | Smooth AdS soliton (negative Casimir energy, antiperiodic fermions) & first-order BH–soliton transition at $T_c L_1 = 1$ |
| Compactified Rindler bridge (Yerevan/Brazil) | Kotanjyan, Saharian & Setare 2022 ([Note 003](/literature/003-kotanjyan-saharian-setare-2022-compactified-rindler-currents)); Ambruș & Winstanley 2017 ([Note 005](/literature/005-ambrus-winstanley-2017-ads-fermions)) | Charged scalar currents in compactified Rindler mapped to cylindrical BH horizons; covariant AdS fermion Green functions |

## Confirmed Open Gaps

1. **Nonlocal topological $\langle T_{\mu\nu}\rangle_{\text{top}}$ and $\langle\bar\psi\psi\rangle_{\text{top}}$ on 4D/higher-$D$ toroidal AdS black holes ($T^{D-2}$):** Local approximations (DeWitt–Schwinger, Page) are blind to $\Phi_i$ and spin structures $\alpha_i$, while existing topological AdS BH mode-sum papers compute only scalar $\langle\phi^2\rangle_{\text{ren}}$ on non-compact planar/hyperbolic horizons.
2. **State-dependent near-horizon behavior for Dirac fields:** Direct comparison of Hartle–Hawking, Boulware-like, and Unruh-like states on $k=0$ toroidal AdS black holes with arbitrary twist phases $\alpha_i$ remains open.
3. **Spin-structure breaking of the BH–soliton transition:** How bulk massive Dirac fields (with twisted phases $\alpha_2, \dots$ and/or fluxes $\alpha_1 \neq \pi$) alter the latent heat, stability, and existence of the Surya–Schleich–Witt transition has not been computed via full nonlocal bulk mode-sums.

## Active Conjectures & Computational Anchor

- **[C003](/conjectures/c003-toroidal-ads-bh-horizon-hierarchy):** Exact radial ratio $L_i(r) T_{\text{loc}}(r) = T_H L_{\text{bdy},i} / \sqrt{1 - r_h^3/r^3}$ links near-horizon Rindler suppression (`C002`) to finite boundary domination; predicts Kruskal-regular $\langle T^\mu{}_\nu\rangle_{\text{top}}^{(HH)}$ and $-\xi^{-D}$ Boulware domination at $r_h$.
- **[C004](/conjectures/c004-toroidal-ads-bh-spin-structure-duality):** Topological exclusion of the Horowitz–Myers AdS soliton for $\alpha_1 \neq \pi$ and exact $\mathbb{Z}_2$ Euclidean duality protection of $T_c L_1 = 1$ at $(\alpha_\tau, \alpha_1) = (\pi, \pi)$, with unprotected $\alpha_2$-dependent latent-heat shifts.
- **Verification script:** `code/02_toroidal_ads_bh_analysis.py` (`SymPy` + `mpmath`).

## Survey Checklist (Task Q-002)

- [x] Survey arXiv papers on QFT in topological/toroidal AdS black holes, BTZ/planar AdS black holes, and black strings.
- [x] Identify standard Green-function / Hadamard / Schwinger–DeWitt / AQFT / Euclidean-action methods used in AdS black hole backgrounds.
- [x] Catalog solved scalar cases vs. open massive Dirac cases, verify geometry and duality checks in Python, and log Conjectures `C003` & `C004`.
