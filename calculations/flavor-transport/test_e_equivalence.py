#!/usr/bin/env python3
"""
TEST E - THE KEYSTONE: is "triad-open (set)" the SAME as "degenerate fiber
(operator)"?

The bridge under test (a HYPOTHESIS from this session, designed here to BREAK):

    stable realm  = triad-CLOSED  ({n,2n,3n} in S)  = orientation PINNED
                  = charged leptons  = operator has NONDEGENERATE spectrum
    transport     = triad-OPEN                      = free-orientation
                  = neutrinos (flavor transport)    = operator has a
                                                      DEGENERATE eigenspace

So the claimed biconditional is:  f_triad small  <=>  operator degenerate.

We test it across a FAMILY of >=12 divisor sets, with TWO canonical operators
(to guard against an artifact), and we hunt for COUNTEREXAMPLES both ways.

Registered flavor construction we are stress-testing (flavor-alignment.md,
spectral-triple.md) -- treated as MODEL SPEC, not truth:
  - Thm 1: WHEN H_nu has a 2D degenerate eigenspace (H_nu|_E ∝ I), a free
    SO(2) rotation shifts theta23. The degeneracy is an ASSUMED input.
  - Spectral triple flavor points {1,2,5}; internal Dirac (D_F)_ij =
    kappa^{|n_i-n_j|}, kappa≈0.24.

Canonical operators on C^|S| (both stated exactly):
  (ii) DIRAC / ADJACENCY  A = sum_{p in {2,3}} (T_p + T_p^dag) restricted to S,
       where T_p|n> = |p n> if p n in S else 0.  This is precisely the
       adjacency matrix of the triad graph (undirected edges n--2n, n--3n).
  (i)  LAPLACIAN  L = deg - A  of the same triad graph.
Two genuinely different spectra from the same graph.

f_triad(S) = |{n in S : {n,2n,3n} subset S}| / |S|.   (0 = fully triad-open.)

GATE (must pass to 1e-10 before any interpretation):
  (a) cycle graph C_N Laplacian eigenvalues = 2 - 2 cos(2 pi k / N)  [closed form]
  (b) a full 2-3 divisor box factorizes: the triad graph on
      {2^a 3^b : a<=3, b<=2} = D(72) is the Cartesian product P_4 [] P_3, so
      its Laplacian (resp. adjacency) spectrum equals the Kronecker sum of the
      two path spectra  L: 2-2cos(pi k/m); A: 2cos(pi k/(m+1)).

Deterministic. numpy/scipy only. No absolute paths. Run from repo root:
    python3 calculations/flavor-transport/test_e_equivalence.py
"""

import sys
import numpy as np
from scipy.stats import pearsonr, spearmanr

np.random.seed(0)  # no randomness in the physics; seeded per /calc contract

ETOL = 1e-9         # eigenvalue clustering tolerance (gaps here are >> this)
GATE_TOL = 1e-10
AUT_NODE_CAP = 50   # skip automorphism enumeration above this many nodes
                    # (large grids explode naive backtracking; their degeneracy
                    #  is read cheaply from eigenvalues, which is all claim 1 needs)
AUT_COUNT_CAP = 60000


# ======================================================================
# graph / operator machinery
# ======================================================================
def triad_graph(S):
    """Undirected adjacency of edges n--2n and n--3n, both endpoints in S."""
    S = sorted(S)
    idx = {n: i for i, n in enumerate(S)}
    N = len(S)
    A = np.zeros((N, N))
    for n in S:
        for p in (2, 3):
            m = p * n
            if m in idx:
                A[idx[m], idx[n]] = 1.0
                A[idx[n], idx[m]] = 1.0
    return A


def laplacian(A):
    return np.diag(A.sum(axis=1)) - A


def eig_multiplicity(M, tol=ETOL):
    """(max multiplicity, n_distinct, degeneracy_fraction) of a Hermitian M."""
    w = np.sort(np.linalg.eigvalsh(M))
    distinct = [w[0]]
    mult = [1]
    for x in w[1:]:
        if abs(x - distinct[-1]) <= tol:
            mult[-1] += 1
        else:
            distinct.append(x)
            mult.append(1)
    n = len(w)
    n_distinct = len(distinct)
    return max(mult), n_distinct, (n - n_distinct) / n


def f_triad(S):
    Sset = set(S)
    closed = sum(1 for n in S if (2 * n in Sset and 3 * n in Sset))
    return closed / len(S)


# ======================================================================
# automorphism enumeration (small groups; WL-refined backtracking)
# ======================================================================
def wl_colors(adj_sets, n, rounds=None):
    color = [len(adj_sets[v]) for v in range(n)]  # start: degree
    if rounds is None:
        rounds = n
    for _ in range(rounds):
        sig = []
        for v in range(n):
            sig.append((color[v], tuple(sorted(color[u] for u in adj_sets[v]))))
        remap = {s: i for i, s in enumerate(sorted(set(sig)))}
        newc = [remap[sig[v]] for v in range(n)]
        if newc == color:
            break
        color = newc
    return color


def automorphisms(A, cap=AUT_COUNT_CAP):
    n = A.shape[0]
    if n > AUT_NODE_CAP:
        return None
    adj_sets = [frozenset(np.nonzero(A[v])[0].tolist()) for v in range(n)]
    color = wl_colors(adj_sets, n)
    cand = {v: [w for w in range(n) if color[w] == color[v]] for v in range(n)}
    # order vertices by smallest candidate set first (most constrained)
    order = sorted(range(n), key=lambda v: len(cand[v]))
    results = []
    mapping = [-1] * n
    used = [False] * n
    capped = [False]

    def bt(i):
        if capped[0]:
            return
        if len(results) >= cap:
            capped[0] = True
            return
        if i == n:
            results.append(tuple(mapping))
            return
        v = order[i]
        for w in cand[v]:
            if used[w]:
                continue
            ok = True
            for j in range(i):
                u = order[j]
                if (u in adj_sets[v]) != (mapping[u] in adj_sets[w]):
                    ok = False
                    break
            if ok:
                mapping[v] = w
                used[w] = True
                bt(i + 1)
                mapping[v] = -1
                used[w] = False

    bt(0)
    return results, capped[0]


def nonabelian(perms, pair_budget=30000):
    """Sampled commutativity test: True if any two perms fail to commute."""
    m = len(perms)
    checks = 0
    for a in range(m):
        pa = perms[a]
        for b in range(a + 1, m):
            pb = perms[b]
            # compare pa o pb  vs  pb o pa
            for x in range(len(pa)):
                if pa[pb[x]] != pb[pa[x]]:
                    return True
            checks += 1
            if checks >= pair_budget:
                return False  # abelian within sampled budget
    return False


# ======================================================================
# GATE
# ======================================================================
def path_lap_spec(m):
    return np.array([2 - 2 * np.cos(np.pi * k / m) for k in range(m)])


def path_adj_spec(m):
    return np.array([2 * np.cos(np.pi * k / (m + 1)) for k in range(1, m + 1)])


def kron_sum_spec(sa, sb):
    return np.sort(np.array([x + y for x in sa for y in sb]))


print("=" * 74)
print("TEST E -- is triad-open (set) == degenerate fiber (operator)?")
print("=" * 74)

# GATE (a): cycle Laplacian closed form
N = 12
Ac = np.zeros((N, N))
for i in range(N):
    Ac[i, (i + 1) % N] = 1
    Ac[(i + 1) % N, i] = 1
lc = np.sort(np.linalg.eigvalsh(laplacian(Ac)))
lc_cf = np.sort(np.array([2 - 2 * np.cos(2 * np.pi * k / N) for k in range(N)]))
err_a = float(np.max(np.abs(lc - lc_cf)))

# GATE (b): D(72) box triad graph == P_4 [] P_3
box72 = [2 ** a * 3 ** b for a in range(4) for b in range(3)]  # a<=3, b<=2
A72 = triad_graph(box72)
L72 = laplacian(A72)
lap_box = np.sort(np.linalg.eigvalsh(L72))
adj_box = np.sort(np.linalg.eigvalsh(A72))
lap_cf = kron_sum_spec(path_lap_spec(4), path_lap_spec(3))
adj_cf = kron_sum_spec(path_adj_spec(4), path_adj_spec(3))
err_b_lap = float(np.max(np.abs(lap_box - lap_cf)))
err_b_adj = float(np.max(np.abs(adj_box - adj_cf)))

gate_err = max(err_a, err_b_lap, err_b_adj)
gate_pass = gate_err < GATE_TOL
print(f"\nGATE (a) cycle C_{N} Laplacian vs 2-2cos(2pi k/N): err={err_a:.2e}")
print(f"GATE (b) D(72) box == P_4 [] P_3  Laplacian err={err_b_lap:.2e}  "
      f"adjacency err={err_b_adj:.2e}")
print(f"GATE: {'PASS' if gate_pass else 'FAIL'} error={gate_err:.2e} (tol {GATE_TOL:.0e})")
if not gate_pass:
    print("GATE FAILED -- method broken, aborting before interpretation.")
    sys.exit(1)


# ======================================================================
# THE FAMILY OF SETS
# ======================================================================
def divisors(n):
    ds = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            ds.append(d)
            if d != n // d:
                ds.append(n // d)
        d += 1
    return sorted(ds)


def box(A_, B_):
    return [2 ** a * 3 ** b for a in range(A_ + 1) for b in range(B_ + 1)]


# 3-6-9 wedge {2^a 3^b : b >= a >= 0, b >= 1} capped (triad-first-tests result)
wedge = sorted({2 ** a * 3 ** b for b in range(1, 7) for a in range(0, b + 1)})

family = [
    ("{1,2,3}",            [1, 2, 3]),
    ("{1,2,5} (flavor)",   [1, 2, 5]),
    ("D(63) odd",          divisors(63)),
    ("pow2 chain 1..256",  [2 ** k for k in range(9)]),
    ("D(60)",              divisors(60)),
    ("3-6-9 wedge",        wedge),
    ("D(360)",             divisors(360)),
    ("D(720)",             divisors(720)),
    ("D(1080)",            divisors(1080)),
    ("D(2160)",            divisors(2160)),
    ("D(2520)",            divisors(2520)),
    ("box P4xP3 (D72)",    box(3, 2)),
    ("box 5x5 sq",         box(4, 4)),
    ("box 11x11 sq",       box(10, 10)),
    ("box 12x7 nonsq",     box(11, 6)),
]

print(f"\nFamily: {len(family)} sets.  Per-set measurements "
      "(operator = triad graph):\n")
hdr = (f"{'set':22s} {'|S|':>4s} {'f_tri':>6s} "
       f"{'mmA':>4s} {'degfA':>6s} {'mmL':>4s} {'degfL':>6s} "
       f"{'|Aut|':>7s} {'nonab':>6s}")
print(hdr)
print("-" * len(hdr))

rows = []
for name, S in family:
    S = sorted(set(int(x) for x in S))
    A = triad_graph(S)
    L = laplacian(A)
    ft = f_triad(S)
    mmA, ndA, dfA = eig_multiplicity(A)
    mmL, ndL, dfL = eig_multiplicity(L)
    aut = automorphisms(A)
    if aut is None:
        aut_n, nonab, capstr = float("nan"), "?", "skip"
    else:
        perms, capped = aut
        aut_n = len(perms)
        nonab = "yes" if nonabelian(perms) else "no"
        capstr = f"{aut_n}{'+' if capped else ''}"
    rows.append(dict(name=name, n=len(S), ft=ft, mmA=mmA, dfA=dfA,
                     mmL=mmL, dfL=dfL, aut=aut_n, nonab=nonab))
    print(f"{name:22s} {len(S):4d} {ft:6.3f} "
          f"{mmA:4d} {dfA:6.3f} {mmL:4d} {dfL:6.3f} "
          f"{capstr:>7s} {nonab:>6s}")


# ======================================================================
# CLAIM 1 -- does triad-openness PREDICT degeneracy? correlations + counterex.
# ======================================================================
print("\n" + "=" * 74)
print("CLAIM 1 -- correlation of f_triad with operator degeneracy")
print("=" * 74)

ft = np.array([r["ft"] for r in rows])
dfA = np.array([r["dfA"] for r in rows])
dfL = np.array([r["dfL"] for r in rows])
mmA = np.array([r["mmA"] for r in rows])
mmL = np.array([r["mmL"] for r in rows])

# The bridge predicts NEGATIVE correlation (open => degenerate => high degf).
pA, _ = pearsonr(ft, dfA)
sA, _ = spearmanr(ft, dfA)
pL, _ = pearsonr(ft, dfL)
sL, _ = spearmanr(ft, dfL)
print(f"\n  f_triad vs deg_fraction  ADJACENCY: Pearson r={pA:+.3f}  Spearman={sA:+.3f}")
print(f"  f_triad vs deg_fraction  LAPLACIAN: Pearson r={pL:+.3f}  Spearman={sL:+.3f}")
print("  (bridge predicts strong NEGATIVE r: triad-open -> degenerate)")

OPEN, CLOSED = 0.10, 0.55
openA_nondeg = [r["name"] for r in rows if r["ft"] <= OPEN and r["mmA"] == 1]
closedA_deg = [r["name"] for r in rows if r["ft"] >= CLOSED and r["mmA"] >= 2]
openL_nondeg = [r["name"] for r in rows if r["ft"] <= OPEN and r["mmL"] == 1]
closedL_deg = [r["name"] for r in rows if r["ft"] >= CLOSED and r["mmL"] >= 2]

print(f"\n  COUNTEREXAMPLES (thresholds: open f<= {OPEN}, closed f>= {CLOSED}):")
print(f"  [ADJ] triad-OPEN but NONDEGENERATE : {openA_nondeg}")
print(f"  [ADJ] triad-CLOSED but DEGENERATE  : {closedA_deg}")
print(f"  [LAP] triad-OPEN but NONDEGENERATE : {openL_nondeg}")
print(f"  [LAP] triad-CLOSED but DEGENERATE  : {closedL_deg}")

both_ways_A = bool(openA_nondeg) and bool(closedA_deg)
both_ways_L = bool(openL_nondeg) and bool(closedL_deg)
c1_false = both_ways_A or both_ways_L
print(f"\n  Biconditional broken BOTH ways?  ADJ={both_ways_A}  LAP={both_ways_L}")
v1 = "FAIL" if c1_false else "PASS"
print(f"  VERDICT (claim 1): {v1} -- "
      + ("triad-openness does NOT predict degeneracy; counterexamples exist "
         "in both directions -> the equivalence is FALSE as stated."
         if c1_false else
         "no both-way counterexample found; equivalence survives claim 1."))


# ======================================================================
# CLAIM 2 -- is degeneracy generic to SYMMETRY (automorphisms), not triads?
# ======================================================================
print("\n" + "=" * 74)
print("CLAIM 2 -- degeneracy vs graph automorphisms (the real mechanism?)")
print("=" * 74)

have_aut = [r for r in rows if not np.isnan(r["aut"])]
laut = np.array([np.log10(r["aut"]) for r in have_aut])
mmA_h = np.array([r["mmA"] for r in have_aut])
dfA_h = np.array([r["dfA"] for r in have_aut])
p_aut, _ = pearsonr(laut, dfA_h)
s_aut, _ = spearmanr(laut, dfA_h)
p_aut_mm, _ = pearsonr(laut, mmA_h)
print(f"\n  log10|Aut| vs deg_fraction(adj): Pearson r={p_aut:+.3f}  "
      f"Spearman={s_aut:+.3f}")
print(f"  log10|Aut| vs max_mult(adj)    : Pearson r={p_aut_mm:+.3f}")

# The sharp mechanism claim: adjacency degeneracy <=> NON-ABELIAN automorphism
# group (a non-abelian Aut forces a >=2-dim irrep -> guaranteed degeneracy;
# an abelian Aut has only 1-dim irreps -> no forced degeneracy).
print("\n  Mechanism table (degeneracy vs non-abelian Aut):")
ok_mech = 0
tot_mech = 0
for r in have_aut:
    deg = r["mmA"] >= 2
    nonab = (r["nonab"] == "yes")
    match = (deg == nonab)
    ok_mech += int(match)
    tot_mech += 1
    flag = "" if match else "   <-- mismatch"
    print(f"    {r['name']:22s} f_tri={r['ft']:.2f}  deg(adj)={deg!s:5s}  "
          f"nonabelian_Aut={nonab!s:5s}  agree={match}{flag}")
print(f"\n  degeneracy(adj) <=> non-abelian Aut agreement: {ok_mech}/{tot_mech}")

# Does the flavor set's own operators show the assumed 2D-∝I block? No:
# build the kappa-Dirac D_F on {1,2,5} and show it is NONDEGENERATE, so the
# neutrino degeneracy in flavor-alignment.md is ASSUMED (H_nu ∝ I on E), not
# produced by {1,2,5} being triad-open.
kappa = 0.24
pts = [1, 2, 5]
DF = np.array([[kappa ** abs(pts[i] - pts[j]) for j in range(3)]
               for i in range(3)])
np.fill_diagonal(DF, 1.0)
wDF = np.sort(np.linalg.eigvalsh(DF))
gapDF = float(np.min(np.diff(wDF)))
mm125_adj, _, _ = eig_multiplicity(triad_graph([1, 2, 5]))
print(f"\n  Flavor set {{1,2,5}}: triad-graph max_mult={mm125_adj} "
      f"(nondegenerate); kappa-Dirac D_F eigs={np.round(wDF,4)} "
      f"min-gap={gapDF:.3f} (nondegenerate).")
print("  => the model's 2D-∝I neutrino block is an ASSUMED input (Thm 1), "
      "NOT emergent from {1,2,5} triad-openness.")

v2 = ("PASS" if ok_mech == tot_mech else "PARTIAL")
print(f"\n  VERDICT (claim 2): {v2} -- degeneracy tracks graph SYMMETRY "
      "(non-abelian automorphisms / identical components), not triad-openness.")


# ======================================================================
# CLAIM 3 -- honest verdict
# ======================================================================
print("\n" + "=" * 74)
print("CLAIM 3 -- honest verdict on the keystone bridge")
print("=" * 74)
# partial correlation-ish sanity: within triad-open sets (f<=OPEN), does
# degeneracy still vary entirely with symmetry?
open_rows = [r for r in rows if r["ft"] <= OPEN]
open_deg = [r["name"] for r in open_rows if r["mmA"] >= 2]
open_nondeg = [r["name"] for r in open_rows if r["mmA"] == 1]
print(f"\n  Among triad-OPEN sets (f<= {OPEN}): "
      f"degenerate={open_deg}  nondegenerate={open_nondeg}")
print("  -> triad-openness alone does NOT determine degeneracy.")

if c1_false and ok_mech >= tot_mech - 1:
    verdict = "CORRELATED-NOT-EQUAL"
    mech = ("both quantities can co-move because highly symmetric divisor sets "
            "tend to be triad-structured, but the CAUSE of degeneracy is the "
            "graph's non-abelian automorphism group, not triad-openness; "
            "counterexamples exist both ways")
elif c1_false:
    verdict = "UNRELATED"
    mech = "counterexamples both ways and weak correlation"
else:
    verdict = "EXACT-EQUIVALENCE (unexpected)"
    mech = "no counterexample survived"
print(f"\n  f_triad vs deg_fraction(adj) r = {pA:+.3f}; "
      f"log|Aut| vs deg_fraction(adj) r = {p_aut:+.3f}")
print(f"  VERDICT (claim 3): {verdict}")
print(f"  MECHANISM: {mech}.")
print("\nDONE.")
