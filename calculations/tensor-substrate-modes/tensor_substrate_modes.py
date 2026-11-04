"""tensor-substrate-modes: route A3 (files/R1-derivation.md section 8), gates V0, G3, G4.

Can a substrate whose local order is a symmetric rank-2 tensor carry exactly two
helicity-+-2 modes at c?  Plane waves, d/dx -> i k, k along z (isotropy), the kinetic
metric is the Frobenius product A.B = A_ij B_ij.  Mode counts use the theorem: for
P(d/dt) x = 0 with det P(w) != 0 identically, the solution space has dimension
deg_w det P, so modes = deg/2.

Run from this folder:  python3.11 tensor_substrate_modes.py
"""
import itertools

import numpy as np
import sympy as sp

rng = np.random.default_rng(20261027)
w, k = sp.symbols("omega k", positive=True)
results = []


def gate(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))


# ---------------------------------------------------------------- bases
def E(i, j):
    m = sp.zeros(3, 3)
    m[i, j] = 1
    return m


s2, s6 = sp.sqrt(2), sp.sqrt(6)
# full symmetric, orthonormal under A.B (6): xx, yy, zz, xy, xz, yz
SYM = [E(0, 0), E(1, 1), E(2, 2),
       (E(0, 1) + E(1, 0)) / s2, (E(0, 2) + E(2, 0)) / s2, (E(1, 2) + E(2, 1)) / s2]
SYM_NAMES = ["xx", "yy", "zz", "xy", "xz", "yz"]
# traceless symmetric, orthonormal (5): plus, breathing-longitudinal, xy, xz, yz
TL = [(E(0, 0) - E(1, 1)) / s2, (E(0, 0) + E(1, 1) - 2 * E(2, 2)) / s6,
      (E(0, 1) + E(1, 0)) / s2, (E(0, 2) + E(2, 0)) / s2, (E(1, 2) + E(2, 1)) / s2]
TL_NAMES = ["plus", "l0", "cross", "xz", "yz"]

Lgen = [sp.Matrix([[0, 0, 0], [0, 0, -1], [0, 1, 0]]),
        sp.Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]),
        sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])]


def dot(A, B):
    return sum(A[i, j] * B[i, j] for i in range(3) for j in range(3))


def rep(basis, L):
    """Matrix of the rotation generator A -> L A - A L in an orthonormal tensor basis."""
    n = len(basis)
    return sp.Matrix(n, n, lambda a, b: dot(basis[a], L * basis[b] - basis[b] * L))


def tensor(basis, c):
    return sum((ci * B for ci, B in zip(c, basis)), sp.zeros(3, 3))


def half_hessian(expr, c):
    return sp.Matrix(len(c), len(c), lambda a, b: sp.diff(expr, c[a], c[b]) / 2)


def helicity_sq(M, Jz):
    """For each distinct eigenvalue of M (which commutes with Jz): eigenvalue, multiplicity, h^2 set."""
    H2 = -(Jz * Jz)
    out = []
    for val, mult, vecs in M.eigenvects():
        V = sp.Matrix.hstack(*vecs)
        proj = sp.simplify((V.T * V).inv() * V.T * H2 * V)
        out.append((sp.factor(val), mult, sorted(set(sp.nsimplify(e) for e in proj.eigenvals()))))
    return out


kvec = sp.Matrix([0, 0, k])
Jz_tl, Jz_sym = rep(TL, Lgen[2]), rep(SYM, Lgen[2])

# ================================================================ V0
print("== V0: validation ==")
L1, L2, a, I = sp.symbols("L1 L2 a I", real=True)
u = sp.symbols("u0:3")
U = sp.Matrix(u)
Vu = L1 * k**2 * (U.T * U)[0] + L2 * (kvec.T * U)[0] ** 2
Mu = half_hessian(Vu, u)
Jz_vec = Lgen[2]
hv = helicity_sq(Mu, Jz_vec)
for row in hv:
    print("   vector:", row)
ok = {(sp.factor(L1 * k**2), 2, (1,)), (sp.factor((L1 + L2) * k**2), 1, (0,))} == \
     {(r[0], r[1], tuple(r[2])) for r in hv}
gate("V0a isotropic vector: L1 k^2 (x2, |h|=1), (L1+L2) k^2 (x1, h=0)  [LL s22: L1=mu, L2=lam+mu]", ok)


def commutant_dim(basis):
    Js = [np.array(rep(basis, L), dtype=float) for L in Lgen]
    n = len(basis)
    rows = []
    for J in Js:  # vec(J X - X J) = (I (x) J - J^T (x) I) vec X
        rows.append(np.kron(np.eye(n), J) - np.kron(J.T, np.eye(n)))
    sv = np.linalg.svd(np.vstack(rows), compute_uv=False)
    return int(np.sum(sv < 1e-10)), sv


d5, _ = commutant_dim(TL)
d6, _ = commutant_dim(SYM)
gate("V0b Schur: commutant dim on traceless symmetric (l=2) = 1", d5 == 1, f"got {d5}")
gate("V0b Schur: commutant dim on symmetric (l=0+2) = 2", d6 == 2, f"got {d6}")

eta = sp.diag(-1, 1, 1, 1)
p_lo = sp.Matrix([-w, 0, 0, k])  # p_mu (lower), d_t -> -i w; overall i's drop from quadratic forms


def deg_and_roots(Mred):
    det = sp.factor(sp.simplify(Mred.det()))
    poly = sp.Poly(sp.expand(det), w)
    W2 = sp.symbols("W2")
    roots = sp.roots(sp.Poly(sp.expand(det).subs(w, sp.sqrt(W2)), W2)) if poly.degree() % 2 == 0 else {}
    return det, poly.degree(), roots


# V0c Maxwell
Av = sp.symbols("A0:4")
A_lo = sp.Matrix(Av)
F = p_lo * A_lo.T - A_lo * p_lo.T
F_up = eta * F * eta
LM = -sp.Rational(1, 4) * sum(F[m, n] * F_up[m, n] for m in range(4) for n in range(4))
MM = half_hessian(LM, Av)
gauge_res = sp.simplify(MM * p_lo)
orbit_rank = sp.Matrix(p_lo).rank()
det, deg, roots = deg_and_roots(MM.extract([0, 1, 2], [0, 1, 2]))  # gauge A_z = 0
print("   Maxwell reduced det =", det, " roots w^2:", roots)
gate("V0c Maxwell: symbol annihilates gauge p_mu; orbit rank 1; deg det = 4 (2 modes); w^2 = k^2",
     gauge_res == sp.zeros(4, 1) and orbit_rank == 1 and deg == 4 and set(roots) == {k**2})

# V0d linearized GR (massless Fierz-Pauli)
idx = [(m, n) for m in range(4) for n in range(m, 4)]
hs = sp.symbols("h0:10")
H = sp.zeros(4, 4)
for s, (m, n) in zip(hs, idx):
    H[m, n] = H[n, m] = s
Hup = eta * H * eta
p_up = eta * p_lo
trh = sum(eta[m, m] * H[m, m] for m in range(4))
p2 = (p_lo.T * p_up)[0]
divh = H * p_up            # p^mu h_mu lambda  (lower lambda)
divh_up = eta * divh
LFP = (-sp.Rational(1, 2) * p2 * sum(H[m, n] * Hup[m, n] for m in range(4) for n in range(4))
       + (divh.T * divh_up)[0]
       - (p_up.T * divh)[0] * trh
       + sp.Rational(1, 2) * p2 * trh**2)
MF = half_hessian(LFP, hs)
gres = []
for b in range(4):
    xi = sp.zeros(4, 1)
    xi[b] = 1
    G = p_lo * xi.T + xi * p_lo.T
    gvec = sp.Matrix([G[m, n] for (m, n) in idx])
    gres.append(sp.simplify(MF * gvec) == sp.zeros(10, 1))
gauge_cols = []
for b in range(4):
    xi = sp.zeros(4, 1)
    xi[b] = 1
    G = p_lo * xi.T + xi * p_lo.T
    gauge_cols.append([G[m, n] for (m, n) in idx])
grank = sp.Matrix(gauge_cols).rank()
drop = [idx.index(t) for t in [(0, 3), (1, 3), (2, 3), (3, 3)]]  # k_i h_0i = 0, k_j h_ij = 0 at k || z
keep = [i for i in range(10) if i not in drop]
det, deg, roots = deg_and_roots(MF.extract(keep, keep))
print("   Fierz-Pauli reduced det =", det, " roots w^2:", roots)
gate("V0d linearized GR: 4 gauge directions annihilated, orbit rank 4; deg det = 4 (2 modes); w^2 = k^2",
     all(gres) and grank == 4 and deg == 4 and set(roots) == {k**2})

# ================================================================ G3
print("\n== G3: Schur obstruction for a local isotropic Q-tensor theory ==")
c5 = sp.symbols("q0:5")
Q = tensor(TL, c5)
kQ = Q * kvec
V3 = L1 * k**2 * dot(Q, Q) + L2 * (kQ.T * kQ)[0] + a * dot(Q, Q)
M3 = half_hessian(V3, c5)
ldg3 = sum(kvec[kk] * kvec[j] * Q[i, j] * Q[i, kk] for i in range(3) for j in range(3) for kk in range(3))
gate("G3a third Landau-de Gennes term d_kQ_ij d_jQ_ik has the L2 Fourier symbol",
     sp.simplify(ldg3 - (kQ.T * kQ)[0]) == 0)
h3 = helicity_sq(M3, Jz_tl)
for row in h3:
    print("   I w^2 =", row[0], " mult", row[1], " h^2", row[2])
want = {(sp.factor(L1 * k**2 + a), 2, (4,)),
        (sp.factor((L1 + L2 / 2) * k**2 + a), 2, (1,)),
        (sp.factor((L1 + 2 * L2 / 3) * k**2 + a), 1, (0,))}
gate("G3a branches: L1k^2+a (x2,|h|=2), (L1+L2/2)k^2+a (x2,|h|=1), (L1+2L2/3)k^2+a (x1,h=0)",
     want == {(r[0], r[1], tuple(r[2])) for r in h3})
gate("G3a k=0: all five eigenvalues = a", set(M3.subs(k, 0).eigenvals()) == {a})

# most general isotropic quadratic form through k^4
m1, m2, m3 = sp.symbols("M1 M2 M3", real=True)
kQk = (kvec.T * Q * kvec)[0]
V3g = V3 + m1 * k**4 * dot(Q, Q) + m2 * k**2 * (kQ.T * kQ)[0] + m3 * kQk**2
M3g = half_hessian(V3g, c5)
h3g = helicity_sq(M3g, Jz_tl)
fh = {tuple(r[2]): sp.expand(r[0]) for r in h3g}
for hh, f in fh.items():
    print("   k^4 theory, h^2 =", hh, ":", f)
gaps = {hh: f.subs(k, 0) for hh, f in fh.items()}
gate("G3b with general k^4 terms every helicity branch has gap a at k=0", set(gaps.values()) == {a},
     f"gaps {gaps}")
fns = {hh: sp.lambdify((k, a, L1, L2, m1, m2, m3), f) for hh, f in fh.items()}
kg = np.linspace(0.0, 3.0, 301)
n_stable = n_bad = 0
max_other_gap_when_h2_gapless = 0.0
for _ in range(20000):
    par = rng.normal(size=6)
    par[0] = abs(par[0]) * rng.choice([0.0, 1.0])  # a: half the samples sit at a = 0 exactly
    vals = {hh: np.array([f(x, *par) for x in kg]) for hh, f in fns.items()}
    if min(v.min() for v in vals.values()) < -1e-12:
        continue
    n_stable += 1
    g2 = vals[(4,)][0]
    others = max(vals[(1,)][0], vals[(0,)][0])
    if abs(g2) < 1e-12:
        max_other_gap_when_h2_gapless = max(max_other_gap_when_h2_gapless, others)
        if others > 1e-12:
            n_bad += 1
print(f"   scan: 20000 draws, {n_stable} stable on k in [0,3]; "
      f"max h0/h1 gap when h2 gapless = {max_other_gap_when_h2_gapless}")
gate("G3b no stable point with h=+-2 gapless and h=0 or +-1 gapped", n_bad == 0 and n_stable > 0,
     f"violations {n_bad}")
c0sq = sp.simplify(((L1 + 2 * L2 / 3) / I).subs(L2, -2 * L1))
c1sq = sp.simplify(((L1 + L2 / 2) / I).subs(L2, -sp.Rational(3, 2) * L1))
print(f"   L2=-2L1: c0^2 = {c0sq};  L2=-3L1/2: c1^2 = {c1sq}")
gate("G3b Step 24: L2=-2L1 -> c0^2=-L1/(3I); L2=-3L1/2 -> c1^2=L1/(4I)",
     sp.simplify(c0sq + L1 / (3 * I)) == 0 and sp.simplify(c1sq - L1 / (4 * I)) == 0)

bb = sp.symbols("b", real=True)
c6 = sp.symbols("g0:6")
Hh = tensor(SYM, c6)
kH = Hh * kvec
V3c = L1 * k**2 * dot(Hh, Hh) + L2 * (kH.T * kH)[0] + a * dot(Hh, Hh) + bb * Hh.trace() ** 2
M3c = half_hessian(V3c, c6)
ev0 = M3c.subs(k, 0).eigenvals()
print("   6-component h, k=0 eigenvalues:", ev0)
gate("G3c trace mass: k=0 eigenvalues a (x5) and a+3b (x1) - only the trace gaps",
     ev0 == {a: 5, a + 3 * bb: 1})
h3c = helicity_sq(M3c, Jz_sym)
for row in h3c:
    print("   6-comp branch:", row)

# ================================================================ G4
print("\n== G4: gauge variants ==")
eps = sp.LeviCivita


def curlcurl(A):
    """O(A)_ij = eps_iab eps_jcd k_a k_c A_bd (symbol of the linearized 3D Einstein / Kroner operator up to sign)."""
    return sp.Matrix(3, 3, lambda i, j: sum(eps(i, a_, b_) * eps(j, c_, d_) * kvec[a_] * kvec[c_] * A[b_, d_]
                                            for a_, b_, c_, d_ in itertools.product(range(3), repeat=4)))


def op_matrix(basis, f):
    return sp.Matrix(len(basis), len(basis), lambda r, s: dot(basis[r], f(basis[s])))


def gauge_matrix(basis, traceless):
    cols = []
    for b in range(3):
        xi = sp.zeros(3, 1)
        xi[b] = 1
        G = kvec * xi.T + xi * kvec.T
        if traceless:
            G = G - sp.Rational(2, 3) * sp.eye(3) * (kvec.T * xi)[0]
        cols.append([dot(B, G) for B in basis])
    return sp.Matrix(cols).T  # n x 3


def count_modes(W, G, drop, extra_rows=None):
    """Lagrangian 1/2|w A + G N|^2 - 1/2 A.W.A (+ lambda r.A); gauge-fix by dropping A-components."""
    n = W.shape[0]
    top = sp.Matrix.hstack(w**2 * sp.eye(n) - W, w * G)
    bot = sp.Matrix.hstack(w * G.T, G.T * G)
    Lam = sp.Matrix.vstack(top, bot)
    if extra_rows is not None:
        r = extra_rows
        col = sp.Matrix.vstack(r, sp.zeros(3, 1))
        Lam = sp.Matrix.vstack(sp.Matrix.hstack(Lam, col), sp.Matrix.hstack(col.T, sp.zeros(1, 1)))
    keep = [i for i in range(Lam.shape[0]) if i not in drop]
    fixing_complete = G.extract(drop, list(range(3))).rank() == 3
    return deg_and_roots(Lam.extract(keep, keep)) + (fixing_complete,)


# G4a full symmetric, spatial gauge
G6 = gauge_matrix(SYM, traceless=False)
O6 = op_matrix(SYM, curlcurl)
gate("G4a gauge orbit rank 3 at k != 0", G6.rank() == 3)
gate("G4a curl-curl annihilates the gauge orbit", sp.simplify(O6 * G6) == sp.zeros(6, 3))
# numeric check of orbit rank and invariance at random k directions
LC = np.zeros((3, 3, 3))
for i_, j_, l_ in itertools.permutations(range(3)):
    LC[i_, j_, l_] = float(eps(i_, j_, l_))
ok = True
for _ in range(5):
    kr = rng.normal(size=3)
    Gn = []
    for b in range(3):
        xi = np.zeros(3)
        xi[b] = 1
        Gm = np.outer(kr, xi) + np.outer(xi, kr)
        Gn.append(Gm)
    On = lambda A: np.einsum("iab,jcd,a,c,bd->ij", LC, LC, kr, kr, A)  # noqa: E731
    ok &= np.linalg.matrix_rank(np.array([g.ravel() for g in Gn])) == 3
    ok &= max(np.abs(On(g)).max() for g in Gn) < 1e-12
gate("G4a orbit rank 3 and invariance hold at 5 random k directions (numeric)", ok)
eTT_plus = (E(0, 0) - E(1, 1)) / s2
eTT_cross = (E(0, 1) + E(1, 0)) / s2
eP = (E(0, 0) + E(1, 1)) / s2
oTT = sp.simplify(dot(eTT_plus, curlcurl(eTT_plus)))
oTTx = sp.simplify(dot(eTT_cross, curlcurl(eTT_cross)))
oP = sp.simplify(dot(eP, curlcurl(eP)))
print(f"   curl-curl on unit TT plus: {oTT}, cross: {oTTx}, transverse trace: {oP}")
sigma = -1 if oTT.subs(k, 1) < 0 else 1  # sign fixed so the TT pair has positive potential energy
W6 = sigma * O6
drop6 = [SYM_NAMES.index(n) for n in ("xz", "yz", "zz")]
det, deg, roots, complete = count_modes(W6, G6, drop6)
print(f"   potential = {sigma:+d} x 1/2 A.curlcurl.A ; reduced det = {det} ; roots w^2: {roots}")
gate("G4a gauge fixing k_j A_ij = 0 is complete", complete)
gate("G4a spatial gauge only: deg det = 6 (3 modes)", deg == 6, f"deg {deg}")
gate("G4a TT pair at w^2 = k^2 (w = ck)", k**2 in roots and roots[k**2] == 2, f"roots {roots}")
scal = [r for r in roots if r != k**2]
print(f"   G4a scalar (transverse trace) w^2 = {scal}  (theorist: unstated; calculator hand check: -k^2)")
results.append(("G4a scalar root recorded (exploratory, no theorist prediction)", True))
r3 = sp.Matrix([dot(B, kvec * kvec.T - k**2 * sp.eye(3)) for B in SYM])
gate("G4a R3 = k_ik_jA_ij - k^2 A_kk is spatially gauge invariant", sp.simplify(r3.T * G6) == sp.zeros(1, 3))
det, deg, roots, complete = count_modes(W6, G6, drop6, extra_rows=r3)
print(f"   with R3 multiplier: reduced det = {det} ; roots w^2: {roots}")
gate("G4a + R3 constraint: deg det = 4 (2 modes), w^2 = k^2", deg == 4 and set(roots) == {k**2},
     f"deg {deg}")

# G4b traceless, trace-projected gauge
G5 = gauge_matrix(TL, traceless=True)
gate("G4b traceless gauge orbit rank 3", G5.rank() == 3)
cq = sp.symbols("x0:5")
Qb = tensor(TL, cq)
kQb = Qb * kvec
structs = {
    0: [dot(Qb, Qb)],
    2: [k**2 * dot(Qb, Qb), (kQb.T * kQb)[0]],
    4: [k**4 * dot(Qb, Qb), k**2 * (kQb.T * kQb)[0], ((kvec.T * Qb * kvec)[0]) ** 2],
}
Ptl = lambda A: A - sp.eye(3) * A.trace() / 3  # noqa: E731
O5 = op_matrix(TL, lambda A: Ptl(curlcurl(A)))
gate("G4b curl-curl (traceless-projected) is NOT invariant under the traceless gauge",
     sp.simplify(O5 * G5) != sp.zeros(5, 3), f"|O5 G5| entries {sp.simplify(O5 * G5).applyfunc(sp.factor).tolist()}")
invariants = {}
for order, sl in structs.items():
    cs = sp.symbols(f"c{order}_0:{len(sl)}")
    Mo = half_hessian(sum(ci * si for ci, si in zip(cs, sl)), cq)
    eqs = [e for e in (Mo * G5) if e != 0]
    sol = sp.linsolve([sp.expand(e) for e in eqs], cs)
    sol = list(sol)[0]
    free = sorted(set().union(*[s.free_symbols for s in sol]) & set(cs), key=str)
    dim = len(free)
    print(f"   order k^{order}: {len(sl)} isotropic structures, gauge-invariant subspace dim = {dim}; solution {sol}")
    invariants[order] = (dim, Mo.subs(dict(zip(cs, sol))), free)
gate("G4b no gauge-invariant potential at k^0", invariants[0][0] == 0)
gate("G4b no gauge-invariant potential at k^2 (conjecture)", invariants[2][0] == 0,
     f"dim {invariants[2][0]}")
gate("G4b a gauge-invariant potential exists at k^4 (conjecture)", invariants[4][0] >= 1,
     f"dim {invariants[4][0]}")
if invariants[4][0] >= 1:
    W5 = invariants[4][1].subs({s: 1 for s in invariants[4][2]})
    hb = helicity_sq(W5, Jz_tl)
    for row in hb:
        print("   k^4 invariant eigen:", row)
    drop5 = [TL_NAMES.index(n) for n in ("xz", "yz", "l0")]
    det, deg, roots, complete = count_modes(W5, G5, drop5)
    print(f"   traceless gauge + k^4 invariant: reduced det = {det} ; roots w^2: {roots}")
    gate("G4b gauge fixing complete", complete)
    tt_roots = [r for r in roots if r != 0]
    gate("G4b 2 modes (deg det = 4), both at w^2 ~ k^4 (w ~ k^2)",
         deg == 4 and all(sp.degree(sp.Poly(r, k)) == 4 for r in tt_roots) and len(tt_roots) >= 1,
         f"deg {deg}, roots {roots}")

print("\n== summary ==")
for n, okk in results:
    print(f"   {'PASS' if okk else 'FAIL'}  {n}")
print(f"   {sum(o for _, o in results)}/{len(results)} gates pass")
