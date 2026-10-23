#!/usr/bin/env python3
"""
phi-cubed-ferrocell-geometry — Wheeler ledger C4/E1.

Claim under test (Ken Wheeler): the ferrocell light pattern demonstrates
phi^3 "field incommensurability" (5 + phi^-3 = 5.236) and shows a REGULAR
PENTAGON (intrinsic 5-fold symmetry) belonging to the magnetic field itself.

Two independent things get checked here, and they land on opposite sides:

  (1) the arithmetic identity  5 + phi^-3 = phi^3 + 1 = 5.236068  --> it is
      exactly TRUE (a closed-form golden-ratio identity, phi^3 - phi^-3 = 4);

  (2) whether the ferrocell rosette is intrinsic phi/pentagon geometry, or a
      Malus's-law polarization caustic set by the CROSSED POLARIZERS. A
      ferrocell is a magneto-optic cell viewed between crossed polarizers;
      the transmitted (isogyre) intensity is I ∝ sin^2(2(alpha - alpha_pol)),
      where alpha is the local field-aligned optic-axis angle. That produces
      dark brushes with 2/4-fold symmetry that TRACK the polarizer angle --
      never an intrinsic 5-fold pentagon.

Pure standard library. No numpy/scipy, no file I/O, no hard-coded physical
constants beyond the supplied ground truth (phi and the 5.236 identity
target). Everything else is derived.
"""

import math

# ----------------------------- ground truth --------------------------------
PHI          = 1.6180339887   # golden ratio  (given; nothing invented)
TARGET_5236  = 5.236068       # 5 + phi^-3 = phi^3 + 1  (given, 6 dp)
TOL          = 1e-6

def deg(r): return r * 180.0 / math.pi
def rad(d): return d * math.pi / 180.0


# ================================================================
#  TEST 1 (GATE) — the phi^3 identity is exact arithmetic
# ================================================================
def test_phi_identity():
    phi3   = PHI ** 3
    phi_m3 = PHI ** -3
    lhs    = 5.0 + phi_m3          # Wheeler's "5 + phi^-3"
    rhs    = phi3 + 1.0            # the identity's other face
    diff43 = phi3 - phi_m3         # exact algebra: = 4

    # closed forms from phi^2 = phi + 1 :  phi^3 = 2phi+1 ,  phi^-3 = 2phi-3
    phi3_alg   = 2 * PHI + 1
    phi_m3_alg = 2 * PHI - 3

    print("=" * 68)
    print(" TEST 1 (GATE) — the phi^3 identity  5 + phi^-3 = phi^3 + 1")
    print("=" * 68)
    print("  phi                = %.10f" % PHI)
    print("  phi^3              = %.10f   (2phi+1 = %.10f)" % (phi3, phi3_alg))
    print("  phi^-3             = %.10f   (2phi-3 = %.10f)" % (phi_m3, phi_m3_alg))
    print("  phi^3 - phi^-3     = %.10f   (exact algebra -> 4)" % diff43)
    print("  5 + phi^-3         = %.10f" % lhs)
    print("  phi^3 + 1          = %.10f" % rhs)
    print("  target (given)     = %.10f" % TARGET_5236)
    print("  |lhs - rhs|        = %.2e" % abs(lhs - rhs))
    print("  |lhs - 5.236068|   = %.2e" % abs(lhs - TARGET_5236))
    print("  => 5 + phi^-3 = phi^3 + 1 = 5.236068 : the identity is TRUE.")
    print()
    return lhs, rhs, diff43


# ================================================================
#  TEST 2 — the ferrocell rosette is a Malus's-law caustic
# ================================================================
# Malus, crossed polarizers, field-aligned optic axis at angle alpha:
#   I ∝ sin^2( 2 (alpha - alpha_pol) )   -> DARK when alpha ≡ alpha_pol (mod 90)
def malus_crossed(alpha, alpha_pol):
    return math.sin(2.0 * (alpha - alpha_pol)) ** 2

# field-direction models around the sample, as a function of azimuth theta:
def radial_alpha(theta):
    # field radiates from a pole face -> local optic axis points along azimuth
    return theta

def dipole_alpha(theta):
    # in-plane magnetic dipole (moment along x); field direction angle:
    bx = 3.0 * math.cos(theta) ** 2 - 1.0
    by = 3.0 * math.sin(theta) * math.cos(theta)
    return math.atan2(by, bx)


def find_brushes(alpha_func, alpha_pol_deg, n=3600, thresh=1e-3):
    """Dark brush = contiguous run of near-zero-intensity samples (wrap-aware).
    Returns the list of brush-center azimuths, in degrees, sorted."""
    apol = rad(alpha_pol_deg)
    inten = [malus_crossed(alpha_func(rad(360.0 * k / n)), apol) for k in range(n)]
    dark  = [v < thresh for v in inten]

    start = next((i for i in range(n) if not dark[i]), None)
    if start is None:
        return []                      # (never happens for these models)

    runs, cur = [], []
    for step in range(n):
        j = (start + step) % n
        if dark[j]:
            cur.append(j)
        elif cur:
            runs.append(cur); cur = []
    if cur:
        runs.append(cur)

    centers = []
    for run in runs:
        angs = [360.0 * j / n for j in run]
        a0   = angs[0]
        adj  = [((a - a0 + 180.0) % 360.0) - 180.0 for a in angs]
        centers.append((a0 + sum(adj) / len(adj)) % 360.0)
    centers.sort()
    return centers


def period_dev(alpha_func, alpha_pol_deg, shift_deg, n=720):
    """Max |I(theta) - I(theta+shift)| — ~0 means shift is a symmetry."""
    apol = rad(alpha_pol_deg)
    m = 0.0
    for k in range(n):
        th = rad(360.0 * k / n)
        ts = rad(360.0 * k / n + shift_deg)
        m = max(m, abs(malus_crossed(alpha_func(th), apol)
                       - malus_crossed(alpha_func(ts), apol)))
    return m


def circ_close(a, b, tol=0.6):
    return abs(((a - b + 180.0) % 360.0) - 180.0) < tol


def test_ferrocell_optics():
    print("=" * 68)
    print(" TEST 2 — ferrocell brush pattern is Malus optics, not a pentagon")
    print("=" * 68)

    # --- Malus sanity: extinction when field aligns with a polarizer ---
    ext = malus_crossed(rad(0.0), rad(0.0))   # alpha - alpha_pol = 0
    brt = malus_crossed(rad(45.0), rad(0.0))  # 45 deg -> maximum
    print("  Malus check:  I(aligned)   = %.2e   (extinction / dark brush)" % ext)
    print("                I(45 deg)     = %.6f   (bright)" % brt)
    print()

    # --- radial field: the classic 4-brush 'Maltese cross' ---
    r0  = find_brushes(radial_alpha, 0.0)
    r30 = find_brushes(radial_alpha, 30.0)
    print("  RADIAL field  (alpha = theta):")
    print("    polarizer @  0 deg -> dark brushes at %s  (n=%d)"
          % (["%.1f" % c for c in r0], len(r0)))
    print("    polarizer @ 30 deg -> dark brushes at %s  (n=%d)"
          % (["%.1f" % c for c in r30], len(r30)))
    if len(r0) >= 2:
        sp = sorted((round((r0[i + 1] - r0[i]) % 360.0)) for i in range(len(r0) - 1))
        print("    brush spacing      = %s deg  (Maltese cross: 90, NOT 72)" % sp)

    # rotate the polarizer -> the whole pattern rotates by the same amount:
    rotates = all(any(circ_close(c30, c0 + 30.0) for c0 in r0) for c30 in r30)
    print("    rotate polarizer +30 deg -> every brush moves +30 deg : %s" % rotates)
    print("    => the pattern is fixed by the POLARIZERS, not the field's phi.")
    print()

    # --- dipole field: still even-fold, never 5 ---
    d0 = find_brushes(dipole_alpha, 0.0)
    print("  DIPOLE field  (in-plane moment):")
    print("    polarizer @  0 deg -> %d dark brushes at %s"
          % (len(d0), ["%.1f" % c for c in d0]))
    print("    (even-fold isogyre set; count is even, never 5)")
    print()

    # --- pentagon vs. the pattern's actual symmetry ---
    dev90 = period_dev(radial_alpha, 0.0, 90.0)   # 4-fold (radial) symmetry?
    dev72 = period_dev(radial_alpha, 0.0, 72.0)   # 5-fold (pentagon) symmetry?
    print("  Rotational symmetry of the radial pattern I(theta):")
    print("    max|I(t) - I(t+90 deg)| = %.2e  -> 90 deg IS a symmetry (4-fold)" % dev90)
    print("    max|I(t) - I(t+72 deg)| = %.4f    -> 72 deg is NOT (no pentagon)" % dev72)
    print("    A regular pentagon needs 72 deg (5-fold) symmetry; the caustic")
    print("    has 4-fold (radial) / 2-fold (dipole). The pentagon is a hand")
    print("    overlay, not field geometry.")
    print()

    return {
        "ext": ext, "brt": brt,
        "radial_n0": len(r0), "radial_n30": len(r30),
        "radial_rotates": rotates,
        "dipole_n": len(d0),
        "dev90": dev90, "dev72": dev72,
    }


# ================================================================
#  RUN + GATE + VERDICT
# ================================================================
def main():
    lhs, rhs, diff43 = test_phi_identity()
    R = test_ferrocell_optics()

    print("=" * 68)
    print(" GATE — ground-truth checks")
    print("=" * 68)

    # (1) the phi^3 identity is exact arithmetic
    assert abs(diff43 - 4.0) < TOL,               "phi^3 - phi^-3 != 4"
    assert abs(lhs - rhs) < 1e-9,                 "5+phi^-3 != phi^3+1"
    assert abs(lhs - TARGET_5236) < TOL,          "5+phi^-3 != 5.236068"
    # (2) Malus's law: extinction when field aligns w/ polarizer, bright at 45
    assert R["ext"] < 1e-12,                       "no extinction at alignment"
    assert R["brt"] > 1.0 - 1e-9,                  "not bright at 45 deg"
    # (3) the pattern is crossed-polarizer geometry, not an intrinsic pentagon
    assert R["radial_n0"] == 4,                    "radial != 4-brush cross"
    assert R["radial_n30"] == 4,                   "radial (rot) != 4 brushes"
    assert R["radial_rotates"],                    "pattern doesn't track polarizer"
    assert R["dev90"] < 1e-6,                       "90 deg not a symmetry"
    assert R["dev72"] > 0.5,                        "72 deg (pentagon) looks like a symmetry"
    assert (R["dipole_n"] % 2 == 0) and R["dipole_n"] != 5, "dipole brush count is 5-fold?!"
    print("  all GATE assertions PASSED")
    print()

    print("=" * 68)
    print(" VERDICT")
    print("=" * 68)
    print("""  The phi identity is true; the pentagon is an optics artifact.
  5 + phi^-3 = phi^3 + 1 = 5.236068 is exact arithmetic (phi^3 - phi^-3 = 4),
  but the ferrocell rosette is a Malus's-law polarization caustic
  (I ∝ sin^2(2(alpha - alpha_pol))) whose dark brushes TRACK the crossed-
  polarizer angle and carry 2/4-fold -- not intrinsic 5-fold -- symmetry:
  radial field -> 4-brush Maltese cross (90 deg spacing), dipole -> 8 brushes,
  and rotating the polarizers rotates the whole pattern. The regular pentagon
  is a hand overlay, not field geometry, so the image does NOT evidence
  phi^3 'field incommensurability'.""")


if __name__ == "__main__":
    main()
