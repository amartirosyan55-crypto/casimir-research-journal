---
id: "C004"
title: "Spin-Structure Selection & Z_2 Duality Protection of the Toroidal AdS Black Hole–Soliton Transition"
track: "02-topological-ads-bh"
status: "formulated"
created: 2026-12-25
updated: 2026-12-25
summary: "Periodic/twisted Dirac spin structures (alpha_1 != pi) on the smallest toroidal cycle topologically exclude the Horowitz-Myers AdS soliton, whereas for antiperiodic (pi, pi) boundary conditions exact Euclidean Z_2 duality protects T_c L_1 = 1 while allowing nonzero spin-structure shifts in the latent heat via transverse twists alpha_2."
---

# Conjecture C004: Spin-Structure Selection & $\mathbb{Z}_2$ Duality Protection of the Toroidal AdS BH–Soliton Transition

**Track:** `02-topological-ads-bh` (cross-links `01-rindler-dirac` and `03-dynamical-compactification`)  
**Status:** `formulated` (classical transition, $D=5$ GKP $3/4$ factor, and 3D boundary Dirac $T^3$ duality verified in `code/02_toroidal_ads_bh_analysis.py`)

## Motivation from Verified Literature

- The Horowitz–Myers **AdS soliton** (`arXiv:hep-th/9808079`, `Note 013`) is obtained by double Wick rotation $\tau \leftrightarrow \phi_1$ of the $k=0$ toroidal AdS black hole (`arXiv:hep-th/0101134`, `Note 014`).
- Smoothness of the contractible cycle enforces **antiperiodic** fermion boundary conditions: $\alpha_\tau = \pi$ on the black hole (where $\tau$ contracts at $r = r_h$) and $\alpha_1 = \pi$ on the soliton (where $\phi_1$ contracts at $r = r_0$).
- At the classical $\mathcal{O}(1/G_D)$ level, the canonical transition occurs exactly at $T_c L_1 = 1$ (where $L_1 = \min_i \ell \Phi_i$ is the shortest boundary spatial circumference).

## Conjecture Statement

Consider a massive Dirac field (without chemical potential, background magnetic flux along $\tau$, or rotation) coupled to a $D$-dimensional toroidal ($k=0$) Schwarzschild–AdS black hole competing with the Horowitz–Myers AdS soliton on the Euclidean boundary torus $S^1_\beta \times S^1_{L_1} \times \dots \times S^1_{L_{D-2}}$ with spin-structure phases $(\alpha_\tau = \pi, \alpha_1, \alpha_2, \dots, \alpha_{D-2})$:

1. **Topological exclusion for $\alpha_1 \neq \pi$:** Whenever the Dirac spin structure on the shortest spatial cycle $S^1_{L_1}$ is periodic ($\alpha_1 = 0$, Ramond) or twisted ($\alpha_1 \notin \pi + 2\pi\mathbb{Z}$), the AdS soliton cannot smoothly carry that spin structure; hence the Surya–Schleich–Witt first-order transition to the soliton is **topologically forbidden** (leaving only the toroidal black hole and, for $T \to 0$, extremal/Poincaré AdS with non-negative quantum Casimir shifts for $\alpha_1 < \alpha_c^{(d)}$).
2. **Exact $\mathbb{Z}_2$ duality protection of $T_c L_1 = 1$ at $\alpha_1 = \pi$:** When $\alpha_1 = \pi$ (Neveu–Schwarz on both $\tau$ and $\phi_1$), the Euclidean diffeomorphism swapping $\tau \leftrightarrow \phi_1$ maps the black-hole and soliton geometries **and** spin structures identically onto each other at $\beta = L_1$, even in the presence of arbitrary finite transverse lengths $L_2, \dots, L_{D-2}$ and arbitrary twist phases $\alpha_2, \dots, \alpha_{D-2}$. Therefore, the **one-loop bulk Dirac free-energy shift vanishes identically at $T_c L_1 = 1$** ($\delta T_c = 0$ to all perturbative orders in $\hbar$ respecting $\mathbb{Z}_2$ symmetry!).
3. **Unprotected latent heat & susceptibility:** Although $T_c L_1 = 1$ is protected for $(\alpha_\tau, \alpha_1) = (\pi, \pi)$, the **slope** (entropy jump / latent heat density $\Delta \mathcal{L} = T_c \Delta s = L_1 \bigl(\partial_\beta f_{\text{BH}} - \partial_{L_1} f_{\text{BH}}\bigr)\big|_{\beta=L_1}$) receives a **nonzero $\mathcal{O}(\hbar)$ correction** that depends smoothly on both the Dirac mass $m\ell$ and the transverse phases $\alpha_2, \dots, \alpha_{D-2}$.

## Falsification & Verification Plan

1. Check explicitly whether adding a **bulk magnetic flux** (or nonzero $U(1)$ chemical potential $\mu \neq 0$, or rotating black hole $\Omega \neq 0$) breaks the $\mathbb{Z}_2$ symmetry and generates a nonzero $\delta T_c / T_c = \mathcal{O}(G_D / \ell^{D-2})$ whose sign flips across the Dirac phase $\alpha_2$.
2. Compute the one-loop bulk Dirac determinant on the 4D Euclidean toroidal SAdS BH vs. soliton (or in the $\text{AdS}_3$ BTZ vs. thermal $\text{AdS}_3$ prototype, where exact heat-kernel image sums exist!) to verify both $\Delta F_{\text{1-loop}}(T_c) = 0$ and the nonzero $\alpha_2$-dependent shift in $\Delta s(T_c)$.
3. Verify whether **non-perturbative** spontaneous breaking of the $\mathbb{Z}_2$ symmetry (e.g., fermion bilinear condensation $\langle\bar\psi\psi\rangle \neq 0$ or Robin/chiral boundary-condition mismatch between $\tau$ and $\phi_1$) can shift $T_c L_1 \neq 1$.
