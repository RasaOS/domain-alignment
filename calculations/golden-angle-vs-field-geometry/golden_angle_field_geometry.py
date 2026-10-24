#!/usr/bin/env python3
"""
Wheeler ledger C2: do magnetic field lines radiate at the golden angle
137.5077° (=360/φ²), universally and shape-independently — the same angle
as phyllotaxis, galaxies, and DNA? And are his two stated values the same?

Tests:
  1. Ground truth: golden angle = 360/φ² = 360(2−φ) = 137.50776°.
  2. Internal consistency: Wheeler also writes 137.52788° — is that the
     golden angle, or a different number? What φ would produce it?
  3. Magnetic field geometry: a dipole field line's direction angle
     α(θ)=atan(tan θ /2) varies continuously 0°→90° — there is no fixed
     137.5° spacing. (Compare to phyllotaxis, where 137.5° is real.)
  4. Galaxies: measured spiral-arm pitch angles are ~10–40°, not 137.5°.
"""
import math

phi = (1 + 5**0.5) / 2
GOLDEN = 360 / phi**2            # the true golden angle

W1 = 137.5077                    # Wheeler value A (correct golden angle)
W2 = 137.52788                   # Wheeler value B (elsewhere)

def approx(a, b, tol=1e-4):
    return abs(a - b) <= tol * abs(b)

print("=" * 68)
print(" GROUND TRUTH — the golden angle")
print("=" * 68)
print(f"  360/φ²  = 360(2−φ) = {GOLDEN:.5f}°   "
      f"[{'PASS' if approx(GOLDEN, 137.50776, 1e-5) else 'FAIL'}]")
print(f"  φ = {phi:.10f}")

print()
print("=" * 68)
print(" TEST 1 — are Wheeler's two values the same golden angle?")
print("=" * 68)
d1 = W1 - GOLDEN
d2 = W2 - GOLDEN
phi_for_W2 = (360 / W2) ** 0.5          # the 'φ' that would give W2
print(f"  137.5077  − golden = {d1:+.5f}°   -> {'matches golden angle' if abs(d1)<1e-3 else 'off'}")
print(f"  137.52788 − golden = {d2:+.5f}°   -> {'matches' if abs(d2)<1e-3 else 'DOES NOT match (off by %.3f°)' % abs(d2)}")
print(f"  the two Wheeler values differ by {abs(W2-W1):.5f}° — internally inconsistent")
print(f"  a φ of {phi_for_W2:.6f} would be needed for 137.52788 (true φ={phi:.6f})")

print()
print("=" * 68)
print(" TEST 2 — a magnetic DIPOLE has no fixed field-line angle")
print("=" * 68)
print("  Dipole field direction vs radial: α(θ) = atan( tanθ / 2 )")
print("  θ (colatitude)   α (field vs radial)")
for th in (10, 30, 45, 60, 80, 89):
    a = math.degrees(math.atan(math.tan(math.radians(th)) / 2))
    print(f"    {th:6.1f}°          {a:7.2f}°")
print("  -> α sweeps 0°→90° continuously; NO single 137.5° angle appears.")

print()
print("=" * 68)
print(" TEST 3 — cross-domain reality check")
print("=" * 68)
print("  phyllotaxis  : 137.5° IS real (auxin-driven divergence)      [Wheeler right here]")
print("  spiral galaxy: measured arm pitch angles ~10–40°  ≠ 137.5°   [claim fails]")
print("  dipole field : continuous α(θ), shape-DEPENDENT (bar≠ring)   [claim fails]")

assert approx(GOLDEN, 137.50776, 1e-5), "golden-angle ground truth failed"
assert abs(d2) > 1e-2, "expected 137.52788 to differ from golden angle"
print()
print("=" * 68)
print(" VERDICT")
print("=" * 68)
print("  137.5077° IS the golden angle (real, and real in phyllotaxis).")
print("  But 137.52788° is NOT (off 0.020°) — Wheeler's own two values")
print("  disagree. A magnetic dipole's field-line angle varies continuously")
print("  and depends on magnet shape, so there is no universal 137.5°")
print("  magnetic spacing; galaxy pitch angles (10–40°) refute the")
print("  'same angle everywhere' claim. Real constant, misapplied.")
print("done.")
