#!/usr/bin/env python3
"""
BRIDGE (i): can 'maximal symmetry' be EARNED from the framework's own tenet
('perfect isotropic symmetry at rest') + discreteness, instead of postulated?

VERDICT (post adversarial red-team wysimtye7 / wf_a409ee5a-b2a): NO — 'earns'
is too strong. 'Perfect isotropy' + 'discrete' is a literal CONTRADICTION (no
discrete set is invariant under continuous SO(3)); resolving it needs a THIRD
principle — 'when forced to break symmetry, break it minimally' — which is in
NEITHER premise. So bridge (i) is a REDUCTION, not a derivation: it trades one
arbitrary postulate (icosahedral / 5-fold / φ) for a more general and more
natural one (minimal symmetry-breaking). What it genuinely delivers: (a) the
theorem-backed CONVERSION 'maximal isotropy ⇒ icosahedral ⇒ φ-quasicrystal ⇒ 5'
via unimpeachable crystallography + invariant theory, and (b) an explanation of
the framework's φ character. What it EXPOSES (the real prize): a tension — the
φ-quasicrystal endpoint is INCOMMENSURATE (φ = most-irrational), which fights
the framework's COMMENSURATE core law ('only harmonics that divide the cycle
persist'). See the tension section at the bottom.

The load-bearing theorem is the crystallographic restriction:
  - a rotation of order n compatible with a PERIODIC lattice needs trace
    1+2cos(2π/n) ∈ ℤ ⇒ 2cos(2π/n) ∈ ℤ ⇒ n ∈ {1,2,3,4,6}.
  - 5-fold (and 10-fold) are FORBIDDEN in any periodic lattice — and are
    exactly where the GOLDEN RATIO appears (2cos72°=1/φ, 2cos36°=φ). So a
    5-fold-symmetric structure MUST be QUASIperiodic (Shechtman 1982).
"""
import math
phi = (1 + 5**0.5) / 2
def approx(a, b, t=1e-9): return abs(a-b) <= t*max(1.0, abs(b))
def is_int(x, t=1e-9): return abs(x - round(x)) < t

# ---------- 1. crystallographic restriction ----------
print("="*70); print(" 1. Crystallographic restriction: which rotation orders fit a lattice?"); print("="*70)
print("  (order-n rotation in a lattice basis ⇒ trace 1+2cos(2π/n) ∈ ℤ ⇒ 2cos(2π/n) ∈ ℤ)")
cryst = []
for n in range(1, 13):
    x = 2*math.cos(2*math.pi/n)
    ok = is_int(x)
    if ok: cryst.append(n)
    tag = ""
    if n == 5: tag = "  = 1/φ  (pentagonal!)"
    if n == 10: tag = "  = φ    (decagonal!)"
    if n == 8: tag = "  = √2"
    if n == 12: tag = "  = √3"
    print(f"    n={n:>2}: 2cos(2π/n) = {x:+.6f}  {'LATTICE-OK' if ok else 'forbidden '}{tag}")
g1 = (cryst == [1, 2, 3, 4, 6])
print(f"  => lattice-compatible rotation orders = {cryst}  (the crystallographic restriction)  "
      f"[{'ok' if g1 else 'FAIL'}]")
print(f"     tight form: 2cos(2π/n) is an algebraic integer of degree Euler-φ(n)/2,")
print(f"     hence a rational integer iff Euler-φ(n) ≤ 2 iff n ∈ {{1,2,3,4,6}}.")
print(f"     5-fold and 10-fold are forbidden — and are EXACTLY where φ enters.")

# ---------- 2. the prime split of {2,3,5} ----------
print(); print("="*70); print(" 2. The prime split of {2,3,5}: two crystallographic, one quasicrystalline"); print("="*70)
def cryst_orders_from_prime(p):
    return [n for n in cryst if n % p == 0 and n > 1]
print(f"  prime 2 → lattice orders {cryst_orders_from_prime(2)} (2,4,6)  — CRYSTALLOGRAPHIC")
print(f"  prime 3 → lattice orders {cryst_orders_from_prime(3)} (3,6)    — CRYSTALLOGRAPHIC")
print(f"  prime 5 → lattice orders {cryst_orders_from_prime(5)} (none!)  — NON-crystallographic → φ / quasiperiodic")
g2 = (cryst_orders_from_prime(5) == [])
print(f"  => within {{2,3,5}}, 5 is the smallest prime forced non-crystallographic. "
      f"[{'ok' if g2 else 'FAIL'}]")
print(f"     2cos(72°) = {2*math.cos(math.radians(72)):.6f} = 1/φ ; 2cos(36°) = {2*math.cos(math.radians(36)):.6f} = φ")
g3 = approx(2*math.cos(math.radians(72)), 1/phi) and approx(2*math.cos(math.radians(36)), phi)
print(f"  CAVEAT (red-team): non-crystallographic does NOT privilege 5 over 7,11,13 —")
print(f"  EVERY prime ≥5 is non-crystallographic. 5's privilege comes from §4: it is the")
print(f"  SMALLEST such order AND the one giving the maximally-ISOTROPIC 3-D quasicrystal")
print(f"  (icosahedral). So '5 is special' rests on the isotropy argument, not the bare split.")

# ---------- 3. icosahedral ⇒ quasicrystal ----------
print(); print("="*70); print(" 3. Icosahedral symmetry ⇒ quasicrystal (it has 5-fold axes)"); print("="*70)
print("  The icosahedral group has 5-fold rotation axes (A5 orders {1,2,3,5}; see")
print("  icosahedral-235-selection). By §1 no PERIODIC 3-D lattice carries a 5-fold axis,")
print("  so any 3-D icosahedrally-ordered structure is necessarily QUASIperiodic — a")
print("  φ-quasicrystal (Shechtman 1982, Nobel 2011). Icosahedral order ≡ quasiperiodicity/φ.")

# ---------- 4. COMPUTE the isotropy ordering (not cite it): lowest invariant harmonic ℓ ----------
print(); print("="*70); print(" 4. WHICH finite group is 'most isotropic'? — computed, not cited"); print("="*70)
print("  Isotropy proxy: the lowest degree ℓ≥1 carrying a G-invariant spherical harmonic.")
print("  # invariants of degree ℓ = (1/|G|) Σ_g χ_ℓ(θ_g),  χ_ℓ(θ)=sin((ℓ+½)θ)/sin(θ/2).")
print("  Higher first-invariant ℓ = isotropic to higher multipole order = MORE isotropic.")
def chi(l, theta):
    if approx(theta % (2*math.pi), 0.0): return 2*l + 1
    return math.sin((l + 0.5)*theta) / math.sin(theta/2)
# rotation-angle multisets (θ, count) for the three chiral polyhedral groups
groups = {
    "tetrahedral T (|G|=12)":  [(0.0, 1), (2*math.pi/3, 8), (math.pi, 3)],
    "octahedral  O (|G|=24)":  [(0.0, 1), (math.pi/2, 6), (math.pi, 9), (2*math.pi/3, 8)],
    "icosahedral I (|G|=60)":  [(0.0, 1), (2*math.pi/5, 12), (4*math.pi/5, 12),
                                (2*math.pi/3, 20), (math.pi, 15)],
}
first_inv = {}
for name, elems in groups.items():
    G = sum(c for _, c in elems)
    ninv = {}
    for l in range(0, 13):
        s = sum(c*chi(l, th) for th, c in elems) / G
        ninv[l] = round(s)
    lowest = next(l for l in range(1, 13) if ninv[l] >= 1)
    first_inv[name] = lowest
    inv_list = [l for l in range(0, 11) if ninv[l] >= 1]
    print(f"    {name}: |G|={G:>3}  invariant harmonics at ℓ = {inv_list}  → first anisotropic ℓ = {lowest}")
g4 = (first_inv["tetrahedral T (|G|=12)"] == 3
      and first_inv["octahedral  O (|G|=24)"] == 4
      and first_inv["icosahedral I (|G|=60)"] == 6)
print(f"  => tetra ℓ=3 < octa ℓ=4 < icosa ℓ=6: icosahedral is quantifiably the MOST isotropic")
print(f"     finite point group — AND (order 60 chiral / 120 full) the LARGEST 3-D-irreducible")
print(f"     one; largest and most-isotropic coincide. [{'ok' if g4 else 'FAIL'}]")

assert g1 and g2 and g3 and g4, "a gate failed"

# ---------- the calibrated argument ----------
print(); print("="*70); print(" THE BRIDGE-(i) ARGUMENT — calibrated after red-team (honest form)"); print("="*70)
print("  Framework tenet:   the rest state is PERFECT isotropic (continuous SO(3)) symmetry.")
print("  Framework premise: the substrate is DISCRETE ('1 is 360, no zero').")
print()
print("  These two are a LITERAL CONTRADICTION (no discrete set is SO(3)-invariant). To keep")
print("  both you must weaken one — and 'weaken exact isotropy to the MOST-FAITHFUL discrete")
print("  isotropy' is a THIRD principle (minimal symmetry-breaking) that neither premise states.")
print("  That third principle is the whole load-bearing step. So bridge (i) does NOT 'earn")
print("  maximal symmetry from the tenet' — it REDUCES the icosahedral/φ/5 postulate to a more")
print("  general one: MINIMAL SYMMETRY-BREAKING + discreteness.")
print()
print("  What the reduction then delivers, by real theorems (§1-§4):")
print("    minimal-breaking + discrete ⇒ most-isotropic finite 3-D group = ICOSAHEDRAL (ℓ=6)")
print("                               ⇒ 5-fold ⇒ φ-QUASICRYSTAL ⇒ the prime 5 / φ.")
print("  Payload: a genuine explanation of WHY the framework is φ-based (5 = the")
print("  quasicrystalline prime), earned from a single natural principle rather than assumed.")
print()
print("  HONEST LIMITS (red-team):")
print("   - REDUCTION, not derivation: 'minimal-breaking' is itself an added principle (though")
print("     more natural than postulating icosahedral directly). 'Maximal' is not free.")
print("   - The continuous→discrete step is KINEMATIC (a best-static-approximation argument),")
print("     NOT dynamical: no order parameter, potential, or energetics says discrete beats")
print("     continuous. It is a structural claim; do not call it physical symmetry-breaking.")
print("   - 'discrete' EQUIVOCATES: §1 forbids 5-fold in a PERIODIC lattice; the icosahedral")
print("     substrate escapes precisely by being NON-periodic (a quasicrystal has NO")
print("     translational symmetry). You buy point-group isotropy at the cost of translational")
print("     order — the framework must say which 'discrete' it means (lattice vs Delone set).")
print("   - Bridge (ii) untouched: this yields an icosahedral φ-QUASICRYSTAL, not the")
print("     DIVISOR-LATTICE substrate.")

print(); print("="*70); print(" THE REAL PRIZE — a tension bridge (i) EXPOSES (commensurate vs φ)"); print("="*70)
print("  Bridge (i) endpoint: a φ-QUASICRYSTAL. φ = %.6f is the MOST-irrational number" % phi)
print("  (continued fraction [1;1,1,...]), the worst-approximable-by-rationals, the LEAST")
print("  resonant / most INCOMMENSURATE number there is.")
print("  Framework core law:  'only harmonics that DIVIDE the cycle persist' — maximally")
print("  COMMENSURATE (divisors, rational ratios); bridge (ii) target = the divisor LATTICE.")
print("  => the two pull OPPOSITE ways. And concretely the two '{2,3,5}'s are different objects:")
print("     · divisor lattice of 360=2³·3²·5: {2,3,5} sets only the DIMENSION COUNT (3 primes);")
print("       the geometric extents are the EXPONENTS (4,3,2) — the prime VALUES never appear.")
print("     · icosahedral: {2,3,5} are the rotation-axis ORDERS — the prime VALUES are geometry.")
print("     Same label, different math ⇒ bridge (ii) isn't just unbuilt; the sets may not match.")
print()
print("  Three ways it could resolve (not claiming which):")
print("   (a) REGIME SPLIT: spatial structure = isotropic φ-quasicrystal; the commensurate")
print("       divide-the-cycle law governs TEMPORAL/dynamical resonance. Space vs time.")
print("   (b) 6-D EMBEDDING (most promising, standard): an icosahedral quasicrystal IS the")
print("       cut-and-project shadow of a PERIODIC ℤ⁶ lattice ⇒ COMMENSURATE upstairs, φ only")
print("       in the 3-D shadow. Reconciles 'divide the cycle' (in 6-D) with 'φ everywhere'.")
print("       6 = 2·3; whether 5 enters via the icosahedral action on ℤ⁶ is the thing to build.")
print("   (c) ONE GIVES: 'divide the cycle / D₃₆₀' is an EFFECTIVE law over a quasicrystal")
print("       substrate (or the quasicrystal is effective over a commensurate one).")
print()
print("  VERDICT: bridge (i) is a REAL but PARTIAL result — a reduction of the icosahedral/φ/5")
print("  postulate to minimal-symmetry-breaking + discreteness, with a theorem-backed φ")
print("  explanation — NOT the advertised 'earns maximal symmetry'. Its most valuable output is")
print("  the exposed COMMENSURATE-vs-INCOMMENSURATE tension, which reframes bridge (ii) as:")
print("  does the 6-D embedding connect the icosahedral {2,3,5} to the divisor-lattice {2,3,5}?")
print("done.")
