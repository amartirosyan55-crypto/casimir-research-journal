"""
Benchmark verification for Project 01 (Conjecture C001):
Exact 4D Minkowski topological Casimir energy density for a massive Dirac field
on R^{1,2} x S^1 with compactification length L and quasi-periodic phase alpha:
    psi(x + L) = exp(i * alpha) * psi(x).

Formula (Bellucci & Saharian, PRD 79, 085019 (2009), standard 4-component Dirac in D=4):
    eps_top(m, L, alpha) = (2 * m^2) / (pi^2 * L^2) * sum_{n=1}^inf [cos(n * alpha) / n^2] * K_2(n * m * L)

As m -> 0:
    eps_top(0, L, alpha) = (4 / (pi^2 * L^4)) * sum_{n=1}^inf cos(n * alpha) / n^4
                         = -(4 / (pi^2 * L^4)) * ((2*pi)^4 / 48) * B_4(alpha / (2*pi))

This script verifies:
  1. Massless limits at alpha=0 (+2*pi^2/(45 L^4)) and alpha=pi (-7*pi^2/(180 L^4)).
  2. Exact closed-form massless critical sign-reversal phase alpha_c^(M)(0).
  3. Monotonic drift of alpha_c^(M)(mL) from ~0.48067*pi (mL=0) to 0.5*pi (mL -> inf),
     providing the exact lambda = L/xi -> 0 anchor for Conjecture C001.
"""

import mpmath as mp

mp.mp.dps = 18


def eps_massless_dirac_4d(alpha, L=mp.mpf(1)):
    """Exact massless 4D Dirac topological Casimir energy density via Bernoulli B_4."""
    x = (alpha % (2 * mp.pi)) / (2 * mp.pi)
    B4 = x**4 - 2 * x**3 + x**2 - mp.mpf(1) / 30
    # sum_{n=1}^inf cos(2*pi*n*x)/n^4 = -(2*pi)^4 / 48 * B_4(x)
    cl4 = -((2 * mp.pi) ** 4 / 48) * B4
    return (4 / (mp.pi**2 * L**4)) * cl4


def eps_massive_dirac_4d(mL, alpha, L=mp.mpf(1), n_max=None):
    """Exact massive 4D Dirac topological Casimir energy density via K_2 series."""
    mL = mp.mpf(mL)
    if mL == 0:
        return eps_massless_dirac_4d(alpha, L=L)
    if n_max is None:
        # K_2(n*mL) ~ exp(-n*mL); choose truncation for < 1e-16 relative error
        n_max = max(25, int(40 / float(mL)) + 10)
    pref = (2 * mL**2) / (mp.pi**2 * L**4)
    total = mp.mpf(0)
    for n in range(1, n_max + 1):
        term = (mp.cos(n * alpha) / (n**2)) * mp.besselk(2, n * mL)
        total += term
        if abs(term) < mp.mpf("1e-18") and n > 4:
            break
    return pref * total


def find_critical_phase(mL):
    """Root alpha_c in (0, pi) where eps_massive_dirac_4d(mL, alpha_c) = 0."""
    return mp.findroot(lambda a: eps_massive_dirac_4d(mL, a), (mp.mpf("1.4"), mp.mpf("1.6")), solver="anderson")


def main():
    # 1. Verify exact massless periodic (alpha=0) and antiperiodic (alpha=pi) benchmarks
    e_per = eps_massless_dirac_4d(mp.mpf(0))
    e_anti = eps_massless_dirac_4d(mp.pi)
    expected_per = 2 * mp.pi**2 / 45
    expected_anti = -7 * mp.pi**2 / 180
    assert abs(e_per - expected_per) < mp.mpf("1e-15"), f"Periodic mismatch: {e_per} vs {expected_per}"
    assert abs(e_anti - expected_anti) < mp.mpf("1e-15"), f"Antiperiodic mismatch: {e_anti} vs {expected_anti}"

    # 2. Verify small-mass numerical continuity against massless closed form
    e_small_m = eps_massive_dirac_4d(mp.mpf("0.05"), mp.mpf(0), n_max=300)
    assert abs(e_small_m - expected_per) / expected_per < mp.mpf("1e-2"), "Small-mass limit failed"

    # 3. Verify exact massless critical phase from B_4(x) = 0 -> x(1-x) = 1/sqrt(30)
    x_exact = (1 - mp.sqrt(1 - 4 / mp.sqrt(30))) / 2
    alpha_c_exact = 2 * mp.pi * x_exact
    assert abs(eps_massless_dirac_4d(alpha_c_exact)) < mp.mpf("1e-15")

    # 4. Tabulate alpha_c^(M)(mL) across mass scales
    print("4D Minkowski Massive Dirac Topological Casimir Benchmark (lambda = L/xi -> 0)")
    print("-" * 74)
    print(f"Periodic (mL=0, alpha=0):       {mp.nstr(e_per, 12)}  (exact 2*pi^2/45)")
    print(f"Antiperiodic (mL=0, alpha=pi):  {mp.nstr(e_anti, 12)}  (exact -7*pi^2/180)")
    print(f"Massless critical phase alpha_c(0): {mp.nstr(alpha_c_exact, 12)} rad = {mp.nstr(alpha_c_exact/mp.pi, 10)} * pi")
    print("-" * 74)
    print(f"{'mL':>8} | {'alpha_c (rad)':>16} | {'alpha_c / pi':>14} | {'eps(alpha=0)*L^4':>18}")
    print("-" * 74)

    prev_alpha = mp.mpf(0)
    for mL in [0, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0]:
        ac = alpha_c_exact if mL == 0 else find_critical_phase(mL)
        e0 = eps_massive_dirac_4d(mL, mp.mpf(0))
        assert ac > prev_alpha, f"Expected monotonic increase of alpha_c with mL at mL={mL}"
        assert ac < mp.pi / 2 + mp.mpf("1e-12"), "alpha_c must stay <= pi/2"
        prev_alpha = ac
        print(f"{mL:8.2f} | {mp.nstr(ac, 12):>16} | {mp.nstr(ac/mp.pi, 10):>14} | {mp.nstr(e0, 10):>18}")

    print("-" * 74)
    print("ALL BENCHMARK ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
