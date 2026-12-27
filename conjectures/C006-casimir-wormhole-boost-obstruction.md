---
id: "C006"
title: "Lorentz-Boost Obstruction & Symmetry-Breaking Criterion for Static Casimir Wormholes"
track: "03-dynamical-compactification"
status: "formulated"
created: 2026-12-26
updated: 2026-12-26
summary: "In any static ultrastatic wormhole throat with local (t, z) Lorentz boost invariance, vacuum stress satisfies T_kk = rho + p_z = 0 along throat-parallel null rays regardless of transverse topology (generalizing Butcher 2014); strict static self-stabilization therefore requires breaking longitudinal boost symmetry via curvature, massive longitudinal boundary conditions, or non-minimal coupling."
---

# Conjecture C006: Lorentz-Boost Obstruction for Static Casimir Wormholes

**Track:** `03-dynamical-compactification` (connecting Casimir wormhole stability with Section 1.11 energy conditions)  
**Status:** `formulated` (flat parallel-plate & ultrastatic Morris–Thorne/Garattini identities verified symbolically in `code/03_dynamical_compactification_hessian.py`; curved twisted-Dirac throat check queued for Phase 2)

## Motivation from Verified Literature & Day 03 Audit

- **Ford & Roman (1996)** (`gr-qc/9510071`, `Note 020`) proved worldline Quantum Energy Inequalities restrict sustained negative energy to radial bands far thinner than a macroscopic wormhole throat.
- **Butcher (2014)** (`1405.1283`, `Note 021`) computed the exact renormalized scalar Casimir stress tensor on a long ultrastatic throat via Abel–Plana summation and Pauli–Villars regularization, discovering that although $\langle T_{\mu\nu}\rangle_{\text{ren}}$ is negative for timelike observers and most null rays, **it vanishes precisely along null rays directed parallel to the throat**, preventing strict static self-stabilization.
- **Garattini (2019)** (`1907.03623`, `Note 022`) inserted the flat parallel-plate profile $\rho(r) = -\pi^2/(720 r^4)$ and $p_r = \omega \rho$ into the Morris–Thorne equations, finding mathematical solutions valid "in principle, not in practice." Our symbolic audit (`code/03_dynamical_compactification_hessian.py`) confirmed two exact identities:
  1. For $\Phi = 0$ with $b(r) = r_0 - r_1 + r_1 r_0/r$ ($r_1 = \pi^3 G/(90 r_0)$), matching the true parallel-plate value $\omega = 3$ forces $r_0 = \sqrt{\pi^3/30}\,\ell_P \approx 1.017\,\ell_P$ (strictly Planckian!).
  2. For flat parallel plates, $T_{\mu\nu} = (\pi^2/720 a^4)\,\mathrm{diag}(-1, +1, +1, -3)$, giving $T_{kk}^{\perp} = -4c < 0$ normal to the plates yet **$T_{kk}^{\parallel} = \rho + p_\parallel = 0$ identically** along plate-parallel null rays.

## Conjecture Statement

For any static, horizonless, ultrastatic product throat region locally isometric to $\mathbb{R}^{1,1}_{t,z} \times \mathcal{K}_{D-2}$ (for **any** compact transverse manifold $\mathcal{K}_{D-2}$—including $S^2$, flat $T^2$, or higher-dimensional twisted tori—and **any** free scalar, Dirac, or gauge field in its Lorentz-invariant vacuum state, even with arbitrary twisted phases $\alpha_i$ on $\mathcal{K}_{D-2}$):

1. **Exact boost obstruction:** Unbroken $(1+1)$D Lorentz boost invariance in the $(t, z)$ plane forces $\langle T^t{}_t\rangle_{\text{ren}} = \langle T^z{}_z\rangle_{\text{ren}}$ (i.e., $p_z = -\rho$), so the null contraction along throat-parallel rays vanishes identically: $T_{\mu\nu} k^\mu k^\nu = \rho + p_z = 0$—independent of field mass, spin, multiplicity, or transverse spin structure $\alpha_i$.
2. **Insufficient thermal cure:** Adding a finite temperature $T > 0$ breaks $(t, z)$ boost invariance but contributes strictly *positive* radiation enthalpy ($\rho_T + p_{z,T} > 0$), worsening rather than curing the parallel null-ray shortfall.
3. **Necessary symmetry-breaking criterion:** Achieving $T_{\mu\nu} k^\mu k^\nu < 0$ along throat-parallel null rays purely from Casimir vacuum energy requires **explicit longitudinal $(t, z)$-boost breaking**—specifically, nontrivial longitudinal throat curvature ($r = r(z)$ varying on scale $L_z \sim r_0$), non-minimal curvature coupling $\xi \neq \xi_c$ combined with longitudinal gradients, or twisted/bounded longitudinal boundary conditions (finite-length Casimir plates along $z$, where $p_z \neq -\rho$). Even then, whether a self-consistent macroscopic throat satisfies worldline QEIs without collapsing remains open.

## Falsification & Verification Plan

1. Check directly whether a massive **Dirac** field on $\mathbb{R}^{1,1}_{t,z} \times S^2$ or $\mathbb{R}^{1,1}_{t,z} \times T^2$ with twisted fluxes satisfies $\rho + p_z = 0$ identically (testing part 1; any nonzero deviation in a strictly translation-invariant throat would falsify part 1).
2. Evaluate $\rho + p_z$ for a short-throat geometry ($L_z \lesssim r_0$) or curved flare profile $r(z) = \sqrt{r_0^2 + z^2}$ with conformal vs. minimal scalar and massive Dirac fields using the mode-sum/Abel–Plana formalism of Track `01` to test whether longitudinal curvature drives $T_{kk}^{\parallel} < 0$.
3. Audit any candidate $T_{kk}^{\parallel} < 0$ configuration against the curved-spacetime Ford–Roman quantum inequality (`gr-qc/9510071`).
