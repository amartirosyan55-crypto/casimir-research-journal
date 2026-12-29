---
title: Research Queue
updated: 2026-12-29
---

# Prioritized Research Queue

Organized on a weekly cadence (`America/New_York`): **Sunday 7:00 AM ET** proposes next week's plan (with fallback), **Mon–Sat 6:00 PM ET** executes focused daily research updates (~1 hour equivalent), and **Sunday 6:00 PM ET** publishes the Weekly Digest and locks in the upcoming week's active plan. Active plan: [Week `2026-W53` Plan](/weekly/2026-w53-plan) (Dec 28 – Jan 3: `Q-004` through `Q-009`). Previous digest: [Week `2026-W52` Digest](/weekly/2026-w52-digest).

## Phase 1: Even Survey of All 5 Flagship Projects (+ Experimental Bridge)

- [x] **Q-001 — Project 1 Survey (Rindler Dirac):** Search arXiv for topological Casimir effect / fermionic condensate / $\langle T_{\mu\nu}\rangle_{\text{ren}}$ for massive Dirac fields in locally flat Rindler spacetime with toroidal compactification (including the 2025 compactified AdS fermionic condensate benchmark `arXiv:2502.01114`). Completed 2026-12-24 ([Day 01 Journal](/journal/2026-12-24-day-01-project-01-rindler-dirac-survey)).
- [x] **Q-002 — Project 2 Survey (Topological AdS Black Holes):** Survey arXiv literature on vacuum polarization ($\langle\varphi^2\rangle_{\text{ren}}$, $\langle T_{\mu\nu}\rangle_{\text{ren}}$, fermionic condensate) around topological/toroidal AdS black holes and black strings in Boulware, Hartle–Hawking, and Unruh states. Write 3–4 reading notes, update `projects/02-topological-ads-bh.md`, and log 1–2 candidate conjectures. Completed 2026-12-25 with 7 reading notes (`008`–`014`), Python verification script `code/02_toroidal_ads_bh_analysis.py`, and Conjectures `C003` & `C004` ([Day 02 Journal](/journal/2026-12-25-day-02-project-02-topological-ads-bh-survey)).
- [x] **Q-003 — Project 3 Survey (Dynamical Compactification):** Survey literature on quantum Casimir stabilization of extra dimensions (anisotropic $T^p$, $V_{\text{eff}}(b_1,\dots,b_p)$, Hessian stability, radion mass, backreaction, and Casimir wormhole stability). Completed 2026-12-26 with 8 reading notes (`015`–`022`), Python verification script `code/03_dynamical_compactification_hessian.py`, and Conjectures `C005` & `C006` ([Day 03 Journal](/journal/2026-12-26-day-03-project-03-dynamical-compactification-survey)).
- [x] **Q-004 — Project 4 Survey (Modified Gravity $f(R)$):** Survey literature on Casimir energy in quadratic gravity $f(R) = R + \alpha R^2$ and extended gravity (parallel plates + curved/compactified extensions, constraints on $\alpha$). Completed 2026-12-29 with 6 reading notes (`023`–`028`) across 5 groups, Python verification script `code/04_fR_quadratic_gravity_casimir.py`, and Conjectures `C007` & `C008` ([Day 04 Journal](/journal/2026-12-29-day-04-project-04-modified-gravity-fR-survey)).
- [ ] **Q-005 — Project 5 Survey (Entanglement Harvesting in Compactified Rindler) *(Tue Dec 29)*:** Survey literature on Unruh–DeWitt detector entanglement harvesting in Rindler, AdS, and toroidally compactified spacetimes; map how the topological Wightman contribution alters negativity/concurrence. Write 3–4 reading notes, update `projects/05-rindler-entanglement.md`, and log 1–2 candidate conjectures.
- [ ] **Q-006 — Experimental & Analogue Bridge (Section 1.13 & 1.8) *(Wed Dec 30)*:** Survey topological Casimir / fermionic condensate / persistent vacuum current predictions in strained graphene, nanotubes, and 2D Dirac materials. Update `projects/06-analogue-experiments.md` and identify which theoretical effects from Projects 1–5 have laboratory analogues.
- [ ] **Q-007 — Phase 1 Comparative Synthesis & Decision Brief *(Thu Dec 31)*:** Synthesize all 5 flagship projects into a side-by-side matrix (novelty, unresolved gaps, analytical tractability, numerical verification path, experimental testability) and propose the top 1–2 Phase 2 deep-dive targets for collaborator review.

## Phase 2: Analytical Derivations & Computational Verification (Queued after Q-007)

- [ ] **Q-008 — Core Method Sheet: Generalized Abel–Plana & Image-Sum Decomposition *(Fri Jan 1)*:** Build a verified reference note in `methods/` plus a Python (`mpmath`/`SymPy`) test script checking finite topological sums against known flat-space and Rindler/AdS limits.
- [ ] **Q-009 — Numerical Exploration of Conjectures C001 & C002 *(Sat Jan 2)*:** Write a reproducible Python script in `code/` to evaluate the compactified Fulling–Rindler Dirac integral representation across $(mL, \lambda, \alpha)$ to map $\alpha_c(\lambda, mL)$ and the crossover radius $\xi_*$, generating SVG figures for `public/figures/`.
