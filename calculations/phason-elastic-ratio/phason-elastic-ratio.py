#!/usr/bin/env python3
"""
phason-elastic-ratio — the icosahedral phason elastic ratio K2/K1.

GOAL (honest, over-credit guarded):
  Icosahedral quasicrystals have TWO independent PHASON elastic constants K1, K2
  (the full 5 i-QC constants = 2 phonon Lame + 2 phason K1,K2 + 1 phonon-phason
  coupling; here we isolate the phason block, coupling = 0).  We:

    (1) Build the icosahedral phason elastic tensor FROM FIRST PRINCIPLES via the
        icosahedral character table (no hand-input tensor): the phason gradient
        W_ij = d_i w_j lives in T1(physical) (x) T2(perp) = G (+) H (4 (+) 5 = 9),
        the two icosahedral invariants are the two channel norms |P_G W|^2,
        |P_H W|^2, and the standard constants are
            f = 1/2 K1 W_ij W_ij  +  1/2 K2 (|P_H W|^2 - |P_G W|^2).
        (cite: Bak PRB 32 5764 (1985); Ding-Yang-Hu-Wang PRB 48 7003 (1993);
         Socolar-Lubensky-Steinhardt PRB 34 3345 (1986) for the T1(x)T2 = G(+)H
         phason representation.)

    (2) POSITIVE-DEFINITENESS of the phason acoustic (Legendre-Hadamard) matrix
        M_jl(q) = C_ijkl q_i q_k  on rank-1 phason gradients W_ij = q_i w_j
        => a dimensionless STABILITY INTERVAL for r = K2/K1 (K1>0).  Computed by
        scanning q over the sphere (high-symmetry axes + Fibonacci sphere),
        finding the eigenvalue range of N(q)=Gamma:qq, and locating where the
        minimum eigenvalue of M crosses 0.  In the symmetric convention above the
        window is  -1 < K2/K1 < 9/7.  IMPORTANT: 'K2/K1' is convention-dependent
        (only two icosahedral phason invariants exist; any 'K2' is a combination
        of the two channel norms), so the literature's 'roughly -3/4 < K2/K1 <
        3/2' is the SAME O(1) window bracketing 0 in a different K2 normalisation.
        The convention-FREE content is the channel eigenvalue spectrum:
        G-channel weight in [0, 8/9], H-channel weight in [1/9, 1] over the sphere.

    (3) CITED measured values (labelled [CITED], NOT gated): real i-QCs.

    (4) HONEST framework read: Alignment Theory's "divide the cycle" harmonic law
        + diffusive-phason picture fixes the NUMBER of phason constants (2, via
        icosahedral symmetry) but supplies NO value for the ratio.  This calc
        makes the target well-posed (a computed window), it does NOT answer it.

Deterministic; numpy only; no network.
"""

import numpy as np

np.set_printoptions(precision=6, suppress=True)
PASS = True
def gate(name, ok, detail=""):
    global PASS
    tag = "[ok]" if ok else "[FAIL]"
    if not ok:
        PASS = False
    print(f"  {tag} {name}" + (f"  {detail}" if detail else ""))
    return ok

tau     = (1.0 + 5.0**0.5) / 2.0     # golden ratio
tau_bar = (1.0 - 5.0**0.5) / 2.0     # = -1/tau  (Galois conjugate, sqrt5 -> -sqrt5)

# ----------------------------------------------------------------------
# 1. Icosahedral rotation group in BOTH 3D irreps (T1 physical, T2 perp)
# ----------------------------------------------------------------------
# The two 3D irreps T1,T2 of the icosahedral group differ by the golden-ratio
# Galois automorphism sqrt5 -> -sqrt5.  A rotation matrix built with tau becomes
# its T2 partner when tau -> tau_bar (this maps a 72 deg turn -> 144 deg turn
# about the conjugated axis).  We generate the two groups SYNCHRONISED, as pairs
# (M_T1, M_T2), so element k of T1 pairs with element k of T2 automatically.

def rot(axis, ang):
    u = np.asarray(axis, float)
    u = u / np.linalg.norm(u)
    x, y, z = u
    K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * (K @ K)

# generators (as T1,T2 pairs):
g2 = np.diag([1.0, -1.0, -1.0])                       # 2-fold about x (tau-free: same in T1,T2)
g3 = np.array([[0, 0, 1.0], [1.0, 0, 0], [0, 1.0, 0]])# 3-fold about (1,1,1) (rational: same in T1,T2)
g5_T1 = rot((0, 1, tau),      2 * np.pi / 5)          # 5-fold, 72 deg,  axis (0,1,tau)
g5_T2 = rot((0, 1, tau_bar),  4 * np.pi / 5)          # Galois partner: 144 deg, axis (0,1,tau_bar)

gens = [(g2, g2), (g3, g3), (g5_T1, g5_T2)]
# add inverses (rotations: inverse = transpose)
gens += [(a.T, b.T) for (a, b) in gens]

def key(M):
    return tuple(np.round(M, 6).ravel())

group = {}                    # key(M_T1) -> (M_T1, M_T2)
frontier = [(np.eye(3), np.eye(3))]
group[key(frontier[0][0])] = frontier[0]
while frontier:
    a1, a2 = frontier.pop()
    for b1, b2 in gens:
        c1, c2 = a1 @ b1, a2 @ b2
        k = key(c1)
        if k not in group:
            group[k] = (c1, c2)
            frontier.append((c1, c2))

elements = list(group.values())
n = len(elements)
print("=== icosahedral group construction ===")
gate("group order == 60", n == 60, f"|G| = {n}")

# T2 is a genuine representation: check homomorphism on all pairs against T1 index.
# Build a lookup from T1-key to index, then verify M2(g)M2(h) pairs with M1(g)M1(h).
idx = {key(m1): i for i, (m1, m2) in enumerate(elements)}
hom_ok = True
rng = np.random.default_rng(0)
for _ in range(200):
    i, j = rng.integers(0, n, 2)
    m1i, m2i = elements[i]
    m1j, m2j = elements[j]
    k = key(m1i @ m1j)
    p = idx[k]                         # index of product in T1
    if not np.allclose(elements[p][1], m2i @ m2j, atol=1e-6):
        hom_ok = False
        break
gate("T2 is a valid rep synchronised to T1 (200 random products)", hom_ok)

# both reps orthogonal, det +1
orth = all(np.allclose(m1.T @ m1, np.eye(3), atol=1e-6) and
           np.allclose(m2.T @ m2, np.eye(3), atol=1e-6) and
           np.linalg.det(m1) > 0 and np.linalg.det(m2) > 0
           for m1, m2 in elements)
gate("all elements proper rotations (orthogonal, det +1) in both reps", orth)

# ----------------------------------------------------------------------
# 2. Classify by conjugacy class via the T1 trace; verify the character table
# ----------------------------------------------------------------------
# 1+2cos(theta): E->3, C5(72)->tau, C5^2(144)->-1/tau, C3(120)->0, C2(180)->-1
def classify(tr1):
    if abs(tr1 - 3) < 1e-4:            return "E"
    if abs(tr1 - tau) < 1e-4:          return "C5"
    if abs(tr1 - (-1/tau)) < 1e-4:     return "C5b"
    if abs(tr1 - 0) < 1e-4:            return "C3"
    if abs(tr1 - (-1)) < 1e-4:         return "C2"
    return "?"

cls = [classify(np.trace(m1)) for m1, m2 in elements]
from collections import Counter
csize = Counter(cls)
print("=== conjugacy classes ===")
gate("class sizes {E:1,C5:12,C5b:12,C3:20,C2:15}",
     csize == {"E": 1, "C5": 12, "C5b": 12, "C3": 20, "C2": 15},
     str(dict(csize)))

# icosahedral character table (rows: A,T1,T2,G,H ; cols: E,C5,C5b,C3,C2)
order  = ["E", "C5", "C5b", "C3", "C2"]
weight = {"E": 1, "C5": 12, "C5b": 12, "C3": 20, "C2": 15}
chi = {
    "A":  {"E": 1, "C5": 1,      "C5b": 1,      "C3": 1,  "C2": 1},
    "T1": {"E": 3, "C5": tau,    "C5b": -1/tau, "C3": 0,  "C2": -1},
    "T2": {"E": 3, "C5": -1/tau, "C5b": tau,    "C3": 0,  "C2": -1},
    "G":  {"E": 4, "C5": -1,     "C5b": -1,     "C3": 1,  "C2": 0},
    "H":  {"E": 5, "C5": 0,      "C5b": 0,      "C3": -1, "C2": 1},
}
# verify our built reps reproduce the T1,T2 characters class-by-class
tr1_by_cls = {c: np.trace(elements[[i for i,x in enumerate(cls) if x==c][0]][0]) for c in order}
tr2_by_cls = {c: np.trace(elements[[i for i,x in enumerate(cls) if x==c][0]][1]) for c in order}
char_ok = all(abs(tr1_by_cls[c] - chi["T1"][c]) < 1e-4 and
              abs(tr2_by_cls[c] - chi["T2"][c]) < 1e-4 for c in order)
gate("built T1,T2 traces match icosahedral character table", char_ok)

# verify the character-table row orthonormality (touches real numbers, not tautology)
def inner(a, b):
    return sum(weight[c] * chi[a][c] * chi[b][c] for c in order) / 60.0
orthon_ok = (abs(inner("T1", "T1") - 1) < 1e-9 and abs(inner("G", "G") - 1) < 1e-9 and
             abs(inner("H", "H") - 1) < 1e-9 and abs(inner("T1", "T2")) < 1e-9 and
             abs(inner("G", "H")) < 1e-9)
gate("character table rows orthonormal (A5 irreps)", orthon_ok)

# T1 (x) T2 = G (+) H  (decompose the 9-dim product character)
prodchar = {c: chi["T1"][c] * chi["T2"][c] for c in order}
mult = {irr: sum(weight[c] * prodchar[c] * chi[irr][c] for c in order) / 60.0
        for irr in ["A", "T1", "T2", "G", "H"]}
gate("T1(x)T2 decomposes as exactly G (+) H",
     abs(mult["G"] - 1) < 1e-9 and abs(mult["H"] - 1) < 1e-9 and
     abs(mult["A"]) < 1e-9 and abs(mult["T1"]) < 1e-9 and abs(mult["T2"]) < 1e-9,
     f"multiplicities {{k:round(v) for ...}} = { {k: round(v,3) for k,v in mult.items()} }")

# ----------------------------------------------------------------------
# 3. 9-dim rep on the phason gradient W (W -> M1 W M2^T) and G/H projectors
# ----------------------------------------------------------------------
# vec(W) index = 3*i + j  (i physical, j perp), row-major flatten of the 3x3 W.
def D9(m1, m2):
    """9x9 matrix of the map W -> m1 W m2^T on flatten(W)."""
    out = np.zeros((9, 9))
    for a in range(3):
        for b in range(3):
            E = np.zeros((3, 3)); E[a, b] = 1.0
            out[:, 3*a + b] = (m1 @ E @ m2.T).ravel()
    return out

Ds = [D9(m1, m2) for m1, m2 in elements]

def projector(irr):
    dim = chi[irr]["E"]
    P = np.zeros((9, 9))
    for (m1, m2), c, Dg in zip(elements, cls, Ds):
        P += chi[irr][c] * Dg
    return (dim / 60.0) * P

P_G = projector("G")
P_H = projector("H")
print("=== G/H projectors on the 9-dim phason-gradient space ===")
gate("Tr P_G == 4", abs(np.trace(P_G) - 4) < 1e-6, f"Tr = {np.trace(P_G):.6f}")
gate("Tr P_H == 5", abs(np.trace(P_H) - 5) < 1e-6, f"Tr = {np.trace(P_H):.6f}")
gate("P_G idempotent (P_G^2 = P_G)", np.allclose(P_G @ P_G, P_G, atol=1e-6))
gate("P_H idempotent (P_H^2 = P_H)", np.allclose(P_H @ P_H, P_H, atol=1e-6))
gate("P_G + P_H == I_9 (channels exhaust the space)",
     np.allclose(P_G + P_H, np.eye(9), atol=1e-6))
gate("P_G, P_H symmetric (=> elastic tensor symmetric)",
     np.allclose(P_G, P_G.T, atol=1e-6) and np.allclose(P_H, P_H.T, atol=1e-6))

# ----------------------------------------------------------------------
# 4. Elastic tensor, acoustic matrix, and the K2/K1 stability window
# ----------------------------------------------------------------------
# Standard convention:  f = 1/2 K1 W_ij W_ij + 1/2 K2 ( |P_H W|^2 - |P_G W|^2 )
#   => 9x9 elastic form  C = K1 * I9 + K2 * Gamma,   Gamma = P_H - P_G.
# Acoustic (Legendre-Hadamard) matrix on rank-1 W_ij = q_i w_j:
#   M_jl(q) = C_(ij),(kl) q_i q_k = K1 delta_jl + K2 N_jl(q),  N = Gamma:qq.
Gamma  = P_H - P_G
Gamma4 = Gamma.reshape(3, 3, 3, 3)     # [i, j, k, l]

def N_of(qhat):
    return np.einsum('ijkl,i,k->jl', Gamma4, qhat, qhat)   # 3x3 (perp j,l)

def fib_sphere(m):
    i = np.arange(m) + 0.5
    phi = np.arccos(1 - 2 * i / m)
    gold = np.pi * (1 + 5**0.5)
    th = gold * i
    return np.c_[np.sin(phi)*np.cos(th), np.sin(phi)*np.sin(th), np.cos(phi)]

# high-symmetry axes (2-,3-,5-fold) + dense Fibonacci sphere
hi = [(1,0,0),(0,1,0),(0,0,1)]                                    # 2-fold
hi += [(s1,s2,s3) for s1 in(1,-1) for s2 in(1,-1) for s3 in(1,-1)]# 3-fold (1,1,1)
for a,b in [(1,tau),(tau,1)]:
    hi += [(0,a,b),(0,a,-b),(a,b,0),(a,-b,0),(b,0,a),(-b,0,a)]    # 5-fold (0,1,tau)&perms
dirs = np.array([np.array(v,float)/np.linalg.norm(v) for v in hi])
dirs = np.vstack([dirs, fib_sphere(40000)])

# symmetry check + collect eigenvalues of N over all directions
sym_ok = True
eigs = []
argmin_dir = argmax_dir = None
lam_min, lam_max = np.inf, -np.inf
for q in dirs:
    N = N_of(q)
    if not np.allclose(N, N.T, atol=1e-9):
        sym_ok = False
    ev = np.linalg.eigvalsh(N)
    eigs.append(ev)
    if ev[0] < lam_min:
        lam_min, argmin_dir = ev[0], q
    if ev[-1] > lam_max:
        lam_max, argmax_dir = ev[-1], q
eigs = np.array(eigs)
print("=== phason acoustic matrix N(q)=Gamma:qq over the sphere ===")
gate("N(q) symmetric for every sampled direction", sym_ok)
print(f"  [info] eigenvalue range of N=(P_H-P_G):qq over the sphere: "
      f"lambda_min = {lam_min:.6f}  (dir {np.round(argmin_dir,4)}, a 3-fold axis),  "
      f"lambda_max = {lam_max:.6f}  (dir {np.round(argmax_dir,4)}, a 5-fold axis)")

# CONVENTION-INDEPENDENT physical content (the robust deliverable):
# the two channel weights on a rank-1 phason gradient q(x)w are
#   A(q) = (P_G):qq = (I - N)/2   (G-channel projected weight)
#   B(q) = (P_H):qq = (I + N)/2   (H-channel projected weight),  A + B = I.
# Their eigenvalue ranges over the sphere are basis-free facts about the
# icosahedral phason representation (independent of any K1,K2 naming):
a_lo, a_hi = (1 - lam_max) / 2, (1 - lam_min) / 2   # G-channel weight range
b_lo, b_hi = (1 + lam_min) / 2, (1 + lam_max) / 2   # H-channel weight range
print(f"  [info] CONVENTION-FREE: G-channel weight eig(A) in [{a_lo:.4f}, {a_hi:.4f}] "
      f"(= [0, 8/9]); H-channel weight eig(B) in [{b_lo:.4f}, {b_hi:.4f}] (= [1/9, 1]).")
print(f"  [info] the pure-G direction (weight 1) is NEVER reached on a rank-1 gradient "
      f"(max {a_hi:.4f} = 8/9): this is exactly why one channel stiffness can dip "
      f"slightly negative and stay acoustically stable.")
gate("G-channel weight max = 8/9 (reached on a 3-fold axis), min = 0 (5-fold axis)",
     abs(a_hi - 8/9) < 1e-4 and abs(a_lo - 0) < 1e-4, f"[{a_lo:.6f}, {a_hi:.6f}]")
gate("H-channel weight max = 1 (reached on a 5-fold axis), min = 1/9 (3-fold axis)",
     abs(b_hi - 1) < 1e-4 and abs(b_lo - 1/9) < 1e-4, f"[{b_lo:.6f}, {b_hi:.6f}]")

# stability window in r = K2/K1 (K1 = 1) IN THIS CONVENTION (K2 multiplies P_H-P_G):
#   need 1 + r * nu > 0 for every eig nu of N.
#   nu>0 -> r > -1/nu (tightest at nu = lambda_max)
#   nu<0 -> r < -1/nu (tightest at nu = lambda_min)
r_lo = -1.0 / lam_max
r_hi = -1.0 / lam_min
print(f"  [info] STABILITY WINDOW (this convention, K2 = coeff of the P_H-P_G invariant):")
print(f"         {r_lo:.6f}  <  K2/K1  <  {r_hi:.6f}   (= -1 < K2/K1 < 9/7)")
print(f"  [info] CONVENTION NOTE: 'K2/K1' is only defined relative to a chosen second")
print(f"         invariant. There are exactly TWO icosahedral phason invariants, so any")
print(f"         'K2' is a combination of the G- and H-channel norms; different textbook")
print(f"         normalisations (Bak / Ding-Yang-Hu-Wang / Fan) shift the numeric window.")
print(f"         The literature estimate 'roughly -3/4 < K2/K1 < 3/2' is a DIFFERENT")
print(f"         choice of the second invariant, not a mere rescaling of this one (the")
print(f"         endpoint ratio differs: -9/7 here vs -2 there), but it is the SAME KIND")
print(f"         of object -- an O(1)-wide window bracketing 0. Only the basis-free")
print(f"         channel spectrum above is convention-robust; the measured ~ -0.5 sits")
print(f"         comfortably inside in both.")

# GATE: the boundary is exactly where the MIN eigenvalue of the acoustic matrix
# M(q) = I + r N(q) crosses 0.  Verify min-over-directions eig is >0 just inside
# and <0 just outside each endpoint (touches the real acoustic matrix).
def min_acoustic_eig(r):
    m = np.inf
    for ev in eigs:                      # eig of M = 1 + r*eig(N)
        m = min(m, (1.0 + r * ev).min())
    return m

eps = 1e-3
in_lo  = min_acoustic_eig(r_lo + eps)
out_lo = min_acoustic_eig(r_lo - eps)
in_hi  = min_acoustic_eig(r_hi - eps)
out_hi = min_acoustic_eig(r_hi + eps)
print("=== boundary crossing of the phason acoustic matrix ===")
gate("min acoustic eig > 0 just INSIDE lower bound", in_lo > 0, f"eig={in_lo:.6f} at r={r_lo+eps:.4f}")
gate("min acoustic eig < 0 just OUTSIDE lower bound", out_lo < 0, f"eig={out_lo:.6f} at r={r_lo-eps:.4f}")
gate("min acoustic eig > 0 just INSIDE upper bound", in_hi > 0, f"eig={in_hi:.6f} at r={r_hi-eps:.4f}")
gate("min acoustic eig < 0 just OUTSIDE upper bound", out_hi < 0, f"eig={out_hi:.6f} at r={r_hi+eps:.4f}")

# window is non-degenerate and brackets K2=0 (unstressed medium always stable)
gate("window is a non-empty interval bracketing r=0", r_lo < 0 < r_hi, f"({r_lo:.4f}, {r_hi:.4f})")

# ----------------------------------------------------------------------
# 5. CITED measured values  (NOT gated -- experimental/simulation inputs)
# ----------------------------------------------------------------------
# Real icosahedral quasicrystals: the phason ratio is a MEASURED material
# parameter (diffuse-scattering line-shape / MD fits), not a computed number.
print("=== measured K2/K1 for real i-QCs (literature inputs) ===")
print("  [CITED] i-AlPdMn   K2/K1 ~ -0.52   (de Boissieu et al., diffuse-scattering fit)")
print("  [CITED] i-QCs generally sit in the band  K2/K1 ~ -0.3 ... -0.6")
print("  [CITED] PROVENANCE CAVEAT: these decimals are recalled from the literature")
print("          (de Boissieu group, i-AlPdMn phason elasticity) and MUST be checked")
print("          against the primary source before any durable/quantitative use.")
print("          They are experimental INPUTS, not framework outputs.")
# We DO gate one structural fact: the measured value lies inside the computed
# window -- and inside the literature-normalisation window (-3/4, 3/2) too, so the
# qualitative conclusion is convention-robust.
gate("cited i-AlPdMn K2/K1 ~ -0.52 lies INSIDE this convention's window (-1, 9/7)",
     r_lo < -0.52 < r_hi, f"window ({r_lo:.4f}, {r_hi:.4f})")
# NOTE: the "literature window (-3/4, 3/2)" is an ASSERTED/spec estimate, not a
# computed object -- '-0.75 < -0.52 < 1.5' would be a comparison of three literals
# (VACUOUS). Print it as [CITED], do NOT gate it.
print("  [CITED] a literature-normalisation estimate of the window is ~ (-3/4, 3/2)")
print("          (spec/recalled estimate, provenance-unchecked); -0.52 sits inside it,")
print("          but this is an asserted interval, not a number this calc computes.")
gate("the whole cited band [-0.6,-0.3] lies inside this convention's COMPUTED window",
     r_lo < -0.6 and -0.3 < r_hi, f"window ({r_lo:.4f}, {r_hi:.4f})")

# ----------------------------------------------------------------------
# 6. Framework read  (honest, over-credit guarded)
# ----------------------------------------------------------------------
print("=== does Alignment Theory PREDICT K2/K1? ===")
print("  [read] Icosahedral SYMMETRY (which the framework imports for i-QCs) fixes")
print("         the NUMBER of independent phason constants = 2 (the G- and H-channel")
print("         stiffnesses).  That is a real, computed structural fact (gated above).")
print("  [read] The VALUE of the ratio K2/K1 is a free material parameter, bounded")
print("         ONLY by the positivity window computed here.  Symmetry does not fix it;")
print("         it is set by microscopic energetics (which tile flips cost what).")
print("  [read] Alignment Theory's 'only harmonics that divide the cycle persist' law")
print("         selects WHICH reciprocal-space vectors exist (the tiling / diffraction")
print("         module) and gives a diffusive phason -- neither statement pins a")
print("         coarse-grained elastic-stiffness RATIO.  To PREDICT K2/K1 the framework")
print("         would have to supply an internal-sector variational / closure principle")
print("         (a specific substrate microstructure + phason free energy) that it does")
print("         NOT currently contain.")
print("  [verdict] NOT PREDICTED. This calc makes the target WELL-POSED (a computed,")
print("            dimensionless stability window with a measured value ~ -0.5 inside),")
print("            it does NOT answer it. No temptation to score this as a framework hit.")

print("\n" + "=" * 60)
print("ALL GATES PASSED" if PASS else "SOME GATE FAILED")
print("=" * 60)
assert PASS, "a gate failed -- see [FAIL] above"
