#!/usr/bin/env python3
"""
TEST B -- CONSERVATION ([P,H] = 0, the corpus's own emergence criterion).

Triad-first falsification battery, topic: triad-first-tests.
Question: which of the three candidate realm triads -- 2-3-5 (primes of 360),
3-6-9 (Tesla), 1-3-7 (Mersenne, prime support {3,7}) -- defines a mode class
that is EXACTLY conserved ([P,H] = 0) by some natural family of coupling
contexts?

Setup (mirrors the registered emergence-stress-test topic):
  Plane-wave modes n in [-K..K], K = 180 (dimension 2K+1 = 361).
  H = diag(n^2) + hermitian couplings n <-> n +/- M with amplitude q_M.
    H_gen  : generic context, M in {1,2,3,5,7}, q = 2.0,1.5,1.3,1.1,0.9
    H_3per : 3-periodic context, M in {3,6,9},  q = 1.3,1.0,0.8
    H_9per : 9-periodic context, M = 9 only,    q = 0.8

Projector conventions (diagonal 0/1 masks on the mode set) -- stated exactly:
  P_235 : n such that |n| divides 360, n = 0 EXCLUDED (0 divides nothing).
  P_369 : n == 0 (mod 3), n = 0 INCLUDED (0 is in the mod-3 zero class).
          [Digital root in {3,6,9} <=> 3|n for n > 0 -- Test D's claim;
           here we use the mod-3 residue class directly.]
  P_137 : |n| in the {3,7}-multiplicative set {3^a * 7^b} = {1,3,7,9,21,27,
          49,63,81,147,...} intersected with [1..K]; n = 0 excluded.

GATE (known result, Bloch / von Neumann): a coupling lattice with every
step M divisible by 3 conserves the crystal-momentum class n mod 3 exactly,
so ||[P_369, H_3per]||_F must be 0 to < 1e-13. If the gate fails the
implementation is broken, not the theory.

Deterministic: no randomness anywhere. numpy/scipy only. Run from repo root:
    python3 calculations/triad-first-tests/test_b_conservation.py
"""

import numpy as np

np.random.seed(0)  # no randomness used; seeded anyway per contract

K = 180
NS = np.arange(-K, K + 1)          # mode labels n
DIM = len(NS)                      # 361
IDX = {int(n): i for i, n in enumerate(NS)}

# ---------------------------------------------------------------- Hamiltonians

def build_H(couplings):
    """H = diag(n^2) + sum_M q_M * (|n+M><n| + h.c.) on the finite lattice."""
    H = np.diag(NS.astype(float) ** 2)
    for M, q in couplings.items():
        for n in NS:
            m = int(n) + M
            if -K <= m <= K:
                H[IDX[m], IDX[int(n)]] += q
                H[IDX[int(n)], IDX[m]] += q
    return H

H_gen  = build_H({1: 2.0, 2: 1.5, 3: 1.3, 5: 1.1, 7: 0.9})
H_3per = build_H({3: 1.3, 6: 1.0, 9: 0.8})
H_9per = build_H({9: 0.8})

HAMS = [("H_gen", H_gen), ("H_3per", H_3per), ("H_9per", H_9per)]
HAM_STEPS = {"H_gen": [1, 2, 3, 5, 7], "H_3per": [3, 6, 9], "H_9per": [9]}

# ---------------------------------------------------------------- Projectors

divisors_360 = sorted(d for d in range(1, 361) if 360 % d == 0 and d <= K)
set_235 = set(divisors_360)                                  # |n| in divisors, n=0 excluded

set_369 = {int(n) for n in NS if n % 3 == 0}                 # n mod 3 == 0, includes 0

set_137 = set()
a = 1
while a <= K:
    b = a
    while b <= K:
        set_137.add(b)
        b *= 7
    a *= 3
set_137 = set(sorted(set_137))                               # {1,3,7,9,21,27,49,63,81,147}

def mask_abs(allowed_abs):
    return np.diag(np.array([1.0 if abs(int(n)) in allowed_abs and n != 0 else 0.0
                             for n in NS]))

P_235 = mask_abs(set_235)
P_369 = np.diag(np.array([1.0 if int(n) in set_369 else 0.0 for n in NS]))
P_137 = mask_abs(set_137)

PROJS = [("P_235", P_235, lambda n: n != 0 and abs(n) in set_235),
         ("P_369", P_369, lambda n: n % 3 == 0),
         ("P_137", P_137, lambda n: n != 0 and abs(n) in set_137)]

def comm_norm(P, H):
    return np.linalg.norm(P @ H - H @ P, "fro")

# ---------------------------------------------------------------- GATE

gate_val = comm_norm(P_369, H_3per)
gate_ok = gate_val < 1e-13
print("=" * 78)
print("GATE: ||[P_369, H_3per]||_F = %.3e  (known: exact 0; tol 1e-13)  -> %s"
      % (gate_val, "PASS" if gate_ok else "FAIL"))
print("      (Bloch/von Neumann: 3-periodic coupling conserves the mod-3 class)")
print("=" * 78)
if not gate_ok:
    raise SystemExit("GATE FAILED -- implementation broken; do not interpret.")

# ---------------------------------------------------------------- commutator table

print("\nStatic commutator table  ||[P,H]||_F / ||H||_F   (raw ||[P,H]||_F in parens)")
hdr = "%-8s" % "" + "".join("%-26s" % name for name, _ in HAMS)
print(hdr)
rel = {}
for pname, P, _ in PROJS:
    row = "%-8s" % pname
    for hname, H in HAMS:
        c = comm_norm(P, H)
        r = c / np.linalg.norm(H, "fro")
        rel[(pname, hname)] = c
        row += "%-26s" % ("%.3e (%.3e)" % (r, c))
    print(row)

EXACT_TOL = 1e-13

# ---------------------------------------------------------------- witness pairs

def first_leak(member, hname):
    """Smallest-|n| witness (n -> n+/-M): n in the class, target in range but
    outside it. Targets m = 0 are skipped so the witness does not hinge on the
    n = 0 exclusion convention (e.g. P_235: 3 -> 0 is also a leak as stated)."""
    for M in HAM_STEPS[hname]:
        for n in sorted((m for m in map(int, NS) if member(m)), key=lambda x: (abs(x), x)):
            for m in (n + M, n - M):
                if -K <= m <= K and m != 0 and not member(m):
                    return (n, m, M)
    return None

# ---------------------------------------------------------------- CLAIM 1

c1a = rel[("P_369", "H_3per")] < EXACT_TOL
c1b = rel[("P_369", "H_9per")] < EXACT_TOL
c1c = rel[("P_369", "H_gen")] > 1e-6
print("\nVERDICT: Claim 1 (P_369 exactly conserved under H_3per & H_9per, broken "
      "under H_gen): %s" % ("PASS" if (c1a and c1b and c1c) else "FAIL"))
print("         ||[P_369,H_3per]||=%.1e  ||[P_369,H_9per]||=%.1e  "
      "||[P_369,H_gen]||=%.3e" %
      (rel[("P_369", "H_3per")], rel[("P_369", "H_9per")], rel[("P_369", "H_gen")]))

# ---------------------------------------------------------------- CLAIM 2

leaks_235 = {h: rel[("P_235", h)] for h, _ in HAMS}
c2 = all(v > EXACT_TOL for v in leaks_235.values())
w = first_leak(PROJS[0][2], "H_3per")
print("\nVERDICT: Claim 2 (P_235 conserved under NO tested context): %s"
      % ("PASS" if c2 else "FAIL"))
print("         ||[P_235,H]||_F = gen %.3e / 3per %.3e / 9per %.3e (all > 0)"
      % (leaks_235["H_gen"], leaks_235["H_3per"], leaks_235["H_9per"]))
print("         witness leak under H_3per: n=%d (|n| divides 360) -> n=%d "
      "(|%d| does NOT divide 360) via M=%d coupling" % (w[0], w[1], w[1], w[2]))

# ---------------------------------------------------------------- CLAIM 3

leaks_137 = {h: rel[("P_137", h)] for h, _ in HAMS}
c3 = all(v > EXACT_TOL for v in leaks_137.values())
w3 = {}
for hname, _ in HAMS:
    w3[hname] = first_leak(PROJS[2][2], hname)
print("\nVERDICT: Claim 3 (P_137 conserved under any context or none): "
      "conserved under NONE -> %s" % ("PASS (as a determinate answer)" if c3 else "PARTIAL"))
print("         ||[P_137,H]||_F = gen %.3e / 3per %.3e / 9per %.3e"
      % (leaks_137["H_gen"], leaks_137["H_3per"], leaks_137["H_9per"]))
for hname in ("H_gen", "H_3per", "H_9per"):
    n, m, M = w3[hname]
    print("         witness under %-6s: n=%d (in {3,7}-set) -> n=%d (not in set), M=%d"
          % (hname, n, m, M))

# ---------------------------------------------------------------- CLAIM 4: dynamics

print("\nDynamics: psi0 = uniform state on each P's allowed set; "
      "t in [0,2], 21 samples; drift = max_t |<P>(t) - <P>(0)|  (<P>(0)=1)")

def evolve_drift(P, H):
    allowed = np.diag(P) > 0.5
    psi0 = np.zeros(DIM)
    psi0[allowed] = 1.0
    psi0 /= np.linalg.norm(psi0)
    evals, evecs = np.linalg.eigh(H)
    c0 = evecs.T @ psi0
    drifts = []
    for t in np.linspace(0.0, 2.0, 21):
        psi_t = evecs @ (np.exp(-1j * evals * t) * c0)
        drifts.append(abs(np.real(np.vdot(psi_t, P @ psi_t)) - 1.0))
    return max(drifts)

dyn = {}
print("%-8s%-16s%-16s" % ("", "drift(H_gen)", "drift(H_3per)"))
for pname, P, _ in PROJS:
    dg = evolve_drift(P, H_gen)
    d3 = evolve_drift(P, H_3per)
    dyn[pname] = (dg, d3)
    print("%-8s%-16.3e%-16.3e" % (pname, dg, d3))

# consistency: exact commutator (<1e-13 relative) must give drift < 1e-10; leaky must not
ok4 = True
for pname, P, _ in PROJS:
    for hname, drift in (("H_gen", dyn[pname][0]), ("H_3per", dyn[pname][1])):
        exact = rel[(pname, hname)] < EXACT_TOL
        if exact and drift >= 1e-10:
            ok4 = False
        if (not exact) and drift < 1e-10:
            ok4 = False
print("\nVERDICT: Claim 4 (dynamics confirm the static commutator verdicts): %s"
      % ("PASS" if ok4 else "FAIL"))
print("         P_369 under H_3per: drift %.1e (< 1e-10, exact); "
      "P_369 under H_gen: drift %.3e (leak)" % (dyn["P_369"][1], dyn["P_369"][0]))
print("         P_235 leaks: H_gen %.3e, H_3per %.3e; "
      "P_137 leaks: H_gen %.3e, H_3per %.3e"
      % (dyn["P_235"][0], dyn["P_235"][1], dyn["P_137"][0], dyn["P_137"][1]))

# ---------------------------------------------------------------- scoreboard

only_369 = ((rel[("P_369", "H_3per")] < EXACT_TOL or rel[("P_369", "H_9per")] < EXACT_TOL)
            and all(rel[(p, h)] > EXACT_TOL
                    for p in ("P_235", "P_137") for h, _ in HAMS))
print("\nVERDICT: Scoreboard (3-6-9 is the ONLY triad exactly conserved by some "
      "natural context family): %s" % ("PASS" if only_369 else "FAIL"))
print("         3-6-9: exact under 3-periodic AND 9-periodic couplings "
      "(it is a mod-3 crystal-momentum class).")
print("         2-3-5: exact under none of the tested contexts -- the divisor-of-360 "
      "set (untruncated) is not closed under any fixed translation step (for any "
      "M >= 1, 360 is in the set but 360+M is not); it can only be selected "
      "by emergence (a context whose symmetry is its own), consistent with v0.17.0.")
print("         [Finite-lattice caveat: at K=180 the degenerate large steps M=300 "
      "and M=360 conserve P_235 by edge truncation alone (only member pairs "
      "-180<->120 and -120<->180 survive); M in {294, 328..360} likewise conserve "
      "P_137. These are truncation artifacts, not natural context families, and "
      "are outside the tested menu.]")
print("         1-3-7: exact under none -- the {3,7}-multiplicative set is closed "
      "under multiplication, not addition; additive (translation) couplings always leak.")
print("\nNOTE (structural, not softened): P_369 is the only one of the three masks "
      "that is a residue class (closed under +/-M for 3|M). P_235 and P_137 are "
      "multiplicatively defined sets, so no non-degenerate translation-coupling "
      "context conserves them exactly (see the finite-lattice caveat above); a "
      "multiplicative-shift context (T_p) would be their natural home.")
