#!/usr/bin/env python3
"""
Test the v2 manifesto's one quantitative claim (points 1, 4, 8):
    "Newton's gravitational constant G IS the elasticity-to-density ratio
     of the Aether."

Method: pure dimensional analysis (SI base dims as vectors over [m, kg, s]),
plus the numerical bridge. Elasticity here = a modulus (bulk/Young/rigidity),
units Pascals; density = kg/m^3. Both readings ('elasticity/density' as
K/rho) give the same dimension.

Ground truth:
  (1) elasticity/density has the dimension of velocity^2   (this is the
      classic elastic-aether result: wave speed = sqrt(modulus/density)).
  (2) G does NOT have that dimension.
  (3) the factor needed to bridge elasticity/density -> G is length/mass.
  (4) numerically, with elasticity/density tuned to c^2 (the historical
      elastic-aether value), the required length/mass factor is exactly
      G/c^2 -> you must already know G to 'derive' G. Circular.
"""

# dimension vectors: [meter, kilogram, second]
def sub(a, b): return [a[i]-b[i] for i in range(3)]
def show(v):
    names = ['m','kg','s']
    parts = [f"{names[i]}^{v[i]}" for i in range(3) if v[i]!=0]
    return "·".join(parts) if parts else "dimensionless"

modulus  = [-1, 1, -2]   # Pa = N/m^2 = kg·m^-1·s^-2   (elasticity)
density  = [-3, 1,  0]   # kg·m^-3
velocity = [ 1, 0, -1]   # m·s^-1
G_dim    = [ 3,-1, -2]   # m^3·kg^-1·s^-2

E_over_rho = sub(modulus, density)         # elasticity / density
vel_sq     = [2*velocity[i] for i in range(3)]
bridge     = sub(G_dim, E_over_rho)        # what you must multiply by to reach G

print("="*70)
print(" CLAIM (v2 pts 1,4,8):  G  =  elasticity / density  of the Aether")
print("="*70)
print(f"  elasticity (modulus)     : {show(modulus)}")
print(f"  density                  : {show(density)}")
print(f"  elasticity / density     : {show(E_over_rho)}")
print(f"  velocity^2  (for compare): {show(vel_sq)}")
print(f"  G                        : {show(G_dim)}")
print()

g1 = (E_over_rho == vel_sq)
g2 = (G_dim != E_over_rho)
g3 = (bridge == sub(velocity,velocity)[:0] or bridge == [1,-1,0])  # length/mass
print(" GROUND TRUTH")
print(f"  (1) elasticity/density == velocity^2 ?  {g1}   "
      f"[{'PASS' if g1 else 'FAIL'}]  -> it is a SPEED squared, not G")
print(f"  (2) G differs from elasticity/density?  {g2}   "
      f"[{'PASS' if g2 else 'FAIL'}]")
print(f"  (3) bridge factor dimension            : {show(bridge)}   "
      f"[{'PASS' if bridge==[1,-1,0] else 'FAIL'}]  -> you must supply a length/mass")
print()

# numerical bridge
c = 2.99792458e8            # m/s
G = 6.674e-11              # m^3 kg^-1 s^-2
E_rho = c**2               # elastic-aether value: modulus/density -> c^2
LM_required = G / E_rho    # length/mass factor needed so (E/rho)*(L/M) = G
G_over_c2   = G / c**2

print("="*70)
print(" NUMERICAL BRIDGE — what scale must you smuggle in?")
print("="*70)
print(f"  elastic-aether value  elasticity/density = c^2 = {E_rho:.3e} m^2/s^2")
print(f"  (a SPEED^2 — historically THIS is how the elastic aether gave the")
print(f"   speed of light, MacCullagh/Maxwell; it is not a coupling constant)")
print(f"  required length/mass factor  L/M = G / (elasticity/density) = {LM_required:.3e} m/kg")
print(f"  G / c^2                                                     = {G_over_c2:.3e} m/kg")
g4 = abs(LM_required - G_over_c2)/G_over_c2 < 1e-12
print(f"  (4) required L/M == G/c^2 ?  {g4}   [{'PASS' if g4 else 'FAIL'}]")
print(f"      -> the 'missing scale' is exactly G/c^2 (the geometrized")
print(f"         mass->length conversion). You need G to obtain G. CIRCULAR.")
print()

assert g1 and g2 and (bridge==[1,-1,0]) and g4, "gate FAILED"
print("="*70)
print(" VERDICT")
print("="*70)
print("  'G = elasticity/density of the Aether' is dimensionally impossible.")
print("  elasticity/density is a VELOCITY SQUARED (m^2/s^2) — it is the aether")
print("  wave-speed^2 (the classic elastic-aether formula for c^2, and the")
print("  same K/rho that sets a superfluid's sound speed c_s^2), NOT the")
print("  gravitational coupling G (m^3/kg/s^2).")
print()
print("  To convert that speed^2 into G you must multiply by a length/mass")
print("  scale, and the required scale is exactly G/c^2 — so the derivation")
print("  presupposes G. This is the session's scale-freedom theorem again:")
print("  a dimensionful coupling cannot be built from scale-free medium")
print("  ratios without inserting a scale, and here the inserted scale IS G.")
print("done.")
