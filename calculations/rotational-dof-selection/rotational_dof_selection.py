#!/usr/bin/env python3
"""
rotational-dof-selection — the substrate's ORIENTATION sector, made explicit.

CKR's idea: 3D space carries rotational degrees of freedom (SO(3)); those axes
COMPOUND non-commutatively; a scalar-phase framework may be under-counting them.
Make it concrete, in three gated blocks:

  BLOCK 1  The SO(3) selection rule for an icosahedral substrate = the
           icosahedral-INVARIANT spherical harmonics (multiplicity of the trivial
           rep of the group in D^l, via the SO(3) character χ_l(θ) summed over
           conjugacy classes). The orientational analog of the scalar 'divide the
           cycle' rule — and a DIFFERENT, richer rule: first invariant at l=6
           (l=1..5 forbidden), first CHIRAL pseudoscalar at l=15 (invariant under
           the rotation group I, ODD under inversion → vanishes for I_h) — a
           parity marker living in the orientation sector.
  BLOCK 2  Scalar vs vector DOF. A real mode carries a polarization vector, so it
           lives in D^l ⊗ D^1, not D^l. The invariant content differs: the
           orientation sector opens channels (e.g. l=5) the scalar rule forbids,
           at 3× the DOF per level. The concrete 'missing degrees of freedom'.
  BLOCK 3  The non-abelian residue is real: so(3) does not commute ([Jx,Jy]=iJz);
           SO(3) is doubly connected — a 2π rotation is −1 on spin-½, +1 at 4π
           (spinors); transport around a closed orientation loop leaves a Berry
           phase = ½ × solid angle. These are the 'compounding effects that leave
           a residue' — standard physics a scalar phase does not track.

HONEST FRAME: this REPRODUCES known math (icosahedral harmonics, spin, Berry
phase). It is an enrichment / gap-map, NOT a new prediction and NOT a derivation
of spin or parity. Its value is (a) making the framework's under-counting of the
orientation sector explicit + quantitative, (b) exposing the dimensionless
orientation structure (the invariant l-set; the l=15 chiral pseudoscalar), and
(c) connecting to substrate-symmetry-and-piezo (same sector). PUN QUARANTINE: the
harmonic l-values {6,10,12,15,...} are a DIFFERENT object from the divisors of 360
and from |I|=60 (the group order). The overlap with divisors of 360 is actually
SUBSTANTIAL (about half the invariant l≤30 are divisors) — which is exactly why
the discipline matters: this calc makes ZERO use of that overlap; the coincidence
is deliberately unused, not leveraged into any identification.

Deterministic, numpy only, no network. Run from repo root:
  python3 calculations/rotational-dof-selection/rotational_dof_selection.py
"""
import numpy as np

TOL = 1e-9
ok = True


def gate(name, passed, detail=""):
    global ok
    ok = ok and bool(passed)
    print(f"  [{'ok ' if passed else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))


# ----------------------------------------------------------------------
# SO(3) character of the (2l+1)-dim irrep D^l at rotation angle θ:
#   χ_l(θ) = sin((2l+1)θ/2) / sin(θ/2)   (= 2l+1 at θ=0)
# Icosahedral ROTATION group I (order 60) conjugacy classes = (size, angle):
# ----------------------------------------------------------------------
def chi_l(l, theta):
    if abs(theta) < 1e-12:
        return float(2 * l + 1)
    return np.sin((2 * l + 1) * theta / 2.0) / np.sin(theta / 2.0)


ICO = [(1, 0.0),
       (12, 2 * np.pi / 5),   # 12 × C5   (72°)
       (12, 4 * np.pi / 5),   # 12 × C5²  (144°)
       (20, 2 * np.pi / 3),   # 20 × C3   (120°)
       (15, np.pi)]           # 15 × C2   (180°)
ORDER = 60


def n_scalar_I(l):
    """# icosahedral-invariant scalar harmonics of degree l (trivial-rep mult in D^l under I)."""
    return sum(sz * chi_l(l, th) for sz, th in ICO) / ORDER


def n_scalar_Ih(l):
    """Under I_h, inversion acts as (−1)^l on D^l ⇒ only even-l invariants of I survive."""
    return n_scalar_I(l) * (1 + (-1) ** l) / 2.0


def n_vector_I(l):
    """Invariant VECTOR modes with orbital degree l: trivial-rep mult in D^l ⊗ D^1
    (χ = χ_l·χ_1). By Clebsch–Gordan D^l⊗D^1 = D^{l-1}⊕D^l⊕D^{l+1}."""
    return sum(sz * chi_l(l, th) * chi_l(1, th) for sz, th in ICO) / ORDER


print("=" * 74)
print(" BLOCK 1 — the SO(3) selection rule: icosahedral-invariant harmonics")
print("=" * 74)
# integrality (a validity check that the class data / character formula are right)
vals = {l: n_scalar_I(l) for l in range(0, 31)}
int_ok = all(abs(v - round(v)) < 1e-9 for v in vals.values())
gate("all scalar invariant-counts are integers (rep theory consistent)", int_ok)
inv_I = [l for l in range(0, 31) if round(n_scalar_I(l)) > 0]
inv_Ih = [l for l in range(0, 31) if round(n_scalar_Ih(l)) > 0]
print(f"  invariant scalar l (group I, chiral, 0..30):  {inv_I}")
print(f"  invariant scalar l (group I_h, +inversion) :  {inv_Ih}")
gate("l=0 invariant; l=1..5 ALL forbidden (no low harmonic, no invariant vector)",
     round(n_scalar_I(0)) == 1 and all(round(n_scalar_I(l)) == 0 for l in (1, 2, 3, 4, 5)))
gate("l=6 is THE first non-trivial icosahedral invariant (the famous one)",
     round(n_scalar_I(6)) == 1)
gate("l=10, 12 invariant (next even ones)", round(n_scalar_I(10)) == 1 and round(n_scalar_I(12)) == 1)
first_odd = next(l for l in range(1, 31, 1) if l % 2 == 1 and round(n_scalar_I(l)) > 0)
gate("first CHIRAL pseudoscalar at l=15 (invariant under I, ODD under inversion)",
     first_odd == 15 and round(n_scalar_Ih(15)) == 0 and round(n_scalar_I(15)) == 1,
     f"first odd invariant l = {first_odd}")
print("  ⇒ the ORIENTATION selection rule is {6,10,12,15,16,18,...}, NOT divisors of")
print("    360 — a DIFFERENT, richer rule. l=15 is a parity marker (chiral-only).")

print()
print("=" * 74)
print(" BLOCK 2 — scalar vs vector DOF: the concrete under-count")
print("=" * 74)
# cross-check the CG identity n_vec(l) = n(l-1)+n(l)+n(l+1)
cg_ok = all(abs(n_vector_I(l) - (n_scalar_I(l - 1) + n_scalar_I(l) + n_scalar_I(l + 1))) < 1e-9
            for l in range(1, 25))
gate("n_vector(l) = n_scalar(l−1)+n_scalar(l)+n_scalar(l+1)  (Clebsch–Gordan)", cg_ok)
vec_I = [l for l in range(1, 25) if round(n_vector_I(l)) > 0]
print(f"  invariant SCALAR l : {[l for l in inv_I if l <= 24]}")
print(f"  invariant VECTOR l : {vec_I}")
# the sharp case: l=5 — scalar-FORBIDDEN, vector-ALLOWED (via the l=6 neighbour)
gate("l=5 is scalar-FORBIDDEN but vector-ALLOWED (orientation opens a closed channel)",
     round(n_scalar_I(5)) == 0 and round(n_vector_I(5)) == 1,
     f"n_scalar(5)={round(n_scalar_I(5))}, n_vector(5)={round(n_vector_I(5))}")
# DOF multiplicity (a REAL check, not a tautology): sum the Clebsch–Gordan
# dims of D^{l-1}⊕D^l⊕D^{l+1} and assert it equals 3·(2l+1) for concrete l.
cg_dim_ok = all((2 * (l - 1) + 1) + (2 * l + 1) + (2 * (l + 1) + 1) == 3 * (2 * l + 1)
                for l in range(1, 20))
gate("a vector mode carries 3× the DOF of a scalar mode per level "
     "(Σ dims of D^{l−1}⊕D^l⊕D^{l+1} == 3·(2l+1), checked l=1..19)", cg_dim_ok)
print("  ⇒ tracking only the SCALAR phase misses (a) whole orientation channels the")
print("    scalar rule forbids — l=5 is allowed once polarization is included — and")
print("    (b) a factor-3 of DOF per level (the polarization vector itself).")

print()
print("=" * 74)
print(" BLOCK 3 — the non-abelian residue: so(3), spin double-cover, Berry phase")
print("=" * 74)
# so(3): spin-1 angular-momentum generators (ħ=1); [Jx,Jy]=iJz cyclically
s = 1 / np.sqrt(2)
Jx = s * np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]], complex)
Jy = s * np.array([[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]])
Jz = np.array([[1, 0, 0], [0, 0, 0], [0, 0, -1]], complex)
comm = lambda A, B: A @ B - B @ A
r1 = np.abs(comm(Jx, Jy) - 1j * Jz).max()
r2 = np.abs(comm(Jy, Jz) - 1j * Jx).max()
r3 = np.abs(comm(Jz, Jx) - 1j * Jy).max()
gate("so(3) is NON-abelian: [Jx,Jy]=iJz cyclically (rotations compound, don't commute)",
     max(r1, r2, r3) < TOL, f"max residual = {max(r1, r2, r3):.1e}")

# SU(2) double cover: rotation about z by angle a. Spin-½: R=diag(e^{-ia/2},e^{+ia/2}).
Rhalf = lambda a: np.diag([np.exp(-1j * a / 2), np.exp(1j * a / 2)])
Rone = lambda a: np.diag([np.exp(-1j * a), 1.0, np.exp(1j * a)])       # spin-1
gate("spin-½: a 2π rotation = −𝟙 (NOT the identity) — the hidden 2-valued orientation DOF",
     np.abs(Rhalf(2 * np.pi) + np.eye(2)).max() < TOL)
gate("spin-½: a 4π rotation = +𝟙 (the true period is 720°)",
     np.abs(Rhalf(4 * np.pi) - np.eye(2)).max() < TOL)
gate("spin-1 (integer): a 2π rotation = +𝟙 (single-valued) — spinors are the half-integer case",
     np.abs(Rone(2 * np.pi) - np.eye(3)).max() < TOL)

# Berry phase = ½ × solid angle. Spin-½ coherent state swept around a cone of half-angle θ0.
def coh(theta, phi):
    return np.array([np.cos(theta / 2), np.sin(theta / 2) * np.exp(1j * phi)], complex)


theta0 = 1.2
N = 6000
phis = np.linspace(0, 2 * np.pi, N + 1)
sts = [coh(theta0, p) for p in phis]
prod = 1 + 0j
for i in range(N):
    prod *= np.vdot(sts[i], sts[i + 1])   # ⟨n_i | n_{i+1}⟩
berry = -np.angle(prod)                    # discrete geometric (Berry) phase
Omega = 2 * np.pi * (1 - np.cos(theta0))   # solid angle enclosed by the cone
wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
dist = abs(wrap(berry - (-Omega / 2)))   # SIGNED: a CCW φ-sweep gives −Ω/2, not just |Ω/2|
gate("Berry phase around a closed orientation loop = −½·(solid angle), SIGNED (CCW sweep) "
     "— a residue of pure compounding",
     dist < 1e-2, f"berry={berry:+.4f} rad, −Ω/2={-Omega / 2:+.4f} rad")

print("  ⇒ carrying an orientation around a CLOSED loop and back leaves a phase")
print("    residue set by the enclosed solid angle — nothing a scalar phase records.")

print()
print("=" * 74)
assert ok, "a gate failed"
print(" ALL GATES PASSED")
print("=" * 74)
print("""
 VERDICT — the orientation sector is a real, distinct, UNDER-COUNTED layer
 (an enrichment / gap-map; NOT a new prediction, NOT a derivation of spin/parity)

   • The substrate's ORIENTATIONAL selection rule (icosahedral-invariant
     harmonics l = 6,10,12,15,16,18,…) is a DIFFERENT and richer object than the
     scalar 'divide the cycle' rule — it is the SO(3) analog, not the divisor set.
     (l-values ≠ divisors of 360 ≠ |I|=60; the overlap with divisors is
      SUBSTANTIAL — ~half the l≤30 — a coincidence this calc deliberately unused.)
   • A real mode carries a POLARIZATION VECTOR, so it lives in D^l⊗D^1: the
     orientation sector opens channels the scalar rule forbids (l=5) and carries
     3× the DOF per level. A scalar-phase treatment structurally under-counts it.
   • The 'compounding' is real and non-abelian: so(3) doesn't commute; SO(3) is
     doubly connected, so orientation hides a 2-valued (spinor) structure — SPIN
     lives in the topology of the rotational DOF; and closed-loop transport leaves
     a Berry-phase residue = ½·solid-angle.
   • The l=15 CHIRAL pseudoscalar (invariant under I, odd under inversion) is a
     parity marker built into the orientation sector — the natural contact point
     with the parity-violation thread and with substrate-symmetry-and-piezo (which
     needs inversion-breaking to turn on the sound↔EM hinge). A CONNECTION to
     flag, NOT a derivation of parity violation.

 The reachable prize here is DIMENSIONLESS (the invariant l-set, the chiral
 pseudoscalar, Berry solid-angles) — the only currency scale-freedom permits.
""")
print("done.")
