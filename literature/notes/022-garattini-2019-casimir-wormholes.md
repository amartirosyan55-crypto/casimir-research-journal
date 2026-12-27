---
title: "Casimir Wormholes"
authors: "R. Garattini"
year: 2019
arxiv: "1907.03623"
url: "https://arxiv.org/abs/1907.03623"
tracks: ["03-dynamical-compactification"]
methods: ["semiclassical-einstein", "wormhole-ansatz", "energy-conditions"]
status: "read"
summary: "Tests whether the flat parallel-plate Casimir energy profile and equation of state p_r = omega rho can source a traversable Morris-Thorne wormhole, finding mathematical solutions that work in principle (at submicroscopic/Planck scales) but not in practice."
---

# Garattini (2019) — Casimir Wormholes

- **Citation:** R. Garattini, *Eur. Phys. J. C* **79**, 951 (2019) · [arXiv:1907.03623](https://arxiv.org/abs/1907.03623)
- **Research Group / Formalism:** University of Bergamo — Morris–Thorne semiclassical Einstein equations sourced by a parallel-plate Casimir profile with equation of state $p_r = \omega \rho$.

## Key Verified Findings

1. **Casimir-sourced shape function:** Substituting the attractive parallel-plate Casimir density $\rho(r) \propto -1/r^4$ and linear radial equation of state $p_r = \omega \rho$ into the Morris–Thorne field equations yields explicit analytical shape functions $b(r)$ satisfying the throat flare-out condition and violating the classical Null and Weak Energy Conditions.
2. **"In principle, not in practice":** Evaluating the physical throat scale and Quantum Weak Energy Condition implications demonstrates that sustaining such a wormhole with standard electromagnetic Casimir energy works only in principle—realistic throat scales collapse to submicroscopic/Planckian regimes without amplification mechanisms or modified gravity.

## Relevance to Project 03

- Contrasts cleanly with **Butcher (2014)** (`Note 021`): Garattini adopts the phenomenological flat-plate equation of state ($\omega = 3$ for parallel plates: $p_\perp = \frac{1}{3}|\rho|$, $p_r = -3|\rho| = 3\rho$ in $\rho < 0$ convention!), whereas self-consistent curved-space quantization reveals the directional null-ray constraint. We explicitly verify the Morris–Thorne flare-out, NEC, and $\omega = 3$ vs. $\omega = 1$ distinction symbolically in `code/03_dynamical_compactification_hessian.py`.
