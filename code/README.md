# Verification Code & Figures (`code/`)

This directory holds reproducible Python scripts (`SymPy`, `SciPy`, `mpmath`, `matplotlib`) used to:

1. **Independently check analytical derivations** (e.g., Abel–Plana summation identities, flat-space and decompactification limits, trace anomalies, conservation $\nabla_\mu \langle T^{\mu\nu}\rangle_{\text{top}} = 0$).
2. **Explore parameter spaces numerically** (sign-change boundaries, Hessian eigenvalues of $V_{\text{eff}}(b_i)$, entanglement harvesting concurrence maps).
3. **Generate clean SVG/PNG figures** saved to `public/figures/` and embedded directly in `projects/`, `conjectures/`, and `journal/` entries.

## Script Naming Convention

- `code/01_rindler_dirac_check.py` (prefixed with track number `01`–`06` or `00_common_...`).
- Every script must be runnable standalone via `python code/<script>.py` and exit `0` when all numerical/symbolic assertions pass.
