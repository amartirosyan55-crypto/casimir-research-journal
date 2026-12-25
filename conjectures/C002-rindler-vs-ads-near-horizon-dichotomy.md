---
id: "C002"
title: "Near-Horizon Suppression vs. Domination Dichotomy: Compactified Rindler vs. Compactified AdS Dirac Vacua"
track: "01-rindler-dirac"
status: "formulated"
created: 2026-12-24
updated: 2026-12-24
summary: "Unlike compactified AdS (where the topological fermionic condensate dominates near the horizon), the topological Dirac energy-momentum tensor in locally flat Rindler spacetime is predicted to be subdominant to the uncompactified Rindler term as xi -> 0."
---

# Conjecture C002: Near-Horizon Dichotomy Between Compactified Rindler and Compactified AdS

**Track:** `01-rindler-dirac` (with direct bridge to `02-topological-ads-bh`)  
**Status:** `formulated` (emerged from Day 01 literature triangulation)

## Motivation from Verified Literature

Triangulating three recent results exposes a striking physical tension:

1. **Compactified locally AdS (`arXiv:2502.01114`, 2025):** The topological fermionic condensate $\langle\bar\psi\psi\rangle_{\text{top}}$ *dominates* the total condensate near the AdS Poincaré horizon (because the proper compactification length $L_{\text{prop}}(z) = (a/z)L$ shrinks to zero at the AdS horizon $z \to \infty$!).
2. **Partially compactified Rindler scalar currents (`arXiv:2109.01140`, 2022):** In locally flat Rindler spacetime ($ds^2 = \xi^2 d\tau^2 - d\xi^2 - dx_\perp^2$), the proper transverse compactification length $L$ stays **constant** as $\xi \to 0$, while the local Unruh temperature $T_U = (2\pi\xi)^{-1}$ diverges—and the scalar vacuum current vanishes on the Rindler horizon.
3. **Accelerating mirror in Fulling–Rindler (`arXiv:2511.04547`, 2025/2026):** The uncompactified Fulling–Rindler Dirac vacuum energy diverges as $\xi \to 0$ (scaling as $-\xi^{-D}$) and dominates over boundary-induced terms near the horizon.

## Conjecture Statement

For a massive Dirac field in $D$-dimensional locally flat Rindler spacetime with $p$ toroidally compactified transverse coordinates ($x_i \sim x_i + L_i$) and arbitrary phases $\alpha_i$:

1. **Near-horizon hierarchy ($\lambda_i = L_i/\xi \gg 1$):** Unlike compactified AdS, $\langle T_{\mu\nu} \rangle_{\text{top}}$ and $\langle \bar\psi\psi \rangle_{\text{top}}$ remain **strictly subdominant** to $\langle T_{\mu\nu} \rangle_{\text{uncomp}}$ (which scales as $\sim -\xi^{-D}$) as $\xi \to 0$, because the proper transverse circumference $L_i$ does not red-shift to zero at the Rindler horizon.
2. **Opposite far-from-horizon hierarchy ($\lambda_i \ll 1$):** Far from the Rindler horizon ($\xi \gg L_i$), $\langle T_{\mu\nu}\rangle_{\text{uncomp}}$ decays rapidly (exponentially for $m\xi \gg 1$ or as $\xi^{-D}$ for $m=0$), so **$\langle T_{\mu\nu}\rangle_{\text{top}}$ dominates** and drives a global sign reversal of the total energy density $\langle T^0{}_0\rangle_{\text{ren}}$ whenever $\alpha_i$ lies in the positive-energy window ($\alpha < \alpha_c^{(M)}(mL)$).
3. **Crossover radius $\xi_*$:** Consequently, for periodic or weakly twisted Dirac phases ($\alpha < \alpha_c$), the total Fulling–Rindler energy density $\langle T^0{}_0 \rangle_{\text{ren}}$ must cross zero at a finite proper distance $\xi_*(m, L, \alpha)$ from the Rindler horizon—being **negative near the horizon** ($\xi < \xi_*$) and **positive far from the horizon** ($\xi > \xi_*$).

## Falsification & Verification Plan

1. Derive the exact topological integral representation of $\langle\bar\psi\psi\rangle_{\text{top}}$ and $\langle T_{\mu\nu}\rangle_{\text{top}}$ in the Fulling–Rindler vacuum using the mode functions of `arXiv:2307.12809` and the Abel–Plana image sum of `arXiv:2109.01140`.
2. Extract the rigorous $\xi \to 0$ ($\lambda \to \infty$) asymptotic scaling via uniform asymptotics of $K_{i\omega}(\gamma \xi)$.
3. Check numerically in Python whether a real zero-crossing surface $\xi_*(m, L, \alpha)$ exists for $\alpha = 0$ and how it maps onto the near-horizon region of toroidal black holes (Track 02).
