---
title: "Problem Taxonomy (Sections 1.1–1.17)"
updated: 2026-12-24
summary: "Structured map of all 14 open research directions, the 3-way vacuum decomposition, and the 8 analytical methods from ProblemsActual2.pdf."
---

# Problem Taxonomy: Casimir Effect in Curved Spacetimes & Nontrivial Topology

Seeded from `sources/ProblemsActual2.pdf` (*Actual research problems in the Casimir effect in gravitational fields and spacetimes with nontrivial topology*).

## Unifying Decomposition

For vacuum expectation values such as $\langle \varphi^2(x)\rangle_{\text{ren}}$, $\langle \bar\psi\psi(x)\rangle_{\text{ren}}$, and $\langle T_{\mu\nu}(x)\rangle_{\text{ren}}$, the brief distinguishes three interacting contributions:

1. **Geometrical contribution:** Vacuum fluctuation shifts induced by local spacetime curvature (or acceleration/horizons).
2. **Topological contribution:** Modifications from nontrivial global spatial topology—such as toroidal compactification $\mathcal{M} = \mathcal{M}_{D-p} \times T^p$ ($x_i \sim x_i + L_i$) or conical identifications.
3. **Boundary contribution:** Modifications from physical boundaries and boundary conditions.

> **Core methodological rule (Section 1.17):** Separate the topological contribution from the uncompactified contribution *before* renormalization whenever the geometry permits:
>
> $$\langle T_{\mu\nu} \rangle_{\text{ren}} = \langle T_{\mu\nu} \rangle_{\text{uncompactified}} + \langle T_{\mu\nu} \rangle_{\text{top}}.$$
>
> Because local UV structure is insensitive to global identifications, $\langle T_{\mu\nu} \rangle_{\text{top}}$ is typically UV-finite directly.

---

## Complete Map of Research Directions (Sections 1.1–1.14)

| Section | Research Direction | Feasibility | Potential | Core Quantities / Questions |
|---|---|---|---|---|
| **1.1** | Curved spacetime with compact dimensions ($\mathcal{M}_{D-p} \times T^p$) | High | Very high | Interplay of curvature & compactification, sign changes, domination of $\langle T_{\mu\nu}\rangle_{\text{top}}$, anisotropic $L_i$, negative energy with positive principal stresses |
| **1.2** | Locally flat Rindler spacetime with toroidal topology | High | Very high | Fulling–Rindler vs. Minkowski vs. thermal vacua; Dirac phases $\psi(x_i+L_i)=e^{i\alpha_i}\psi(x_i)$; dimensionless ratio $\lambda_i = L_i/\xi$; sign changes |
| **1.3** | Black-hole spacetimes with nontrivial topology | Medium | Very high | Schwarzschild, RN, Schwarzschild–AdS, toroidal horizons, black strings/branes; Boulware/HH/Unruh states; freely falling near-horizon finiteness; BH thermodynamics & AdS phases |
| **1.4** | Casimir energy as a gravitational source | Medium | Very high | Semiclassical Einstein equations $G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi G\langle T_{\mu\nu}\rangle_{\text{ren}}$; dynamical stabilization of $b_i(t)$ ($\partial V_{\text{eff}}/\partial b_i=0$, Hessian $>0$); wormhole stability |
| **1.5** | Modified theories of gravity ($f(R) = R + \alpha R^2$) | Medium | High | Curvature + topological corrections to Casimir stresses; whether topology enhances experimental/theoretical sensitivity to $\alpha$ |
| **1.6** | de Sitter & cosmological spacetimes | — | — | Evolving physical length $L_{\text{phys}}(t)=a(t)L$; effective equation of state $w_{\text{top}}(t)=p_{\text{top}}/\rho_{\text{top}}$; effective $\Lambda$; local dS symmetry violation |
| **1.7** | Cosmic-string & global-monopole spacetimes | High | High | Conical deficit $0 \le \phi \le 2\pi/q$ + compact $z \sim z+L$; Dirac stresses, magnetic flux, effective string tension |
| **1.8** | Magnetic fluxes & gauge fields | High | High | Aharonov–Bohm phases $\alpha_i$, persistent vacuum currents along compact dimensions, gravitational modification of flux periodicity, non-Abelian extensions |
| **1.9** | Finite-temperature topological Casimir effect | High | High | Tolman relation $T_{\text{loc}}(x)N(x)=T_0$; thermal Rindler time vs. proper time; temperature-induced sign reversals |
| **1.10** | Electromagnetic fields in curved compactified spacetime | Medium | High | Gauge fixing, physical polarizations, zero modes, global flux sectors, qualitative anisotropy vs. scalar/Dirac |
| **1.11** | Quantum inequalities & energy conditions | Medium | Very high | NEC ($\langle T_{\mu\nu}\rangle k^\mu k^\nu \ge 0$), WEC, DEC violations; local vs. spacetime-averaged bounds; wormhole feasibility |
| **1.12** | Dynamical Casimir effect ($L = L(t)$) | Medium | High | Time-dependent compactification radii $\omega_n(t)$, parametric fermionic/scalar particle creation, energy transfer from geometry |
| **1.13** | Analogue gravitational systems (Graphene / 2D materials) | Medium | High | Strain-induced effective metrics, Rindler analogues, Dirac condensates & persistent currents in nanoribbons/nanotubes; separating topological vs. ordinary finite-size effects |
| **1.14** | Entanglement & Casimir energy in curved spacetime | Medium | Very high | Vacuum entanglement entropy, mutual information, Unruh–DeWitt detector entanglement harvesting via topological Wightman functions |

---

## Key Cross-Cutting Themes

1. **Sign-reversal phase diagrams:** Across Rindler (1.2), cosmic strings (1.7), finite temperature (1.9), and EM fields (1.10), a recurring high-value question is mapping the exact hypersurface in parameter space $(m, L_i, \alpha_i, \xi, T, q)$ where $\langle T^0{}_0\rangle_{\text{top}}$ changes sign.
2. **Horizon behavior & observer frames:** Both Rindler (1.2), AdS (1.1), and black holes (1.3) ask whether topological terms dominate near horizons—and whether static-coordinate divergences remain finite in freely falling frames.
3. **Theory-to-experiment bridges:** Section 1.13 (graphene/2D Dirac materials) and Section 1.5 (constraints on $f(R)$ gravity) provide concrete avenues toward empirical validation.
