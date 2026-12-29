---
id: "C007"
title: "Spin-Selective Scalaron Curvature Coupling in Vacuum f(R) = R + alpha R^2 Topological Casimir Energy"
track: "04-modified-gravity-fR"
status: "formulated"
created: 2026-12-29
updated: 2026-12-29
summary: "Outside a spherical source, GR has R=0 identically while f(R)=R+alpha R^2 generates a non-vanishing vacuum Ricci scalar R(r) ~ (GM/(alpha r)) exp(-r/sqrt(6 alpha)), inducing a first-order O(xi R L_p^2) fractional topological Casimir shift for non-conformally coupled scalars that vanishes at leading order for massless 4D Dirac and electromagnetic fields."
---

# Conjecture C007: Spin-Selective Scalaron Signature in Vacuum $f(R) = R + \alpha R^2$ Gravity

**Track:** `04-modified-gravity-fR`  
**Status:** `formulated` (linearized $R(r)$, proper-length equivalence-principle cancellation, and small-mass topological expansion verified in `code/04_fR_quadratic_gravity_casimir.py`)

## Physical Motivation

In weak-field Casimir analyses (`arXiv:1611.06494`, `arXiv:1811.12261`, `arXiv:1903.00512`, `arXiv:2007.05512`), constant-potential shifts $\mathcal{O}(\Phi_0, \Psi_0)$ cancel identically once the local Casimir energy density is expressed in physically measured proper length $L_p = L\sqrt{-g_{zz}}$ (equivalence principle). To separate **genuinely physical modified-gravity signatures** from coordinate artifacts, one must track **coordinate-invariant local curvature**.

In General Relativity, vacuum spacetime outside a static spherical mass $M$ is strictly Ricci-flat ($R_{\text{GR}}(r) = 0$). In metric quadratic gravity $f(R) = R + \alpha R^2$ ($\alpha > 0$, scalaron mass $m_s = (6\alpha)^{-1/2}$), the Yukawa-split potentials $\Phi(r) = -(GM/r)(1 + \tfrac{1}{3}e^{-m_s r})$ and $\Psi(r) = -(GM/r)(1 - \tfrac{1}{3}e^{-m_s r})$ produce a **non-vanishing vacuum Ricci scalar** directly outside the source:

$$R_{f(R)}(r) = -\frac{2 G M m_s^2}{r}\,e^{-m_s r} = -\frac{G M}{3\alpha r}\,e^{-r/\sqrt{6\alpha}} \neq 0$$

(under our standard signature $(+, -, -, -)$ and $R_{bd} = R^a{}_{bad}$, verified symbolically in `code/04_fR_quadratic_gravity_casimir.py`).

## Conjecture Statement

Consider a quantum field on a locally compactified spatial circle $S^1$ of proper circumference $L_p \ll r, m_s^{-1}$ immersed in the weak static vacuum exterior of a mass $M$ in $f(R) = R + \alpha R^2$ gravity:

1. **Equivalence-principle filter:** All constant-potential $\mathcal{O}(\Phi_0, \Psi_0)$ terms cancel identically in local proper observables expressed in terms of $L_p$.
2. **Non-conformal scalar amplification ($\xi \neq 1/6$):** A massless scalar field with curvature coupling $\xi$ acquires an effective local mass-squared $m_{\text{eff}}^2(r) = \xi R_{f(R)}(r)$, shifting its topological energy density at **first order in $GM$**:
   $$\frac{\delta \varepsilon_{\text{top}}^{\text{scalar}}(r)}{\varepsilon_{\text{top}}^{(0)}} = -\frac{15}{4\pi^2}\,\xi\,R_{f(R)}(r)\,L_p^2 + \mathcal{O}\!\left((\xi R L_p^2)^{3/2}\right),$$
   which vanishes identically in GR vacuum ($R_{\text{GR}} = 0$) and grows quadratically with $L_p^2$.
3. **Zero-mode non-analyticity on periodic $S^1$:** For a periodic scalar ($\alpha_{\text{top}} = 0$) when $\xi R_{f(R)}(r) > 0$, the zero mode generates a non-analytic $\mathcal{O}((\xi R)^{3/2}/L_p)$ term that is absent for twisted phases ($\alpha_{\text{top}} \neq 0$) and absent for antiperiodic Dirac fermions.
4. **Spin-selective suppression for massless Dirac & EM fields:** Because massless 4D Dirac and electromagnetic fields are conformally invariant (no free $\xi R$ coupling), they exhibit **no** $\mathcal{O}(R L_p^2)$ vacuum shift in $f(R)$ gravity; their leading curvature shifts enter only via mass terms ($m^2 R$ for massive Dirac) or tidal Weyl / $\mathcal{O}(R^2)$ invariants.

## Falsification & Verification Plan

1. Compute the full local heat-kernel / Schwinger–DeWitt expansion of $\langle T_{\mu\nu}\rangle_{\text{top}}$ on $M_3 \times S^1$ in an exact background with $R \neq 0$ and $C_{\mu\nu\rho\sigma} \neq 0$ to check whether the conformal-improvement term in $T_{\mu\nu}$ shifts the coefficient $-\frac{15}{4\pi^2}\xi$ to $-\frac{15}{4\pi^2}(\xi - \tfrac{1}{6})$.
2. Explicitly verify the massless 4D Dirac Lichnerowicz operator $\not\!\nabla^2 = \nabla^2 + \tfrac{1}{4}R$ cancellation in the conformally related static weak-field metric.
