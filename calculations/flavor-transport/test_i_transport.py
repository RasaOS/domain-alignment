#!/usr/bin/env python3
"""
TEST I - is a triad-OPEN layer the NECESSARY conduit between stable realms?

Bridge under test (HYPOTHESIS; the job is to BREAK it, not confirm it):
  a "stable realm"   = triad-CLOSED ({n,2n,3n} in S) = orientation-PINNED
                       = charged leptons;
  a "transport layer"= triad-OPEN = free-orientation / degenerate fiber
                       = neutrinos ("oscillation = flavor transport").
This session's stronger corollary: transport between two stable realms must
pass through a shared, triad-OPEN interface, claimed to sit at the mod-9 layer
(the gcd of the 360-realm and a 7-containing realm is 9).

OPERATIONALIZATION (concrete, checkable):
  * A realm A is the divisor set D(A) = { d : d | A }.
  * The universe joining realms A,B is D(lcm(A,B)).
  * A "transport path" from a in D(A) to b in D(B) is a walk in the
    PRIME-STEP GRAPH on D(lcm(A,B)): vertices = divisors; an edge joins d and
    d*p (equivalently d and d/p) for a prime p, when both endpoints are still
    divisors of lcm(A,B). This is exactly the Hasse/covering graph of the
    divisor lattice. It is a known lattice fact that it is CONNECTED.

  Anchor realms: A = 360 = 2^3 * 3^2 * 5 (the enclosing stable realm),
                 B = 63  = 3^2 * 7        (the parallel 1-3-7 realm).
                 gcd = 9, lcm = 2520 = 2^3 * 3^2 * 5 * 7, |D(2520)| = 48.

triad-closure fraction (the domain's locked definition, from
triad-first-tests/test_c and flavor-transport/README):
      f_triad(S) = |{ n in S : {n, 2n, 3n} subset of S }| / |S|.
  Cross-check identity used as ground truth: inside D(360), n is triad-closed
  iff n | 60  (because 2n|360 and 3n|360  <=>  6n|360  <=>  n|60).

Deterministic (no RNG; pure arithmetic + BFS + a small unit-capacity max-flow).
numpy only, no absolute paths.
Run from repo root:  python3 calculations/flavor-transport/test_i_transport.py
"""

import math
from collections import deque
from itertools import combinations
import numpy as np

np.random.seed(0)  # nothing random here; seeded for the /calc discipline.


# ----------------------------------------------------------------------
# arithmetic helpers
# ----------------------------------------------------------------------
def divisors(n):
    ds = [d for d in range(1, n + 1) if n % d == 0]
    return sorted(ds)


def has_prime(d, p):
    return d % p == 0


def prime_step_edges(universe):
    """Undirected edges of the prime-step (covering) graph on D(universe)."""
    V = set(divisors(universe))
    primes = [2, 3, 5, 7]
    E = set()
    for d in V:
        for p in primes:
            u = d * p
            if u in V:
                E.add((d, u))  # d -- d*p  (covering edge)
    return V, E


def adjacency(V, E):
    adj = {v: set() for v in V}
    for a, b in E:
        adj[a].add(b)
        adj[b].add(a)
    return adj


def connected_component(adj, start, forbidden=frozenset()):
    seen = set()
    if start in forbidden:
        return seen
    dq = deque([start])
    seen.add(start)
    while dq:
        x = dq.popleft()
        for y in adj[x]:
            if y not in seen and y not in forbidden:
                seen.add(y)
                dq.append(y)
    return seen


def f_triad(S):
    """Locked triad-closure fraction. Returns (fraction, closed_list)."""
    Sset = set(S)
    closed = [n for n in Sset if (2 * n in Sset) and (3 * n in Sset)]
    frac = len(closed) / len(Sset) if Sset else 0.0
    return frac, sorted(closed)


# ----------------------------------------------------------------------
# tiny Edmonds-Karp max-flow (unit internal caps) for the min EDGE cut
# ----------------------------------------------------------------------
def max_flow(cap, source, sink):
    """cap: dict[u] -> dict[v] -> capacity. Returns max flow value."""
    # residual as nested dict
    res = {u: dict(nb) for u, nb in cap.items()}
    for u in list(res):
        for v in list(res[u]):
            res.setdefault(v, {})
            res[v].setdefault(u, res[v].get(u, 0))
    flow = 0
    while True:
        parent = {source: None}
        dq = deque([source])
        while dq:
            u = dq.popleft()
            if u == sink:
                break
            for v, c in res[u].items():
                if c > 0 and v not in parent:
                    parent[v] = u
                    dq.append(v)
        if sink not in parent:
            break
        # bottleneck
        b = math.inf
        v = sink
        while parent[v] is not None:
            u = parent[v]
            b = min(b, res[u][v])
            v = u
        v = sink
        while parent[v] is not None:
            u = parent[v]
            res[u][v] -= b
            res[v][u] += b
            v = u
        flow += b
    return flow


# ======================================================================
# GATE  --  known lcm/gcd facts + graph connectivity (must PASS)
# ======================================================================
print("=" * 72)
print("GATE: exact gcd/lcm facts + connectivity of the D(2520) prime-step graph")
print("=" * 72)

facts = [
    ("gcd(360,63)", math.gcd(360, 63), 9),
    ("lcm(360,63)", 360 * 63 // math.gcd(360, 63), 2520),
    ("gcd(63,126)", math.gcd(63, 126), 63),
    ("lcm(63,126)", 63 * 126 // math.gcd(63, 126), 126),
    ("|D(2520)|", len(divisors(2520)), 48),
    ("|D(360)|", len(divisors(360)), 24),
    ("|D(63)|", len(divisors(63)), 6),
    ("|D(126)|", len(divisors(126)), 12),
    ("360 factorization 2^3*3^2*5", 8 * 9 * 5, 360),
    ("2520 = 7*360", 7 * 360, 2520),
]
gate_facts_ok = True
for name, got, want in facts:
    ok = (got == want)
    gate_facts_ok &= ok
    print(f"  {name:32s} = {got:6d}  (want {want:6d})  {'OK' if ok else 'MISMATCH'}")

V, E = prime_step_edges(2520)
adjD = adjacency(V, E)
comp = connected_component(adjD, 1)
connected = (len(comp) == len(V) == 48)
print(f"  prime-step graph D(2520): |V|={len(V)}, |E|={len(E)}, "
      f"component from 1 = {len(comp)}  -> connected={connected}")

gate_pass = gate_facts_ok and connected
print(f"  GATE: {'PASS' if gate_pass else 'FAIL'} "
      f"(facts_ok={gate_facts_ok}, connected={connected})")
assert gate_pass, "GATE FAILED -- method broken, do not interpret."
print()


# ======================================================================
# Partition D(2520): P = pure {2,3,5} (= D(360)),  Q = 7-carrying divisors
# ======================================================================
P = set(d for d in V if d % 7 != 0)     # divisors with NO factor of 7
Q = set(d for d in V if d % 7 == 0)     # divisors carrying a 7
assert P == set(divisors(360)), "P must equal D(360)"
assert len(Q) == 24
print(f"partition: |P (pure 2,3,5 = D(360))|={len(P)}, |Q (7-carrying)|={len(Q)}")
print()


# ======================================================================
# CLAIM 1 -- does every transport path 360-realm -> 7-realm pass through the
#            mod-9 gcd layer {1,3,9}?  Is {1,3,9} a vertex cut / bottleneck?
# ======================================================================
print("-" * 72)
print("CLAIM 1: is the mod-9 layer {1,3,9} a bottleneck (vertex cut) separating")
print("         the pure-{2,3,5} divisors from the 7-carrying divisors?")
print("-" * 72)

mod9 = {1, 3, 9}
assert mod9 == set(divisors(9))

# (a) crossing edges: edges of the prime-step graph with one endpoint in P and
#     one in Q. A 7 can only be introduced by multiplying by 7, so every
#     crossing edge is of the form d -- 7d with d in D(360).
crossing = [(a, b) for (a, b) in E
            if (a in P) != (b in P)]  # exactly one endpoint carries 7
crossing_norm = sorted((min(a, b), max(a, b)) for (a, b) in crossing)
# verify each crossing edge is d -- 7d
all_7mult = all((max(a, b) == 7 * min(a, b)) for (a, b) in crossing_norm)
# verify perfect matching: each P-endpoint distinct, each Q-endpoint distinct
p_ends = [min(a, b) for (a, b) in crossing_norm]
q_ends = [max(a, b) for (a, b) in crossing_norm]
is_matching = (len(set(p_ends)) == len(p_ends) == len(P)) and \
              (len(set(q_ends)) == len(q_ends) == len(Q))
print(f"  crossing (P<->Q) edges: {len(crossing_norm)}  "
      f"(all of form d--7d: {all_7mult}; perfect matching P<->Q: {is_matching})")
print(f"  crossing edges incident to mod-9 layer {{1,3,9}}: "
      f"{sorted(e for e in crossing_norm if (e[0] in mod9 or e[1] in mod9))}")

# (b) is {1,3,9} a vertex cut? remove it, ask: can any P node still reach any Q?
forb = mod9
# reachable set from each surviving P node
reaches_Q = False
witness = None
for s in sorted(P - forb):
    comp_s = connected_component(adjD, s, forbidden=forb)
    hitQ = comp_s & (Q - forb)
    if hitQ:
        reaches_Q = True
        witness = (s, sorted(hitQ)[0])
        break
print(f"  remove {{1,3,9}}: does a pure-{{2,3,5}} divisor still reach a "
      f"7-divisor? {reaches_Q}  (witness P->Q pair: {witness})")

# concrete transport path 360-realm -> 63-realm avoiding {1,3,9}:
# 4 -> 28 (x7) -> 14 (/2) -> 7 (/2).  4 in D(360), 7 in D(63).
demo = [4, 28, 14, 7]
edgeset = set((min(a, b), max(a, b)) for (a, b) in E)
demo_valid = all(x in V for x in demo) and \
    all((min(demo[i], demo[i+1]), max(demo[i], demo[i+1])) in edgeset
        for i in range(len(demo) - 1)) and not (set(demo) & mod9)
print(f"  explicit path 4->28->14->7 (D(360)->D(63)) valid & avoids mod-9: "
      f"{demo_valid}")

# (c) actual min EDGE cut P|Q via unit-capacity max-flow (rigor, not hand-wave)
INF = 10 ** 6
SRC, SINK = -1, -2
cap = {v: {} for v in V}
cap[SRC] = {}
cap[SINK] = {}
for (a, b) in E:
    cap[a][b] = cap[a].get(b, 0) + 1
    cap[b][a] = cap[b].get(a, 0) + 1
for p in P:
    cap[SRC][p] = INF
for q in Q:
    cap[q][SINK] = INF
mincut = max_flow(cap, SRC, SINK)
print(f"  min EDGE cut separating P from Q (unit-cap max-flow) = {mincut}")
print(f"  min VERTEX cut = |perfect matching| = {len(crossing_norm)} "
      f"(must delete one endpoint of each d--7d edge)")

# verdict
mod9_is_cut = not reaches_Q
claim1_pass = mod9_is_cut  # PASS only if mod-9 IS a genuine bottleneck
print(f"  --> mod-9 layer is a vertex cut? {mod9_is_cut}. "
      f"It covers {3}/{len(crossing_norm)} = "
      f"{3/len(crossing_norm):.3f} of the interface.")
verdict1 = "PASS" if claim1_pass else "FAIL"
print(f"VERDICT [claim 1]: {verdict1} -- the mod-9 'interface' claim is "
      f"{'a genuine bottleneck' if claim1_pass else 'FALSE'}: min cut={mincut} "
      f"(not 3); paths cross 7 at ANY d in D(360) (e.g. 2->14), bypassing "
      f"{{1,3,9}}. The shared interface is D(360) as a whole, not the mod-9 layer.")
print()


# ======================================================================
# CLAIM 2 -- is the 7-region (transport territory) more triad-OPEN than the
#            pure-{2,3,5} bulk?  Prediction: transport region more open.
# ======================================================================
print("-" * 72)
print("CLAIM 2: is the 7-carrying region more triad-OPEN than the pure bulk?")
print("-" * 72)

f_bulk, closed_bulk = f_triad(P)          # = D(360)
f_seven, closed_seven = f_triad(Q)        # = 7 * D(360)
# ground-truth cross-check: closed in D(360) == n | 60
gt_closed_360 = sorted(n for n in P if n in set(divisors(60)))
xcheck = (closed_bulk == gt_closed_360)
print(f"  f_triad(pure bulk D(360))  = {f_bulk:.4f}  "
      f"(closed = {len(closed_bulk)}/{len(P)}; == D(60)? {xcheck})")
print(f"  f_triad(7-region 7*D(360)) = {f_seven:.4f}  "
      f"(closed = {len(closed_seven)}/{len(Q)})")

# structural reason: n=7d in Q has {n,2n,3n} subset Q  <=>  {d,2d,3d} subset D(360)
iso_map_ok = all(
    ((7 * d in Q) and
     ((2 * (7 * d) in Q) == (2 * d in P)) and
     ((3 * (7 * d) in Q) == (3 * d in P)))
    for d in P
)
print(f"  7-region is a scaled replica of D(360) (n->7n bijection preserves "
      f"2n/3n membership): {iso_map_ok}")
more_open = f_seven < f_bulk - 1e-9
equal_open = abs(f_seven - f_bulk) < 1e-9
verdict2 = "FAIL" if equal_open else ("PASS" if more_open else "FAIL")
print(f"VERDICT [claim 2]: {verdict2} -- prediction was 'transport region MORE "
      f"triad-open'. Reality: f_seven={f_seven:.3f} vs f_bulk={f_bulk:.3f} -> "
      f"{'EXACTLY EQUAL' if equal_open else ('more open' if more_open else 'LESS open')}. "
      f"The 7-region is an isomorphic copy of the bulk, not a more-open layer.")
print()


# ======================================================================
# CLAIM 3 -- does adding a factor of 2 (63 -> 126 -> ... -> 2520's 7-region)
#            RESCUE triadic closure?
# ======================================================================
print("-" * 72)
print("CLAIM 3: does the factor of 2 rescue triadic closure of the carrier?")
print("-" * 72)

sets3 = {
    "D(63)=3^2*7":            divisors(63),
    "D(126)=2*3^2*7":         divisors(126),
    "D(252)=2^2*3^2*7":       divisors(252),
    "7-region in D(2520)":    sorted(Q),
}
prev = None
rows = []
for name, S in sets3.items():
    f, cl = f_triad(S)
    rows.append((name, len(S), f, cl))
    print(f"  {name:24s} |S|={len(S):2d}  f_triad={f:.4f}  closed={cl}")

f63 = rows[0][2]
f126 = rows[1][2]
f_region = rows[-1][2]
rescued = (f63 == 0.0) and (f126 > f63) and (f_region >= f126)
# but is it a DEEP rescue or a definitional one? a triad needs 2n present at all;
# an odd modulus can NEVER contain 2n -> f=0 is forced by the definition.
odd_forces_zero = (f63 == 0.0 and 63 % 2 == 1)
print(f"  monotone 0 -> {f126:.3f} -> {f_region:.3f} as factors of 2 accrue: "
      f"{f63 < f126 <= f_region}")
print(f"  NOTE: D(63) f=0 is FORCED by odd modulus (2n never divides an odd N), "
      f"a definitional floor, not a dynamical gap: {odd_forces_zero}")
verdict3 = "PARTIAL"
print(f"VERDICT [claim 3]: {verdict3} -- adding the factor of 2 does raise "
      f"f_triad (0 -> {f126:.3f} -> {f_region:.3f}), so the numbers PERMIT "
      f"'carrier binds only at the even junction'. But it does NOT independently "
      f"PREDICT it: a triad {{n,2n,3n}} definitionally requires a doubling, so any "
      f"odd-modulus realm is triad-open by tautology. 'Rescue' = restoring the 2n "
      f"the definition demands, not a physical binding mechanism.")
print()


# ======================================================================
# SUMMARY
# ======================================================================
print("=" * 72)
print("SUMMARY")
print("=" * 72)
print(f"  GATE                : PASS")
print(f"  Claim 1 (mod-9 cut) : {verdict1}  (min cut={mincut} vs |mod9|=3; "
      f"bypass 2->14 exists)")
print(f"  Claim 2 (region open): {verdict2}  (f_seven={f_seven:.3f} == "
      f"f_bulk={f_bulk:.3f}; scaled replica)")
print(f"  Claim 3 (2 rescues) : {verdict3}  (0 -> {f126:.3f} -> {f_region:.3f}; "
      f"but tautological)")
print("=" * 72)
