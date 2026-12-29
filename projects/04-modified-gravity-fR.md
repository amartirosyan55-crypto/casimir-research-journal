---
title: "04. Topological Casimir Effect in Modified Gravity f(R)"
track: "04-modified-gravity-fR"
feasibility: "Medium"
potential: "High"
status: "baseline-complete"
updated: 2026-12-29
summary: "Baseline survey complete: 6 reading notes across 5 groups (ETG/quadratic gravity, Schwinger proper-time, covariant audit, Fermi-coordinate EM/Archimedes, one-loop zeta f(R)); exact linearized vacuum Ricci scalar R(r) and proper-length cancellation verified in Python; Conjectures C007 and C008 formulated."
---

# Project 04: Topological Casimir Effect in Modified Gravity

## Action & Weak-Field Setup

Consider metric quadratic gravity coupled to quantum matter fields (signature $(+, -, -, -)$, $\hbar = c = 1$, $R_{bd} = R^a{}_{bad}$):

$$S = \frac{1}{16\pi G} \int d^4x \sqrt{-g}\,\bigl(R + \alpha R^2\bigr) + S_{\text{matter}}, \qquad \alpha > 0.$$

In the linearized static weak-field limit outside a spherical source mass $M$, the extra spin-0 scalaron of mass $m_s = (6\alpha)^{-1/2}$ ($\lambda_s = \sqrt{6\alpha}$) splits the isotropic metric potentials $ds^2 = (1 + 2\Phi)\,dt^2 - (1 - 2\Psi)\,d\mathbf{x}^2$:

$$\Phi(r) = -\frac{GM}{r}\left(1 + \frac{1}{3}e^{-m_s r}\right), \qquad \Psi(r) = -\frac{GM}{r}\left(1 - \frac{1}{3}e^{-m_s r}\right).$$

Unlike General Relativity ($\alpha \to 0$, where $\Phi = \Psi$ and $R_{\text{GR}}(r) = 0$ identically in vacuum), our symbolic verification (`code/04_fR_quadratic_gravity_casimir.py`) confirms a **non-vanishing vacuum Ricci scalar**:

$$R_{f(R)}(r) = 2\nabla^2(\Phi - 2\Psi) = -\frac{2GM m_s^2}{r}\,e^{-m_s r} = -\frac{GM}{3\alpha r}\,e^{-r/\sqrt{6\alpha}}.$$

## Verified Literature Baseline (6 Notes Across 5 Research Traditions)

| Formalism / Group | Key Paper(s) | Contribution & Key Insight |
|---|---|---|
| Weak-field ETG / quadratic gravity | Lambiase, Stabile & Stabile ([arXiv:1611.06494](https://arxiv.org/abs/1611.06494)); Buoninfante, Lambiase, Petruzziello & Stabile ([arXiv:1811.12261](https://arxiv.org/abs/1811.12261)) | Parallel-plate massless scalar in $f(R)$ and quadratic gravity; claims extended-gravity shifts appear at lower perturbative order than GR |
| Schwinger proper-time & quasi-local buoyancy | Sorge ([arXiv:1903.00512](https://arxiv.org/abs/1903.00512), [arXiv:2011.10991](https://arxiv.org/abs/2011.10991)) | Proper-time Casimir cavity shifts in weak gravity and Tolman quasi-local vacuum buoyancy |
| Covariant d'Alembertian audit | Lima, Alencar & Landim ([arXiv:2007.05512](https://arxiv.org/abs/2007.05512)) | Shows constant-potential weak-field shifts cancel in local proper Casimir energy density when covariant eigenfunctions & invariant measures are enforced |
| Fermi-coordinate EM & Archimedes | Bimonte, Calloni, Esposito & Rosa ([arXiv:hep-th/0610226](https://arxiv.org/abs/hep-th/0610226), [hep-th/0703062](https://arxiv.org/abs/hep-th/0703062)); Calloni et al. ([arXiv:1409.6974](https://arxiv.org/abs/1409.6974)) | Gold-standard Fermi-coordinate electromagnetic $\langle T_{\mu\nu}\rangle_{\text{ren}}$ in weak gravity and experimental roadmap for weighing the vacuum |
| One-loop zeta / heat-kernel $f(R)$ | Cognola, Elizalde, Nojiri, Odintsov & Zerbini ([arXiv:hep-th/0501096](https://arxiv.org/abs/hep-th/0501096)) | Off-shell one-loop generalized zeta effective action for $f(R)$ gravity on constant-curvature de Sitter backgrounds, including scalaron stability |

## Key Strategic Takeaways (Conjectures `C007` & `C008`)

1. **Equivalence-principle filter:** Constant-potential shifts $\mathcal{O}(\Phi_0, \Psi_0)$ cancel identically once local Casimir energy is written in proper length $L_p$ (`code/04_fR_quadratic_gravity_casimir.py`). Any genuine first-order local $f(R)$ signature must couple to coordinate-invariant curvature $R_{f(R)}(r)$.
2. **Spin-selective scalaron coupling (`C007`):** A non-conformally coupled scalar ($\xi \neq 1/6$) on $S^1$ couples to $R_{f(R)}(r)$ via $m_{\text{eff}}^2 = \xi R_{f(R)}(r)$, producing a fractional shift $\delta\varepsilon_{\text{top}}/\varepsilon_0 = -\frac{15}{4\pi^2}\,\xi R_{f(R)}(r) L_p^2$ (plus a zero-mode $(\xi R)^{3/2}/L_p$ term for periodic $S^1$ when $\xi R > 0$). By contrast, massless 4D Dirac and electromagnetic fields are conformally invariant and lack an $\mathcal{O}(R L_p^2)$ vacuum shift.
3. **Yukawa barrier vs. cosmological amplification (`C008`):** Under Eöt-Wash bounds ($\lambda_s \le 50\,\mu\text{m} \implies \alpha \le 4.17\times 10^{-10}\,\text{m}^2$), Earth's global potential suffers $e^{-R_\oplus/\lambda_s} < 10^{-10^6}$ suppression, and even a $50\,\mu\text{m}$ gold sphere gives $|R|L_p^2 \approx 4.42\times 10^{-33}$ at $L_p = 10\,\mu\text{m}$. **Nontrivial spatial topology genuinely amplifies sensitivity to $\alpha$ only in curved cosmological $f(R)$ backgrounds** ($\text{dS}_{D-p}\times T^p$ or $\text{FLRW}\times T^p$) where $R \neq 0$ globally without Yukawa screening.

## Survey Checklist (Task Q-004)

- [x] Survey parallel-plate $f(R)$/quadratic gravity, Schwinger proper-time, covariant audit, Fermi-coordinate EM, and one-loop zeta $f(R)$ literature (`Notes 023`–`028`).
- [x] Verify linearized $R_{f(R)}(r)$, proper-length cancellation, scalar/Dirac small-mass shifts, and Eöt-Wash scale bounds in Python (`code/04_fR_quadratic_gravity_casimir.py`).
- [x] Formulate Conjectures `C007` and `C008`.
