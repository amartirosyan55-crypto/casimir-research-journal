---
id: "C001"
title: "Phase-Driven Sign Reversal Surface for Massive Dirac Fields in Compactified Rindler Spacetime"
track: "01-rindler-dirac"
status: "idea"
created: 2026-12-24
updated: 2026-12-24
summary: "Hypothesis that the topological energy density of a massive Dirac field in compactified Rindler spacetime admits a sharp critical periodicity phase surface where the sign flips, shifted non-trivially by the acceleration ratio L/xi."
---

# Conjecture C001: Phase-Driven Sign Reversal Surface in Compactified Rindler Spacetime

**Track:** `01-rindler-dirac`  
**Status:** `idea` (seeded from `ProblemsActual2.pdf`, Sections 1.2.2–1.2.4 & 1.16)

## Preliminary Statement

Consider a massive Dirac field of mass $m$ in $D$-dimensional locally flat Rindler spacetime with one compactified transverse coordinate $x \sim x + L$ and quasi-periodic boundary condition

$$\psi(x + L) = e^{i\alpha}\psi(x), \qquad \alpha \in [0, 2\pi).$$

In flat Minkowski spacetime, varying $\alpha$ between periodic ($\alpha = 0$) and antiperiodic ($\alpha = \pi$) smoothly interpolates the topological Casimir energy density $\langle T^0{}_0 \rangle_{\text{top}}$ across a sign-reversal point $\alpha_c^{(M)}(mL)$.

**Hypothesis:** In the **Fulling–Rindler vacuum** $|0_R\rangle$, the critical phase $\alpha_c(\lambda, mL)$ where $\langle T^0{}_0 \rangle_{\text{top}} = 0$ acquires a nontrivial dependence on the dimensionless acceleration parameter $\lambda = L/\xi$:

1. For $\lambda \ll 1$ (weak acceleration / far from the Rindler horizon), $\alpha_c(\lambda, mL)$ approaches the Minkowski critical phase $\alpha_c^{(M)}(mL)$ with power-law or exponential corrections controlled by $\lambda$.
2. For $\lambda \gg 1$ (near the Rindler horizon, $\xi \ll L$), the Rindler horizon modification shifts the balance between discrete momentum modes—potentially suppressing or inverting the sign-reversal window compared to Minkowski space.
3. Moreover, there may exist a regime in $(\lambda, mL, \alpha)$ where $\langle T^0{}_0 \rangle_{\text{top}} < 0$ while transverse and compactified principal stresses exhibit opposite signs (anisotropic vacuum stress tensor).

## Falsification & Verification Plan

1. **Literature check (`Q-001`):** Verify whether the exact Fulling–Rindler vs. Minkowski topological $\langle T_{\mu\nu}\rangle_{\text{top}}$ for massive Dirac fields with arbitrary $\alpha$ has already been derived in full, or only partially (e.g., fermionic condensate or massless limit).
2. **Analytical derivation:** Express $\langle T^0{}_0 \rangle_{\text{top}}$ via the generalized Abel–Plana formula in terms of integrals of Macdonald functions $K_{i\omega}(\gamma \xi)$.
3. **Numerical check (`Q-009`):** Evaluate the exact integral representation in Python (`mpmath`/`SciPy`) across a grid of $(mL, \lambda, \alpha)$ to map $\alpha_c(\lambda, mL)$ directly and check whether the sign reversal persists as $\lambda \to \infty$.
4. **Analogue link (`06-analogue-experiments`):** Check whether the critical phase $\alpha_c$ maps onto a flux-driven sign change of vacuum energy/persistent current in a strained carbon nanotube.
