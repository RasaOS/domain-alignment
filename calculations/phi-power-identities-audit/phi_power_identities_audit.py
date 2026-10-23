#!/usr/bin/env python3
"""
phi-power-identities-audit  (Wheeler ledger C4/C3)

Audit a cluster of golden-ratio claims from Ken Wheeler,
'Uncovering the Missing Secrets of Magnetism' (3rd ed., 2014):

  - true identities:  5 + phi^-3 = 5.236 ;  phi^-3 + 1 = 1.236 ;
                      phi^3 - phi^-3 = 4 ;  1/phi^3 = phi^-3
  - "85/360 = phi^3"
  - magnetic reluctance  Lambda = 1/phi^3  (offered as a fixed constant)
  - "108, 72, 54, 36, 18 all total to 9" as a field property

Pure Python. No numpy, no scipy, no file I/O, no absolute paths.
The only imported constant is the mathematical square root; phi is
derived from its closed form phi = (1 + sqrt(5)) / 2 (definition,
not an invented physical constant).
"""

from math import sqrt, isclose

# ---------------------------------------------------------------------------
# Ground truth  (closed form only -- phi is a MATH constant, derived here)
# ---------------------------------------------------------------------------
PHI  = (1.0 + sqrt(5.0)) / 2.0     # golden ratio, exact closed form
PHI3 = PHI ** 3                     # phi^3
PHI_3 = PHI ** -3                   # phi^-3
PHI6 = PHI ** 6                     # phi^6  (the mislabel factor)

TOL = 1e-9   # tolerance for exact closed-form identities

print("=" * 70)
print("phi-power-identities-audit  --  Wheeler ledger C4/C3")
print("=" * 70)
print()
print("Derived constants (from phi = (1 + sqrt(5))/2):")
print(f"  phi     = {PHI:.10f}   (ground truth 1.6180339887)")
print(f"  phi^3   = {PHI3:.10f}   (ground truth 4.2360679)")
print(f"  phi^-3  = {PHI_3:.10f}   (ground truth 0.2360679)")
print(f"  phi^6   = {PHI6:.10f}")
print()

# ---------------------------------------------------------------------------
# TEST 1  --  the TRUE identities  (this is the GATE)
# ---------------------------------------------------------------------------
print("-" * 70)
print("TEST 1  --  verify the true phi identities  [GATE]")
print("-" * 70)

id_a_lhs = 5.0 + PHI_3        # 5 + phi^-3
id_a_rhs = PHI3 + 1.0         # phi^3 + 1
id_b     = PHI_3 + 1.0        # phi^-3 + 1     -> should be 1.236068
id_c     = PHI3 - PHI_3       # phi^3 - phi^-3 -> should be exactly 4
id_d_lhs = 1.0 / PHI3         # 1/phi^3
id_d_rhs = PHI_3              # phi^-3

print(f"  (a) 5 + phi^-3        = {id_a_lhs:.9f}")
print(f"      phi^3 + 1         = {id_a_rhs:.9f}   equal? {isclose(id_a_lhs, id_a_rhs, abs_tol=TOL)}  (both = 5.236068)")
print(f"  (b) phi^-3 + 1        = {id_b:.9f}   == 1.236068? {isclose(id_b, 1.236068, abs_tol=1e-6)}")
print(f"  (c) phi^3 - phi^-3    = {id_c:.9f}   == 4 exactly? {isclose(id_c, 4.0, abs_tol=TOL)}")
print(f"  (d) 1/phi^3           = {id_d_lhs:.9f}")
print(f"      phi^-3            = {id_d_rhs:.9f}   equal? {isclose(id_d_lhs, id_d_rhs, abs_tol=TOL)}")
print()
print("  --> All four identities hold. These are genuine algebraic facts")
print("      (they follow from phi^2 = phi + 1, i.e. phi^3 = 2phi+1,")
print("       phi^-3 = 2phi-3, so phi^3 - phi^-3 = 4 exactly).")
print()

# ---------------------------------------------------------------------------
# TEST 2  --  audit "85/360 = phi^3"
# ---------------------------------------------------------------------------
print("-" * 70)
print("TEST 2  --  audit the claim  85/360 = phi^3")
print("-" * 70)

ratio = 85.0 / 360.0
err_to_inv = abs(ratio - PHI_3)          # distance to phi^-3
err_to_cube = abs(ratio - PHI3)          # distance to phi^3
mislabel_factor = PHI3 / PHI_3           # = phi^6

print(f"  85/360                = {ratio:.9f}")
print(f"  phi^-3                = {PHI_3:.9f}   |85/360 - phi^-3| = {err_to_inv:.2e}")
print(f"  phi^3                 = {PHI3:.9f}   |85/360 - phi^3|  = {err_to_cube:.2e}")
print(f"  claimed label 'phi^3' vs actual value phi^-3:")
print(f"    ratio phi^3 / phi^-3 = phi^6 = {mislabel_factor:.6f}  (~17.94)")
print()
print("  --> 85/360 = 0.23611 sits ~4.3e-05 from phi^-3 and ~4.0 from phi^3.")
print("      The NUMBER is ~phi^-3; Wheeler's LABEL 'phi^3' is wrong by")
print(f"      a factor phi^6 ~ {mislabel_factor:.2f}.  (Note: 0.23611 != phi^-3 exactly")
print("      either -- it is off by ~4e-05; 85/360 is a near-coincidence, not")
print("      an identity.)")
print()

# ---------------------------------------------------------------------------
# TEST 3  --  reluctance Lambda = 1/phi^3 is dimensionally impossible
# ---------------------------------------------------------------------------
print("-" * 70)
print("TEST 3  --  magnetic reluctance Lambda = 1/phi^3 : dimensional check")
print("-" * 70)
print("  Magnetic reluctance R_m = mmf / flux.")
print("    mmf   : ampere-turns          [A]   (turns dimensionless)")
print("    flux  : weber                 [Wb] = [V*s] = [kg*m^2*A^-1*s^-2]")
print("    R_m   : ampere-turns / weber  [A/Wb] = [1/H]  (inverse henry)")
print()
print("  R_m for a magnetic circuit is R_m = l / (mu * A):")
print("    length l [m], permeability mu [H/m], area A [m^2]  ->  [1/H].")
print("  It scales over MANY orders of magnitude with geometry and material")
print("  (mu_r spans ~1 to ~1e5), so it is NOT a universal number.")
print()
print(f"  A dimensionless constant 0.236 (= phi^-3 = {PHI_3:.6f}) carries NO")
print("  units. A dimensionful quantity [1/H] cannot equal a bare number.")
print("  --> The claim is a category/dimensional error: it equates a")
print("      geometry- and material-dependent [1/H] quantity with a pure")
print("      number. FAILS.")
print()

# ---------------------------------------------------------------------------
# TEST 4  --  "108, 72, 54, 36, 18 all total to 9"  is a base-10 artifact
# ---------------------------------------------------------------------------
print("-" * 70)
print("TEST 4  --  digit-sum-to-9 of {108,72,54,36,18} : field property or artifact?")
print("-" * 70)

def digital_root(n, base=10):
    """Iterated digit sum in the given base until a single digit remains."""
    n = abs(int(n))
    while n >= base:
        s = 0
        m = n
        while m > 0:
            s += m % base
            m //= base
        n = s
    return n

nums = [108, 72, 54, 36, 18]
print("  number   /9?   /18?   digital-root(base10)   digital-root(base8)")
for n in nums:
    print(f"   {n:>4}    {'yes' if n % 9 == 0 else 'no ':>3}   {'yes' if n % 18 == 0 else 'no ':>3}"
          f"          {digital_root(n, 10):>2}                    {digital_root(n, 8):>2}")
print()
print("  Cross-check: digital-root(base 10) == 9  <=>  divisible by 9.")
allroot9 = all(digital_root(n, 10) == 9 for n in nums)
alldiv9  = all(n % 9 == 0 for n in nums)
print(f"    all five give base-10 digital root 9 : {allroot9}")
print(f"    all five divisible by 9             : {alldiv9}")
# An arbitrary, unrelated multiple of 9 also gives 9 -- shows it is automatic.
arb = 9 * 137  # 1233, nothing to do with magnetism
print(f"    arbitrary multiple of 9 (9*137={arb}) digital root(base10) = {digital_root(arb,10)}")
print(f"    same numbers in base 8 give digital roots "
      f"{[digital_root(n,8) for n in nums]}  (NOT all 9)")
print()
print("  --> 'Summing to 9' is the base-10 casting-out-nines fact: ANY")
print("      multiple of 9 has base-10 digital root 9. In base 8 the property")
print("      vanishes. It is a property of the decimal NUMERAL SYSTEM, not of")
print("      any magnetic field. FAILS as physics.")
print()

# ---------------------------------------------------------------------------
# GATE  --  assert the ground-truth checks (script must fix itself, not GT)
# ---------------------------------------------------------------------------
# True identities (exact closed form):
assert isclose(id_a_lhs, id_a_rhs, abs_tol=TOL),          "id (a) 5+phi^-3 = phi^3+1 failed"
assert isclose(id_a_lhs, 5.236068, abs_tol=1e-6),         "id (a) value != 5.236068"
assert isclose(id_b, 1.236068, abs_tol=1e-6),             "id (b) phi^-3+1 != 1.236068"
assert isclose(id_c, 4.0, abs_tol=TOL),                   "id (c) phi^3-phi^-3 != 4"
assert isclose(id_d_lhs, id_d_rhs, abs_tol=TOL),          "id (d) 1/phi^3 != phi^-3"
# Audit facts (ground truth about the two failing claims):
assert isclose(ratio, 0.236111, abs_tol=1e-5),            "85/360 numeric check failed"
assert err_to_inv < 1e-4,                                 "85/360 should be ~phi^-3"
assert err_to_cube > 3.9,                                 "85/360 should be far from phi^3"
assert isclose(mislabel_factor, 17.9442719, abs_tol=1e-5),"phi^6 mislabel factor check failed"
assert allroot9 and alldiv9,                              "digit-root/divisibility check failed"
assert [digital_root(n, 8) for n in nums] != [9] * len(nums), "base-8 should NOT all be 9"

print("=" * 70)
print("VERDICT")
print("=" * 70)
print("The pure identities are TRUE; two specific claims fail.")
print(f"  5 + phi^-3 = phi^3 + 1 = {id_a_lhs:.6f}   [TRUE]")
print(f"  phi^-3 + 1             = {id_b:.6f}   [TRUE]")
print(f"  phi^3 - phi^-3         = {id_c:.6f}        [TRUE, exact]")
print(f"  1/phi^3 = phi^-3       = {PHI_3:.6f}   [TRUE]")
print("  ---")
print(f"  85/360 = {ratio:.5f}  equals phi^-3 (0.23607), NOT the phi^3 (4.236)")
print(f"           Wheeler labels it -- off by phi^6 ~ {mislabel_factor:.1f}   [LABEL WRONG]")
print("  reluctance Lambda is dimensionful [1/H], geometry/material-dependent;")
print("           it cannot equal a bare 0.236                       [DIM ERROR]")
print("  108/72/54/36/18 'summing to 9' is a base-10 artifact of being")
print("           multiples of 9 (fails in base 8)                    [NUMEROLOGY]")
print()
print("GATE PASSED: all ground-truth identity + audit checks hold.")
