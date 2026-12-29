---
title: "Day 04: Project 04 Baseline Survey — Topological Casimir Effect in Modified Gravity f(R)"
date: 2026-12-29
summary: "Synthesized six verified literature clusters across five groups on weak-field and one-loop f(R) = R + alpha R^2 Casimir physics, verified the non-vanishing vacuum scalaron Ricci scalar and equivalence-principle cancellation in SymPy/mpmath, and formulated Conjectures C007 and C008."
track: "04-modified-gravity-fR"
tags: ["modified-gravity", "fR-gravity", "scalaron", "casimir", "literature", "conjectures"]
---

# Day 04: Project 04 Baseline Survey — Modified Gravity $f(R) = R + \alpha R^2$

Completed **Task `Q-004`** (catching up from Monday Dec 28, bringing Phase 1 to **`4 / 6` baseline surveys complete**).

## 1. Literature Baseline Across Five Formalisms (`Notes 023`–`028`)

1. **Weak-field Extended & Quadratic Gravity:** Lambiase, Stabile & Stabile (*PRD* 95, 084019, 2017 · [arXiv:1611.06494](https://arxiv.org/abs/1611.06494)) and Buoninfante, Lambiase, Petruzziello & Stabile (*EPJC* 79, 41, 2019 · [arXiv:1811.12261](https://arxiv.org/abs/1811.12261)) analyze parallel-plate scalar Casimir cavities in weak-field $f(R)$ and general quadratic gravity, finding lower-order perturbative shifts than GR. ([Note 023](/literature/023-lambiase-stabile-stabile-2017-etg-casimir), [Note 024](/literature/024-buoninfante-lambiase-petruzziello-stabile-2019-quadratic-gravity-casimir))
2. **Schwinger Proper-Time & Vacuum Buoyancy:** Sorge (*CQG* 36, 235006, 2019 · [arXiv:1903.00512](https://arxiv.org/abs/1903.00512); *CQG* 38, 025003, 2021 · [arXiv:2011.10991](https://arxiv.org/abs/2011.10991)) evaluates weak-field Casimir shifts via proper-time methods and Tolman quasi-local vacuum buoyancy. ([Note 025](/literature/025-sorge-2019-2021-weak-gravity-schwinger-buoyancy))
3. **Covariant Equivalence-Principle Audit:** Lima, Alencar & Landim ([arXiv:2007.05512](https://arxiv.org/abs/2007.05512)) critique weak-field proper-time tracing, showing that covariant d'Alembertian eigenfunctions and proper invariant measures cancel apparent constant-potential shifts in local Casimir energy density. ([Note 026](/literature/026-lima-alencar-landim-2020-comment-weak-gravity-casimir))
4. **Fermi-Coordinate EM Baseline & Archimedes:** Bimonte, Calloni, Esposito & Rosa ([arXiv:hep-th/0610226](https://arxiv.org/abs/hep-th/0610226), [hep-th/0703062](https://arxiv.org/abs/hep-th/0703062)) and Calloni et al. ([arXiv:1409.6974](https://arxiv.org/abs/1409.6974)) establish the coordinate-clean Fermi-frame electromagnetic $\langle T_{\mu\nu}\rangle_{\text{ren}}$ in weak gravity and the Archimedes vacuum-weighing roadmap. ([Note 027](/literature/027-bimonte-calloni-esposito-rosa-archimedes-weak-gravity))
5. **One-Loop Zeta-Regularized Curved $f(R)$:** Cognola, Elizalde, Nojiri, Odintsov & Zerbini (*JCAP* 02, 010, 2005 · [arXiv:hep-th/0501096](https://arxiv.org/abs/hep-th/0501096)) compute the off-shell one-loop zeta effective action for $f(R)$ gravity in de Sitter space, tracking scalaron stability beyond weak-field screening. ([Note 028](/literature/028-cognola-elizalde-nojiri-odintsov-zerbini-2005-one-loop-fR))

## 2. Symbolic & Numerical Verification (`code/04_fR_quadratic_gravity_casimir.py`)

Using `SymPy` and `mpmath` (signature $(+,-,-,-)$, $R_{bd} = R^a{}_{bad}$, all assertions passed):

- **Exact vacuum Ricci scalar contrast:** Verified $R_{\text{lin}} = 2\nabla^2(\Phi - 2\Psi)$, confirming **$R_{\text{GR}}(r) = 0$ identically** outside a spherical source while **$f(R) = R + \alpha R^2$** ($m_s = (6\alpha)^{-1/2}$) generates a non-vanishing vacuum curvature:
  $$R_{f(R)}(r) = -\frac{2 G M m_s^2}{r}\,e^{-m_s r} = -\frac{G M}{3\alpha r}\,e^{-r/\sqrt{6\alpha}}.$$
- **Equivalence-principle cancellation:** Verified symbolically that constant potentials $(\Phi_0, \Psi_0)$ drop out completely when local mode frequencies and energy densities are expressed in physically measured proper length $L_p = L\sqrt{-g_{zz}}$.
- **Scalar vs. Dirac small-mass topological expansion:** Confirmed the fractional shift coefficient $-\frac{15}{4\pi^2} \approx -0.379954$ for a periodic scalar on $S^1$ (with a non-analytic $-m^3/(12\pi L)$ zero-mode term), contrasted against the smooth $+m^2/(12 L^2)$ shift (zero $m^3$ term) for antiperiodic 4D Dirac fermions.
- **Quantitative Eöt-Wash scale audit:** At the torsion-balance bound $\lambda_s = \sqrt{6\alpha} \le 50\,\mu\text{m}$ ($\alpha \le 4.167\times 10^{-10}\,\text{m}^2$), the Earth-radius Yukawa factor is $e^{-R_\oplus/\lambda_s} < 10^{-10^6}$ (strictly zero), and even a $50\,\mu\text{m}$ gold sphere at $r = 50\,\mu\text{m}$ with $L_p = 10\,\mu\text{m}$ gives $|R|L_p^2 \approx 4.42\times 10^{-33}$.

## 3. New Conjectures Formulated (`C007` & `C008`)

- **[Conjecture C007](/conjectures/c007-fr-spin-selective-scalaron-casimir):** Once constant-potential coordinate artifacts are filtered out, the vacuum scalaron Ricci scalar $R_{f(R)}(r)$ induces a **first-order, spin-selective** $\mathcal{O}(\xi R L_p^2)$ topological Casimir shift for non-conformally coupled scalars ($\xi \neq 1/6$) that vanishes at leading order for conformally invariant massless 4D Dirac and electromagnetic fields.
- **[Conjecture C008](/conjectures/c008-fr-yukawa-barrier-vs-cosmological-topology):** Because Eöt-Wash bounds screen Earth-field Yukawa shifts to zero, nontrivial topology cannot enhance terrestrial weak-field constraints on $\alpha$; instead, genuine topological amplification occurs in **curved/cosmological $f(R)$ backgrounds** ($\text{dS}_{D-p}\times T^p$ or $\text{FLRW}\times T^p$) where $R \neq 0$ globally without Yukawa screening.

## Up Next (Tonight, Tue Dec 29 at 6:00 PM ET — Task `Q-005`)

Proceed to **Project 05: Entanglement harvesting in compactified Rindler spacetime** (`projects/05-rindler-entanglement.md`), connecting Track 01's topological Wightman function to two localized Unruh–DeWitt detectors.
