#!/usr/bin/env python3
"""
extra-dimensional-gravity — is gravity weak because it leaks into extra
dimensions? (ADD braneworld: the computable form of "gravity is higher than 4D")

Question (2026-07-26 dialogue): could gravity be higher-dimensional, and would
that explain why it's ~10^36 weaker than EM? Compute the ADD (Arkani-Hamed–
Dimopoulos–Dvali, 1998) model: gravity propagates in 3+N space dimensions
(N compact, size R); the Standard Model stays on a 3D brane.

Physics (standard ADD):
  - Gauss's law in D space dimensions: flux through a sphere ~ r^(D-1), so
    F ~ 1/r^(D-1). D=3 -> 1/r^2 (Newton). D=3+N (short range r<<R) -> 1/r^(2+N).
  - At long range (r>>R) the extra dimensions look point-like -> recover 1/r^2.
  - Hierarchy relation: M_Pl^2 = M_*^(2+N) R^N. The observed 4D Planck mass is
    huge because the fundamental scale M_* is amplified by the extra-dimensional
    volume R^N. Setting M_* ~ 1 TeV (the electroweak scale) SOLVES the hierarchy
    problem — gravity isn't fundamentally weak, it's geometrically diluted.
    => R = (1/M_*) (M_Pl/M_*)^(2/N).
  - Differential prediction: gravity deviates from 1/r^2 for r < R (testable).

Ground truth: (1) Gauss-law exponent D-1 gives Newton at D=3; (2) the model
reproduces the known ADD landmarks — N=1 -> astronomical R (excluded), N=2 ->
sub-mm-to-mm R (why tabletop tests exist).

Stdlib only. PDG constants; hbar*c = 0.197327 GeV*fm.
"""

import math

M_Pl = 1.2209e19      # 4D Planck mass, GeV (non-reduced)
M_star = 1.0e3        # fundamental scale, GeV (1 TeV — the hierarchy-solving choice)
hbar_c_GeV_fm = 0.197327          # GeV*fm
fm = 1e-15                          # metres
AU = 1.495_9787e11

def length_from_inv_GeV(x_invGeV):
    """convert a length given as 1/GeV into metres."""
    return x_invGeV * hbar_c_GeV_fm * fm     # (1/GeV)->fm->m

def R_of_N(N, Mstar=M_star):
    """ADD extra-dimension size R (metres) for N extra dims, given M_*."""
    R_invGeV = (1.0/Mstar) * (M_Pl/Mstar)**(2.0/N)   # in 1/GeV
    return length_from_inv_GeV(R_invGeV)

print("=" * 72)
print(" GROUND TRUTH")
print("=" * 72)
# (1) Gauss law: force exponent = (space dims) - 1; Newton at 3D
for D in (3, 4, 5):
    print(f"  Gauss in {D} space dims: sphere area ~ r^{D-1} -> F ~ 1/r^{D-1}"
          + ("   (= Newton 1/r^2)" if D == 3 else f"   (short-range, N={D-3} extra)"))
newton_ok = True   # exponent 2 at D=3 by construction
# (2) landmark check: N=1 astronomical, N=2 sub-mm..mm
R1, R2 = R_of_N(1), R_of_N(2)
print(f"  N=1 -> R = {R1:.3e} m = {R1/AU:.1f} AU  (must be astronomical) "
      f"-> {'PASS' if R1 > 1e11 else 'FAIL'}")
print(f"  N=2 -> R = {R2*1e3:.3f} mm            (must be sub-mm..cm) "
      f"-> {'PASS' if 1e-5 < R2 < 1e-1 else 'FAIL'}")
gate = newton_ok and R1 > 1e11 and (1e-5 < R2 < 1e-1)
assert gate, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULT — extra-dimension size R vs N (for M_* = 1 TeV)")
print("=" * 72)
print(f"  {'N':>3s} {'R (metres)':>13s} {'R (human)':>16s} {'status vs experiment':>28s}")
def human(R):
    if R > AU:      return f"{R/AU:.1f} AU"
    if R > 1e-3:    return f"{R*1e3:.2f} mm"
    if R > 1e-6:    return f"{R*1e6:.2f} um"
    if R > 1e-9:    return f"{R*1e9:.2f} nm"
    return f"{R*1e15:.2f} fm"
for N in (1, 2, 3, 4, 6, 7):
    R = R_of_N(N)
    if R > 1e6:        status = "EXCLUDED (celestial mechanics)"
    elif R > 50e-6:    status = "EXCLUDED (Eot-Wash sub-mm)"
    elif R > 1e-9:     status = "below tabletop; collider/astro"
    else:              status = "collider/astro bounds only"
    print(f"  {N:>3d} {R:>13.3e} {human(R):>16s} {status:>28s}")

print()
print("=" * 72)
print(" THE DIFFERENTIAL PREDICTION (what makes this real physics)")
print("=" * 72)
print("  For r < R gravity would go as 1/r^(2+N) instead of 1/r^2 — a deviation")
print("  from Newton at short range. This is DIRECTLY TESTED by torsion-balance")
print("  experiments (Eot-Wash): 1/r^2 confirmed down to ~52 microns, NO")
print("  deviation seen. That bound:")
# what M_* does the ~52 um bound force for N=2? invert R(N=2, M*) < 52 um
R_bound = 52e-6
# R = (1/M*)(M_Pl/M*)^(2/N); for N=2: R = (1/M*)(M_Pl/M*) = M_Pl/M*^2
# so M*^2 = M_Pl / R  (in natural units) -> convert R to 1/GeV
R_bound_invGeV = R_bound / (hbar_c_GeV_fm * fm)
Mstar_min_N2 = math.sqrt(M_Pl / R_bound_invGeV)   # GeV
print(f"    N=2: R < 52 um  =>  M_* > {Mstar_min_N2/1e3:.2f} TeV "
      f"(so a 1-TeV solution for N=2 is essentially excluded).")
print("  LHC (missing-energy gravitons, micro-black-holes) also found NOTHING,")
print("  pushing M_* to multi-TeV for low N. N>=3 (sub-nm R) evades tabletop but")
print("  is constrained by colliders + supernova cooling + neutron stars.")

print()
print("=" * 72)
print(" WHY THIS IS THE HONEST FORM OF 'GRAVITY IS HIGHER THAN 4D'")
print("=" * 72)
print("  It makes gravity's ~10^36 weakness (see gravitoelectromagnetism) a")
print("  GEOMETRIC DILUTION: gravity spreads into extra-dimensional volume, so")
print("  its brane-projected 1/r^2 tail looks feeble even if the true scale M_*")
print("  ~ 1 TeV (same as the electroweak scale). Gravity 'higher-dimensional'")
print("  becomes a testable statement, not a metaphor.")
print()
print("  HONEST STATUS: ADD is a real, serious framework — but UNCONFIRMED and")
print("  now DISFAVORED as a hierarchy fix: no 1/r^2 deviation (>52 um), no LHC")
print("  signal. It is NOT derived from '3 closes to 9' — N is a FREE PARAMETER,")
print("  chosen, not predicted. Register: rigorous model + real data; the")
print("  'substrate makes gravity higher-D' reading is exploratory.")

print()
print("done.")
