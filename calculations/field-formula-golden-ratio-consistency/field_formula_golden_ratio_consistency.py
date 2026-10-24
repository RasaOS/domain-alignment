#!/usr/bin/env python3
"""
Wheeler ledger C1: the "Magnetic & Dielectric Field Formula" places field
boundary radii at the ratios  φ⁻³ : φ⁻² : 2φ : φ³
(0.23606 : 0.38197 : 3.23606 : 4.23606), and calls the gyromagnetic
"precession movement" = φ⁻³ = 0.236.

Tests:
  1. Ground truth (GATE): the four φ values, plus the two exact identities
     2φ + 1 = φ³  and  φ³ − φ⁻³ = 4.
  2. Are the four "field radii" a self-similar set (geometric progression)?
     Compute the three consecutive ratios and show they are NOT constant
     (φ, 2φ³≈8.47, φ²/2≈1.31) — an ad hoc quartet, not nested "shells".
  3. A magnetic dipole |B| ∝ 1/r³ is scale-free: the radius where |B|
     crosses a threshold B_thr is r = (k/B_thr)^(1/3). Tabulate r across
     thresholds to show the boundary radius slides continuously — there
     are NO intrinsic φ-spaced boundary radii.
  4. Dimensional note: a gyromagnetic ratio / precession rate is
     dimensionful (rad·s⁻¹·T⁻¹, or MHz/T), so "precession = 0.236"
     (a bare number) is a category error.
"""

phi   = (1 + 5**0.5) / 2      # the ONLY constant used — golden ratio
inv3  = phi**-3               # φ⁻³
inv2  = phi**-2               # φ⁻²
two_p = 2 * phi               # 2φ
cube  = phi**3               # φ³


def approx(a, b, tol=1e-5):
    return abs(a - b) <= tol * max(1.0, abs(b))


print("=" * 68)
print(" GROUND TRUTH (GATE) — the four φ values + two exact identities")
print("=" * 68)
print(f"  φ        = {phi:.10f}")
print(f"  φ⁻³      = {inv3:.7f}   expect 0.2360680   "
      f"[{'PASS' if approx(inv3, 0.2360680) else 'FAIL'}]")
print(f"  φ⁻²      = {inv2:.7f}   expect 0.3819660   "
      f"[{'PASS' if approx(inv2, 0.3819660) else 'FAIL'}]")
print(f"  2φ       = {two_p:.7f}   expect 3.2360680   "
      f"[{'PASS' if approx(two_p, 3.2360680) else 'FAIL'}]")
print(f"  φ³       = {cube:.7f}   expect 4.2360680   "
      f"[{'PASS' if approx(cube, 4.2360680) else 'FAIL'}]")
id1 = two_p + 1 - cube        # should be 0 exactly
id2 = (cube - inv3) - 4.0     # should be 0 exactly
print(f"  identity 2φ+1 = φ³ :  residual = {id1:+.2e}   "
      f"[{'PASS' if abs(id1) < 1e-12 else 'FAIL'}]")
print(f"  identity φ³−φ⁻³ = 4:  residual = {id2:+.2e}   "
      f"[{'PASS' if abs(id2) < 1e-12 else 'FAIL'}]")

print()
print("=" * 68)
print(" TEST 1 — are the four radii a self-similar (geometric) set?")
print("=" * 68)
radii = [inv3, inv2, two_p, cube]
labels = ["φ⁻³", "φ⁻²", "2φ", "φ³"]
r1 = inv2 / inv3      # = φ
r2 = two_p / inv2     # = 2φ·φ² = 2φ³
r3 = cube / two_p     # = φ²/2
print("  ordered radii:  " + "  ".join(f"{l}={v:.5f}" for l, v in zip(labels, radii)))
print(f"  consecutive ratios:")
print(f"    φ⁻²/φ⁻³ = {r1:.5f}   (= φ)")
print(f"    2φ /φ⁻² = {r2:.5f}   (= 2φ³)")
print(f"    φ³ /2φ  = {r3:.5f}   (= φ²/2)")
spread = max(r1, r2, r3) / min(r1, r2, r3)
print(f"  ratios span {min(r1,r2,r3):.3f}..{max(r1,r2,r3):.3f} "
      f"(factor {spread:.2f}) — NOT constant.")
print("  -> the quartet is NOT a geometric progression / not nested shells.")

print()
print("=" * 68)
print(" TEST 2 — a dipole |B| ∝ 1/r³ is scale-free: no intrinsic radius")
print("=" * 68)
print("  boundary radius where |B| crosses B_thr:  r = (k/B_thr)^(1/3),  k=1")
print("   B_thr        r=(k/B_thr)^(1/3)")
k = 1.0
prev = None
for b_thr in (0.1, 0.5, 1.0, 2.0, 5.0, 10.0):
    r = (k / b_thr) ** (1.0 / 3.0)
    tag = "" if prev is None else f"   (×{r/prev:.3f} vs previous row)"
    print(f"   {b_thr:6.2f}       {r:10.5f}{tag}")
    prev = r
print("  -> r moves smoothly with the CHOSEN threshold; nothing pins it")
print("     to φ⁻³, φ⁻², 2φ, or φ³. No φ-spaced boundary radii exist.")

print()
print("=" * 68)
print(" TEST 3 — dimensional check on 'precession = 0.236'")
print("=" * 68)
print("  A gyromagnetic ratio / precession rate carries units:")
print("    [γ] = rad·s⁻¹·T⁻¹   (equivalently MHz/T)")
print("  φ⁻³ = 0.236 is a pure (dimensionless) number.")
print("  Equating a dimensionful rate to a bare number is a category")
print("  error — the value changes with the unit system, φ⁻³ does not.")

# ---- GATE: ground-truth checks only ----
assert approx(inv3, 0.2360680), "φ⁻³ ground truth failed"
assert approx(inv2, 0.3819660), "φ⁻² ground truth failed"
assert approx(two_p, 3.2360680), "2φ ground truth failed"
assert approx(cube, 4.2360680), "φ³ ground truth failed"
assert abs(id1) < 1e-12, "identity 2φ+1=φ³ failed"
assert abs(id2) < 1e-12, "identity φ³−φ⁻³=4 failed"
# corroborating (non-ground-truth) structural checks
assert not (approx(r1, r2, 1e-3) and approx(r2, r3, 1e-3)), \
    "ratios unexpectedly constant"

print()
print("=" * 68)
print(" VERDICT")
print("=" * 68)
print("  True φ arithmetic, physically ungrounded. The φ identities are")
print("  exact (2φ+1=φ³, φ³−φ⁻³=4), but the four 'field radii' are not")
print(f"  even a self-similar set (consecutive ratios {r1:.2f}, {r2:.2f}, {r3:.2f}),")
print("  and a dipole field |B|∝1/r³ is scale-free — its boundary radius")
print("  slides continuously with the chosen threshold, so there are no")
print("  intrinsic φ-spaced shells. 'Precession=0.236' equates a")
print("  dimensionful rate to a bare number.")
print("done.")
