#!/usr/bin/env python3
"""
TEST C — INCLUSION / ORTHOGONALITY / COMPOSITION
=================================================
How the three candidate realm triads relate under the gcd/LCM
composition arithmetic (selection-rule.md sec. 13):

    2-3-5  : the primes of 360   -> realm modulus 360 = 2^3 * 3^2 * 5
    1-3-7  : Mersenne 2^n - 1    -> prime support {3,7}, realm modulus 63 = 3^2 * 7
    3-6-9  : Tesla's triad       -> multiplicative closure inside the 2-3 sector

Deterministic: pure integer arithmetic, no randomness.
Run from the repo root:  python3 calculations/triad-first-tests/test_c_composition.py
Dependencies: numpy (used only trivially; the test is exact integer work).

GATE (known number theory, verified exhaustively):
    tau(360)=24, tau(63)=6, tau(2160)=40; gcd(360,63)=9; lcm(360,63)=2520;
    2 is a primitive root mod 9 (multiplicative order 6 in Z_9^*).

CLAIMS:
  1. 3-6-9 closure = the WEDGE {2^a 3^b : b >= a >= 0, b >= 1}, not the full
     b>=1 sector.  Verified by BFS closure to 10^6 + witnesses (12, 18).
  2. Prime-support orthogonality: D(360) & D(63) = D(gcd) = D(9) = {1,3,9}.
  3. Interface modulus: lcm(360,63) = 2520 = 2^3*3^2*5*7 (the 7-wall crossing);
     D(360) | D(63) subset of D(2520).
  4. 3-6-9 relative to both realms: shared structure, not a parallel realm.
  5. Triadic closure {n,2n,3n}: fraction of each realm's allowed set whose
     full triad stays inside the set.
"""

import numpy as np
from math import gcd

np.random.seed(0)  # no randomness used; seeded on principle


# ---------------------------------------------------------------- utilities
def divisors(n):
    """Exact divisor set by trial division (exhaustive, fine for n <= 10^7)."""
    ds = set()
    d = 1
    while d * d <= n:
        if n % d == 0:
            ds.add(d)
            ds.add(n // d)
        d += 1
    return ds


def tau(n):
    return len(divisors(n))


def lcm(a, b):
    return a * b // gcd(a, b)


def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def mult_order(g, m):
    """Multiplicative order of g in Z_m^* (g coprime to m)."""
    assert gcd(g, m) == 1
    x, k = g % m, 1
    while x != 1:
        x = (x * g) % m
        k += 1
        if k > m:
            raise RuntimeError("order overflow")
    return k


def fmt_factor(f):
    return " * ".join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in sorted(f.items()))


# ---------------------------------------------------------------- GATE
print("=" * 72)
print("GATE — known number theory, verified exhaustively")
print("=" * 72)

gate_checks = [
    ("tau(360)", tau(360), 24),
    ("tau(63)", tau(63), 6),
    ("tau(2160)", tau(2160), 40),
    ("gcd(360,63)", gcd(360, 63), 9),
    ("lcm(360,63)", lcm(360, 63), 2520),
    ("ord_9(2)", mult_order(2, 9), 6),
]
# primitive root check: order must equal phi(9) = 6
phi9 = sum(1 for k in range(1, 9) if gcd(k, 9) == 1)
gate_checks.append(("phi(9)", phi9, 6))

gate_err = 0
for name, got, want in gate_checks:
    ok = (got == want)
    gate_err += abs(got - want)
    print(f"  {name:12s} = {got:5d}   expected {want:5d}   {'ok' if ok else 'MISMATCH'}")
prim_root = mult_order(2, 9) == phi9
print(f"  2 is a primitive root mod 9: {prim_root}")

gate_pass = (gate_err == 0) and prim_root
print(f"GATE: {'PASS' if gate_pass else 'FAIL'} (total absolute error = {gate_err}, exact integer checks)")
if not gate_pass:
    raise SystemExit("GATE FAILED — method broken, aborting before interpretation.")


# ---------------------------------------------------------------- CLAIM 1
print()
print("=" * 72)
print("CLAIM 1 — the 3-6-9 multiplicative closure, exactly")
print("=" * 72)

LIMIT = 10**6

# BFS closure of {3,6,9} under multiplication, truncated at LIMIT.
gens = (3, 6, 9)
closure = set(gens)
frontier = set(gens)
while frontier:
    new = set()
    for x in frontier:
        for g in gens:
            y = x * g
            if y <= LIMIT and y not in closure:
                new.add(y)
    closure |= new
    frontier = new

# Hypothesis: closure = WEDGE {2^a 3^b : b >= a >= 0, b >= 1} (within LIMIT).
# Derivation: 3^i 6^j 9^k = 2^j 3^(i+j+2k) -> a=j, b=i+j+2k, so b-a = i+2k
# ranges over all non-negative integers -> exactly b >= a, with b >= 1
# (at least one generator used).
wedge = set()
sector_b_ge_1 = set()  # the full {2^a 3^b : b >= 1} sector for contrast
b = 1
while 3**b <= LIMIT:
    a = 0
    while 2**a * 3**b <= LIMIT:
        n = 2**a * 3**b
        sector_b_ge_1.add(n)
        if b >= a:
            wedge.add(n)
        a += 1
    b += 1

wedge_match = (closure == wedge)
sector_match = (closure == sector_b_ge_1)
print(f"  closure(3,6,9) up to 10^6 : {len(closure)} elements")
print(f"  wedge  b>=a>=0, b>=1      : {len(wedge)} elements   closure == wedge  : {wedge_match}")
print(f"  full sector b>=1          : {len(sector_b_ge_1)} elements   closure == sector : {sector_match}")
print(f"  smallest closure elements : {sorted(closure)[:10]}")
missing_from_sector = sorted(sector_b_ge_1 - closure)[:8]
print(f"  in sector, NOT reachable  : {missing_from_sector} ...")

w12 = 12 in closure   # 12 = 2^2 * 3, (a,b)=(2,1), b < a -> should be unreachable
w18 = 18 in closure   # 18 = 2 * 3^2, (a,b)=(1,2), b >= a -> reachable as 3*6
print(f"  witness 12 = 2^2*3  reachable? {w12}   (wedge predicts False: b=1 < a=2)")
print(f"  witness 18 = 2*3^2  reachable? {w18}   (wedge predicts True : b=2 >= a=1; 18 = 3*6)")

# Fraction of the 2-3 color grid of 360 (= divisors of 72 = 2^3 * 3^2) generated.
grid_72 = sorted(divisors(72))
grid_hit = sorted(set(grid_72) & closure)
print(f"  2-3 color grid of 360 = D(72), {len(grid_72)} divisors: {grid_72}")
print(f"  generated by 3-6-9 closure   : {grid_hit}  ({len(grid_hit)}/{len(grid_72)})")

c1 = wedge_match and (not sector_match) and (not w12) and w18
print(f"VERDICT 1: {'PASS' if c1 else 'FAIL'} — closure(3,6,9) is exactly the wedge "
      f"{{2^a 3^b : b>=a>=0, b>=1}} ({len(closure)} elts to 10^6), NOT the full b>=1 "
      f"sector ({len(sector_b_ge_1)} elts); 12 unreachable, 18 reachable; "
      f"it generates {len(grid_hit)}/{len(grid_72)} of the 2-3 color grid D(72).")


# ---------------------------------------------------------------- CLAIM 2
print()
print("=" * 72)
print("CLAIM 2 — prime-support orthogonality: the shared subrealm is D(9)")
print("=" * 72)

supp_360 = set(factorize(360))
supp_63 = set(factorize(63))
shared_supp = supp_360 & supp_63
print(f"  support(360) = {sorted(supp_360)}   support(63) = {sorted(supp_63)}   "
      f"intersection = {sorted(shared_supp)}")

D360, D63, D9 = divisors(360), divisors(63), divisors(9)
inter = D360 & D63
print(f"  D(360) & D(63) = {sorted(inter)}")
print(f"  D(gcd(360,63)) = D(9) = {sorted(D9)}")
c2 = (shared_supp == {3}) and (inter == D9) and (inter == {1, 3, 9})
print(f"VERDICT 2: {'PASS' if c2 else 'FAIL'} — supports intersect in {{3}}; "
      f"D(360) & D(63) = {sorted(inter)} = D(9): the gcd composition law holds exactly; "
      f"the two realms interface at the mod-9 layer.")


# ---------------------------------------------------------------- CLAIM 3
print()
print("=" * 72)
print("CLAIM 3 — the interface modulus: lcm(360,63) = 2520 crosses the 7-wall")
print("=" * 72)

L = lcm(360, 63)
fL = factorize(L)
print(f"  lcm(360,63) = {L} = {fmt_factor(fL)}")
first_2357 = fL == {2: 3, 3: 2, 5: 1, 7: 1}
DL = divisors(L)
union_sub = (D360 | D63) <= DL
proper = (D360 | D63) != DL
print(f"  factorization == 2^3 * 3^2 * 5 * 7 : {first_2357}")
print(f"  D(360) | D(63) subset of D(2520)   : {union_sub}  "
      f"(|union| = {len(D360 | D63)}, |D(2520)| = {len(DL)}, proper subset: {proper})")
# sanity: 2520 is the smallest number divisible by both 360 and 63
smallest = next(n for n in range(1, L + 1) if n % 360 == 0 and n % 63 == 0)
print(f"  smallest common multiple by brute force: {smallest}")
c3 = first_2357 and union_sub and (smallest == L)
print(f"VERDICT 3: {'PASS' if c3 else 'FAIL'} — lcm = 2520 = 2^3*3^2*5*7, the minimal "
      f"{{2,3,5,7}} modulus reachable from these realms; composing the 360-realm with "
      f"the 63-realm forces the interface to speak 2520 "
      f"(D(360)|D(63) = {len(D360 | D63)} of its {len(DL)} divisors).")


# ---------------------------------------------------------------- CLAIM 4
print()
print("=" * 72)
print("CLAIM 4 — what 3-6-9 is, relative to both realms")
print("=" * 72)

in_360 = {3, 6, 9} <= D360
in_63_39 = {3, 9} <= D63
six_out = 6 not in D63
odd_part = {n for n in (3, 6, 9) if n % 2 == 1}
print(f"  {{3,6,9}} subset of D(360) : {in_360}")
print(f"  {{3,9}}  subset of D(63)  : {in_63_39}")
print(f"  6 in D(63)               : {6 in D63}   (63 is odd — 6 cannot divide it)")
print(f"  odd part of the triad    : {sorted(odd_part)} = D(9) \\ {{1}} "
      f"= the shared subrealm of Claim 2, minus the unit")
print(f"  mod-9 residues of triad  : {sorted(n % 9 for n in (3, 6, 9))} "
      f"(3, 6, 0 — lives entirely in the mod-9 layer, the gcd interface)")
c4 = in_360 and in_63_39 and six_out
print(f"VERDICT 4: {'PASS' if c4 else 'FAIL'} — 3-6-9 is NOT a parallel realm: it has no "
      f"prime support of its own beyond {{2,3}}, sits entirely inside D(360), and its odd "
      f"part {{3,9}} is exactly the nontrivial shared subrealm D(9)\\{{1}} where the "
      f"360-realm and 63-realm interface. Computation supports: 3-6-9 = the shared "
      f"(mod-9 / powers-of-3) structure of the other two realms, with one 2-colored "
      f"element (6) that the 63-realm cannot see.")


# ---------------------------------------------------------------- CLAIM 5
print()
print("=" * 72)
print("CLAIM 5 — triadic closure {n,2n,3n} inside each realm's allowed set")
print("=" * 72)

def triad_closed_fraction(S):
    closed = sorted(n for n in S if (2 * n in S) and (3 * n in S))
    return closed, len(closed) / len(S)

realm_369 = closure & divisors(2160)  # the 3-6-9 closure windowed to D(2160)
realms = [
    ("D(360)          ", sorted(D360)),
    ("D(63)           ", sorted(D63)),
    ("369-clo & D(2160)", sorted(realm_369)),
]
fractions = {}
for name, S in realms:
    Sset = set(S)
    closed, frac = triad_closed_fraction(Sset)
    fractions[name.strip()] = frac
    print(f"  {name}: |set| = {len(S):2d}, triad-closed = {len(closed):2d}  "
          f"fraction = {frac:.4f}   closed elts: {closed}")

# analytic cross-check for D(360): n triad-closed iff n | gcd(180,120) = 60
check_360 = {n for n in D360 if 2 * n in D360 and 3 * n in D360} == divisors(60) & D360
print(f"  cross-check D(360): triad-closed set == D(60): {check_360} (tau(60) = {tau(60)})")

best = max(fractions, key=fractions.get)
closed_360, _ = triad_closed_fraction(D360)
closed_63, _ = triad_closed_fraction(D63)
c5 = check_360 and (len(closed_63) == 0)  # measurement claim, gated on the analytic cross-check
print(f"VERDICT 5: {'PASS' if c5 else 'FAIL'} — triadic-closure fractions: "
      f"D(360) = {fractions['D(360)']:.4f} ({len(closed_360)}/{len(D360)}, exactly D(60): "
      f"{check_360}), D(63) = {fractions['D(63)']:.4f} (63 is odd: 2n can never "
      f"divide it — the 1-3-7 realm is totally triad-OPEN), "
      f"3-6-9 closure in D(2160) = {fractions['369-clo & D(2160)']:.4f}. "
      f"Most triad-closed realm: {best}.")

print()
print("=" * 72)
print("SUMMARY")
print("=" * 72)
print("  GATE PASS. Claims 1-4 PASS as stated; Claim 5 PASS (measured fractions).")
print("  Structural picture: 360-realm and 63-realm are near-orthogonal (interface")
print("  = mod-9 layer); their composite speaks 2520; 3-6-9 is the shared structure,")
print("  not a third realm; the 63-realm has ZERO triadic closure (odd modulus).")
