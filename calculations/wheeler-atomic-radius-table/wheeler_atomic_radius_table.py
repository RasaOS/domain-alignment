#!/usr/bin/env python3
"""
Topic: wheeler-atomic-radius-table

Claim under test (Ken Wheeler, book p97): a table of atomic radii
  Bi 143, Ti 176, Po 190, Pb 154, Fe 156   (picometres)
is invoked in a bismuth / magneto-geometry argument. The exact assertion is
under-specified in the source, so we (1) verify the numbers are real published
values, (2) test for a golden-ratio pattern in the radii, and (3) test for any
monotone "capacitance / mass" ordering.

Pure Python (stdlib itertools + arithmetic only). No numpy/scipy, no file I/O,
no hardcoded physical constants beyond the ground-truth values supplied in the
task (atomic numbers Z are definitional element identities, not measured
constants).
"""

from itertools import permutations

# ----------------------------------------------------------------------
# Ground truth (supplied in the task; nothing invented here)
# ----------------------------------------------------------------------
PHI = 1.6180339887              # golden ratio
INV_PHI = 1.0 / PHI            # 0.6180339887...

# Clementi/Raimondi/Reinhardt (1963) CALCULATED atomic radii (pm).
# A real published set; Po's calculated value is NOT part of it.
CLEMENTI_CALC = {"Ti": 176, "Fe": 156, "Bi": 143, "Pb": 154}

# Po empirical/covalent radius range (pm) -- a DIFFERENT (empirical) source.
PO_EMPIRICAL_RANGE = (168, 190)

# ----------------------------------------------------------------------
# Claim under test: Wheeler book p97 table (pm)
# ----------------------------------------------------------------------
WHEELER = {"Bi": 143, "Ti": 176, "Po": 190, "Pb": 154, "Fe": 156}

# Atomic numbers Z -- definitional element identity (proton count),
# not a measured physical constant.
Z = {"Bi": 83, "Ti": 22, "Po": 84, "Pb": 82, "Fe": 26}


# ----------------------------------------------------------------------
# TEST 1 -- are the numbers real?  (vs Clementi 1963 calculated set)
# ----------------------------------------------------------------------
print("=" * 66)
print("TEST 1 -- are the numbers real? (vs Clementi 1963 calculated set)")
print("=" * 66)
matches = {}
for el, r_cl in sorted(CLEMENTI_CALC.items()):
    r_w = WHEELER[el]
    ok = (r_w == r_cl)
    matches[el] = ok
    tag = "MATCH" if ok else "MISMATCH"
    print(f"  {el:2s}  Wheeler={r_w:3d} pm   Clementi(calc)={r_cl:3d} pm   {tag}")

po = WHEELER["Po"]
po_lo, po_hi = PO_EMPIRICAL_RANGE
po_in = po_lo <= po <= po_hi
po_tag = "in empirical range" if po_in else "OUT of range"
print(f"  Po  Wheeler={po:3d} pm   Clementi(calc)=(not in set)   "
      f"empirical~{po_lo}-{po_hi} pm  -> {po_tag}")

n_match = sum(matches.values())
print(f"\n  four calc elements matching Clementi: {n_match}/4")
print("  table provenance: MIXED (4 calculated + Po empirical)")


# ----------------------------------------------------------------------
# TEST 2 -- golden-ratio structure in the radii?
# ----------------------------------------------------------------------
print()
print("=" * 66)
print("TEST 2 -- golden-ratio structure in the radii?")
print("=" * 66)
radii = sorted(WHEELER.values())            # [143, 154, 156, 176, 190]
print(f"  radii (pm, sorted): {radii}")
span = max(radii) / min(radii)
print(f"  span ratio max/min = {span:.5f}   (phi={PHI:.5f}, 1/phi={INV_PHI:.5f})")

# all ordered pairwise ratios (5 taken 2 = 20)
ratios = [(a[0] + "/" + b[0], a[1] / b[1]) for a, b in permutations(WHEELER.items(), 2)]
rmin = min(r for _, r in ratios)
rmax = max(r for _, r in ratios)
print(f"  pairwise ratios: n={len(ratios)}, range [{rmin:.5f}, {rmax:.5f}]")


def closest(target):
    lab, val = min(ratios, key=lambda kv: abs(kv[1] - target))
    return lab, val, abs(val - target), abs(val - target) / target * 100.0


lab_p, val_p, d_p, pct_p = closest(PHI)
lab_i, val_i, d_i, pct_i = closest(INV_PHI)
print(f"  closest to phi   ({PHI:.5f}): {lab_p:8s} = {val_p:.5f}  "
      f"(off {d_p:.5f}, {pct_p:.2f}%)")
print(f"  closest to 1/phi ({INV_PHI:.5f}): {lab_i:8s} = {val_i:.5f}  "
      f"(off {d_i:.5f}, {pct_i:.2f}%)")

for tol in (0.02, 0.05, 0.10):
    n = sum(1 for _, r in ratios
            if abs(r - PHI) / PHI <= tol or abs(r - INV_PHI) / INV_PHI <= tol)
    print(f"  ratios within {int(tol * 100):2d}% of phi or 1/phi: {n}/{len(ratios)}")

phi_reachable = (rmax >= PHI) or (rmin <= INV_PHI)
print(f"  is phi (or 1/phi) even reachable given the radius span? {phi_reachable}")


# ----------------------------------------------------------------------
# TEST 3 -- monotone ordering by Z / mass / "capacitance"?
# ----------------------------------------------------------------------
print()
print("=" * 66)
print("TEST 3 -- monotone ordering by Z / mass / 'capacitance'?")
print("=" * 66)
by_z = sorted(WHEELER.keys(), key=lambda el: Z[el])
seq = [WHEELER[el] for el in by_z]
print("  element order by Z: " +
      ", ".join(f"{el}(Z={Z[el]},r={WHEELER[el]})" for el in by_z))
print(f"  radii in Z order: {seq}")
inc = all(seq[i] < seq[i + 1] for i in range(len(seq) - 1))
dec = all(seq[i] > seq[i + 1] for i in range(len(seq) - 1))
print(f"  strictly increasing with Z? {inc}")
print(f"  strictly decreasing with Z? {dec}")
print(f"  monotone with Z? {inc or dec}")
print(f"  concrete inversion: Fe(Z={Z['Fe']})={WHEELER['Fe']} pm  >  "
      f"Pb(Z={Z['Pb']})={WHEELER['Pb']} pm   (higher Z, smaller radius)")
heavy = [WHEELER['Pb'], WHEELER['Bi'], WHEELER['Po']]
print(f"  heavy trio by Z: Pb(82)={WHEELER['Pb']}, Bi(83)={WHEELER['Bi']}, "
      f"Po(84)={WHEELER['Po']}  ->  {heavy}  non-monotone (mass tracks Z here)")


# ----------------------------------------------------------------------
# GATE -- ground-truth checks (my ground truth is correct)
# ----------------------------------------------------------------------
print()
print("=" * 66)
print("GATE -- ground-truth checks")
print("=" * 66)
assert abs(PHI * INV_PHI - 1.0) < 1e-12, "phi*(1/phi) != 1"
for el, r_cl in CLEMENTI_CALC.items():
    assert WHEELER[el] == r_cl, f"{el} does not match Clementi calc ({WHEELER[el]} != {r_cl})"
assert PO_EMPIRICAL_RANGE[0] <= WHEELER["Po"] <= PO_EMPIRICAL_RANGE[1], "Po not in empirical range"
print("  PASS: Ti/Fe/Bi/Pb match Clementi (1963) calculated radii exactly")
print("  PASS: Po=190 lies in the empirical range 168-190 (mixed table)")
print("  PASS: phi*(1/phi)=1 (constant sanity)")


# ----------------------------------------------------------------------
# VERDICT
# ----------------------------------------------------------------------
print()
print("=" * 66)
print("VERDICT")
print("=" * 66)
print(
    "Real numbers, no pattern. Ti=176, Fe=156, Bi=143, Pb=154 are exactly the\n"
    "Clementi (1963) CALCULATED atomic radii (Po 190 is from an empirical set\n"
    "-> the table is MIXED), so the values are genuine published data, not\n"
    "invented. But they show no golden-ratio structure: the radii span only\n"
    "190/143 = 1.329, so phi (1.618) is not even reachable by any pairwise\n"
    "ratio (nearest approach ~18%), and 0 of 20 ratios land within 10% of phi\n"
    "or 1/phi. And there is no monotone capacitance/mass ordering: radii by Z\n"
    "go 176,156,154,143,190 (non-monotone) -- e.g. Fe(Z=26)=156 > Pb(Z=82)=154.\n"
    "The numbers are real; the implied harmonic/capacitance pattern is not."
)
