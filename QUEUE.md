---
title: Research Queue
updated: 2026-12-24
---

# Prioritized Research Queue

Each daily automated run picks **one** top `pending` item (or prioritizes any new directive in `FEEDBACK.md`), executes it with full mathematical rigor, logs results in `journal/`, updates `STATUS.md`, verifies `npm run build`, and pushes to GitHub.

## Phase 1: Even Survey of All 5 Flagship Projects (+ Experimental Bridge)

- [ ] **Q-001 — Project 1 Survey (Rindler Dirac):** Search arXiv for topological Casimir effect / fermionic condensate / $\langle T_{\mu\nu}\rangle_{\text{ren}}$ for massive Dirac fields in locally flat Rindler spacetime with toroidal compactification (including the 2025 compactified AdS fermionic condensate benchmark mentioned in the brief, plus Saharian/Bellucci/Bezerra de Mello lineage). Write 2–3 structured reading notes in `literature/notes/`, update `projects/01-rindler-dirac.md`, and refine Conjecture `C001`.
- [ ] **Q-002 — Project 2 Survey (Topological AdS Black Holes):** Survey arXiv literature on vacuum polarization ($\langle\varphi^2\rangle_{\text{ren}}$, $\langle T_{\mu\nu}\rangle_{\text{ren}}$, fermionic condensate) around topological/toroidal AdS black holes and black strings in Boulware, Hartle–Hawking, and Unruh states. Write 2–3 reading notes, update `projects/02-topological-ads-bh.md`, and log 1–2 candidate conjectures.
- [ ] **Q-003 — Project 3 Survey (Dynamical Compactification):** Survey literature on quantum Casimir stabilization of extra dimensions (anisotropic $T^p$, $V_{\text{eff}}(b_1,\dots,b_p)$, Hessian stability, radion mass, backreaction, and Casimir wormhole stability). Write 2–3 reading notes, update `projects/03-dynamical-compactification.md`, and log 1–2 candidate conjectures.
- [ ] **Q-004 — Project 4 Survey (Modified Gravity $f(R)$):** Survey literature on Casimir energy in quadratic gravity $f(R) = R + \alpha R^2$ and extended gravity (parallel plates + curved/compactified extensions, constraints on $\alpha$). Write 2–3 reading notes, update `projects/04-modified-gravity-fR.md`, and log 1–2 candidate conjectures.
- [ ] **Q-005 — Project 5 Survey (Entanglement Harvesting in Compactified Rindler):** Survey literature on Unruh–DeWitt detector entanglement harvesting in Rindler, AdS, and toroidally compactified spacetimes; map how the topological Wightman contribution alters negativity/concurrence. Write 2–3 reading notes, update `projects/05-rindler-entanglement.md`, and log 1–2 candidate conjectures.
- [ ] **Q-006 — Experimental & Analogue Bridge (Section 1.13 & 1.8):** Survey topological Casimir / fermionic condensate / persistent vacuum current predictions in strained graphene, nanotubes, and 2D Dirac materials. Update `projects/06-analogue-experiments.md` and identify which theoretical effects from Projects 1–5 have laboratory analogues.
- [ ] **Q-007 — Phase 1 Comparative Synthesis & Decision Brief:** Synthesize all 5 flagship projects into a side-by-side matrix (novelty, unresolved gaps, analytical tractability, numerical verification path, experimental testability) and propose the top 1–2 Phase 2 deep-dive targets for collaborator review.

## Phase 2: Analytical Derivations & Computational Verification (Queued after Q-007)

- [ ] **Q-008 — Core Method Sheet: Generalized Abel–Plana & Image-Sum Decomposition:** Build a verified reference note in `methods/` plus a Python (`mpmath`/`SciPy`) test script checking finite topological sums against known flat-space and Rindler/AdS limits.
- [ ] **Q-009 — Numerical Exploration of Conjecture C001:** Write a reproducible Python script in `code/` to compute sign-change boundaries of $\langle T^0{}_0\rangle_{\text{top}}$ as a function of mass $m$, periodicity phase $\alpha$, and dimensionless ratio $\lambda = L/\xi$, generating SVG figures for `public/figures/`.
