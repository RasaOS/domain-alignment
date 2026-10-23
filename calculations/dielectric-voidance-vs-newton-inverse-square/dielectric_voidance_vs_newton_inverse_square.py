#!/usr/bin/env python3
"""
dielectric-voidance-vs-newton-inverse-square
=============================================

External-source test (Wheeler ledger row I1 — NOT CKR canon).

CLAIM under test (Ken Wheeler, 'Uncovering the Missing Secrets of
Magnetism', 3rd ed. 2014, paraphrased): Newton's law of gravitation is
"really" a law of "Dielectric Voidance" written D.V. = M1*M2 / d^2, with
the gravitational constant G simply dropped; and at doubled distance there
is a "missing three-fourths of the force" that is mediated "in counterspace."

Two independent checks settle it:

  (1) Dimensional / numerical. M1*M2/d^2 does not have the dimensions of a
      force. Dropping G is not a bookkeeping choice — it breaks the units.
      G is exactly the object that carries mass^-1 * length^3 * time^-2 and
      converts kg^2 / m^2 into a newton (kg * m * s^-2).

  (2) The "missing 3/4". For any inverse-square law, F(2r)/F(r) = 1/4
      exactly. The 1/4 IS the force that remains at doubled distance;
      the 3/4 is simply how much the force has already fallen off. Nothing
      is "missing" and nothing needs a "counterspace" to hide in.

Ground truth (given, never invented):
  G = 6.674e-11 m^3 kg^-1 s^-2   (CODATA-rounded value supplied for this test)
  F = G * M1 * M2 / r^2          (Newton's law of universal gravitation)
  SI force dimension = kg * m * s^-2

No file I/O, no external packages. Pure Python. Dimensions are represented
as integer exponent triples over (kg, m, s).
"""

# ---------------------------------------------------------------------------
# Ground-truth constants (SUPPLIED — do not invent physical constants)
# ---------------------------------------------------------------------------
G = 6.674e-11  # m^3 * kg^-1 * s^-2

# Dimensions as exponent triples (kg, m, s).
DIM_MASS   = (1, 0, 0)          # kg
DIM_LENGTH = (0, 1, 0)          # m
DIM_FORCE  = (1, 1, -2)         # kg * m * s^-2   (from F = m*a)
DIM_G      = (-1, 3, -2)        # m^3 * kg^-1 * s^-2


def dim_add(*dims):
    """Multiply quantities => add exponent triples."""
    return tuple(sum(axis) for axis in zip(*dims))


def dim_str(d):
    names = ("kg", "m", "s")
    parts = []
    for exp, nm in zip(d, names):
        if exp == 0:
            continue
        parts.append(nm if exp == 1 else "{}^{}".format(nm, exp))
    return " * ".join(parts) if parts else "dimensionless"


def newton_force(m1, m2, r):
    """Newton's law of universal gravitation, F = G*M1*M2 / r^2  (newtons)."""
    return G * m1 * m2 / r**2


def dielectric_voidance(m1, m2, d):
    """Wheeler's D.V. = M1*M2 / d^2  (G dropped) — units of kg^2 / m^2."""
    return m1 * m2 / d**2


# ---------------------------------------------------------------------------
# TEST 1 — dimensional: is 'G dropped' a legal move?
# ---------------------------------------------------------------------------
print("=" * 70)
print("TEST 1  --  Dimensional analysis: can G be dropped?")
print("=" * 70)

# Dimension of M1*M2 / d^2  =  mass + mass - 2*length
dim_dv = dim_add(DIM_MASS, DIM_MASS, (0, -2, 0))
print("  dim( M1*M2 / d^2 )   = ({}) = {}".format(dim_dv, dim_str(dim_dv)))
print("  dim( force, SI )     = ({}) = {}".format(DIM_FORCE, dim_str(DIM_FORCE)))
dims_differ = dim_dv != DIM_FORCE
print("  --> M1*M2/d^2 has force dimensions?  {}".format(not dims_differ))
print("  --> the two dimensions DIFFER?       {}".format(dims_differ))

# Restore G and re-check: dim( G * M1*M2 / r^2 )
dim_newton = dim_add(DIM_G, DIM_MASS, DIM_MASS, (0, -2, 0))
print()
print("  Restoring the constant:")
print("  dim( G )             = ({}) = {}".format(DIM_G, dim_str(DIM_G)))
print("  dim( G*M1*M2 / r^2 ) = ({}) = {}".format(dim_newton, dim_str(dim_newton)))
newton_is_force = dim_newton == DIM_FORCE
print("  --> WITH G, dimensions equal a force? {}".format(newton_is_force))
print("      (G is precisely the mass^-1 * length^3 * time^-2 factor that")
print("       converts kg^2/m^2 into kg*m*s^-2 — it is required, not droppable.)")

# Numerical absurdity: two 1 kg masses at 1 m.
m1 = m2 = 1.0   # kg
r = 1.0         # m
dv_val = dielectric_voidance(m1, m2, r)   # kg^2 / m^2
f_val = newton_force(m1, m2, r)           # newtons
print()
print("  Numerical (1 kg, 1 kg, 1 m):")
print("    M1*M2/d^2         = {:.6g}   [kg^2/m^2]   (a NUMBER, not a force)".format(dv_val))
print("    real F = G*M1M2/r^2 = {:.6g}   [N]".format(f_val))
print("    ratio (dv / F)    = {:.6g}x   (off by 1/G — the dropped constant)".format(dv_val / f_val))

# ---------------------------------------------------------------------------
# TEST 2 — the "missing three-fourths of the force"
# ---------------------------------------------------------------------------
print()
print("=" * 70)
print("TEST 2  --  The 'missing 3/4 of the force' at doubled distance")
print("=" * 70)

r0 = 1.0
F_r = newton_force(m1, m2, r0)        # force at r
F_2r = newton_force(m1, m2, 2 * r0)   # force at 2r
ratio = F_2r / F_r
dropped = 1.0 - ratio                 # fraction the force has ALREADY fallen

print("  F(r)   = {:.6g} N".format(F_r))
print("  F(2r)  = {:.6g} N".format(F_2r))
print("  F(2r)/F(r)              = {:.6g}   (inverse-square: exactly 1/4)".format(ratio))
print("  1 - F(2r)/F(r)         = {:.6g}   (the '3/4' — how much fell off)".format(dropped))
print()
print("  General inverse-square falloff  F(k*r)/F(r) = 1/k^2 :")
print("    {:>6} {:>14} {:>16}".format("k", "F(k*r)/F(r)", "fraction dropped"))
for k in (1, 2, 3, 4):
    rr = ratio_k = 1.0 / k**2
    print("    {:>6} {:>14.6g} {:>16.6g}".format(k, ratio_k, 1.0 - ratio_k))
print()
print("  Reading: the 1/4 IS the force present at 2r. The 3/4 is not a")
print("  quantity that went anywhere — it is the ordinary amount an")
print("  inverse-square force has decreased by. There is nothing left over")
print("  to be 'mediated in counterspace.'")

# ---------------------------------------------------------------------------
# GATE — assert on the ground-truth checks
# ---------------------------------------------------------------------------
print()
print("=" * 70)
print("GATE")
print("=" * 70)

# Ground-truth validations (must hold if our dimensional algebra is correct):
assert dim_newton == DIM_FORCE, "Newton's law (with G) must have force dimensions"
assert abs(f_val - G) < 1e-30, "F for 1kg,1kg,1m must equal G numerically"
print("  [ground truth] dim(G*M1*M2/r^2) == force ................ PASS")
print("  [ground truth] F(1kg,1kg,1m) == G = {:.6g} N ..... PASS".format(G))

# Claim tests:
assert dims_differ, "M1*M2/d^2 must NOT share force's dimensions (G not droppable)"
assert ratio == 0.25, "inverse-square F(2r)/F(r) must equal exactly 0.25"
print("  [claim test]   dim(M1*M2/d^2) != dim(force) ............. PASS (G required)")
print("  [claim test]   F(2r)/F(r) == 0.25 exactly .............. PASS (no 3/4 missing)")

print()
print("=" * 70)
print("VERDICT")
print("=" * 70)
print("  Wheeler's 'Dielectric Voidance' is Newton's law with its constant")
print("  removed, and the 'missing three-fourths' is a misreading of 1/r^2.")
print()
print("  * M1*M2/d^2 has units kg^2 * m^-2, NOT force (kg * m * s^-2).")
print("    Dropping G is dimensionally impossible; numerically it is off by")
print("    1/G ~ 1.5e10. G is required, not droppable.")
print("  * F(2r)/F(r) = 1/4 EXACTLY. The 1/4 IS the force at doubled")
print("    distance; the 3/4 is simply how far an inverse-square force has")
print("    already fallen. Nothing is missing, and nothing is 'mediated in")
print("    counterspace' — only the ordinary inverse-square falloff.")
print("=" * 70)
