#!/usr/bin/env python3
"""
Wheeler's visible photon energies via E = hc/lambda.

Ledger rows J2/J4 (Ken Wheeler, "Uncovering the Missing Secrets of
Magnetism", 3rd ed. 2014): Wheeler calls Einstein's photoelectric account
"a lie" and denies that real electrons are emitted -- yet he concedes the
threshold law E = hf and lists visible photon energies:
    2.95 / 2.64 / 2.34 / 2.14 / 2.00 / 1.77 eV.

This script tests that list on its own terms:

  TEST 1  For each Wheeler eV value, compute lambda = hc/E and map it to a
          visible color. GATE: the six wavelengths fall in the visible band
          (380-700 nm), land on the expected canonical values, and run in
          correct spectral order (violet -> red).

  TEST 2  Show these ARE the standard E = hc/lambda photon energies, i.e.
          Wheeler affirms the exact photon relation (E = hf, hf = hc/lambda
          via c = f*lambda) whose particle he elsewhere denies.
          Round-trip lambda -> E reproduces his numbers -> self-contradiction.

  TEST 3  Note (illustrative, NOT gated) that photoelectrons are directly
          detected, counted, and energy-analyzed: stopping potential and
          Millikan's verification of K_max = hf - W. This refutes the
          "no electrons emitted" claim.

Ground-truth constant (the ONLY physical constant used in the gate):
    hc = 1239.841984 eV*nm   (CODATA-consistent product; E[eV] = hc / lambda[nm])

Pure Python. No numpy/scipy. No file I/O.
"""

# ---------------------------------------------------------------------------
# GROUND TRUTH (do not invent constants)
# ---------------------------------------------------------------------------
HC_EV_NM = 1239.841984          # h*c in eV*nm; E[eV] = HC_EV_NM / lambda[nm]
VISIBLE_LO_NM = 380.0           # approximate visible-band edges
VISIBLE_HI_NM = 700.0

# Wheeler's conceded visible photon-energy list (eV) and the canonical
# visible wavelengths (nm) + colors they are meant to map to.
WHEELER = [
    # eV,   expected_nm (rounded), expected_color
    (2.95, 420, "violet"),
    (2.64, 470, "blue"),
    (2.34, 530, "green"),
    (2.14, 579, "yellow"),
    (2.00, 620, "orange"),
    (1.77, 700, "red"),
]


def color_of(nm):
    """Standard visible-spectrum color bins (nm), half-open [lo, hi)."""
    bins = [
        (380, 450, "violet"),
        (450, 495, "blue"),
        (495, 570, "green"),
        (570, 590, "yellow"),
        (590, 625, "orange"),
        (625, 750, "red"),
    ]
    for lo, hi, name in bins:
        if lo <= nm < hi:
            return name
    return "out-of-band"


def lam_from_eV(E):
    return HC_EV_NM / E


def eV_from_lam(nm):
    return HC_EV_NM / nm


# ---------------------------------------------------------------------------
# TEST 1 -- E -> lambda -> color
# ---------------------------------------------------------------------------
print("=" * 68)
print("TEST 1  Wheeler eV -> wavelength (lambda = hc/E) -> visible color")
print("        hc = %.6f eV*nm" % HC_EV_NM)
print("=" * 68)
print("  %-8s %-12s %-9s %-9s %-8s" %
      ("E (eV)", "lambda (nm)", "round nm", "expect", "color"))
print("  " + "-" * 52)

computed = []
for E, exp_nm, exp_color in WHEELER:
    lam = lam_from_eV(E)
    lam_r = round(lam)
    col = color_of(lam_r)
    computed.append((E, lam, lam_r, col, exp_nm, exp_color))
    print("  %-8.2f %-12.4f %-9d %-9d %-8s" % (E, lam, lam_r, exp_nm, col))

# ---------------------------------------------------------------------------
# TEST 2 -- round-trip: these ARE the E = hc/lambda photon energies
# ---------------------------------------------------------------------------
print()
print("=" * 68)
print("TEST 2  Round-trip lambda -> E reproduces Wheeler's own numbers")
print("        (E = hf and hf = hc/lambda via c = f*lambda are the SAME law)")
print("=" * 68)
print("  %-10s %-12s %-12s %-10s" %
      ("expect nm", "E=hc/lam eV", "Wheeler eV", "|diff| eV"))
print("  " + "-" * 48)

max_roundtrip_err = 0.0
for E, lam, lam_r, col, exp_nm, exp_color in computed:
    E_back = eV_from_lam(exp_nm)          # from the canonical color wavelength
    diff = abs(E_back - E)
    max_roundtrip_err = max(max_roundtrip_err, diff)
    print("  %-10d %-12.4f %-12.2f %-10.4f" % (exp_nm, E_back, E, diff))

print()
print("  max round-trip discrepancy: %.4f eV (Wheeler quotes 2-3 sig figs)"
      % max_roundtrip_err)
print("  -> Wheeler AFFIRMS the exact photon relation E = hf = hc/lambda")
print("     that he elsewhere calls 'a lie'. Self-contradiction.")

# ---------------------------------------------------------------------------
# TEST 3 -- photoelectrons are real, detected, and energy-analyzed
#           (illustrative example; NOT part of the ground-truth gate)
# ---------------------------------------------------------------------------
print()
print("=" * 68)
print("TEST 3  Photoelectrons are directly measured (refutes 'no electrons')")
print("=" * 68)
print("  Einstein photoelectric equation:  K_max = h*f - W = hc/lambda - W")
print("  Stopping potential:               e*V_stop = K_max  =>")
print("                                    V_stop[V] = K_max[eV] (numerically)")
print()
# Illustrative work function (a measured MATERIAL property, clearly flagged --
# NOT a gated ground-truth constant). Sodium ~2.28 eV is textbook-typical.
W_illustrative_eV = 2.28   # illustrative only; not asserted
print("  Illustrative metal (W ~ %.2f eV, e.g. sodium; NOT a gated constant):"
      % W_illustrative_eV)
print("  %-12s %-12s %-14s %-12s" %
      ("lambda(nm)", "E_ph(eV)", "K_max(eV)", "V_stop(V)"))
print("  " + "-" * 50)
for E, lam, lam_r, col, exp_nm, exp_color in computed:
    E_ph = E
    K_max = E_ph - W_illustrative_eV
    if K_max > 0:
        print("  %-12d %-12.2f %-14.2f %-12.2f" % (exp_nm, E_ph, K_max, K_max))
    else:
        print("  %-12d %-12.2f %-14s %-12s" %
              (exp_nm, E_ph, "(below thr.)", "-"))
print()
print("  Photoelectrons are detected as a current, counted (rate scales with")
print("  intensity), and energy-analyzed via the stopping potential; Millikan")
print("  (1916) confirmed K_max = hf - W and measured h this way. The electron")
print("  is not inferred -- it is collected. 'No electrons emitted' is false.")

# ---------------------------------------------------------------------------
# GROUND-TRUTH GATE
# ---------------------------------------------------------------------------
# 1) Each computed (rounded) wavelength matches the canonical visible value.
for E, lam, lam_r, col, exp_nm, exp_color in computed:
    assert lam_r == exp_nm, \
        "lambda mismatch at E=%.2f eV: got %d nm, expected %d nm" % (E, lam_r, exp_nm)

# 2) Each wavelength sits in the visible band 380-700 nm.
for E, lam, lam_r, col, exp_nm, exp_color in computed:
    assert VISIBLE_LO_NM <= lam_r <= VISIBLE_HI_NM, \
        "lambda %d nm (E=%.2f eV) outside visible band" % (lam_r, E)

# 3) Colors match the expected spectral assignment.
for E, lam, lam_r, col, exp_nm, exp_color in computed:
    assert col == exp_color, \
        "color mismatch at %d nm: got %s, expected %s" % (lam_r, col, exp_color)

# 4) Correct spectral order: energy decreasing => wavelength strictly increasing.
lams = [c[2] for c in computed]
assert all(lams[i] < lams[i + 1] for i in range(len(lams) - 1)), \
    "wavelengths not in strictly increasing (violet->red) order"

# 5) Round-trip photon relation holds to Wheeler's quoted precision (<0.01 eV).
assert max_roundtrip_err < 0.01, \
    "round-trip E=hc/lambda discrepancy too large: %.4f eV" % max_roundtrip_err

# ---------------------------------------------------------------------------
# VERDICT
# ---------------------------------------------------------------------------
print()
print("=" * 68)
print("VERDICT")
print("=" * 68)
print("""Correct numbers, self-contradictory stance.

All six of Wheeler's energies map via E = hc/lambda (hc = 1239.84 eV*nm)
to the right visible colors, in order:
    2.95 eV -> 420 nm violet
    2.64 eV -> 470 nm blue
    2.34 eV -> 530 nm green
    2.14 eV -> 579 nm yellow
    2.00 eV -> 620 nm orange
    1.77 eV -> 700 nm red

Wheeler thereby AFFIRMS the exact photon relation E = hf = hc/lambda that
he elsewhere calls 'a lie' -- the round-trip lambda -> E reproduces his own
numbers to < 0.01 eV. And photoelectrons are directly detected, counted,
and energy-analyzed (stopping potential; Millikan's K_max = hf - W),
refuting the claim that 'no electrons are emitted'.

GATE PASSED.""")
