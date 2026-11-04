"""tensor-substrate-modes: VALIDATOR's independent reproduction (crew item #16).

Not the calculator's route.  Differences, on purpose:
  * k points along random unit directions (never z); tensors live in the 9-dim index space
    vec(A), the symmetric / traceless subspaces are reached by projectors, no hand basis.
  * Operators are built as 4-index tensors from delta and k (float64 numpy), eigenvalues
    numerically, helicity as the eigenvalue of the rotation generator about k-hat (signed h).
  * Gauge variants: the shift multiplier N_i is integrated out exactly, which turns the kinetic
    form into |P_perp A-dot|^2 (P_perp = orthogonal projector off the gauge orbit).  Modes are then
    the eigenvalues of the potential on the orbit complement (and on the constraint surface for
    R3 = 0): the count is a dimension, not the degree of a determinant.
  * G4b: on the traceless space any gauge-invariant isotropic potential annihilates the orbit, so
    it is f(k) P_TT on the 2-dim complement (Schur for the h = +-2 pair).  An invariant at order
    k^(2n) exists iff k^(2n) P_TT is a polynomial in k_i: tested by least-squares fitting each
    entry to all degree-2n monomials over random k.
  * General isotropic operator scan goes to k^6 (calculator: k^4), own seed.

Tolerance: 1e-10 absolute on quantities of order 1 (operators normalised to |k| = 1 or entries
O(1)); float64 eigen-solvers on 9x9 matrices err at ~1e-15, so 1e-10 separates round-off from a
real discrepancy by five orders.

Run from this folder:  /opt/homebrew/bin/python3.11 validate_tensor_modes.py
"""
import itertools

import numpy as np

rng = np.random.default_rng(16016)  # validator seed (item #16); calculator used 20261027
TOL = 1e-10
results = []


def gate(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))


d3 = np.eye(3)
LC = np.zeros((3, 3, 3))
for p in itertools.permutations(range(3)):
    LC[p] = np.linalg.det(d3[list(p)])


def unit(v):
    return v / np.linalg.norm(v)


def mat(T):
    """4-index T[i,j,l,m] -> 9x9 acting on vec(A) (row-major ij)."""
    return T.reshape(9, 9)


# projectors on vec(A)
P_S = mat(0.5 * (np.einsum("il,jm->ijlm", d3, d3) + np.einsum("im,jl->ijlm", d3, d3)))
TR = mat(np.einsum("ij,lm->ijlm", d3, d3))  # vec(delta) vec(delta)^T
P_T = P_S - TR / 3.0


def orth(M, tol=1e-9):
    """Orthonormal basis (columns) of the range of M."""
    U, s, _ = np.linalg.svd(M)
    return U[:, s > tol]


def null(M, tol=1e-9):
    _, s, Vt = np.linalg.svd(M)
    r = int(np.sum(s > tol))
    return Vt[r:].T


def gen_tensor(kh):
    """Rotation generator about k-hat on vec(A): A -> L A - A L, L_ij = -eps_ijl k_l (real antisym)."""
    L = -np.einsum("ijl,l->ij", LC, kh)
    return np.kron(L, d3) - np.kron(d3, L.T)  # vec(L A) - vec(A L)


def helicities(V, J):
    """|h| values of the subspace spanned by columns of V (J real antisymmetric commuting with it)."""
    Jr = V.T @ J @ V
    ev = np.linalg.eigvals(Jr)
    return sorted(np.round(np.abs(ev.imag), 8).tolist())


def branches(M, B, J):
    """Eigen-decompose the symmetric operator M restricted to the subspace with basis B.
    Returns list of (eigenvalue, multiplicity, sorted |h| list)."""
    Mr = B.T @ M @ B
    Mr = 0.5 * (Mr + Mr.T)
    vals, vecs = np.linalg.eigh(Mr)
    out, i = [], 0
    while i < len(vals):
        j = i
        while j + 1 < len(vals) and abs(vals[j + 1] - vals[i]) < 1e-8:
            j += 1
        V = B @ vecs[:, i:j + 1]
        out.append((float(np.mean(vals[i:j + 1])), j - i + 1, helicities(V, J)))
        i = j + 1
    return out


# isotropic building blocks for given k (vector, not unit)
def K2(kv):  # |k_j Q_ij|^2 = Q_ij k_j k_m Q_im  -> delta_il k_j k_m, symmetrised
    return P_S @ mat(np.einsum("il,j,m->ijlm", d3, kv, kv)) @ P_S


def K4(kv):  # (k Q k)^2
    return mat(np.einsum("i,j,l,m->ijlm", kv, kv, kv, kv))


def CC(kv):  # S_{ij,bd} = eps_iab eps_jcd k_a k_c  (curl-curl symbol, sign of k_a k_c, no i's)
    return P_S @ mat(np.einsum("iab,jcd,a,c->ijbd", LC, LC, kv, kv)) @ P_S


def P_TT(kv):
    kh = unit(kv)
    P = d3 - np.outer(kh, kh)
    return mat(0.5 * (np.einsum("il,jm->ijlm", P, P) + np.einsum("im,jl->ijlm", P, P)
                      - np.einsum("ij,lm->ijlm", P, P)))


def orbit(kv, traceless):
    """Columns: vec(k xi^T + xi k^T [- (2/3) delta k.xi]) for xi = e_1, e_2, e_3."""
    cols = []
    for b in range(3):
        G = np.outer(kv, d3[b]) + np.outer(d3[b], kv)
        if traceless:
            G = G - (2.0 / 3.0) * d3 * kv[b]
        cols.append(G.reshape(9))
    return np.array(cols).T


B_T = orth(P_T)  # 5-dim traceless symmetric
B_S = orth(P_S)  # 6-dim symmetric
dirs = [unit(rng.normal(size=3)) for _ in range(5)]

# ================================================================ W0: validation of the route
print("== W0: validation of this route on known answers ==")
mu_, lam_ = 1.3, 0.7
ok, info = True, []
for kh in dirs:
    kv = 1.7 * kh
    M = mu_ * (kv @ kv) * d3 + (lam_ + mu_) * np.outer(kv, kv)  # Landau-Lifshitz s22 (rho = 1)
    L = -np.einsum("ijl,l->ij", LC, kh)
    br = branches(M, d3, L)
    want = {(round(mu_ * 1.7**2, 8), 2, (1.0, 1.0)), (round((lam_ + 2 * mu_) * 1.7**2, 8), 1, (0.0,))}
    got = {(round(v, 8), m, tuple(h)) for v, m, h in br}
    ok &= got == want
    info = br
gate("W0a isotropic elastic vector: w^2 = mu k^2 (x2, |h|=1), (lam+2mu) k^2 (x1, h=0) [LL s22]", ok,
     f"last dir {[(round(v, 6), m, h) for v, m, h in info]}")

# Maxwell by the projection route: L = 1/2|A-dot - grad A0|^2 - 1/2|curl A|^2, A0 a multiplier.
ok = True
for kh in dirs:
    kv = 2.1 * kh
    Kx = np.einsum("iaj,a->ij", LC, kv)  # (k x A)_i = eps_iaj k_a A_j
    W = Kx.T @ Kx
    G = kv.reshape(3, 1)
    Bc = null(G.T)  # orbit complement
    ev = np.linalg.eigvalsh(Bc.T @ W @ Bc)
    ok &= Bc.shape[1] == 2 and np.allclose(ev, (kv @ kv) * np.ones(2), atol=TOL) and np.allclose(W @ G, 0, atol=TOL)
gate("W0b Maxwell via orbit projection: curl annihilates orbit, 2 modes at w^2 = k^2", ok)

# helicity labels of known tensors: e+ e+ is h=2, sym(e+ k) h=1, traceless k k h=0
kh = dirs[0]
J = gen_tensor(kh)
e1 = unit(np.cross(kh, rng.normal(size=3)))
e2 = np.cross(kh, e1)
ep = (e1 + 1j * e2) / np.sqrt(2)
hs = []
for T in [np.outer(ep, ep), np.outer(ep, kh) + np.outer(kh, ep), 3 * np.outer(kh, kh) - d3]:
    v = T.reshape(9)
    hs.append(complex(np.vdot(v, 1j * J @ v) / np.vdot(v, v)))  # <iJ> = h up to an overall sign convention
gate("W0c helicity generator: e+e+ -> |h|=2, sym(e+ k) -> |h|=1, (3kk - 1) -> h=0",
     np.allclose(np.abs(np.real(hs)), [2, 1, 0], atol=TOL) and np.allclose(np.imag(hs), 0, atol=TOL),
     f"<iJ> = {[round(h.real, 12) for h in hs]}")
# Schur, by exact averaging over the icosahedral rotation group (order 60; l=2 is its 5-dim irrep H),
# instead of the calculator's commutant linear system over so(3) generators.


def axis_rot(n, th):
    n = unit(np.asarray(n, float))
    Kn = -np.einsum("ijl,l->ij", LC, n)
    return d3 + np.sin(th) * Kn + (1 - np.cos(th)) * Kn @ Kn


phi = (1 + np.sqrt(5)) / 2
gens = [axis_rot([0, 1, phi], 2 * np.pi / 5), axis_rot([1, 1, 1], 2 * np.pi / 3)]
grp = [d3]
frontier = [d3]
while frontier:
    nxt = []
    for g in frontier:
        for h in gens:
            m = h @ g
            if not any(np.allclose(m, x, atol=1e-9) for x in grp):
                grp.append(m)
                nxt.append(m)
    frontier = nxt


def commutant_dim_by_average(B):
    """dim of the space of B-block operators commuting with the group = rank of the averaging map."""
    n = B.shape[1]
    reps = [B.T @ np.kron(R, R) @ B for R in grp]
    Avg = sum(np.kron(Rr, Rr) for Rr in reps) / len(reps)  # X -> mean R X R^T on vec(X)
    return int(round(np.trace(Avg))), n


c5, _ = commutant_dim_by_average(B_T)
c6, _ = commutant_dim_by_average(B_S)
gate("W0d Schur by exact icosahedral average: |group| = 60, commutant dim l=2 -> 1, l=0+2 -> 2",
     len(grp) == 60 and c5 == 1 and c6 == 2, f"|group| {len(grp)}, dims {c5}, {c6}")

# ================================================================ G3
print("\n== G3: local isotropic Q-tensor theory (traceless, 5 components) ==")
ok, shown = True, None
for kh in dirs:
    J = gen_tensor(kh)
    for _ in range(4):
        a, L1, L2 = rng.uniform(0.1, 2), rng.uniform(0.1, 2), rng.uniform(-1, 2)
        kk = rng.uniform(0.3, 2.5)
        kv = kk * kh
        M = (L1 * kk**2 + a) * P_T + L2 * P_T @ K2(kv) @ P_T
        br = branches(M, B_T, J)
        want = {2.0: L1 * kk**2 + a, 1.0: (L1 + L2 / 2) * kk**2 + a, 0.0: (L1 + 2 * L2 / 3) * kk**2 + a}
        mult = {2.0: 2, 1.0: 2, 0.0: 1}
        for v, m, h in br:
            hh = max(h)
            ok &= len(set(h)) == 1 and m == mult[hh] and abs(v - want[hh]) < TOL
        shown = (a, L1, L2, kk, br)
gate("G3a branches L1k^2+a (x2,|h|=2), (L1+L2/2)k^2+a (x2,|h|=1), (L1+2L2/3)k^2+a (x1,h=0), 20 random dirs/params",
     ok, f"e.g. a,L1,L2,k={tuple(round(x, 4) for x in shown[:4])} -> {[(round(v, 6), m, h) for v, m, h in shown[4]]}")

# third Landau-de Gennes term d_k Q_ij d_j Q_ik  -> Q_ij k_k k_j Q_ik : same symbol as L2 on traceless Q
kv = 1.3 * dirs[1]
# direct: form F(Q) = sum Q_ij k_k k_j Q_ik ; compare with sum Q_ij k_j k_k Q_ik for random symmetric traceless Q
okf = True
for _ in range(20):
    q = rng.normal(size=(3, 3))
    q = q + q.T
    q -= np.trace(q) / 3 * d3
    f3 = np.einsum("ij,k,j,ik->", q, kv, kv, q)
    f2 = np.einsum("ij,j,k,ik->", q, kv, kv, q)
    okf &= abs(f3 - f2) < TOL and abs(q.reshape(9) @ K2(kv) @ q.reshape(9) - f2) < TOL
gate("G3a third LdG term has the L2 symbol (20 random symmetric traceless Q)", okf)

ok = True
for kh in dirs[:2]:
    for _ in range(3):
        a, L1, L2 = rng.uniform(0.1, 2), rng.uniform(0.1, 2), rng.uniform(-1, 2)
        ev = np.linalg.eigvalsh(B_T.T @ (a * P_T + L2 * P_T @ K2(0 * kh) @ P_T) @ B_T)
        ok &= np.allclose(ev, a, atol=TOL)
gate("G3a k=0: all five eigenvalues = a", ok)

# Step 24
L1 = 0.9
kv = 1.0 * dirs[2]
J = gen_tensor(dirs[2])
br0 = {max(h): v for v, m, h in branches(L1 * P_T + (-2 * L1) * P_T @ K2(kv) @ P_T, B_T, J)}
br1 = {max(h): v for v, m, h in branches(L1 * P_T + (-1.5 * L1) * P_T @ K2(kv) @ P_T, B_T, J)}
gate("G3b Step 24: L2=-2L1 -> c0^2 = -L1/3; L2=-3L1/2 -> c1^2 = L1/4 (I=1, k=1)",
     abs(br0[0.0] + L1 / 3) < TOL and abs(br1[1.0] - L1 / 4) < TOL,
     f"c0^2 = {br0[0.0]:.12f} (-L1/3 = {-L1 / 3:.12f}); c1^2 = {br1[1.0]:.12f} (L1/4 = {L1 / 4:.12f})")


# general isotropic parity-even polynomial operator through k^6 on traceless Q:
#   M(k) = A(k^2) 1 + B(k^2) K2 + C(k^2) K4, A = a + L1 k^2 + M1 k^4 + N1 k^6, B = L2 + M2 k^2 + N2 k^4,
#   C = M3 + N3 k^2   (delta_ij- and delta_lm-terms vanish on traceless; eps-terms are parity-odd)
def Mgen(c, kv):
    a, L1, L2, M1, M2, M3, N1, N2, N3 = c
    q = kv @ kv
    A = a + L1 * q + M1 * q**2 + N1 * q**3
    Bc = L2 + M2 * q + N2 * q**2
    C = M3 + N3 * q
    return P_T @ (A * np.eye(9) + Bc * K2(kv) + C * K4(kv)) @ P_T


kgrid = np.linspace(0, 3, 31)
kh = dirs[3]
J = gen_tensor(kh)
ND, nstable, viol, maxgap = 4000, 0, 0, 0.0
for n in range(ND):
    c = rng.uniform(-2, 2, size=9)
    c[0] = 0.0 if n % 2 == 0 else rng.uniform(0, 2)
    stable = True
    for kk in kgrid:
        ev = np.linalg.eigvalsh(B_T.T @ Mgen(c, kk * kh) @ B_T)
        if ev.min() < -1e-12:
            stable = False
            break
    if not stable:
        continue
    nstable += 1
    kk = 1e-4
    br = branches(Mgen(c, kk * kh), B_T, J)
    gaps = {}
    for v, m, h in br:
        for hh in set(h):
            gaps[hh] = v
    if len(gaps) == 3 and abs(gaps[2.0]) < 1e-6:
        g = max(abs(gaps[1.0]), abs(gaps[0.0]))
        maxgap = max(maxgap, g)
        if g > 1e-6:
            viol += 1
print(f"   scan through k^6: {ND} draws, {nstable} stable on k in [0,3]; max h0/h1 omega^2 at k=1e-4 when h2 gapless = {maxgap:.3e}")
gate("G3b no stable point (general isotropic operator through k^6) with h=+-2 gapless and h=0/+-1 gapped",
     viol == 0 and nstable > 100, f"violations {viol}, stable {nstable}")

# G3c 6-component h with trace mass b (h_kk)^2 at k=0
ok = True
for _ in range(5):
    a, b = rng.uniform(0.1, 2), rng.uniform(-1, 2)
    ev = np.sort(np.linalg.eigvalsh(B_S.T @ (a * P_S + b * TR) @ B_S))
    want = np.sort(np.r_[a * np.ones(5), a + 3 * b])
    ok &= np.allclose(ev, want, atol=TOL)
gate("G3c 6-component h + trace mass b(h_kk)^2: k=0 eigenvalues a (x5), a+3b (x1)", ok,
     f"last: a={a:.4f}, b={b:.4f} -> {np.round(ev, 6).tolist()}")

# ================================================================ G4
print("\n== G4: gauge variants (shift multiplier integrated out; modes = spectrum on orbit complement) ==")
ok_rank, ok_inv, ok_spec, ok_r3inv, ok_r3, ok_hel = True, True, True, True, True, True
for kh in dirs:
    kk = rng.uniform(0.4, 2.5)
    kv = kk * kh
    J = gen_tensor(kh)
    G = orbit(kv, traceless=False)
    ok_rank &= np.linalg.matrix_rank(G, tol=1e-9) == 3
    S = CC(kv)
    ok_inv &= np.allclose(S @ G, 0, atol=TOL)
    Bc = null(np.vstack([G.T, (np.eye(9) - P_S)]))  # symmetric and orthogonal to the orbit
    W = -S  # sign that makes TT stable
    br = branches(W, Bc, J)
    spec = sorted((round(v / kk**2, 9), m, tuple(h)) for v, m, h in br)
    ok_spec &= Bc.shape[1] == 3 and spec == [(-1.0, 1, (0.0,)), (1.0, 2, (2.0, 2.0))]
    r = (np.outer(kv, kv) - kk**2 * d3).reshape(9)  # R3 = k_i k_j A_ij - k^2 A_kk
    ok_r3inv &= np.allclose(r @ G, 0, atol=TOL)
    Bcr = null(np.vstack([G.T, (np.eye(9) - P_S), r]))
    brr = branches(W, Bcr, J)
    ok_r3 &= Bcr.shape[1] == 2 and len(brr) == 1 and abs(brr[0][0] - kk**2) < TOL and brr[0][2] == [2.0, 2.0]
    last = (kk, spec, [(round(v / kk**2, 12), m, h) for v, m, h in brr])
gate("G4a spatial gauge: orbit rank 3 (5 random k)", ok_rank)
gate("G4a curl-curl annihilates the orbit", ok_inv)
gate("G4a 3 modes: |h|=2 pair at w^2 = +k^2, h=0 scalar at w^2 = -k^2", ok_spec, f"last k={last[0]:.4f}: (w^2/k^2, mult, |h|) {last[1]}")
gate("G4a R3 = k_ik_jA_ij - k^2 A_kk is gauge invariant", ok_r3inv)
gate("G4a + R3 = 0: 2 modes, |h|=2, w^2 = k^2", ok_r3, f"{last[2]}")

# G4b traceless gauge
ok_rank, ok_noninv, ok_cmp, ok_tt, ok_disp = True, True, True, True, True
melems = []
for kh in dirs:
    kk = rng.uniform(0.4, 2.5)
    kv = kk * kh
    J = gen_tensor(kh)
    G = orbit(kv, traceless=True)
    ok_rank &= np.linalg.matrix_rank(G, tol=1e-9) == 3
    S5 = P_T @ CC(kv) @ P_T
    ok_noninv &= np.linalg.norm(S5 @ G) > 1e-3
    e0 = ((3 * np.outer(kh, kh) - d3) / np.sqrt(6)).reshape(9)  # unit h=0 traceless
    Gk = (2 * np.outer(kv, kh) - (2.0 / 3.0) * d3 * kk)  # orbit vector for xi = k-hat
    melems.append(abs(e0 @ S5 @ Gk.reshape(9)) / kk**3)
    Bc = null(np.vstack([G.T, (np.eye(9) - P_T)]))
    ok_tt &= Bc.shape[1] == 2 and helicities(Bc, J) == [2.0, 2.0] \
        and np.allclose(np.einsum("i,ijx->jx", kv, Bc.reshape(3, 3, -1)), 0, atol=TOL)
    Vcalc = 2 * kk**4 * P_T - 4 * kk**2 * P_T @ K2(kv) @ P_T + P_T @ K4(kv) @ P_T  # calculator's invariant
    ok_cmp &= np.allclose(Vcalc, 2 * kk**4 * (P_T @ P_TT(kv) @ P_T), atol=TOL * kk**4) and np.allclose(Vcalc @ G, 0, atol=TOL * kk**5)
    ev = np.linalg.eigvalsh(Bc.T @ Vcalc @ Bc)
    ok_disp &= np.allclose(ev, 2 * kk**4, atol=TOL * kk**4)
gate("G4b traceless gauge: orbit rank 3", ok_rank)
gate("G4b traceless-projected curl-curl is NOT invariant", ok_noninv,
     f"|<e0|P_T S P_T|orbit(xi=k-hat)>|/k^3 = {np.mean(melems):.12f}, 2 sqrt6/9 = {2 * np.sqrt(6) / 9:.12f}")
gate("G4b orbit complement in traceless space = TT pair (|h|=2, k.A=0)", ok_tt)


# polynomiality of k^(2n) P_TT restricted to traceless: fit every entry to all degree-2n monomials in k
def monomials(kv, deg):
    return np.array([np.prod(kv ** np.array(e)) for e in itertools.product(range(deg + 1), repeat=3) if sum(e) == deg])


NS = 300
ks = [rng.normal(size=3) for _ in range(NS)]
resid = {}
for n in (0, 1, 2, 3):
    X = np.array([monomials(kv, 2 * n) for kv in ks])
    Y = np.array([((kv @ kv) ** n * (P_T @ P_TT(kv) @ P_T)).reshape(81) for kv in ks])
    coef, *_ = np.linalg.lstsq(X, Y, rcond=None)
    resid[n] = np.linalg.norm(X @ coef - Y) / np.linalg.norm(Y)
print("   rel. residual of polynomial fit of k^(2n) P_TT (traceless):", {f"k^{2 * n}": f"{r:.2e}" for n, r in resid.items()})
gate("G4b no invariant at k^0: P_TT not polynomial", resid[0] > 1e-3)
gate("G4b no invariant at k^2: k^2 P_TT not polynomial", resid[1] > 1e-3)
gate("G4b invariant at k^4: k^4 P_TT polynomial (unique up to scale by Schur on the TT pair)", resid[2] < TOL)
gate("G4b calculator's V = 2k^4 Q.Q - 4k^2|kQ|^2 + (kQk)^2 equals 2 k^4 P_TT and annihilates the orbit", ok_cmp)
gate("G4b 2 modes at w^2 = 2k^4 (w ~ k^2)", ok_disp)

print("\n== summary ==")
for n_, o in results:
    print(f"   {'PASS' if o else 'FAIL'}  {n_}")
print(f"   {sum(o for _, o in results)}/{len(results)} gates pass")
