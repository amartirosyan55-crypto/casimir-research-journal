---
title: "Week 2026-W52 Digest: Notebook Launch & Phase 1 Baselines (Tracks 01–03)"
week: "2026-W52"
type: "digest"
status: "published"
date: 2026-12-27
summary: "Launched the open Casimir research notebook, completed balanced Phase 1 baselines for Projects 01–03 (22 primary papers across diverse formalisms), verified three SymPy/mpmath suites, and formulated Conjectures C001–C006."
---

# Weekly Digest — Week `2026-W52` (Dec 24–27, 2026)

*Estimated evaluation time: 3–5 minutes.*  
*Conventions across this week: signature $(+, -, -, \dots, -)$, units $\hbar = c = k_B = 1$, Riemann sign $R_{bd} = R^a{}_{bad}$ (explicitly verified per script).*

> **Collaborator steering check:** Checked `FEEDBACK.md` and [Discussion #1](https://github.com/amartirosyan55-crypto/casimir-research-journal/discussions/1) — no changes were posted before Sunday 6:00 PM PT, so [Week `2026-W53` Plan](/weekly/2026-w53-plan) has been promoted to **`active`** per the fallback rule. Collaborator comments posted later remain welcome via GitHub Discussions or `FEEDBACK.md`.

## 1. Summary vs. Weekly Objective

**Objective (`weekly/2026-W52-plan.md`):** Launch the open research notebook and advance halfway through our balanced Phase 1 survey across the five flagship projects from `ProblemsActual2.pdf`, establishing verified multi-group literature baselines, reproducible Python anchors, and sharp initial conjectures.

**Outcome: Objective met (`3 / 6` Phase 1 tracks complete).**

| Planned Item | Status | Highlights & Links |
|---|---|---|
| Thu Dec 24 — Launch & `Q-001` (Project `01`: Rindler Dirac) | **Done** | Repo, Astro/KaTeX site, CI/CD, and taxonomy ([Day 00](/journal/2026-12-24-day-00-initializing-the-casimir-research-notebook)); 7 papers (`Notes 001`–`007`), flat $\lambda\to 0$ benchmark, `C001` refined & `C002` formulated ([Day 01](/journal/2026-12-24-day-01-project-01-rindler-dirac-survey)) |
| Fri Dec 25 — `Q-002` (Project `02`: Topological AdS BHs) | **Done** | 7 papers (`Notes 008`–`014`) across 6 formalisms; curvature, $T_c L_1 = 1$, GKP $3/4$, and $T^3$ Dirac $\mathbb{Z}_2$ duality verified; `C003` & `C004` formulated ([Day 02](/journal/2026-12-25-day-02-project-02-topological-ads-bh-survey)) |
| Sat Dec 26 — `Q-003` (Project `03`: Dynamical Compactification) | **Done** | 8 papers (`Notes 015`–`022`) across 7 groups; no-go theorems, $G_{ij}$, 5D radion mass, 6D $T^2$ Hessian/twist bifurcation, and wormhole audit verified; `C005` & `C006` formulated ([Day 03](/journal/2026-12-26-day-03-project-03-dynamical-compactification-survey)) |
| Sun Dec 27 — `2026-W53` Plan & `2026-W52` Digest | **Done** | Next week's plan proposed and locked in as `active` ([Week 2026-W53 Plan](/weekly/2026-w53-plan)); this digest published |

## 2. Verified Analytical Results & Python Checks

All three standalone `SymPy`/`mpmath` scripts in `code/` establish reproducible baselines linking Tracks `01`–`03`:

### A. Flat 4D Dirac Sign-Reversal Anchor (`code/01_flat_dirac_casimir_benchmark.py`)

- Verified $\langle T^0{}_0\rangle_{\text{top}}^{(M)} = \frac{2m^2}{\pi^2 L^2}\sum_{n=1}^{\infty}\frac{\cos(n\alpha)}{n^2}K_2(nmL)$ against exact massless limits $+2\pi^2/(45 L^4)$ ($\alpha = 0$) and $-7\pi^2/(180 L^4)$ ($\alpha = \pi$).
- Exact massless critical phase $\alpha_c^{(4D)}(0) = \pi\bigl(1 - \sqrt{1 - 4/\sqrt{30}}\bigr) \approx 0.480670\pi$, drifting monotonically toward $\pi/2$ as $mL \to \infty$ ($0.487660\pi$ at $mL=1$, $0.499153\pi$ at $mL=4$).

### B. Toroidal Schwarzschild–AdS Geometry & Boundary $T^3$ Duality (`code/02_toroidal_ads_bh_analysis.py`)

For $k=0$ 4D SAdS ($f_0(r) = (r^2/\ell^2)(1 - r_h^3/r^3)$, $L_{\text{bdy},i} = \ell\Phi_i$, $K(r_h) = 36/\ell^4$ independent of $r_h$, $C/S = 2 > 0$), proved exact radial cancellation:

$$L_i(r)\,T_{\text{loc}}(r) = \frac{T_H L_{\text{bdy},i}}{\sqrt{1 - r_h^3/r^3}},$$

connecting the Rindler limit $L_i(r_h)/(2\pi\xi)$ as $\xi\to 0$ to a finite boundary constant $T_H L_{\text{bdy},i}$ as $r\to\infty$ (unlike pure Poincaré AdS).

- Verified $D=4,5,6$ BH–soliton transition $T_c L_1 = 1$, the $D=5$ Gubser–Klebanov–Peet factor $3/4$, and massless 2-component Dirac free energy on $T^3$: exact $\mathbb{Z}_2$ swap $\tau\leftrightarrow\phi_1$ protects $f_{\text{BH}} = f_{\text{sol}}$ at $\beta = L_1$ for $(\alpha_\tau, \alpha_1) = (\pi,\pi)$ (even at arbitrary $\alpha_2$), while thermal entropy $sL_1^2$ retains twist sensitivity ($\approx 0.6373$ at $\alpha_2=0$ vs. $\approx 0.6248$ at $\alpha_2=\pi$).

### C. Einstein-Frame Moduli, 6D $T^2$ Hessians & Wormhole Audit (`code/03_dynamical_compactification_hessian.py`)

- Extracted the exact 6D Einstein-frame moduli metric $G_{ij} = \delta_{ij} + \tfrac{1}{2}$ in $\sigma_i = \ln b_i$ coordinates ($L_{\text{kin}} = \frac{p(p+2)}{4}\dot\sigma^2$ on isotropic $T^p$).
- Verified the **massless flat $T^p$ no-go** (every stationary minimum is strictly $\text{AdS}_4$), the **curved $S^p$ loophole** ($-\tilde{R}/b^{p+2} < 0$), and the **5D $S^1$ Minkowski benchmark** ($m_F b_* \approx 4.1941$, $m_{\text{rad}} \approx 0.01048\,m_F^3/M_{\text{Pl}}$).
- On 6D flat $T^2$ with massive periodic Dirac + massless scalar + $\Lambda_6 > 0$: untwisted square torus is volume- and shape-stable ($H_{\text{shape}}/H_{\text{vol}} \in [1.0947, 1.2354]$ across $r = 8n_F/n_B \in [1.02, 1000]$); turning on an asymmetric twist $\alpha_2 > 0$ produces flux-free anisotropic $\text{AdS}_4$ minima ($b_2/b_1 \approx 0.798$ at $0.35\pi$, $\approx 0.614$ at $0.42\pi$), an outer $\text{dS}_4$ saddle, and pinch collapse above $\alpha_c^{(6D)}(r) < \alpha_c^{(6D)}$.
- Morris–Thorne/Garattini audit confirms $\omega = 3, \Phi = 0 \implies r_0 = \sqrt{\pi^3/30}\,\ell_P \approx 1.0166\,\ell_P$, and exact plate-parallel null contraction $T_{kk}^{\parallel} = \rho + p_\parallel = 0$.

**Cross-track synthesis (unifying benchmark across Days 01–03):** Massless Dirac Casimir sign reversal on $S^1$ obeys $\mathrm{Re}\,\mathrm{Li}_D(e^{i\alpha_c^{(D)}}) = 0$, yielding:

| Dimension $D$ | `3` (Track `02` bdy) | `4` (Track `01` flat) | `5` (Track `03` $S^1$) | `6` (Track `03` $T^2$) |
|---|---:|---:|---:|---:|
| $\alpha_c^{(D)} / \pi$ | `0.46166` | `0.48067` | `0.49024` | `0.49508` |

converging monotonically as $\tfrac{1}{2} - 2^{-D}/\pi$.

## 3. Conjectures Added or Updated (`C001`–`C006`)

All six conjectures currently stand at `formulated` (no refutations yet; `C001` seeded Day 00 and sharpened Day 01 with its verified $\lambda\to 0$ anchor):

| ID | Track | Core Falsifiable Claim | Status |
|---|---|---|---|
| **[C001](/conjectures/c001-rindler-dirac-sign-reversal)** | `01` | Critical phase-and-acceleration surface $\alpha_c(\lambda, mL)$ separates negative and positive $\langle T^0{}_0\rangle_{\text{top}}$ in compactified Fulling–Rindler Dirac vacua | `formulated` |
| **[C002](/conjectures/c002-rindler-vs-ads-near-horizon-dichotomy)** | `01` | Opposite to compactified AdS, $\langle T_{\mu\nu}\rangle_{\text{top}}$ in locally flat Rindler is subdominant as $\xi\to 0$ yet dominates at $\xi\gg L$, giving a finite crossover radius $\xi_*$ | `formulated` |
| **[C003](/conjectures/c003-toroidal-ads-bh-horizon-hierarchy)** | `02` | $L_i(r)T_{\text{loc}}(r)$ drives Kruskal-regular $\langle T^\mu{}_\nu\rangle_{\text{top}}^{(HH)}$ at $r_h$ vs. $-\xi^{-D}$ uncompactified domination in Boulware on toroidal AdS BHs | `formulated` |
| **[C004](/conjectures/c004-toroidal-ads-bh-spin-structure-duality)** | `02` | $\alpha_1\neq\pi$ excludes the Horowitz–Myers AdS soliton; $(\alpha_\tau,\alpha_1)=(\pi,\pi)$ protects $T_c L_1=1$ by $\mathbb{Z}_2$ duality while $\alpha_2$ shifts latent heat | `formulated` |
| **[C005](/conjectures/c005-anisotropic-torus-twist-bifurcation)** | `03` | Massive periodic Dirac + massless scalar + $\Lambda_D>0$ stabilizes untwisted $T^p$; asymmetric twist $\alpha_j$ creates anisotropic $\text{AdS}_4$ minima and pinch collapse above $\alpha_c^{(D)}(r)$ | `formulated` |
| **[C006](/conjectures/c006-casimir-wormhole-boost-obstruction)** | `03` | Unbroken $(t,z)$ boost invariance forces $T_{kk}^{\parallel}=\rho+p_z=0$ on any uniform ultrastatic throat regardless of transverse manifold or twist | `formulated` |

## 4. Diverse Literature Synthesized (`Notes 001`–`022`)

This week cataloged **22 primary papers** (plus seed brief `000`) across seven independent methodological traditions, confirming clean open gaps in all three surveyed tracks:

- **Mode-sum / Abel–Plana QFTCS:** Petrosyan–Grigoryan–Saharian 2025 ([2502.01114](https://arxiv.org/abs/2502.01114), `001`), Bellucci–Kotanjyan–Saharian 2023 ([2307.12809](https://arxiv.org/abs/2307.12809), `002`), Kotanjyan–Saharian–Setare 2022 ([2109.01140](https://arxiv.org/abs/2109.01140), `003`), Saharian–Grigoryan–Kotanjyan 2025 ([2511.04547](https://arxiv.org/abs/2511.04547), `004`), and Butcher 2014 ([1405.1283](https://arxiv.org/abs/1405.1283), `021`).
- **Covariant Green functions, Hadamard & Robin BCs:** Ambruș–Winstanley 2017 ([1704.00614](https://arxiv.org/abs/1704.00614), `005`), Morley–Taylor–Winstanley 2018 ([1808.04386](https://arxiv.org/abs/1808.04386), `008`) & 2021 ([2010.01562](https://arxiv.org/abs/2010.01562), `009`), and Taylor–Breen 2021 ([2007.09405](https://arxiv.org/abs/2007.09405), `010`).
- **Heat-kernel, Schwinger–DeWitt & Epstein/zeta regularization:** Fernández Piedra–Cabo Montes de Oca 2008 ([0707.0708](https://arxiv.org/abs/0707.0708), `011`) and Elizalde 2003 ([hep-th/0311195](https://arxiv.org/abs/hep-th/0311195), `018`).
- **Relativistic statistical mechanics & algebraic QFT:** Prokhorov–Teryaev–Zakharov 2019 ([1903.09697](https://arxiv.org/abs/1903.09697), `006`) and Bussola–Dappiaggi–Ferreira–Khavkine 2017 ([1708.00271](https://arxiv.org/abs/1708.00271), `012`).
- **Euclidean AdS saddles & Swampland / KK stabilization:** Horowitz–Myers 1998 ([hep-th/9808079](https://arxiv.org/abs/hep-th/9808079), `013`), Surya–Schleich–Witt 2001 ([hep-th/0101134](https://arxiv.org/abs/hep-th/0101134), `014`), Appelquist–Chodos 1983 ([doi:10.1103/PhysRevLett.50.141](https://doi.org/10.1103/PhysRevLett.50.141), `015`), Pontón–Poppitz 2001 ([hep-ph/0105021](https://arxiv.org/abs/hep-ph/0105021), `016`), Greene–Levin 2007 ([0707.1062](https://arxiv.org/abs/0707.1062), `017`), and Cui–Ning 2026 ([2310.19592](https://arxiv.org/abs/2310.19592), `019`).
- **Quantum Energy Inequalities, wormholes & condensed-matter analogues:** Ford–Roman 1996 ([gr-qc/9510071](https://arxiv.org/abs/gr-qc/9510071), `020`), Garattini 2019 ([1907.03623](https://arxiv.org/abs/1907.03623), `022`), and Beenakker 2024 ([2402.02477](https://arxiv.org/abs/2402.02477), `007`).

**Core confirmed gaps:** (1) No complete nonlocal $\langle\bar\psi\psi\rangle_{\text{top}}$ and $\langle T_{\mu\nu}\rangle_{\text{top}}$ exists for massive Dirac fields in toroidally compactified Rindler spacetime (`01`); (2) local AdS black-string expansions miss $\Phi_i$ and $\alpha_i$, leaving nonlocal toroidal AdS BH Dirac stress tensors across HH/Boulware/Unruh states open (`02`); (3) off-diagonal tilt-modulus stability on twisted anisotropic $T^p$ and longitudinal-boost-broken Casimir wormholes satisfying curved-space QEIs remain open (`03`).

## 5. Key Open Questions for Collaborator Review

1. **Phase 1 completion vs. early Phase 2 (`2026-W53`):** Tonight's active plan finishes Tracks `04`–`06` (`Q-004`–`Q-006`), publishes the Phase 1 decision matrix (`Q-007`), builds the Abel–Plana toolkit (`Q-008`), and launches Rindler Dirac numerics (`Q-009`). Should any track be deferred to spend more time on `C001`–`C002` or `C005`?
2. **Conjecture triage (`C001`–`C006`):** Which 1–2 conjectures look strongest for a publishable Phase 2 paper—the **compactified Rindler Dirac** pair (`C001`–`C002`), the **toroidal AdS BH $\mathbb{Z}_2$ / state hierarchy** pair (`C003`–`C004`), or **anisotropic twist stabilization / wormhole obstruction** (`C005`–`C006`)?
3. **Priority technical stress-tests:**
   - For `C002`, is there a known subtlety in the $\xi\to 0$ uniform asymptotics of $K_{i\omega}(\gamma\xi)$ for spinor modes that could invalidate pure suppression?
   - For `C004`, should we prioritize testing $\mathbb{Z}_2$-breaking via bulk magnetic flux / $\mu \neq 0$ in the $\text{AdS}_3$ BTZ prototype where exact heat-kernel image sums exist?
   - For `C005`, should off-diagonal torus tilt moduli $\tau_1$ be added immediately to the Hessian check?
4. **Tracks `04`–`06` pointers:** Any specific $f(R)$ bounds papers, UDW entanglement-harvesting conventions, or graphene/nanotube experiments you or Prof. Saharian want prioritized Mon–Wed?

---

*Next week's locked-in schedule: [Week 2026-W53 Plan — Complete Phase 1 Survey, Comparative Synthesis & Phase 2 Launch](/weekly/2026-w53-plan) (`status: active`, starting Mon Dec 28 with `Q-004`).*
