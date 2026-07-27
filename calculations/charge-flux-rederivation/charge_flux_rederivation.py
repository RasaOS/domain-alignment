#!/usr/bin/env python3
"""
Re-derive Wheeler's charge formula (ledger F2): Q = Φ × Ψ
("magnetic flux × dielectric flux = charge = 'the Planck'").

Claim decoded: charge is the product of a magnetic flux Φ (Wb) and a
"dielectric flux" Ψ (Coulombs, in his Dollard scheme). Called BOTH
"charge Q" AND "the Planck".

Tests (SI dims over [kg, m, s, A]):
  1. What are the dimensions of Φ_mag × charge?  (Is it charge, or action?)
  2. If it is action, the correct relation with that dimension is flux
     quantization:  h = 2e·Φ0  (action = Cooper-pair charge × flux quantum).
  3. The actual charge<->flux law is Gauss:  Q = ε0·Φ_E  (charge = ε0 ×
     ELECTRIC flux) — verify it lands on charge.
  4. E and B are not two independent fluxes to multiply — one tensor F_μν
     (a boost mixes them); charge SOURCES the field (Gauss/Ampère).
"""
import math
def approx(a, b, tol=1e-9): return abs(a-b) <= tol*max(1.0, abs(b))
def show(v):
    n=['kg','m','s','A']; p=[f"{n[i]}^{v[i]}" for i in range(4) if v[i]] ; return "·".join(p) or "1"
def add(a,b): return [a[i]+b[i] for i in range(4)]

charge = [0,0,1,1]          # A·s
flux_B = [1,2,-2,-1]        # Wb = V·s
flux_E = [1,3,-3,-1]        # V·m = ∮E·dA
eps0   = [-1,-3,4,2]        # F/m
action = [1,2,-1,0]         # J·s

print("="*68); print(" TEST 1 — dimensions of Wheeler's product Φ_mag × Ψ(=charge)"); print("="*68)
prod = add(flux_B, charge)
print(f"  Φ_mag × charge = {show(prod)}   (action J·s = {show(action)})  "
      f"{'== ACTION' if prod==action else '??'}")
print(f"  charge would be {show(charge)}  ->  the product is NOT charge.")
print("  So 'Q = Φ×Ψ = the Planck' is self-inconsistent: the product is")
print("  ACTION (matching 'the Planck' = h), which is NOT charge Q. action ≠ charge.")

print(); print("="*68); print(" TEST 2 — that action dimension is SHARED with h, but '=h' is DEFINITIONAL"); print("="*68)
h=6.62607015e-34; e=1.602176634e-19; Phi0=h/(2*e)
print(f"  Φ0 = h/2e = {Phi0:.6e} Wb   ->   2e·Φ0 = {2*e*Phi0:.6e} J·s   vs h = {h:.6e}")
g2 = approx(2*e*Phi0, h)
print(f"  2e·Φ0 == h ?  {g2}  — but Φ0 IS DEFINED as h/2e, so this is a")
print("  tautology (substitution), NOT a derived result.")
print("  A GENERIC flux × GENERIC charge is an arbitrary action, not h; it")
print("  equals h only for the one pair (Φ0, 2e). So Wheeler's product merely")
print("  SHARES h's dimension (action); it does NOT encode flux quantization")
print("  (the separate law Φ = n·h/2e). Sharing a dimension ≠ being the law.")

print(); print("="*68); print(" CAVEAT — the whole action reading is contingent on Ψ=charge"); print("="*68)
alt = add(flux_B, flux_E)          # Ψ = electric flux (V·m) instead of charge
print(f"  Taking Ψ=charge (Dollard displacement-flux Ψ_D=Q) gave action above.")
print(f"  If instead Ψ = ELECTRIC flux (V·m): Φ_mag × Φ_E = {show(alt)}")
print(f"     — neither action ({show(action)}) nor charge ({show(charge)}).")
print("  So the 'action / the Planck' reading holds ONLY under Ψ=charge; the")
print("  calc is internally consistent with that choice, but it is a choice.")

print(); print("="*68); print(" TEST 3 — the actual charge<->flux law: Gauss  Q = ε0·Φ_E"); print("="*68)
epsF = add(eps0, flux_E)
print(f"  ε0 × Φ_E(electric flux) = {show(epsF)}   {'== charge ✓' if epsF==charge else 'FAIL'}")
eps0v=8.8541878128e-12; Qtest=e
Phi_E = Qtest/eps0v                      # Gauss: total electric flux of charge Q
print(f"  point charge Q=e: Φ_E=Q/ε0={Phi_E:.4e} V·m ; ε0·Φ_E={eps0v*Phi_E:.6e} C vs e={e:.6e}  "
      f"{'ok' if approx(eps0v*Phi_E, e) else 'FAIL'}")
print("  -> charge = ε0 × ELECTRIC flux (Gauss's law). NOT magnetic×dielectric.")

print(); print("="*68); print(" TEST 4 — E & B are one tensor, not two fluxes to multiply"); print("="*68)
print("  E and B are components of the antisymmetric F_μν; a Lorentz boost")
print("  mixes E↔B (so neither is an independent 'flux'), and charge is the")
print("  SOURCE: ∂_μF^μν = μ0 J^ν  (Gauss ∮E·dA = Q/ε0). Wheeler's 'conjugate")
print("  dielectric/magnetic pair' is a folk image of exactly this unification.")

assert prod==action and g2 and epsF==charge and alt!=action and alt!=charge, "gate failed"
print(); print("="*68); print(" VERDICT — mislabeled quantity (calibrated)"); print("="*68)
print("  With Ψ=charge, Φ_mag×Ψ is ACTION (J·s): so Wheeler's 'the Planck'")
print("  label is dimensionally OK, but his 'charge Q' label is WRONG")
print("  (action ≠ charge). That relabel is the real correction. It does NOT")
print("  'derive' or 'express' flux quantization — 2e·Φ0=h is the DEFINITION of")
print("  Φ0 (a tautology), the product only SHARES h's dimension, and even that")
print("  hinges on choosing Ψ=charge. The genuine charge↔flux law is Gauss")
print("  Q = ε0·Φ_E; E and B unify as F_μν, not a product of two fluxes.")
print("  Pattern as before: a real intuition (charge/flux/action are related;")
print("  E&B conjugate) wrapped around a mislabeled, dimensionally-loose formula.")
print("done.")
