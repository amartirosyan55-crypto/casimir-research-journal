---
title: "Comment on 'Casimir effect in a weak gravitational field: Schwinger's approach'"
authors: "A. P. C. M. Lima, G. Alencar, R. R. Landim"
year: 2020
arxiv: "2007.05512"
url: "https://arxiv.org/abs/2007.05512"
tracks: ["04-modified-gravity-fR"]
methods: ["heat-kernel", "green-function-decomposition"]
status: "read"
summary: "Critical covariant audit showing that when covariant d'Alembertian eigenfunctions and proper spacetime volume measures are handled consistently in a static weak field, apparent gravitational corrections to the local mean Casimir energy density cancel."
---

# Lima, Alencar & Landim (2020) — Covariant Audit of Weak-Field Casimir Corrections

- **Citation:** A. P. C. M. Lima, G. Alencar, and R. R. Landim (2020) · [arXiv:2007.05512](https://arxiv.org/abs/2007.05512)

## Core Analytical Critique

- Scrutinizes proper-time Hamiltonian tracing in static weak gravitational fields (`arXiv:1903.00512`).
- Demonstrates that constructing eigenfunctions of the **covariant d'Alembertian** with the proper invariant spacetime volume measure cancels putative gravitational shifts to the local mean Casimir energy density when expressed in physical proper quantities (consistent with the equivalence principle at constant potential / uniform acceleration order).

## Impact on Project 04 (Conjectures `C007` & `C008`)

- Establishes a mandatory **equivalence-principle filter** for all $f(R)$ Casimir calculations:
  1. Constant-potential shifts $\mathcal{O}(\Phi_0, \Psi_0)$ vanish identically once written in terms of proper plate separation / proper torus circumference $L_p$ (verified symbolically in `code/04_fR_quadratic_gravity_casimir.py`).
  2. Therefore, genuinely physical **first-order** $f(R)$ signatures must couple directly to **coordinate-invariant local curvature**—specifically the non-vanishing vacuum Ricci scalar $R(r) \propto (GM/\alpha r) e^{-r/\sqrt{6\alpha}}$ induced by the scalaron—or appear in **global quasi-local weight / cosmological backreaction**.
