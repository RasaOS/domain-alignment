#!/usr/bin/env python3
"""
Test the framework's Phase Gradient Law (the "Atla-Tane Force"):

        F = -∇φ            (EQUATIONS.md:126, phase-mechanics §2; interpretive·postulate)

CALIBRATED VERSION (after adversarial review). The honest structure is a SPLIT:

  (A) THE FORCE LAW itself, F = -∇φ, is the DEFINITION of a conservative force
      (⇔ ∇×F = 0). It recovers inverse-square/Hooke by definition — a restatement,
      not a prediction — and it is FALSE as a universal force law (rotational
      fields, the magnetic Lorentz force qv×B, and friction are not -∇(scalar)).

  (B) THE REAL, FALSIFIABLE, CONFIRMED CONTENT — quantized circulation
      ∮∇φ·dℓ = 2πn — does NOT come from the force law. It comes from a SEPARATE
      premise (φ is a single-valued phase; the physical object is e^{iφ}, φ mod 2π)
      via the companion winding relation q = ∮∇φ·dℓ. That is standard topology
      (Onsager–Feynman / London), scale-free, and NOT framework-derived.

Note the two-hats hazard: in TEST 1 φ is a scalar potential (energy units); in
TEST 2/3 φ is a dimensionless angle mod 2π. Different objects, same symbol.
"""
import math
def approx(a, b, tol=1e-6): return abs(a - b) <= tol * max(1.0, abs(b))

# ===============================================================
print("=" * 70)
print(" (A) THE FORCE LAW  F=-∇φ  — a RESTATEMENT of 'conservative force'")
print("=" * 70)
k = 3.0
def dfd(f, r, h=1e-6): return (f(r+h) - f(r-h)) / (2*h)
ok_rec = True
for r in (0.5, 1.0, 2.0, 5.0):
    Fn = -dfd(lambda x: k/x, r); Fa = k/r**2; ok_rec &= approx(Fn, Fa, 1e-4)
    print(f"  φ=k/r  r={r:>4}: -dφ/dr={Fn:+.5f}  k/r²={Fa:+.5f}  {'ok' if approx(Fn,Fa,1e-4) else 'FAIL'}")
for r in (0.5, 1.0, 2.0):
    Fn = -dfd(lambda x: 0.5*k*x*x, r); Fa = -k*r; ok_rec &= approx(Fn, Fa, 1e-4)
    print(f"  φ=½κr² r={r:>4}: -dφ/dr={Fn:+.5f}  -κr ={Fa:+.5f}  {'ok' if approx(Fn,Fa,1e-4) else 'FAIL'}")
print("  -> recovers inverse-square + Hooke. But that is what 'force from a scalar")
print("     potential' MEANS (∇×F=0). A restatement, not a prediction.")

print()
print(" LIMIT — F=-∇φ is NOT the universal force law:")
# rotational field F=(-y, x): closed-loop work != 0  ->  not a gradient
N = 200000; circ = 0.0
for i in range(N):
    th = 2*math.pi*i/N; th2 = 2*math.pi*(i+1)/N
    x, y = math.cos(th), math.sin(th)
    dx, dy = math.cos(th2)-math.cos(th), math.sin(th2)-math.sin(th)
    circ += (-y)*dx + (x)*dy           # ∮F·dℓ for F=(-y,x)
curl = 2.0                              # ∂x/∂x - ∂(-y)/∂y = 1-(-1)
print(f"  rotational F=(-y,x): ∮F·dℓ = {circ:+.4f}  (= 2π = {2*math.pi:.4f}) ≠ 0,"
      f"  curl = {curl:.0f} ≠ 0  -> NOT -∇(any scalar)")
print("  likewise the magnetic Lorentz force qv×B (velocity-dependent) and kinetic")
print("  friction are non-conservative -> 'all force is -∇φ' is FALSE.")
ok_limit = approx(circ, 2*math.pi, 1e-3)

# ===============================================================
print()
print("=" * 70)
print(" (B) THE WINDING RELATION  q=∮∇φ·dℓ  — the real content (SEPARATE premise)")
print("=" * 70)
print("  φ here is a single-valued PHASE (angle mod 2π), NOT the energy potential")
print("  of (A). Single-valuedness of e^{iφ} ⇒ integer winding (topology π₁(S¹)=ℤ):")
def winding(n, M=100000):
    tot = 0.0; prev = 0.0
    for i in range(1, M+1):
        cur = n*(2*math.pi*i/M); tot += cur-prev; prev = cur
    return tot
ok_wind = True
for n in (1, 2, 3, 7, -4):
    c = winding(n); ok_wind &= approx(c, 2*math.pi*n, 1e-6)
    print(f"    n={n:>3}: ∮∇φ·dℓ = {c:+.5f}   2πn = {2*math.pi*n:+.5f}   {'ok' if approx(c,2*math.pi*n,1e-6) else 'FAIL'}")
print("  This quantization is pure topology + the winding relation — the FORCE LAW")
print("  contributes nothing to it. It is imported standard physics, not derived here.")

print()
print(" Is it real? (yes — measured; Onsager–Feynman / London):")
h = 6.62607015e-34; e = 1.602176634e-19; m_He4 = 6.6446573357e-27
kappa = h/m_He4; Phi0 = h/(2*e)
print(f"    superfluid circulation quantum κ=h/m = {kappa:.4e} m²/s  (meas ≈9.97e-8) {'ok' if approx(kappa,9.97e-8,2e-3) else 'FAIL'}")
print(f"    SC flux quantum               Φ0=h/2e = {Phi0:.4e} Wb   (2.0678e-15)    {'ok' if approx(Phi0,2.0678e-15,1e-3) else 'FAIL'}")
ok_real = approx(kappa,9.97e-8,2e-3) and approx(Phi0,2.0678e-15,1e-3)

# ===============================================================
print()
print("=" * 70)
print(" SCALE & DIMENSIONS")
print("=" * 70)
print("  A dimensionless phase φ makes -∇φ a 1/length, NOT a force; a real force")
print("  needs an energy/amplitude coupling (the framework's own P=Ψ²∇φ carries a")
print("  κ|Ψ|² prefactor). The winding 2πn is dimensionless; the physical scales")
print("  κ=h/m, Φ0=h/2e come from h,m,e — inputs, not framework-derived. Scale-free.")

assert ok_rec and ok_limit and ok_wind and ok_real, "a gate failed"
print()
print("=" * 70)
print(" VERDICT — split, calibrated")
print("=" * 70)
print("  (A) F=-∇φ as a force law: a RESTATEMENT of 'conservative force' (∇×F=0).")
print("      Recovers inverse-square/Hooke by definition; carries no novel or")
print("      independently-falsifiable content; and is FALSE as a universal law")
print("      (rotational fields, magnetic Lorentz qv×B, friction are not -∇φ).")
print("  (B) The genuine physics near it — quantized circulation ∮∇φ·dℓ=2πn,")
print("      real & measured (κ=nh/m, Φ0=h/2e) — belongs to the SINGLE-VALUED-PHASE")
print("      premise + the winding relation q=∮∇φ·dℓ, is standard (Onsager–Feynman/")
print("      London), scale-free, and NOT a consequence of the force law.")
print("  Divisor note: nature allows ALL integer windings (multiply-quantized")
print("  vortices are observed in BECs / mesoscopic SCs; selection among integers")
print("  is ENERGETIC, not a divisor rule) — a divisor restriction holds only as")
print("  the framework's post-v0.17.0 CONTEXTUAL reading, and 'divisor' specifically")
print("  has no support from vortex physics.")
print("done.")
