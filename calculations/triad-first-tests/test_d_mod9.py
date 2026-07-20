#!/usr/bin/env python3
"""
TEST D — THE MOD-9 / DIGITAL-ROOT LAYER
Question: is Tesla's 3-6-9 real arithmetic (structure of Z_9), and does it
hook into D360?

Triads under test (context): 2-3-5 (primes of 360), 3-6-9 (Tesla),
1-3-7 (Mersenne). This test probes the 3-6-9 triad specifically.

Run from repo root:  python3 calculations/triad-first-tests/test_d_mod9.py
Deterministic; numpy only (stdlib math would suffice, numpy used for the
exhaustive sweep).
"""

import sys
import numpy as np

N_MAX = 10**6  # exhaustive range for gate + claim 1

print("=" * 72)
print("TEST D — MOD-9 / DIGITAL-ROOT LAYER (Tesla 3-6-9 vs Z_9 structure)")
print("=" * 72)


# ----------------------------------------------------------------------
# Digital root, computed the honest way: repeated digit summation.
# ----------------------------------------------------------------------
def digital_root_by_summation(n: int) -> int:
    while n >= 10:
        n = sum(int(c) for c in str(n))
    return n


# ======================================================================
# GATE — known theorem: dr(n) = 1 + ((n-1) mod 9), i.e. n ≡ dr(n) (mod 9),
# exhaustive for n = 1..10^6. Digital roots computed by literal repeated
# digit summation, compared against the closed form. Zero exceptions
# required.
# ======================================================================
# Vectorized repeated digit-summation via numpy (base-10 digit sums until
# single digit), plus a spot check with the literal string method.
n = np.arange(1, N_MAX + 1, dtype=np.int64)
dr = n.copy()
while dr.max() >= 10:
    s = np.zeros_like(dr)
    d = dr.copy()
    while d.max() > 0:
        s += d % 10
        d //= 10
    dr = s
closed_form = 1 + ((n - 1) % 9)
gate_exceptions = int(np.count_nonzero(dr != closed_form))

# Independent spot check: literal string summation on a deterministic sample
rng = np.random.default_rng(360)  # seeded — deterministic
sample = rng.integers(1, N_MAX + 1, size=2000)
spot_bad = sum(
    1 for k in sample
    if digital_root_by_summation(int(k)) != 1 + ((int(k) - 1) % 9)
)

gate_pass = (gate_exceptions == 0) and (spot_bad == 0)
print(f"\nGATE: dr(n) == 1 + ((n-1) mod 9) exhaustive n=1..{N_MAX}: "
      f"{'PASS' if gate_pass else 'FAIL'} "
      f"(exceptions={gate_exceptions}, string-method spot-check "
      f"mismatches={spot_bad}/2000, max|dr - closed_form|="
      f"{int(np.abs(dr - closed_form).max())})")
if not gate_pass:
    print("GATE FAILED — method broken, aborting before any interpretation.")
    sys.exit(1)


# ======================================================================
# CLAIM 1 — dr(n) ∈ {3,6,9} ⟺ 3 | n, exhaustive to 10^6.
# ======================================================================
in_369 = np.isin(dr, (3, 6, 9))
div3 = (n % 3 == 0)
c1_exceptions = int(np.count_nonzero(in_369 != div3))
c1_pass = (c1_exceptions == 0)
print(f"\nVERDICT (claim 1): dr(n) in {{3,6,9}} <=> 3|n, n=1..{N_MAX}: "
      f"{'PASS' if c1_pass else 'FAIL'} (exceptions={c1_exceptions}; "
      f"count with dr in {{3,6,9}} = {int(in_369.sum())}, "
      f"count with 3|n = {int(div3.sum())})")
print("   Sharp restatement: Tesla's triad = the mod-3 zero class of Z_9 "
      "seen through digital roots.")


# ======================================================================
# CLAIM 2 — THE DOUBLING ORBIT: iterate x -> dr(2x) on digital roots.
# Orbit of 1 should be {1,2,4,8,7,5} with period 6; excluded set exactly
# {3,6,9}. Then verify {1,2,4,5,7,8} = units of Z_9 and that 2 is a
# primitive root mod 9.
# ======================================================================
def dr_fast(k: int) -> int:
    return 1 + ((k - 1) % 9) if k > 0 else 0

# Orbit of 1 under x -> dr(2x)
orbit = []
x = 1
for _ in range(20):
    if x in orbit:
        break
    orbit.append(x)
    x = dr_fast(2 * x)
period = len(orbit)
orbit_set = set(orbit)
excluded = set(range(1, 10)) - orbit_set
orbit_ok = (orbit == [1, 2, 4, 8, 7, 5]) and period == 6 \
           and excluded == {3, 6, 9}

# Units of Z_9 (invertible residues) computed from first principles
units = {r for r in range(1, 9) if np.gcd(r, 9) == 1}
units_ok = (units == {1, 2, 4, 5, 7, 8}) and (orbit_set == units)

# Is 2 a primitive root mod 9?  ord(2) should equal phi(9) = 6.
powers = []
p = 1
for _ in range(1, 7):
    p = (p * 2) % 9
    powers.append(p)
ord2 = powers.index(1) + 1
phi9 = len(units)
prim_ok = (ord2 == phi9 == 6) and (set(powers) == units)

# All non-orbit digital roots are zero divisors of Z_9 (gcd(r,9) > 1)
zero_div_ok = all(np.gcd(r, 9) > 1 for r in excluded)

c2_pass = orbit_ok and units_ok and prim_ok and zero_div_ok
print(f"\nVERDICT (claim 2): doubling orbit / units of Z_9: "
      f"{'PASS' if c2_pass else 'FAIL'}")
print(f"   orbit of 1 under x->dr(2x): {orbit} (period {period}); "
      f"excluded = {sorted(excluded)}")
print(f"   units of Z_9 (gcd(r,9)=1): {sorted(units)}; "
      f"orbit == units: {orbit_set == units}")
print(f"   ord_9(2) = {ord2} = phi(9) = {phi9} -> 2 is a primitive root "
      f"mod 9: {prim_ok}; powers of 2 mod 9: {powers}")
print(f"   excluded {{3,6,9}} are all zero-divisor classes "
      f"(gcd>1 with 9): {zero_div_ok}")
print("   Sharp restatement: '3-6-9 vs the doubling circuit' = "
      "zero-divisors vs units of Z_9.")


# ======================================================================
# CLAIM 3 — THE D360 HOOK: 9-alignment of the moduli, and the digital-
# root split of the 24 divisors of 360.
# ======================================================================
mods = {360: 360 % 9, 2160: 2160 % 9, 63: 63 % 9, 60: 60 % 9}
aligned_ok = (mods[360] == 0 and mods[2160] == 0 and mods[63] == 0)
contrast_ok = (mods[60] != 0)

divisors = sorted(d for d in range(1, 361) if 360 % d == 0)
n_div = len(divisors)
dr_div = {d: dr_fast(d) for d in divisors}
in369_div = sorted(d for d in divisors if dr_div[d] in (3, 6, 9))
in_orbit_div = sorted(d for d in divisors if dr_div[d] in orbit_set)
div3_div = sorted(d for d in divisors if d % 3 == 0)
split_matches_div3 = (in369_div == div3_div)

c3_pass = aligned_ok and contrast_ok and (n_div == 24) \
          and split_matches_div3
print(f"\nVERDICT (claim 3): D360 hook: {'PASS' if c3_pass else 'FAIL'}")
print(f"   360 mod 9 = {mods[360]}, 2160 mod 9 = {mods[2160]}, "
      f"63 mod 9 = {mods[63]}  (all 9-aligned: {aligned_ok}); "
      f"contrast: 60 mod 9 = {mods[60]} (NOT 0: {contrast_ok})")
print(f"   |D(360)| = {n_div}; split: {len(in369_div)} divisors with "
      f"dr in {{3,6,9}} vs {len(in_orbit_div)} in doubling orbit "
      f"({len(in369_div)}/{len(in_orbit_div)} = {n_div} total)")
print(f"   dr-in-{{3,6,9}} divisors == 3|d divisors exactly: "
      f"{split_matches_div3} ({len(div3_div)} of {n_div})")
print(f"   divisors with dr in {{3,6,9}}: {in369_div}")
print(f"   divisors in doubling orbit:   {in_orbit_div}")
dr_counts = {}
for d in divisors:
    dr_counts[dr_div[d]] = dr_counts.get(dr_div[d], 0) + 1
print(f"   digital-root histogram over D(360): "
      f"{dict(sorted(dr_counts.items()))}")


# ======================================================================
# CLAIM 4 — THE 24 COINCIDENCE, HANDLED HONESTLY: Pisano periods.
# ======================================================================
def pisano(m: int) -> int:
    a, b = 0, 1
    for k in range(1, 6 * m * m + 1):
        a, b = b, (a + b) % m
        if a == 0 and b == 1:
            return k
    raise RuntimeError(f"pisano({m}) not found")

pi9 = pisano(9)
controls = {m: pisano(m) for m in (3, 6, 7, 12, 60)}
coincides = (pi9 == n_div == 24)
# Mechanism check: does any known theorem link pi(9) to |D(360)|? None
# exhibited here. Controls sharing the value 24 (pi(6), pi(12)) show 24
# is not unique to the 9-360 pairing.
others_with_24 = sorted(m for m, v in controls.items() if v == 24)
quarantined = coincides and len(others_with_24) > 0
print(f"\nVERDICT (claim 4): pi(9) = {pi9}, |D(360)| = {n_div}: "
      f"{'PASS' if quarantined else 'PARTIAL'} — equality holds but is "
      f"flagged NUMERICAL COINCIDENCE (no mechanism exhibited).")
print(f"   controls: " + ", ".join(f"pi({m}) = {v}"
                                   for m, v in sorted(controls.items())))
print(f"   pi also equals 24 for m in {others_with_24} -> the value 24 "
      f"is not special to the 9-vs-360 pairing.")
print("   QUARANTINE: any inference from pi(9) = |D(360)| is mechanism-"
      "free numerology until a structural map is exhibited. Detected "
      "and quarantined: YES.")


# ======================================================================
# CLAIM 5 — Fibonacci mod 9: one full period, visited/avoided digital
# roots. Facts only, no interpretation.
# ======================================================================
fib_mod9 = []
a, b = 0, 1
for _ in range(pi9):
    fib_mod9.append(a)
    a, b = b, (a + b) % 9
# digital roots of F_n for n >= 1 (F_0 = 0 has no digital root; residue
# 0 for n >= 1 corresponds to dr = 9)
visited_residues = sorted(set(fib_mod9))
dr_visited = sorted({(r if r != 0 else 9) for r in fib_mod9[1:]} |
                    ({9} if 0 in fib_mod9[1:] else set()))
dr_avoided = sorted(set(range(1, 10)) - set(dr_visited))
print(f"\nVERDICT (claim 5): Fibonacci mod 9 — facts only: PASS (computed)")
print(f"   one full period (length {pi9}): {fib_mod9}")
print(f"   residues visited: {visited_residues}")
print(f"   digital roots visited by F_n (n>=1): {dr_visited}; "
      f"avoided: {dr_avoided}")

print("\n" + "=" * 72)
print("DONE.")
