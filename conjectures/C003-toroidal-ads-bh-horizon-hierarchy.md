---
id: "C003"
title: "Horizon-Scale Ratio & State-Dependent Topological Hierarchy for Toroidal AdS Black Holes"
track: "02-topological-ads-bh"
status: "formulated"
created: 2026-12-25
updated: 2026-12-25
summary: "In D-dimensional toroidal Schwarzschild-AdS black holes, L_i(r) T_loc(r) diverges as L_i(r_h)/(2 pi xi) near the horizon and saturates to T_H L_{bdy,i} at infinity, implying finite freely-falling topological stress-energy in Hartle-Hawking vs. uncompactified -xi^{-D} domination in Boulware."
---

# Conjecture C003: Near-Horizon Regularity & State-Dependent Hierarchy on Toroidal AdS Black Holes

**Track:** `02-topological-ads-bh` (direct continuation of Track `01` and [Conjecture C002](/conjectures/c002-rindler-vs-ads-near-horizon-dichotomy))  
**Status:** `formulated` (kinematic ratio verified symbolically in `code/02_toroidal_ads_bh_analysis.py`; full bulk mode-sum pending Phase 2)

## Motivation from Verified Literature & Day 02 Derivation

For a 4D toroidal ($k=0$) Schwarzschild–AdS black hole with metric $ds^2 = f_0(r)\,dt^2 - f_0(r)^{-1} dr^2 - r^2(d\phi_1^2 + d\phi_2^2)$, $f_0(r) = (r^2/\ell^2)(1 - r_h^3/r^3)$, and $\phi_i \sim \phi_i + \Phi_i$, the proper compactification length $L_i(r) = r \Phi_i$ and local Tolman temperature $T_{\text{loc}}(r) = T_H / \sqrt{f_0(r)}$ satisfy an exact radial cancellation:

$$L_i(r)\,T_{\text{loc}}(r) = \frac{T_H L_{\text{bdy},i}}{\sqrt{1 - r_h^3/r^3}}, \qquad L_{\text{bdy},i} \equiv \ell \Phi_i, \qquad T_H = \frac{3 r_h}{4\pi \ell^2}.$$

- Near the horizon ($r \to r_h^+$, proper distance $\xi \approx \sqrt{2(r-r_h)/\kappa}$), $L_i(r) T_{\text{loc}}(r) \sim L_i(r_h)/(2\pi\xi) \to \infty$, matching locally flat Rindler spacetime (`arXiv:2109.01140`, `Note 003`).
- Near the conformal boundary ($r \to \infty$), $L_i(r) T_{\text{loc}}(r) \to T_H L_{\text{bdy},i}$ (finite and $r$-independent!), unlike **pure Poincaré AdS** (`arXiv:2502.01114`, `Note 001`) where $T_{\text{loc}} = 0$ and $L_{\text{prop}} \to 0$ at the Poincaré horizon.
- Local Schwinger–DeWitt calculations on Lemos black strings (`arXiv:0707.0708`, `Note 011`) miss all global $\Phi_i$ and spin-structure dependence, while Robin-BC studies on topological AdS black holes (`arXiv:2010.01562`, `Note 009`) show finite universal asymptotic limits for non-Dirichlet boundary conditions.

## Conjecture Statement

For a massive scalar or Dirac field on a $D$-dimensional toroidal Schwarzschild–AdS black hole ($k = 0$, $D \ge 4$) with compactification lengths $L_{\text{bdy},i} = \ell \Phi_i$ and quasi-periodicity phases $\alpha_i$:

1. **Hartle–Hawking state ($T = T_H$):** Because thermal fluctuations at $T_{\text{loc}}(r)$ cancel the local Rindler divergence while $L_i(r_h) = r_h \Phi_i > 0$ stays finite, the purely **topological** contribution $\langle T^\mu{}_\nu\rangle_{\text{top}}^{(HH)} \equiv \langle T^\mu{}_\nu\rangle_{T^{D-2}}^{(HH)} - \langle T^\mu{}_\nu\rangle_{\mathbb{R}^{D-2}}^{(HH)}$ is **regular at $r = r_h$ in freely falling (Kruskal) frames**, obeying $\langle T^t{}_t\rangle_{\text{top}}^{(HH)} - \langle T^r{}_r\rangle_{\text{top}}^{(HH)} = \mathcal{O}(f_0(r))$ as $r \to r_h^+$, with horizon amplitude controlled by $L_i(r_h)^{-D}$ (and spin-structure phases $\alpha_i$ for Dirac fields) rather than diverging.
2. **Boulware-like state ($T = 0$):** As $r \to r_h^+$, the **uncompactified** vacuum polarization dominates as $-\xi^{-D}$ (reproducing `C002` in the Rindler limit), while $\langle T^\mu{}_\nu\rangle_{\text{top}}^{(B)}$ remains strictly subdominant at the horizon yet dominates the **asymptotic AdS region** ($r \gg r_h$) whenever $L_{\text{bdy},i}$ is small compared to $\ell$ (for massive fields in the positive-energy phase window $\alpha_i < \alpha_c$).
3. **Finite boundary ratio control:** In the Hartle–Hawking state for $T_H L_{\text{bdy},i} \ll 1$, $\langle T^\mu{}_\nu\rangle_{\text{top}}^{(HH)}$ dominates over thermal-bath terms throughout $r \gg r_h$ (and flips sign as a function of $\alpha_i$ for Dirac fields, generalizing `C001`).

## Falsification & Verification Plan

1. Verify numerically via mode-sum / extended-coordinate Hadamard subtraction (`arXiv:1808.04386`, `arXiv:2201.05174`) on the 4D $k=0$ SAdS background that $\bigl(\langle T^t{}_t\rangle_{\text{top}}^{(HH)} - \langle T^r{}_r\rangle_{\text{top}}^{(HH)}\bigr)/f_0(r)$ approaches a finite constant as $r \to r_h^+$.
2. Check whether the pure Dirac topological term can diverge logarithmically or as a negative power of $\xi$ on the horizon for special resonant phases $\alpha_i$ (which would falsify part 1).
3. Test the cross-over between the local Schwinger–DeWitt $\mathcal{O}(m^{-2})$ term (`arXiv:0707.0708`) and the nonlocal topological Casimir term as a function of $m L_i(r_h)$ and $r_h / \ell$.
