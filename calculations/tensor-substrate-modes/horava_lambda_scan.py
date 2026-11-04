"""tensor-substrate-modes addendum (item #17): Horava lambda scan of the G4a setup.

Full symmetric A_ij, spatial gauge A -> A + d_i xi_j + d_j xi_i, shift N_i,
kinetic 1/2 (K_ij K_ij - lam K^2), K_ij = A-dot_ij - d_i N_j - d_j N_i,
potential sigma * 1/2 A.curlcurl.A (sigma fixed so TT has w^2 = +k^2).
Pre-registered in README.md (gates H0-H3). Own construction, independent of
tensor_substrate_modes.py. Run: python3.11 horava_lambda_scan.py
"""
import itertools
import numpy as np
import sympy as sp

lam, w, W = sp.symbols("lambda omega W", real=True)
k = sp.symbols("k", positive=True)
kv = [0, 0, k]  # k along z
results = []


def gate(tag, ok, msg=""):
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} {msg}")


# Frobenius-orthonormal basis of symmetric 3x3 tensors
basis = []
for i in range(3):
    E = sp.zeros(3, 3); E[i, i] = 1; basis.append(E)
for i, j in [(0, 1), (0, 2), (1, 2)]:
    E = sp.zeros(3, 3); E[i, j] = E[j, i] = 1 / sp.sqrt(2); basis.append(E)
frob = lambda X, Y: sum(X[i, j] * Y[i, j] for i in range(3) for j in range(3))
coords = lambda X: sp.Matrix([frob(X, B) for B in basis])

# DeWitt-type kinetic metric G(X,Y) = X.Y - lam trX trY
G = sp.Matrix(6, 6, lambda a, b: frob(basis[a], basis[b]) - lam * basis[a].trace() * basis[b].trace())

# curl-curl symbol C(A)_ij = eps_iab eps_jcd k_a k_c A_bd
eps = sp.LeviCivita
def curlcurl(A):
    return sp.Matrix(3, 3, lambda i, j: sum(eps(i, a, b) * eps(j, c, d) * kv[a] * kv[c] * A[b, d]
                                             for a, b, c, d in itertools.product(range(3), repeat=4)))
C = sp.Matrix(6, 6, lambda a, b: frob(basis[a], curlcurl(basis[b])))

# gauge / shift map S: N -> k_i N_j + k_j N_i (coordinates)
def Smap(n):
    N = sp.Matrix(3, 3, lambda i, j: kv[i] * n[j] + kv[j] * n[i])
    return coords(N)
S = sp.Matrix.hstack(*[Smap([1 if q == p else 0 for q in range(3)]) for p in range(3)])
gate("setup: curl-curl annihilates the gauge orbit", sp.simplify(C * S) == sp.zeros(6, 3))

# sign so that TT has w^2 = +k^2 with lam-independent TT kinetic norm 1
ePlus = coords(sp.Matrix([[1, 0, 0], [0, -1, 0], [0, 0, 0]]) / sp.sqrt(2))
cTT = sp.simplify((ePlus.T * C * ePlus)[0])
sigma = sp.Integer(1) if sp.simplify(cTT / k**2) > 0 else sp.Integer(-1)
print(f"   TT plus: <e+|C|e+> = {cTT}; potential sign sigma = {sigma}")
V = sigma * C  # potential matrix: L_pot = -1/2 A.V.A

# ---- method 1: integrate out N (Schur complement), generalized eigenproblem on orbit complement
SGS = sp.simplify(S.T * G * S)
print(f"   S^T G S = {SGS.tolist()}  det = {sp.factor(SGS.det())}")
Geff = sp.simplify(G - G * S * SGS.inv() * S.T * G)
# orbit complement (Frobenius): kernel of S^T
comp = sp.Matrix.hstack(*S.T.nullspace())
Gc = sp.simplify(comp.T * Geff * comp)
Vc = sp.simplify(comp.T * V * comp)
print(f"   complement dim = {comp.shape[1]}")
ev = sp.Matrix(Gc.inv() * Vc)
eigs = {sp.factor(sp.simplify(e)): m for e, m in ev.eigenvals().items()}
print(f"   w^2 eigenvalues (exact in lambda): {eigs}")
# identify modes: TT pair (xx-yy, xy) and the scalar (xx+yy)
eT = coords(sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 0]]) / sp.sqrt(2))
eX = coords(sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]]) / sp.sqrt(2))
def ratio(e):
    num = sp.simplify((e.T * V * e)[0]); den = sp.simplify((e.T * Geff * e)[0])
    return sp.factor(sp.simplify(num / den)), sp.factor(den)
w2P, kP = ratio(ePlus); w2X, kX = ratio(eX); w2S, kS = ratio(eT)
print(f"   TT plus : w^2 = {w2P}, kinetic coeff = {kP}")
print(f"   TT cross: w^2 = {w2X}, kinetic coeff = {kX}")
print(f"   scalar (transverse trace, N_z integrated out): w^2 = {w2S}, kinetic coeff = {kS}")
# check these three are exactly the eigen-set
gate("modes identified: {TT, TT, scalar} equals the eigenvalue set",
     sp.simplify(sum(m * e for e, m in eigs.items()) - (w2P + w2X + w2S)) == 0 and sum(eigs.values()) == 3)

print("\n== H0: lambda = 0 reproduces G4a ==")
gate("H0", sp.simplify(w2P.subs(lam, 0) - k**2) == 0 and sp.simplify(w2X.subs(lam, 0) - k**2) == 0
     and sp.simplify(w2S.subs(lam, 0) + k**2) == 0, "TT w^2 = k^2 (x2), scalar w^2 = -k^2, 3 modes")

print("\n== H1: TT independent of lambda ==")
gate("H1", sp.diff(w2P, lam) == 0 and sp.diff(w2X, lam) == 0, f"TT w^2 = {w2P}, {w2X}")

print("\n== H2: scalar vs lambda ==")
pred = -(lam - 1) / (3 * lam - 1) * k**2
res = sp.simplify(w2S - pred)
print(f"   scalar w^2/k^2 = {sp.factor(w2S / k**2)} ; kinetic coeff = {kS}")
print(f"   recalled literature form -(lam-1)/(3lam-1): residual = {res}")
gate("H2", res == 0, "matches the projectable-Horava IR scalar form")
print("   lambda      w^2/k^2        kinetic   reading")
for lv in [sp.Rational(-1), 0, sp.Rational(1, 4), sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(2, 3),
           sp.Rational(9, 10), 1, sp.Rational(11, 10), 2, 10]:
    if lv in (sp.Rational(1, 3), 1):
        print(f"   {str(lv):>6}   {'singular':>12}   {'':>8}   (excluded from method 1; see below)")
        continue
    r = (w2S / k**2).subs(lam, lv); kk = kS.subs(lam, lv)
    rd = "stable" if (r > 0 and kk > 0) else ("gradient-unstable" if (r < 0 and kk > 0) else
         ("ghost" if kk < 0 else "?"))
    print(f"   {str(lv):>6}   {float(r):12.6f}   {float(kk):8.4f}   {rd}")

# ---- method 2 (cross-check): full det of the EL operator with complete gauge fixing k_j A_ij = 0
print("\n== cross-check: deg_w det of EL operator, gauge k_j A_ij = 0 (A_xz = A_yz = A_zz = 0) ==")
keep = [0, 1, 3]  # xx, yy, xy coordinates
def el_det(lv, with_R3=False, drop_free=False):
    Gl = G.subs(lam, lv)
    M = sp.Matrix(sp.BlockMatrix([[w**2 * Gl - V, w * Gl * S], [w * S.T * Gl, S.T * Gl * S]]))
    idx = keep + [6, 7, 8]
    Mr = M.extract(idx, idx)
    if with_R3:
        # R3 ~ k_i k_j A_ij - k^2 A_kk ; multiplier row/col
        R3 = sp.Matrix([[frob(sp.Matrix(3, 3, lambda i, j: kv[i] * kv[j] - (k**2 if i == j else 0)), basis[b])
                         for b in keep] + [0, 0, 0]])
        Mr = sp.Matrix(sp.BlockMatrix([[Mr, R3.T], [R3, sp.zeros(1, 1)]]))
    if drop_free:
        # det = 0 means the system is degenerate: print the null vector, then fix the variable it
        # names (N_z, the longitudinal shift) to 0 -- a gauge choice -- and recount
        Ms = sp.simplify(Mr)
        names = ["A_xx", "A_yy", "A_xy", "N_x", "N_y", "N_z", "mult_R3"]
        ns = Ms.nullspace()
        print(f"      null vectors: {[dict((names[r], sp.simplify(v[r])) for r in range(len(names)) if v[r] != 0) for v in ns]}")
        print(f"      N_z equation row: {[sp.simplify(x) for x in Ms.row(5)]}")
        print(f"      R3 row          : {[sp.simplify(x) for x in Ms.row(6)]}")
        keep_idx = [r for r in range(Ms.shape[0]) if r != 5]
        Mr = Ms.extract(keep_idx, keep_idx)
    d = sp.factor(sp.simplify(Mr.det()))
    if d == 0:
        return d, None, {}
    deg = sp.degree(sp.expand(d), w)
    roots = sp.roots(sp.Poly(sp.expand(d), w))
    w2 = {}
    for r_, m_ in roots.items():
        if r_ == 0:
            continue
        w2[sp.simplify(r_**2)] = w2.get(sp.simplify(r_**2), 0) + m_
    w2 = {q: m // 2 for q, m in w2.items()}
    return d, deg, w2
for lv in [0, sp.Rational(1, 2), 2]:
    d, deg, w2 = el_det(lv)
    print(f"   lambda = {lv}: deg = {deg} ({deg//2 if deg else '-'} modes), w^2 roots {w2}")
    gate(f"cross-check lambda={lv}", deg == 6 and sp.simplify(sum(q * m for q, m in w2.items())
         - (w2P + w2X + w2S).subs(lam, lv)) == 0)

print("\n== H3: lambda = 1 (DeWitt / GR kinetic metric) ==")
print(f"   S^T G S at lambda=1: {SGS.subs(lam, 1).tolist()}  (singular: longitudinal shift drops out)")
d, deg, w2 = el_det(1)
print(f"   without R3: det = {d} ; deg = {deg} ; w^2 roots {w2}")
d3, deg3, w23 = el_det(1, with_R3=True)
print(f"   with R3 multiplier, no further fixing: det = {d3}  (0 => an undetermined variable remains)")
d3, deg3, w23 = el_det(1, with_R3=True, drop_free=True)
print(f"   with R3 multiplier, undetermined variable fixed: det = {d3} ; deg = {deg3} ; w^2 roots {w23}")
gate("H3 with R3: 2 modes at w^2 = k^2", deg3 == 4 and w23 == {k**2: 2})
d0, deg0, w20 = el_det(0, with_R3=True, drop_free=True)
print(f"   (lambda = 0 with R3, same procedure: deg = {deg0}, w^2 roots {w20}; G4a ground truth 2 modes at k^2)")
gate("H3 control lambda=0 with R3 reproduces G4a (2 modes at k^2)", deg0 == 4 and w20 == {k**2: 2})

# numeric spot check of method 1 at random lambda (float)
rng = np.random.default_rng(17017)
mx = 0.0
for _ in range(20):
    lv = float(rng.uniform(-3, 3))
    if min(abs(lv - 1 / 3), abs(lv - 1)) < 1e-2:
        continue
    Gn = np.array(Gc.subs({lam: lv, k: 1.3}), dtype=float); Vn = np.array(Vc.subs({k: 1.3}), dtype=float)
    e = np.sort(np.linalg.eigvals(np.linalg.solve(Gn, Vn)).real)
    ex = np.sort([float(x.subs({lam: lv, k: 1.3})) for x in (w2P, w2X, w2S)])
    mx = max(mx, np.max(np.abs(e - ex)))
print(f"\n   numeric generalized-eigen check, 20 random lambda: max |diff| = {mx:.2e}")
gate("numeric check < 1e-10", mx < 1e-10)
print(f"\n{sum(results)}/{len(results)} gates pass")
