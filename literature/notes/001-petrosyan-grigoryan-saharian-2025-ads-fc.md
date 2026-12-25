---
title: "Topological Casimir effect for fermionic condensate in AdS spacetime with compact dimensions"
authors: "T. A. Petrosyan, A. A. Grigoryan, A. A. Saharian"
year: 2025
arxiv: "2502.01114"
url: "https://arxiv.org/abs/2502.01114"
tracks: ["01-rindler-dirac", "06-analogue-experiments"]
methods: ["abel-plana", "green-function-decomposition", "uniform-asymptotics"]
status: "read"
summary: "Exact 2025 benchmark cited in ProblemsActual2.pdf: topological fermionic condensate of a massive Dirac field in compactified AdS dominates near the horizon and decays as a power law at large proper compactification lengths."
---

# Petrosyan, Grigoryan & Saharian (2025) — Compactified AdS Fermionic Condensate

- **Citation:** T. A. Petrosyan, A. A. Grigoryan, and A. A. Saharian, *EPL (Europhysics Letters)* **149**, 64001 (2025) · [arXiv:2502.01114](https://arxiv.org/abs/2502.01114)
- **Relevance:** Directly matches the 2025 compactified-AdS fermionic condensate benchmark highlighted on page 2 of `sources/ProblemsActual2.pdf`.

## Physical Setup

- Locally anti-de Sitter (AdS) spacetime with a subset of spatial coordinates toroidally compactified.
- Massive Dirac field obeying general quasi-periodic boundary conditions (arbitrary spin-structure phases $\alpha_i$) plus a constant background gauge field (enclosed magnetic flux).

## Verified Key Results

1. **Pre-renormalization topological split:** The topological Casimir contribution to the fermionic condensate $\langle\bar{\psi}\psi\rangle_{\text{top}}$ is isolated cleanly, reducing all UV renormalization to the uncompactified AdS bulk.
2. **Flux periodicity:** $\langle\bar{\psi}\psi\rangle_{\text{top}}$ is an even, periodic function of the enclosed magnetic flux, with period equal to one flux quantum.
3. **Boundary vs. horizon behavior:** The topological contribution **vanishes on the AdS boundary**, whereas it **dominates the total fermionic condensate near the AdS horizon**.
4. **Power-law vs. exponential decay:**
   - When proper compactification length is much smaller than the AdS curvature radius, gravitational corrections are weak and the leading asymptotics reproduce compactified Minkowski spacetime.
   - At large proper compactification length, the topological fermionic condensate decays as a **power law even for massive fields**—in sharp contrast to the exponential decay $e^{-mL}$ in flat Minkowski space.
5. **Condensed-matter connection:** Notes direct applications to 2D Dirac materials (feeding into Track `06-analogue-experiments`).

## Open Gaps Relevant to Project 01

- Treats locally **AdS** spacetime (constant negative curvature) and focuses on the **fermionic condensate** rather than the complete energy-momentum tensor $\langle T_{\mu\nu}\rangle_{\text{top}}$ in **locally flat Rindler spacetime**.
- Raises a sharp comparative question (logged as Conjecture `C002`): does the topological Dirac contribution in **Rindler** spacetime similarly dominate near the Rindler horizon ($\xi \to 0$), or is it suppressed there like scalar vacuum currents (`arXiv:2109.01140`) and accelerating-mirror boundary terms (`arXiv:2511.04547`)?
