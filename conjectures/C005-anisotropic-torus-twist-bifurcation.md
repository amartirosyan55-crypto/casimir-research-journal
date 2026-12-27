---
id: "C005"
title: "Spin-Structure-Induced Anisotropic Hierarchy & Pinch Collapse on Flat T^p"
track: "03-dynamical-compactification"
status: "formulated"
created: 2026-12-26
updated: 2026-12-26
summary: "On flat M^4 x T^p with massive periodic Dirac fermions, massless periodic scalars, and Lambda_D > 0, the untwisted Minkowski minimum is both volume- and shape-stable, while an asymmetric twist alpha_j generates a flux-free anisotropic AdS_4 rectangle and triggers pinch collapse of cycle j above alpha_c^(D)(r) < alpha_c^(D) < pi/2."
---

# Conjecture C005: Spin-Structure-Induced Anisotropic Hierarchy & Pinch Collapse on Flat $T^p$

**Track:** `03-dynamical-compactification` (directly extending Day 01's 4D $\alpha_c^{(4D)}$ and Day 02's 3D $\alpha_c^{(3D)}$ benchmarks!)  
**Status:** `formulated` (6D $T^2$ Hessian scan & asymmetric-twist bifurcation verified numerically in `code/03_dynamical_compactification_hessian.py`; general $p \ge 3$ and finite-temperature/flux extensions queued for Phase 2)

## Motivation from Verified Literature & Day 03 Computation

Combining Pontón & Poppitz (`hep-ph/0105021`, `Note 016`), Greene & Levin (`0707.1062`, `Note 017`), and Cui & Ning (`2310.19592`, `Note 019`), a massive periodic Dirac fermion ($n_F, m_F$) paired with a massless periodic scalar ($n_B$) and $\Lambda_D > 0$ breaks scale invariance on flat $T^p$ and lifts the stabilized vacuum from $\text{AdS}_4$ (our exact massless $T^p$ no-go theorem) to Minkowski/$\text{dS}_4$.

In our 6D $T^2$ verification (`code/03_dynamical_compactification_hessian.py`):
1. **Untwisted ($\boldsymbol{\alpha} = \mathbf{0}$) Minkowski stability:** Across UV degree-of-freedom ratios $r = 8 n_F / n_B \in [1.02, 1000]$, the square torus $b_1 = b_2 = b_*$ has **strictly positive** volume and shape Hessian eigenvalues ($H_{\text{shape}}/H_{\text{vol}} \in [1.0947, 1.2354]$) and rises monotonically along the volume-preserving anisotropy slice out to $b_2/b_1 = 20$.
2. **Dimensional scaling of the pure Dirac sign-reversal phase:** Solving $\mathrm{Re}\,\mathrm{Li}_D(e^{i\alpha_c^{(D)}}) = 0$ gives $\alpha_c^{(D)}/\pi \approx 0.46166$ ($D=3$), $0.48067$ ($D=4$), $0.49024$ ($D=5$), and $0.49508$ ($D=6$), approaching $1/2 - 2^{-D}/\pi$.
3. **Asymmetric twist bifurcation ($\alpha_1 = 0, \alpha_2 > 0$, fixed $\Lambda_{6,\text{Mink}}$, $n_B = n_F = 1$):**
   - $\alpha_2 = 0$: square Minkowski minimum ($b_1 = b_2 = 5.60805$, $V = 0$).
   - $\alpha_2 = 0.15\pi$: anisotropic $\text{AdS}_4$ minimum ($b_1 = 5.56568, b_2 = 5.40469, b_2/b_1 = 0.97108, V = -6.414\times 10^{-9}$).
   - $\alpha_2 = 0.25\pi$: anisotropic $\text{AdS}_4$ minimum ($b_1 = 5.46837, b_2 = 4.99489, b_2/b_1 = 0.91342, V = -2.651\times 10^{-8}$).
   - $\alpha_2 = 0.35\pi$: deeper anisotropic $\text{AdS}_4$ minimum ($b_1 \approx 5.16, b_2 \approx 4.12, b_2/b_1 \approx 0.798, V \approx -1.31\times 10^{-7}$), separated by a shrinking barrier from an outer anisotropic $\text{dS}_4$ saddle ($b_1 = 5.95254, b_2 = 9.17007, V = +1.824\times 10^{-8}$, $H_{\text{eigs}} = [-1.087\times 10^{-7}, +4.112\times 10^{-7}]$).
   - $\alpha_2 = 0.42\pi$: strong hierarchy ($b_1 \approx 4.56, b_2 \approx 2.80, b_2/b_1 \approx 0.614, V \approx -1.41\times 10^{-6}$).
   - $\alpha_2 \ge 0.48\pi$: short-distance fermionic repulsion collapses along cycle 2, triggering runaway **anisotropic pinch collapse** ($b_2 \to 0$).

## Conjecture Statement

For a $D = 4+p$-dimensional flat compactification $\mathbb{R}^{1,3} \times T^p$ ($p \ge 2$) with $\Lambda_D > 0$, $n_B$ massless periodic real scalars, and $n_F$ massive periodic Dirac spinors (mass $m_F$) with UV d.o.f. ratio $r \equiv 2^{\lfloor D/2\rfloor} n_F / n_B > 1$:

1. **Untwisted complete moduli stability:** At $\boldsymbol{\alpha} = \mathbf{0}$ and Minkowski uplift $\Lambda_D = \Lambda_{D,\text{Mink}}(r)$, the isotropic torus $b_1 = \dots = b_p = b_*(r)$ is a **global minimum** along all volume-preserving shape directions as well as a local minimum of the full $p \times p$ Hessian (all $p$ canonically normalized squared masses $m_k^2 > 0$).
2. **Flux-free anisotropic hierarchy:** Turning on a single asymmetric phase $\alpha_j \in (0, \alpha_c^{(D)}(r))$ (with $\alpha_{i\neq j} = 0$) continuously shifts the minimum to a **strictly positive-definite anisotropic $\text{AdS}_4$ minimum** with $b_{j,*} < b_{i,*}$ (aspect ratio $b_{j,*}/b_{i,*} \to 0$ as $\alpha_j \to \alpha_c^{(D)}(r)^-$) while simultaneously spawning a metastable-barrier **anisotropic $\text{dS}_4$ saddle** at $b_j > b_i$.
3. **Species-shifted pinch threshold:** There exists a critical twist phase $\alpha_c^{(D)}(r) < \alpha_c^{(D)} < \pi/2$ above which the cycle-$j$ local minimum ceases to exist and cycle $j$ undergoes runaway pinch collapse ($b_j \to 0$), while the remaining $p-1$ cycles stay finite—suggesting a topological mechanism for separating "ultra-small" from "micron-scale" extra dimensions (or diagnosing spin-structure instabilities in Swampland models).

## Falsification & Verification Plan

1. Verify parts 1–3 explicitly for $p = 3$ ($T^3$, $D = 7$) and $p = 2$ with arbitrary **massive** scalars ($m_B > 0$) and multiple fermion masses to determine the exact locus $\alpha_c^{(D)}(r, m_B/m_F)$.
2. Test whether non-rectangular torus **angle/tilt moduli** $\tau_1$ (off-diagonal metric components $g_{ij}$ on $T^2$) remain strictly stabilized ($m_{\tau_1}^2 > 0$) at both the untwisted Minkowski minimum and the twisted anisotropic $\text{AdS}_4$ minimum—a tachyonic $\tau_1$ mode would falsify complete moduli stability!
3. Check whether a tiny $\text{dS}_4$ uplift ($\Lambda_D > \Lambda_{D,\text{Mink}}$) permits a **strictly positive-energy** anisotropic minimum for small $\alpha_j > 0$ before crossing into $\text{AdS}_4$.
