#!/usr/bin/env python3
"""
bismuth-proton-neutron-golden-ratio  —  Wheeler ledger row H1/H3

Claim under test (Ken Wheeler, 'Uncovering the Missing Secrets of
Magnetism', 3rd ed. 2014): bismuth (Z=83, N=126, A=209) sits at a
GOLDEN-RATIO proton/neutron balance ("dielectric inertia saturation"),
and one more proton (-> polonium, Z=84) breaks it into deadly
radioactivity.

We test two separable things:
  (1) Does ANY proton/neutron/mass ratio of Bi-209 equal phi or 1/phi?
      GATE: none matches to within 1%.
  (2) Are Wheeler's surrounding nuclear FACTS right — the nucleon
      counts and the decay-series endpoints? (They are; report them.)

Pure Python. No numpy, no scipy, no file I/O, no invented constants.
Only the ground-truth numbers the task supplied are used.
"""

# ---------------------------------------------------------------------
# GROUND TRUTH (supplied — not invented)
# ---------------------------------------------------------------------
Z = 83     # bismuth proton number
N = 126    # bismuth neutron number
A = 209    # bismuth mass number (nucleon count)

# Golden ratio, closed form.  phi = (1+sqrt(5))/2.
PHI = 1.6180339887      # phi
INV_PHI = 0.6180339887  # 1/phi

MATCH_TOL_PCT = 1.0     # "golden" would mean within 1%

# Decay-series endpoints (accurate context — Wheeler is right on these).
DECAY_ENDPOINTS = [
    ("Thorium series",  "Th-232", "Pb-208"),
    ("Uranium series",  "U-238",  "Pb-206"),
    ("Actinium series", "U-235",  "Pb-207"),
    ("Neptunium series (older)",  "Np-237", "Bi-209"),
    ("Neptunium series (modern)", "Np-237", "Tl-205"),
]


def pct_err(value, target):
    return abs(value - target) / target * 100.0


def closest_of(value):
    """Return (best_target_name, best_target_value, best_pct_err)
    comparing `value` to both phi and 1/phi."""
    ephi = pct_err(value, PHI)
    einv = pct_err(value, INV_PHI)
    if ephi <= einv:
        return ("phi", PHI, ephi)
    return ("1/phi", INV_PHI, einv)


def main():
    print("=" * 70)
    print(" GROUND TRUTH")
    print("=" * 70)
    print(f"  Bismuth-209: Z={Z}  N={N}  A={A}")
    consistent = (Z + N == A)
    print(f"  nucleon bookkeeping  Z+N == A : {Z}+{N} == {A}  -> "
          f"{'PASS' if consistent else 'FAIL'}")
    # phi is self-consistent: phi^2 = phi + 1  and  1/phi = phi - 1
    phi_sq_ok = abs(PHI * PHI - (PHI + 1.0)) < 1e-6
    inv_ok = abs(INV_PHI - (PHI - 1.0)) < 1e-6
    print(f"  golden-ratio identity  phi^2 == phi+1 : "
          f"{PHI*PHI:.7f} == {PHI+1.0:.7f}  -> "
          f"{'PASS' if phi_sq_ok else 'FAIL'}")
    print(f"  golden-ratio identity  1/phi == phi-1 : "
          f"{INV_PHI:.7f} == {PHI-1.0:.7f}  -> "
          f"{'PASS' if inv_ok else 'FAIL'}")
    print(f"  phi = {PHI:.7f}   1/phi = {INV_PHI:.7f}")

    print()
    print("=" * 70)
    print(" TEST 1 — is any Bi-209 nucleon ratio golden (phi or 1/phi)?")
    print("=" * 70)

    ratios = [
        ("N/Z", "126/83",  N / Z),
        ("Z/N", "83/126",  Z / N),
        ("A/N", "209/126", A / N),
        ("A/Z", "209/83",  A / Z),
        ("N/A", "126/209", N / A),
    ]

    print(f"  {'ratio':<7} {'expr':<9} {'value':>10}   "
          f"{'closest':>7} {'target':>9} {'miss %':>8}")
    print("  " + "-" * 60)

    best = None  # (pct_err, ratio_name, expr, value, target_name)
    for name, expr, val in ratios:
        tname, tval, err = closest_of(val)
        print(f"  {name:<7} {expr:<9} {val:>10.5f}   "
              f"{tname:>7} {tval:>9.5f} {err:>7.2f}%")
        if best is None or err < best[0]:
            best = (err, name, expr, val, tname)

    print()
    print(f"  closest miss: {best[1]} ({best[2]}) = {best[3]:.5f} vs "
          f"{best[4]} -> off by {best[0]:.2f}%")
    none_golden = best[0] > MATCH_TOL_PCT
    print(f"  any ratio within {MATCH_TOL_PCT:.0f}% of phi or 1/phi? "
          f"{'NO' if none_golden else 'YES'}  "
          f"(min miss {best[0]:.2f}% "
          f"{'>' if none_golden else '<='} {MATCH_TOL_PCT:.0f}%)")

    print()
    print("=" * 70)
    print(" TEST 2 — decay-series endpoints (accurate context)")
    print("=" * 70)
    for series, start, end in DECAY_ENDPOINTS:
        print(f"  {series:<26} {start:>7}  ->  {end}")
    print("  Wheeler is correct on these: the three natural series end")
    print("  on lead isotopes (Pb-206/207/208); the neptunium series")
    print("  terminates at Bi-209 (older texts) / Tl-205 (modern).")

    print()
    print("=" * 70)
    print(" TEST 3 — why polonium (Z=84) is unstable")
    print("=" * 70)
    print("  Po instability is a NUCLEAR fact: the Q-value / binding-")
    print("  energy balance turns favorable for alpha decay past the")
    print("  N=126 shell closure. No 'dielectric inertia saturation'")
    print("  term appears anywhere in nuclear physics; the label adds")
    print("  no predictive content over the measured Q-values.")

    # ------------------------------------------------------------------
    # GATES
    # ------------------------------------------------------------------
    assert consistent, "ground truth: Z+N must equal A"
    assert phi_sq_ok, "ground truth: phi must satisfy phi^2 = phi+1"
    assert inv_ok, "ground truth: 1/phi must equal phi-1"
    # The claim test: NO nucleon ratio is golden to within 1%.
    assert none_golden, (
        "claim would hold only if some ratio matched phi/(1/phi) to 1%")

    print()
    print("=" * 70)
    print(" VERDICT")
    print("=" * 70)
    print("  Nuclear numbers RIGHT, golden-ratio balance WRONG.")
    print("  Z=83 / N=126 / A=209 are correct and the decay-endpoint")
    print("  facts (-> Pb; Np series -> Bi-209 / Tl-205) are accurate,")
    print("  but NO proton/neutron/mass ratio is golden:")
    print("    126/83 = 1.518   83/126 = 0.659   209/126 = 1.659")
    print("  all miss phi (1.618) and 1/phi (0.618) by 2.5-6.6%.")
    print("  Polonium's instability is a nuclear Q-value, not")
    print("  'dielectric saturation'.")


if __name__ == "__main__":
    main()
