#!/usr/bin/env python3
"""
theta23-harmonic-label — GATE ONLY (R1-T3, candidate D3, item #18).

Reproduces the sub-cycle law's own facts (content/framework/selection-rule.md
"Sub-cycle correction (v0.27.0)" + §3a; calculations/sub-cycle-repair-vs-corpus/,
capture run-2026-08-01.txt) by a route independent of that topic's script:

  G1  V_m = m·Z_N contains 0 and is closed under mode addition and negation,
      for every N <= 200 and every m | N (set level).  D_N fails both for N>2.
  G2  P_V keeps a real field real: P_V built as an FFT mask, applied to random
      real fields, for every (N, m), N <= 200.  Also P_V equals the group
      average over translations by N/m (the "symmetry-protected sector" claim),
      a second construction of the same projector.
  G3  Aut(Z_N)-invariance: a·V_m = V_m for every unit a of Z_N, and the operator
      commutator ||[P_V, Pi_a]|| = 0 where Pi_a is the dilation x_n -> x_{a n},
      for every N <= 200, m | N, unit a.  D_N: count of N in 3..200 where some
      unit breaks it.
  G4  gcd/LCM composition: V_m1 ∩ V_m2 = V_lcm, V_m1 + V_m2 = V_gcd, every pair
      m1, m2 | N, every N <= 200, plus N = 360 (the reference topic's range).
  G5  Exhaustive subset search N = 6, 8, 9, 10, 12: subsets closed under + number
      exactly d(N) and are exactly the subgroups m·Z_N.
  G6  The reference topic's quoted numbers: Z_12 real-field max|Im| for D_N
      (0.683, rng seed 0) and V_3 (roundoff); benzene ||[P, sigma_v]|| for D_6
      (2.000) and V_2 (roundoff); |V_m| and |D_360 ∩ V_m| table (Z_360 context).

Context declaration (calculations/README.md D360 rule): every projector here is
the Z_N context's own, N stated per test; N = 360 appears only as the reference
topic's founding-modulus test range, and D_N appears only as the negative
control the reference topic compared against.

Deterministic (numpy default_rng seeds stated).  Exit 0 iff every gate passes.
"""
import sys
import math
import numpy as np
import scipy

NMAX = 200
TOL = 1e-12


def divisors(N):
    return [d for d in range(1, N + 1) if N % d == 0]


def V(N, m):
    """sector m of Z_N: the modes that are multiples of m (m | N)."""
    return frozenset(range(0, N, m))


def D(N):
    """negative control: the divisors of N, as residues mod N."""
    return frozenset(d % N for d in divisors(N))


def units(N):
    return [a for a in range(1, N + 1) if math.gcd(a, N) == 1]


def mask_projector(N, S):
    """P = F^-1 diag(1_S) F, built column by column through numpy's FFT."""
    m = np.zeros(N)
    m[list(S)] = 1.0
    return np.fft.ifft(m[:, None] * np.fft.fft(np.eye(N), axis=0), axis=0)


def average_projector(N, m):
    """P = (1/m) sum_j T^{j N/m}, T the unit translation x_n -> x_{n+1}."""
    s = N // m
    P = np.zeros((N, N))
    for j in range(m):
        P += np.roll(np.eye(N), j * s, axis=0)
    return P / m


fails = []


def gate(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        fails.append(name)


print("# T3 gate: sub-cycle law facts, N = 1..%d (independent route)" % NMAX)
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

pairs = [(N, m) for N in range(1, NMAX + 1) for m in divisors(N)]
print(f"# (N, m | N) pairs tested: {len(pairs)}")

# ---------------------------------------------------------------- G1
print("\nG1  subgroup closure (set level)")
bad_add = [(N, m) for N, m in pairs
           if 0 not in V(N, m) or any((a + b) % N not in V(N, m) for a in V(N, m) for b in V(N, m))]
bad_neg = [(N, m) for N, m in pairs if any((-a) % N not in V(N, m) for a in V(N, m))]
gate("V_m closed under + (and contains 0)", not bad_add, f"failures {len(bad_add)} of {len(pairs)}")
gate("V_m closed under negation", not bad_neg, f"failures {len(bad_neg)} of {len(pairs)}")
D_add = [N for N in range(3, NMAX + 1) if any((a + b) % N not in D(N) for a in D(N) for b in D(N))]
D_neg = [N for N in range(3, NMAX + 1) if any((-a) % N not in D(N) for a in D(N))]
gate("D_N fails + for every N in 3..200 (control)", len(D_add) == NMAX - 2, f"{len(D_add)} of {NMAX - 2} fail")
gate("D_N fails negation for every N in 3..200 (control)", len(D_neg) == NMAX - 2, f"{len(D_neg)} of {NMAX - 2} fail")

# ---------------------------------------------------------------- G2
print("\nG2  P_V keeps a real field real; P_V = translation-average projector")
rng = np.random.default_rng(20261023)
max_im_field = 0.0
max_im_matrix = 0.0
max_avg_diff = 0.0
max_idem = 0.0
for N, m in pairs:
    P = mask_projector(N, V(N, m))
    X = rng.standard_normal((N, 4))
    max_im_field = max(max_im_field, np.max(np.abs((P @ X).imag)))
    max_im_matrix = max(max_im_matrix, np.max(np.abs(P.imag)))
    max_avg_diff = max(max_avg_diff, np.max(np.abs(P - average_projector(N, m))))
    max_idem = max(max_idem, np.max(np.abs(P @ P - P)))
gate("max |Im P_V x| over real x, all (N,m)", max_im_field < TOL, f"{max_im_field:.2e}")
gate("max |Im P_V| (matrix), all (N,m)", max_im_matrix < TOL, f"{max_im_matrix:.2e}")
gate("P_V idempotent, all (N,m)", max_idem < TOL, f"{max_idem:.2e}")
gate("FFT-mask P_V = (1/m) sum_j T^(jN/m), all (N,m)", max_avg_diff < TOL, f"{max_avg_diff:.2e}")

# ---------------------------------------------------------------- G3
print("\nG3  Aut(Z_N)-invariance")
bad_set = 0
n_set = 0
max_comm = 0.0
for N in range(1, NMAX + 1):
    U = units(N)
    for m in divisors(N):
        S = V(N, m)
        P = mask_projector(N, S)
        for a in U:
            n_set += 1
            if frozenset((a * k) % N for k in S) != S:
                bad_set += 1
            perm = (a * np.arange(N)) % N          # (Pi_a x)_n = x_{a n}
            C = P[np.ix_(perm, perm)] - P          # Pi_a P Pi_a^T - P
            max_comm = max(max_comm, np.linalg.norm(C))
gate("a·V_m = V_m for every unit a", bad_set == 0, f"failures {bad_set} of {n_set} (N,m,a) triples")
gate("||[P_V, Pi_a]|| (Frobenius), every unit a", max_comm < 1e-10, f"max {max_comm:.2e}")
D_aut = [N for N in range(3, NMAX + 1)
         if any(frozenset((a * k) % N for k in D(N)) != D(N) for a in units(N))]
gate("D_N not Aut-invariant for every N in 3..200 (control)", len(D_aut) == NMAX - 2, f"{len(D_aut)} of {NMAX - 2} fail")

# ---------------------------------------------------------------- G4
print("\nG4  gcd/LCM composition")


def compose_ok(N):
    ok_meet = ok_join = True
    n = 0
    for m1 in divisors(N):
        for m2 in divisors(N):
            n += 1
            A, B = V(N, m1), V(N, m2)
            ok_meet &= (A & B) == V(N, math.lcm(m1, m2))
            ok_join &= frozenset((a + b) % N for a in A for b in B) == V(N, math.gcd(m1, m2))
    return ok_meet, ok_join, n


tot = 0
bad_meet = bad_join = 0
for N in range(1, NMAX + 1):
    om, oj, n = compose_ok(N)
    tot += n
    bad_meet += (not om)
    bad_join += (not oj)
gate("V_m1 ∩ V_m2 = V_lcm, N <= 200", bad_meet == 0, f"N failing: {bad_meet}; pairs {tot}")
gate("V_m1 + V_m2 = V_gcd, N <= 200", bad_join == 0, f"N failing: {bad_join}")
om, oj, n = compose_ok(360)
gate("both laws, all pairs m1,m2 | 360 (Z_360 context)", om and oj, f"meet {om}, join {oj}, pairs {n}")

# ---------------------------------------------------------------- G5
print("\nG5  exhaustive subset search: subsets closed under + = the d(N) subgroups")
for N in (6, 8, 9, 10, 12):
    closed = []
    for bits in range(1, 1 << N):
        S = [k for k in range(N) if bits >> k & 1]
        Sset = set(S)
        if all((a + b) % N in Sset for a in S for b in S):
            closed.append(frozenset(S))
    subgroups = {V(N, m) for m in divisors(N)}
    ok = len(closed) == len(divisors(N)) and set(closed) == subgroups
    gate(f"Z_{N}: {2 ** N} subsets", ok, f"{len(closed)} closed, d({N}) = {len(divisors(N))}, equal to {{m·Z_{N}}}: {set(closed) == subgroups}")

# ---------------------------------------------------------------- G6
print("\nG6  the reference topic's quoted numbers")
N = 12
x = np.random.default_rng(0).standard_normal(N)       # same seed as the reference script
imD = np.max(np.abs((mask_projector(N, D(N)) @ x).imag))
imV = np.max(np.abs((mask_projector(N, V(N, 3)) @ x).imag))
gate("Z_12 D_N real-field max|Im| = 0.683 (quoted)", round(imD, 3) == 0.683, f"{imD:.6f}")
gate("Z_12 V_3 real-field max|Im| at roundoff (quoted 7.9e-16)", imV < TOL, f"{imV:.2e}")
N = 6
sig = np.zeros((N, N))
for n in range(N):
    sig[(-n) % N, n] = 1.0
PD = mask_projector(N, D(N))
PV = mask_projector(N, V(N, 2))
cD = np.linalg.norm(PD @ sig - sig @ PD)
cV = np.linalg.norm(PV @ sig - sig @ PV)
gate("benzene ||[P_D, sigma_v]|| = 2.000 (quoted)", round(cD, 3) == 2.0, f"{cD:.6f}")
gate("benzene ||[P_V2, sigma_v]|| at roundoff (quoted 9.3e-16)", cV < TOL, f"{cV:.2e}")
quoted = {1: (360, 24), 2: (180, 18), 3: (120, 16), 5: (72, 12), 8: (45, 6),
          15: (24, 8), 24: (15, 4), 60: (6, 4)}
print("     m  |V_m|  |D_360 ∩ V_m|   quoted")
ok = len(D(360)) == 24
for m, (q1, q2) in quoted.items():
    a, b = len(V(360, m)), len(D(360) & V(360, m))
    ok &= (a, b) == (q1, q2)
    print(f"  {m:4d} {a:6d} {b:14d}   {q1}/{q2}")
gate("Z_360 table (|D_360| = 24, |V_m|, overlaps)", ok, "all match" if ok else "MISMATCH")
gate("d(360) = 24 sectors", len(divisors(360)) == 24, f"d(360) = {len(divisors(360))}")

print("\n" + "=" * 70)
if fails:
    print(f"GATE FAILED: {len(fails)} check(s): {fails}")
    sys.exit(1)
print("GATE PASSED: every check. T3 question not run (pending the lead).")
