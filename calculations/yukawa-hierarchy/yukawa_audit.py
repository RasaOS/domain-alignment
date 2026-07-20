#!/usr/bin/env python3
"""
Audit A — Does the single geometric coupling kappa DERIVE the Yukawa mass
hierarchy and the numeric outputs (m3 ~= 0.058 eV, delta_CP ~= -87 deg), or
do the VEV terms (alpha_i) and complex VEV phases (phi_ij) carry the physics?

Claim under audit (spectral-triple.md sec 5 / EQUATIONS.md row):
  (D_F)_ij = kappa^{|n_i - n_j|}, kappa ~= 0.24, on flavor points n_i = {1,2,5}
  M_f = D_F + H_vev, with claimed eigenvalues
    m3 ~= 1 + kappa (1 + a1)
    m2 ~= 1 - kappa (1 + a1)
    m1 ~= 1 - kappa^4 (1 + a3)^2 - kappa^6 (1 + a2)^2
  outputs: m3 ~= 0.058 eV (neutrino), delta_CP ~ -87 deg,
    th12 ~= kappa(1+a1)/2, th23 ~ kappa^3, th13 ~ kappa^4,
    delta ~= phi12 + phi23 - phi13.

Method: ground truth FIRST, then attack the hierarchy SHAPE, count free
parameters vs genuine outputs, and test whether delta_CP / m3 are derived
or set by a fit/scale. No absolute paths; runnable as-is.
"""

import numpy as np

np.set_printoptions(precision=6, suppress=True)
KAPPA = 0.24
SITES = [1, 2, 5]

# Observed charged-lepton masses (MeV) — comparison ground truth.
M_E, M_MU, M_TAU = 0.5110, 105.66, 1776.86


def sep(t):
    print("\n" + "=" * 72)
    print(t)
    print("=" * 72)


# ----------------------------------------------------------------------
# 0. GROUND TRUTH — must pass before any novel number is interpreted.
# ----------------------------------------------------------------------
def ground_truth():
    sep("0. GROUND TRUTH (validate solver before interpreting)")
    ok = True

    # (a) singular values of a diagonal matrix == |diagonal| exactly.
    d = np.array([3.0, -7.0, 0.25])
    D = np.diag(d)
    sv = np.linalg.svd(D, compute_uv=False)
    err_a = np.max(np.abs(np.sort(sv) - np.sort(np.abs(d))))
    print(f"(a) diag SVD vs |diag|: max err = {err_a:.2e}")
    ok &= err_a < 1e-12

    # (b) known symmetric 3x3 with closed-form eigenvalues.
    #     [[2,1,0],[1,2,1],[0,1,2]] has eigenvalues 2, 2 +/- sqrt(2).
    A = np.array([[2.0, 1, 0], [1, 2, 1], [0, 1, 2]])
    w = np.sort(np.linalg.eigvalsh(A))
    exact = np.sort([2 - np.sqrt(2), 2.0, 2 + np.sqrt(2)])
    err_b = np.max(np.abs(w - exact))
    print(f"(b) 3x3 symmetric eig vs closed form: max err = {err_b:.2e}")
    ok &= err_b < 1e-12

    print(f"GROUND TRUTH {'PASS' if ok else 'FAIL'}")
    assert ok, "ground truth failed — do not interpret novel numbers"
    return ok


# ----------------------------------------------------------------------
# Build D_F and the mass matrix.
# ----------------------------------------------------------------------
def build_DF(sites=SITES, kappa=KAPPA):
    n = len(sites)
    D = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            D[i, j] = kappa ** abs(sites[i] - sites[j])
    return D


def claimed_formula_eigs(kappa, a1, a2, a3):
    """The three eigenvalue APPROXIMATIONS written in spectral-triple.md sec 5."""
    m3 = 1 + kappa * (1 + a1)
    m2 = 1 - kappa * (1 + a1)
    m1 = 1 - kappa ** 4 * (1 + a3) ** 2 - kappa ** 6 * (1 + a2) ** 2
    return np.array([m1, m2, m3])


# ----------------------------------------------------------------------
# 1. Does kappa ALONE (alpha=0) produce the hierarchy?
# ----------------------------------------------------------------------
def kappa_only():
    sep("1. kappa-ONLY hierarchy (alpha = 0): does one coupling make the spread?")
    print(f"|n_i - n_j| on {SITES}: "
          f"|1-2|=1, |1-5|=4, |2-5|=3  -> exponents {{1,3,4}}")
    D = build_DF()
    print("D_F =\n", D)
    eig = np.sort(np.linalg.eigvalsh(D))
    sv = np.sort(np.linalg.svd(D, compute_uv=False))
    print(f"eigenvalues (sorted)      = {eig}")
    print(f"singular values (sorted)  = {sv}")

    # closed-form approximation vs true matrix eigenvalues
    approx = np.sort(claimed_formula_eigs(KAPPA, 0, 0, 0))
    print(f"claimed-formula eigs a=0  = {approx}")
    print(f"formula-vs-matrix max err = {np.max(np.abs(np.sort(eig)-approx)):.3e}")

    # the hierarchy the model predicts vs the one nature shows
    r_model = sv / sv.max()
    print(f"\nMODEL mass ratios (sv / sv_max, alpha=0) = {r_model}")
    print(f"   model spread (max/min)  = {sv.max()/sv.min():.3f}  "
          f"(= {np.log10(sv.max()/sv.min()):.2f} decades)")

    lep = np.array([M_E, M_MU, M_TAU])
    r_lep = lep / lep.max()
    print(f"OBSERVED lepton ratios (m/m_tau)         = {r_lep}")
    print(f"   lepton spread (m_tau/m_e) = {M_TAU/M_E:.1f}  "
          f"(= {np.log10(M_TAU/M_E):.2f} decades)")
    print("\n--> kappa alone gives THREE O(1) numbers clustered near 1;")
    print("    the real lepton hierarchy spans ~3.5 decades. kappa supplies")
    print("    essentially NONE of the hierarchy magnitude.")
    return sv


# ----------------------------------------------------------------------
# 2. How much hierarchy does alpha carry? Fit alpha to the leptons.
# ----------------------------------------------------------------------
def alpha_carries_hierarchy():
    sep("2. Do the alpha (VEV) terms carry the hierarchy? (fit to leptons)")
    # Using the claimed closed-form eigenvalues, solve for alpha so the
    # RATIOS match the observed charged leptons. Overall scale is a 4th knob.
    # m3/m2 = (1+k(1+a1))/(1-k(1+a1)) must equal m_tau/m_mu.
    k = KAPPA
    ratio_32 = M_TAU / M_MU
    # (1+x)/(1-x) = ratio -> x = (ratio-1)/(ratio+1), x = k(1+a1)
    x = (ratio_32 - 1) / (ratio_32 + 1)
    a1 = x / k - 1
    m3 = 1 + x
    m2 = 1 - x
    print(f"target m_tau/m_mu = {ratio_32:.3f}")
    print(f"  -> required k(1+a1) = {x:.4f}  ->  a1 = {a1:.4f}")
    print(f"  (a1 is an O(1)-to-O(10) FREE knob doing the 2-3 splitting; "
          f"kappa=0.24 is inert)")

    # now m1: match m1/m2 = m_e/m_mu. m1 = 1 - k^4(1+a3)^2 - k^6(1+a2)^2.
    # one equation, two unknowns (a2,a3): infinitely many solutions -> set a2=0.
    m1_target = (M_E / M_MU) * m2
    a2 = 0.0  # fixed by hand — the m1 equation is underdetermined in (a2,a3)
    # 1 - m1 = k^4(1+a3)^2 + k^6  (a2=0)
    rhs = 1 - m1_target - k ** 6
    a3 = np.sqrt(max(rhs, 0)) / k ** 2 - 1
    m1 = 1 - k ** 4 * (1 + a3) ** 2 - k ** 6
    print(f"target m_e/m_mu   = {M_E/M_MU:.4e}")
    print(f"  -> need m1 = {m1_target:.5f}; with a2=0, a3 = {a3:.4f}")
    print(f"     (a2 free & UNDETERMINED -> the m1 equation is underdetermined:")
    print(f"      2 VEV knobs a2,a3 for 1 mass -> a continuum of fits)")

    eig_fit = np.sort([m1, m2, m3])
    r_fit = eig_fit / eig_fit.max()
    r_lep = np.sort([M_E, M_MU, M_TAU]) / M_TAU
    print(f"\nfitted eigenvalue ratios = {r_fit}")
    print(f"observed lepton ratios   = {r_lep}")
    print(f"match max err            = {np.max(np.abs(r_fit-r_lep)):.2e}")
    print("\n--> 3 masses reproduced by 3 free alpha (a1,a2,a3) [+ 1 scale].")
    print("    Params >= outputs. Exact fit with alpha to spare -> NO")
    print("    predictive content. kappa does not set the ratios.")
    return a1, a2, a3


# ----------------------------------------------------------------------
# 2b. Variance decomposition: fraction of log-mass spread from kappa vs alpha
# ----------------------------------------------------------------------
def variance_decomposition():
    sep("2b. Sensitivity: share of the hierarchy set by kappa vs by alpha")
    k = KAPPA
    # kappa-only spread (alpha=0), in log10:
    sv0 = np.sort(np.linalg.svd(build_DF(), compute_uv=False))
    span_k = np.log10(sv0.max() / sv0.min())
    # spread once alpha is turned on to reach the lepton hierarchy:
    span_target = np.log10(M_TAU / M_E)
    print(f"log10 spread from kappa alone (alpha=0)   = {span_k:.3f} decades")
    print(f"log10 spread needed for charged leptons   = {span_target:.3f} decades")
    print(f"fraction of the hierarchy kappa supplies   = "
          f"{span_k/span_target*100:.1f}%")
    print(f"fraction the alpha (VEV) terms must supply = "
          f"{(1-span_k/span_target)*100:.1f}%")
    print("\n--> alpha carries ~95%+ of the hierarchy; kappa carries a few %.")


# ----------------------------------------------------------------------
# 3. delta_CP: is -87 deg a prediction or a sum of 3 FREE phases?
# ----------------------------------------------------------------------
def delta_cp():
    sep("3. delta_CP = phi12 + phi23 - phi13 : prediction or 3 free phases?")
    rng = np.random.default_rng(0)
    N = 200000
    p12 = rng.uniform(-np.pi, np.pi, N)
    p23 = rng.uniform(-np.pi, np.pi, N)
    p13 = rng.uniform(-np.pi, np.pi, N)
    delta = np.angle(np.exp(1j * (p12 + p23 - p13)))  # wrap to (-pi, pi]
    ddeg = np.degrees(delta)
    # is the -87 deg value special, or just one draw?
    hist, edges = np.histogram(ddeg, bins=12, range=(-180, 180))
    print("delta distribution over uniform free phases (deg bins):")
    for h, lo, hi in zip(hist, edges[:-1], edges[1:]):
        print(f"  [{lo:7.1f},{hi:7.1f}) : {h/N*100:5.2f}%")
    print(f"\nmean |density| deviation from uniform (8.33%/bin) = "
          f"{np.std(hist/N*100):.3f} pp")
    # show that -87 is reachable and generic
    frac_near_m87 = np.mean(np.abs(ddeg - (-87)) < 5) * 100
    print(f"fraction of random phase draws within 5 deg of -87 = "
          f"{frac_near_m87:.2f}%  (a few % -> nothing special)")
    print("\n--> delta is a LINEAR COMBINATION of 3 unconstrained VEV phases.")
    print("    It is UNIFORM on the full circle: -87 deg is one choice among")
    print("    all values, NOT a derived prediction. 3 free phases -> 1 output.")


# ----------------------------------------------------------------------
# 4. m3 = 0.058 eV : derived or an overall-scale fit?
# ----------------------------------------------------------------------
def m3_scale():
    sep("4. m3 ~= 0.058 eV : derived number or overall-scale fit?")
    sv = np.sort(np.linalg.svd(build_DF(), compute_uv=False))
    m3_dimensionless = sv.max()
    target_eV = 0.058
    scale = target_eV / m3_dimensionless
    print(f"largest dimensionless eigenvalue (alpha=0) = {m3_dimensionless:.4f}")
    print(f"to land m3 = {target_eV} eV, overall scale  = {scale:.5f} eV")
    print(f"  (0.058 eV = sqrt(dm^2_atm) ~ 0.05 eV, the KNOWN atmospheric scale)")
    print("  The eigenvalue is O(1) and dimensionless; the eV value comes")
    print("  ENTIRELY from choosing the overall (VEV x Yukawa-norm) scale.")
    print("\n--> m3 = 0.058 eV is a SCALE FIT to the measured atmospheric mass,")
    print("    not a derived output. The model fixes ratios (badly), never")
    print("    the absolute eV scale.")


# ----------------------------------------------------------------------
# 5. Parameter vs output ledger.
# ----------------------------------------------------------------------
def ledger():
    sep("5. PARAMETER LEDGER (free inputs vs genuine outputs)")
    print("""  FREE PARAMETERS (real d.o.f.):
    kappa                     1  (fixed 0.24 by fiat; inert for hierarchy)
    alpha_1, alpha_2, alpha_3 3  (VEV reals -> set the mass ratios)
    overall mass scale        1  (sets the eV / MeV magnitude, e.g. m3)
    phi12, phi23, phi13       3  (complex VEV phases -> set delta_CP)
    ---------------------------------------------------------------
    TOTAL free reals          8

  GENUINE OUTPUTS claimed:
    m1, m2, m3                3  (fit by alpha_i + scale)
    theta12,theta23,theta13   3  (ordering ~ kappa powers is the ONE real
                                  qualitative kappa-output; VALUES wrong/CKM)
    delta_CP                  1  (= sum of 3 free phases -> any value)
    ---------------------------------------------------------------
    TOTAL outputs             7

  Free params (8) >= outputs (7).  The masses (3 alpha + scale for 3 masses)
  and delta_CP (3 phases for 1 angle) are OVERDETERMINED-FREE: exact fits
  with parameters to spare. The single genuine kappa-derived structure is
  the small-angle ORDERING theta12 > theta23 > theta13 (~ kappa/2, k^3, k^4)
  -- qualitatively CKM-like, quantitatively too small for PMNS
  (see calculations/flavor-transport, Test H).""")


if __name__ == "__main__":
    ground_truth()
    kappa_only()
    alpha_carries_hierarchy()
    variance_decomposition()
    delta_cp()
    m3_scale()
    ledger()
    sep("VERDICT")
    print("""FIT dressed as derivation. The single coupling kappa does NOT derive
the mass hierarchy: on {1,2,5} it yields three O(1) eigenvalues (spread
< 0.3 decades) against the leptons' ~3.5-decade hierarchy. The alpha VEV
terms carry ~95%+ of the hierarchy and fit 3 masses with 3 free reals
(+ scale). delta_CP is a sum of 3 unconstrained phases -> uniform ->
-87 deg is a choice, not a prediction. m3 = 0.058 eV is an overall-scale
fit to the known atmospheric scale. Only the small-angle mixing ORDERING
is a genuine (but CKM-sized, PMNS-failing) kappa output.""")
