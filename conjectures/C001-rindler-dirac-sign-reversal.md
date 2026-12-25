---
id: "C001"
title: "Phase-Driven Sign Reversal Surface for Massive Dirac Fields in Compactified Rindler Spacetime"
track: "01-rindler-dirac"
status: "formulated"
created: 2026-12-24
updated: 2026-12-24
summary: "Hypothesis that the topological energy density of a massive Dirac field in compactified Rindler spacetime admits a sharp critical periodicity phase surface where the sign flips, shifted non-trivially by the acceleration ratio L/xi."
---

# Conjecture C001: Phase-Driven Sign Reversal Surface in Compactified Rindler Spacetime

**Track:** `01-rindler-dirac`  
**Status:** `formulated` (flat $\lambda \to 0$ anchor verified numerically in Python on 2026-12-24)

## Statement

Consider a massive 4-component Dirac field of mass $m$ in $D = 4$ locally flat Rindler spacetime with one compactified transverse coordinate $x \sim x + L$ and quasi-periodic boundary condition

$$\psi(x + L) = e^{i\alpha}\psi(x), \qquad \alpha \in [0, 2\pi),$$

with dimensionless acceleration-to-compactification ratio $\lambda = L / \xi$.

### Verified $\lambda \to 0$ (Minkowski) Anchor

In the zero-acceleration limit $\lambda \to 0$, the exact topological Casimir energy density is

$$\langle T^0{}_0 \rangle_{\text{top}}^{(M)}(m, L, \alpha) = \frac{2 m^2}{\pi^2 L^2} \sum_{n=1}^{\infty} \frac{\cos(n\alpha)}{n^2} K_2(n m L),$$

verified numerically in `code/01_flat_dirac_casimir_benchmark.py` (all assertions passed):

| $mL$ | Critical phase $\alpha_c^{(M)}$ (rad) | $\alpha_c^{(M)} / \pi$ | $\langle T^0{}_0\rangle_{\text{top}}^{(M)}(\alpha=0)\cdot L^4$ |
|---:|---:|---:|---:|
| `0.00` | `1.51007052719` | `0.4806703776` | `+0.4386490845` ($= 2\pi^2/45$) |
| `0.25` | `1.51236119937` | `0.4813995212` | `+0.4296879155` |
| `0.50` | `1.51792307214` | `0.4831699203` | `+0.4075553933` |
| `1.00` | `1.53203021202` | `0.4876603624` | `+0.3437778254` |
| `2.00` | `1.55366943804` | `0.4945483420` | `+0.2093787092` |
| `4.00` | `1.56813404646` | `0.4991525698` | `+0.0565714046` |
| `8.00` | `1.57074303444` | `0.4999830365` | `+0.0024034732` |

The massless exact root follows from $B_4(\alpha/(2\pi)) = 0 \implies \alpha_c^{(M)}(0) = \pi\left(1 - \sqrt{1 - 4/\sqrt{30}}\right) \approx 0.480670\pi$, drifting monotonically upward toward $\pi/2$ as $mL \to \infty$ (where the $n=1$ mode $\cos\alpha\, K_2(mL)$ dominates).

### Conjectured Rindler Deformation ($\lambda > 0$)

In the **Fulling–Rindler vacuum** $|0_R\rangle$:

1. **Critical phase surface $\alpha_c(\lambda, mL)$:** Turning on acceleration ($\lambda = L/\xi > 0$) shifts the critical phase $\alpha_c(\lambda, mL)$ where $\langle T^0{}_0 \rangle_{\text{top}} = 0$ away from the flat band $[0.48067\pi, 0.5\pi)$—with small-$\lambda$ corrections controlled by $\lambda$ and large-$\lambda$ behavior governed by the near-horizon Macdonald-function spectrum.
2. **Pure topological anisotropy:** Because the uncompactified Fulling–Rindler massive Dirac stress tensor (`arXiv:2307.12809`) is strictly negative and **isotropic**, any sign reversal in $\langle T^0{}_0\rangle_{\text{top}}$ or mismatch between compactified ($p_\parallel$) and transverse ($p_\perp$) pressures is an unambiguous topological signal.

## Next Falsification & Verification Steps

1. Derive the exact generalized Abel–Plana integral representation for $\langle T_{\mu\nu}\rangle_{\text{top}}$ in the Fulling–Rindler vacuum combining the Dirac Rindler modes of `arXiv:2307.12809` with the toroidal image-sum structure of `arXiv:2109.01140`.
2. Numerically compute $\alpha_c(\lambda, mL)$ on a $(\lambda, mL)$ grid (`Q-009`) and verify whether $\alpha_c$ stays bounded inside $(0, \pi)$ as $\lambda \to \infty$ or disappears altogether near the horizon.
