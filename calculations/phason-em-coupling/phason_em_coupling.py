#!/usr/bin/env python3
"""
phason-em-coupling — does the PHASON linearly couple to the electromagnetic field
under icosahedral symmetry? A documented NEGATIVE that kills a hypothesis.

CONTEXT: after ghc-dimensional-basis (charge = the missing coupling axis),
charge-coupling-not-dimension (topological charge lives in the abelian internal
sector), and piezo-subgroups-electrostriction (the sound↔EM hinge needs
inversion-breaking), a hypothesis was floated: the PHASON / internal sector IS
the substrate's electromagnetic/charge sector. This calc TESTS the linear leg of
that hypothesis and REFUTES it.

THE TEST: the lowest-order linear phason-EM coupling is a free-energy term
d'_ijk w_ij E_k — the phason strain w_ij times the E-field E_k. Whether it can be
nonzero is pure icosahedral representation theory:
  • the phason strain w_ij (physical gradient index i × internal/perp index j)
    lives in T1 ⊗ T2 = G ⊕ H  (the two icosahedral phason channels);
  • E is a physical polar vector → T1;  B is a physical axial vector → T1 too;
  • the coupling exists iff (G⊕H)⊗T1 contains the trivial rep A.

RESULT (gate-verified below): (G⊕H)⊗T1 contains NO trivial rep (multiplicity 0),
so the linear phason–E and phason–B couplings are SYMMETRY-FORBIDDEN under the
chiral group I; under I_h they are doubly forbidden (the phason–E term is
parity-odd). Only a generic QUADRATIC w:E² (electrostriction-style, via H⊗H)
survives — and that exists in essentially any medium, giving the phason no special
charge-sector status. ⇒ the 'phason = EM sector' hypothesis loses its linear leg.

HONEST FRAME: this is standard crystallographic representation theory (Neumann's
principle); the Alignment content is only that it CLOSES a hypothesis we raised.
It derives no number and no α (scale-freedom untouched). Conditional on the
(contested) icosahedral substrate symmetry.

Deterministic, numpy only, no network. Run from repo root:
  python3 calculations/phason-em-coupling/phason_em_coupling.py
"""
import numpy as np

TOL = 1e-9
ok = True


def gate(name, passed, detail=""):
    global ok
    ok = ok and bool(passed)
    print(f"  [{'ok ' if passed else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))


# ----------------------------------------------------------------------
# Icosahedral rotation group I = A5: character table (5 irreps × 5 classes)
# classes: E, 12·C5(72°), 12·C5²(144°), 20·C3(120°), 15·C2(180°)
# ----------------------------------------------------------------------
phi = (1 + np.sqrt(5)) / 2
SIZES = np.array([1, 12, 12, 20, 15])
ORDER = 60
CHAR = {
    'A':  np.array([1, 1, 1, 1, 1], float),
    'T1': np.array([3, phi, 1 - phi, 0, -1], float),      # the physical vector rep (E, B, ∂)
    'T2': np.array([3, 1 - phi, phi, 0, -1], float),      # the Galois-conjugate rep (perp space)
    'G':  np.array([4, -1, -1, 1, 0], float),
    'H':  np.array([5, 0, 0, -1, 1], float),
}
IRREPS = list(CHAR)


def inner(chi_a, chi_b):
    """⟨χ_a, χ_b⟩ = (1/|G|) Σ_class size·χ_a·χ_b  (real characters)."""
    return float(np.sum(SIZES * chi_a * chi_b) / ORDER)


def decompose(chi):
    """Multiplicities of chi over the irreps (rounded)."""
    return {r: round(inner(chi, CHAR[r])) for r in IRREPS}


print("=" * 72)
print(" GROUND TRUTH — the icosahedral character table is correct")
print("=" * 72)
# orthonormality
orth = all(abs(inner(CHAR[a], CHAR[b]) - (1 if a == b else 0)) < TOL
           for a in IRREPS for b in IRREPS)
gate("irreducible characters are orthonormal (valid A5 table)", orth)
# known tensor products
t1t1 = decompose(CHAR['T1'] * CHAR['T1'])
t1t2 = decompose(CHAR['T1'] * CHAR['T2'])
gate("T1⊗T1 = A ⊕ T1 ⊕ H (known)",
     t1t1 == {'A': 1, 'T1': 1, 'T2': 0, 'G': 0, 'H': 1}, str(t1t1))
gate("T1⊗T2 = G ⊕ H (known) — the two phason channels",
     t1t2 == {'A': 0, 'T1': 0, 'T2': 0, 'G': 1, 'H': 1}, str(t1t2))

print()
print("=" * 72)
print(" THE TEST — linear phason–EM coupling  d'_ijk w_ij E_k")
print("=" * 72)
# phason strain w lives in T1⊗T2 = G⊕H; couple to a physical vector (E or B ~ T1)
chi_phason = CHAR['G'] + CHAR['H']                    # the phason-strain rep
chi_lin = chi_phason * CHAR['T1']                     # (G⊕H) ⊗ T1
dec_lin = decompose(chi_lin)
mult_lin = dec_lin['A']
print(f"  (G⊕H)⊗T1 decomposes as {dec_lin}")
gate("linear phason–E coupling FORBIDDEN under chiral I: trivial mult == 0",
     mult_lin == 0, f"A-multiplicity = {mult_lin}")
# B is an axial vector but still transforms as T1 under proper rotations ⇒ same 0
gate("linear phason–B coupling ALSO forbidden under I (B is T1 for rotations)",
     mult_lin == 0)
# I_h: E is parity-ODD, the phason strain w=∂(perp-disp) is parity-EVEN ⇒ w·E is
# parity-ODD ⇒ cannot be an I_h (centrosymmetric) invariant. Doubly forbidden.
# NOTE: these parities are ASSERTED (standard I_h inversion assignments: polar
# vector E odd; perp displacement u⊥ odd ⇒ its gradient w even), not derived by
# this script. The rotation result (mult 0) above is the fully-computed gate.
phason_parity, E_parity = +1, -1                      # even, odd under inversion
gate("under I_h the phason–E term is parity-ODD ⇒ doubly forbidden (no A_g)",
     phason_parity * E_parity == -1,
     f"parity(w·E) = {phason_parity * E_parity} (odd)")

print()
print("=" * 72)
print(" THE ONE SURVIVOR — quadratic w:E²  (electrostriction-style, generic)")
print("=" * 72)
# Sym²(E) = Sym²(T1) = A ⊕ H  (trace + traceless-symmetric)
chi_symEE = 0.5 * (CHAR['T1'] ** 2 + np.array(
    [CHAR['T1'][0],                                   # χ(g²): C5²→144°(idx2), C5⁴=C5(idx1)? use g² class map
     CHAR['T1'][2], CHAR['T1'][1], CHAR['T1'][3], CHAR['T1'][0]], float))
dec_symEE = decompose(chi_symEE)
gate("Sym²(E) = A ⊕ H (trace + traceless)", dec_symEE == {'A': 1, 'T1': 0, 'T2': 0, 'G': 0, 'H': 1},
     str(dec_symEE))
chi_quad = chi_phason * chi_symEE                     # (G⊕H) ⊗ Sym²(E), fully computed
mult_quad = decompose(chi_quad)['A']
gate("quadratic w:E² ALLOWED (via H⊗H): trivial mult == 1 — but generic",
     mult_quad == 1, f"A-multiplicity = {mult_quad}")

print()
print("=" * 72)
assert ok, "a gate failed"
print(" ALL GATES PASSED")
print("=" * 72)
print("""
 VERDICT — the 'phason = EM sector' hypothesis loses its LINEAR leg (a documented
 negative; standard rep theory, conditional on icosahedral symmetry)

   • Linear phason–E and phason–B coupling: SYMMETRY-FORBIDDEN under the chiral
     group I (trivial mult 0). The phason–E term is ADDITIONALLY parity-odd under
     I_h (doubly forbidden); phason–B is parity-EVEN (B axial/gerade, w gerade), so
     it is forbidden by the rotation result alone. Either way the phason does NOT
     linearly couple to the electromagnetic field.
   • The only survivor is a QUADRATIC w:E² (electrostriction-style, mult 1 via
     H⊗H) — but that generic even-order coupling exists in essentially any medium
     and gives the phason NO special charge/EM-sector status.
   • So the last session's 'the internal/phason sector is the substrate's EM/charge
     sector' is refuted on its linear leg. Charge-topology still lives in the
     abelian phase/torus sector (charge-coupling-not-dimension), but that is NOT
     the icosahedral phason coupling to EM — a different object.

 Derives no number, no α (scale-freedom untouched). Value: closes a hypothesis so
 it is not re-litigated.
""")
print("done.")
