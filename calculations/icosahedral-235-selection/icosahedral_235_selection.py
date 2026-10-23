#!/usr/bin/env python3
"""
Chase the {2,3,5} lead: are the framework's substrate primes {2,3,5} FORCED
by the icosahedral / E8 mathematics, or a deep-but-unbridged coincidence?

Verify the real cluster of facts, then locate exactly where forcing stops:
  1. (2,3,5) is the LAST finite (spherical) triangle group; 5 enters only there.
  2. {2,3,5} = the rotation-axis orders of the ICOSAHEDRAL group A5, the
     MAXIMAL finite subgroup of SO(3) (|A5|=60 > octahedral 24 > tetrahedral 12).
  3. Binary icosahedral 2I ↔ E8 (McKay): its 9 irrep dims = the affine-E8
     Coxeter marks; Σdim = 30 = h(E8); Σdim² = 120 = |2I|.
  4. The icosahedron lives in ℚ(√5): vertices (0,±1,±φ) cyclic, degree 5,
     φ = (1+√5)/2 with φ²=φ+1. Prime 5 ↔ φ ↔ 5-fold symmetry.
Then: does any of this FORCE {2,3,5} as the SUBSTRATE primes? (Honest gaps.)
"""
import numpy as np
from itertools import permutations, combinations

def approx(a, b, t=1e-9): return abs(a-b) <= t*max(1.0, abs(b))

def factorize(n):
    f = {}; d = 2
    while d*d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

# ---------- 1. triangle-group classification ----------
print("="*70); print(" 1. (2,3,5) is the LAST finite triangle group; 5 enters only there"); print("="*70)
finite_nondihedral = []
for p in range(2, 8):
    for q in range(p, 8):
        for r in range(q, 8):
            s = 1/p + 1/q + 1/r
            if p == 2 and q == 2:      # (2,2,n) = dihedral (skip the infinite family)
                continue
            if s > 1 + 1e-12:
                finite_nondihedral.append((p, q, r))
print(f"  finite non-dihedral triangle groups (1/p+1/q+1/r > 1): {finite_nondihedral}")
print(f"  (2,3,6): 1/2+1/3+1/6 = {1/2+1/3+1/6:.3f} (Euclidean) ; "
      f"(2,3,7): {1/2+1/3+1/7:.3f} (first hyperbolic)")
g1 = finite_nondihedral == [(2, 3, 3), (2, 3, 4), (2, 3, 5)]
primes_by_group = {g: sorted({x for x in g if x in (2, 3, 5, 7)}) for g in finite_nondihedral}
print(f"  distinct primes: (2,3,3)→{{2,3}}, (2,3,4)→{{2,3}} (4=2²), (2,3,5)→{{2,3,5}}")
print(f"  => the prime 5 appears ONLY at the icosahedral (2,3,5) — the maximal case. [{ 'ok' if g1 else 'FAIL'}]")

# ---------- 2. A5 = icosahedral rotations: element orders {1,2,3,5}, maximal ----------
print(); print("="*70); print(" 2. {2,3,5} = axis orders of A5 (icosahedral), the maximal finite SO(3)"); print("="*70)
def sign(perm):
    inv = sum(1 for i, j in combinations(range(len(perm)), 2) if perm[i] > perm[j])
    return 1 if inv % 2 == 0 else -1
def perm_order(p):
    o, cur, e = 1, p, tuple(range(len(p)))
    while cur != e:
        cur = tuple(p[cur[i]] for i in range(len(p))); o += 1
    return o
A5 = [p for p in permutations(range(5)) if sign(p) == 1]
orders = sorted(set(perm_order(p) for p in A5))
print(f"  |A5| = {len(A5)} (icosahedral rotations) ; element orders = {orders}")
print(f"  finite SO(3) subgroups: C_n, D_n (UNBOUNDED order, but reducible/axial) + the")
print(f"  irreducible polyhedral ones: tetra |A4|=12 < octa |S4|=24 < icosa |A5|=60.")
g2 = (len(A5) == 60 and orders == [1, 2, 3, 5])
print(f"  => A5 is the maximal finite subgroup acting IRREDUCIBLY on R³ (C_n/D_n are larger")
print(f"     but axial); its prime axis orders = {{2,3,5}}. [{ 'ok' if g2 else 'FAIL'}]")
print(f"  (note: |2I|=120 = SL(2,5) [binary, perfect] is a DIFFERENT group from the full")
print(f"   icosahedral I_h ≅ A5×C2 [also order 120]; McKay uses 2I.)")

# ---------- 3. E8 / McKay: 2I irrep dims = affine-E8 marks ----------
print(); print("="*70); print(" 3. binary icosahedral 2I ↔ E8 (McKay correspondence)"); print("="*70)
dims_2I = [1, 2, 3, 4, 5, 6, 4, 2, 3]        # irrep dims of 2I = affine-E8 Coxeter marks
h_E8 = 30                                     # Coxeter number of E8
print(f"  2I irrep dims (= affine-E8 marks): {dims_2I}   (# = {len(dims_2I)} = affine-E8 nodes)")
print(f"  Σ dim  = {sum(dims_2I)}  (= h(E8) = {h_E8})")
print(f"  Σ dim² = {sum(d*d for d in dims_2I)}  (= |2I| = 120)")
g3 = (len(dims_2I) == 9 and sum(dims_2I) == h_E8 and sum(d*d for d in dims_2I) == 120)
print(f"  => the 3 exceptional groups map to E6,E7,E8 (tetra,octa,icosa); E8 is the")
print(f"     maximal exceptional, and it is the ICOSAHEDRAL / {{2,3,5}} one. [{ 'ok' if g3 else 'FAIL'}]")

# ---------- 4. φ and the prime 5 (icosahedron in ℚ(√5)) ----------
print(); print("="*70); print(" 4. the icosahedron lives in ℚ(√5): prime 5 ↔ φ ↔ 5-fold"); print("="*70)
phi = (1 + 5**0.5) / 2
V = []
for a, b in [(1, phi)]:
    for s1 in (1, -1):
        for s2 in (1, -1):
            V += [(0, s1*a, s2*b), (s1*a, s2*b, 0), (s2*b, 0, s1*a)]
V = np.array(sorted(set(map(tuple, np.round(V, 9))))); V = np.unique(V, axis=0)
D = np.sqrt(((V[:, None, :] - V[None, :, :])**2).sum(-1))
emin = D[D > 1e-6].min()
deg = (np.abs(D - emin) < 1e-6).sum(1)
print(f"  {len(V)} vertices (0,±1,±φ) cyclic ; min edge length = {emin:.6f} ; "
      f"each vertex has {int(deg[0])} neighbours (5-fold)")
print(f"  φ = {phi:.6f}, φ² = {phi**2:.6f}, φ+1 = {phi+1:.6f}  (φ²=φ+1: {approx(phi**2, phi+1)})")
g4 = (len(V) == 12 and np.all(deg == 5) and approx(phi**2, phi+1))
print(f"  => 5 is the prime whose √ gives φ; the icosahedron is inherently 5-fold. [{ 'ok' if g4 else 'FAIL'}]")

assert g1 and g2 and g3 and g4, "a gate failed"

# ---------- 5. INDEPENDENT route to {2,3,5}: highly-composite-number theory ----------
print(); print("="*70); print(" 5. an INDEPENDENT route to {2,3,5}: divisor-richness (HCN theory)"); print("="*70)
def numdiv(n):
    c = 1
    for _, e in factorize(n).items(): c *= (e+1)
    return c
best, hc = 0, []
for n in range(1, 3001):
    dn = numdiv(n)
    if dn > best: best, _ = dn, hc.append(n)
print("  Highly-composite numbers (each a new record for divisor count) & their primes:")
for n in hc:
    f = factorize(n)
    print(f"    {n:>5} = {'·'.join(f'{p}^{e}' for p, e in f.items()):16s}  d={numdiv(n):>3}  primes={sorted(f)}")
print("  Primes enter in ORDER: 2 (at 2), 3 (at 6), 5 (at 60), 7 (at 840). So a divisor-rich")
print("  modulus with exactly 3 primes MUST be {2,3,5} — and 360, 2160 are exactly that.")
print("  This selects {2,3,5} with ZERO symmetry input — purely 'the smallest primes'.")

print(); print("="*70); print(" THE FORCING QUESTION — calibrated (post review wf_137b7d0b)"); print("="*70)
print("  The MATH side is a theorem-grade CONDITIONAL forcing (NOT a coincidence — McKay/")
print("  ADE/icosahedron↔E8 is one of the most canonical webs in mathematics):")
print("    {discrete + 3-D (or SU(2)) + maximal-IRREDUCIBLE symmetry} ⇒ icosahedral ⇒ {2,3,5}.")
print("  The failure is entirely FRAMEWORK-SIDE — it earns none of the premises and never")
print("  bridges group→substrate:")
print()
print("  GAP 1 (why maximal — and a TENSION): nothing forces 'maximal finite symmetry';")
print("     worse, the framework's OWN tenet is 'perfect symmetry at rest' = CONTINUOUS")
print("     (full SO(3)), NOT a finite maximal subgroup — so the premise is in mild tension")
print("     with its own axiom. And v0.17.0 already WITHDREW universal-{2,3,5} (selection is")
print("     contextual), so 'is {2,3,5} forced' is partly moot.")
print("  GAP 2 (symmetry → substrate): axis orders {2,3,5} of a rotation GROUP ≠ modulus")
print("     primes {2,3,5} of a divisor-lattice SUBSTRATE. This bridge is unbuilt.")
print("  E8 does NOT escape the 3-D circularity: E8→{2,3,5} runs through McKay = finite")
print("     subgroups of SU(2)=Spin(3), re-importing 3-D; 'maximal E8' alone points at rank")
print("     8 / dim 248, NOT the primes.")
print()
print("  THE HONEST RESOLUTION: {2,3,5} is selected TWICE, INDEPENDENTLY — (A) maximal")
print("  irreducible 3-D symmetry (icosahedral) and (B) divisor-richness (HCN, §5) — and")
print("  both land on {2,3,5} for the SAME banal reason: they are the three SMALLEST primes,")
print("  and both 'maximal' principles extremize toward small primes. The convergence is")
print("  REAL but not mysterious; and neither, as the framework stands, DERIVES the substrate.")
print()
print("  VERDICT: a genuine CONDITIONAL forcing whose premises are unearned postulates (one")
print("  in tension with the framework's own axiom) atop an unbuilt group→lattice bridge —")
print("  and 'not yet a derivation' is over-determined by the framework's own emergence pivot.")
print("  What's worth building stays sharp: (i) earn 'maximal/exceptional' as a principle,")
print("  (ii) build the symmetry→lattice map. {2,3,5}→3-D remains chosen — for TWO good")
print("  reasons that are really one: the smallest primes.")
print("done.")
