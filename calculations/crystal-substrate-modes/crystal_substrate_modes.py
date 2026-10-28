"""crystal-substrate-modes: can an isotropic Cauchy or Cosserat substrate carry a
helicity +-2 (plus/cross) wave?  Plus the definition-free part of the Kerr river
(Doran form).  Crew crystal-spacetime, item #6, R1.  Gates pre-registered in README.md.

Q-A: plane waves u, phi ~ exp(i(k.x - w t)), so grad -> i k.  Mass matrix diag(rho, rho j).
Q-B: G = c = 1.
No projector or allowed-mode set appears: this topic has no selection context.
"""
import numpy as np
import sympy as sp
from scipy.linalg import eigh

rng = np.random.default_rng(20261026)
TOL = 1e-9
fails = []


def gate(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(name)


lam, mu, kap, al, be, ga, rho, j, k, W = sp.symbols('lambda mu kappa alpha beta gamma rho j k W', real=True)


def cross_mat(kv):
    return sp.Matrix([[0, -kv[2], kv[1]], [kv[2], 0, -kv[0]], [-kv[1], kv[0], 0]])


def cauchy_A(kv, L, Mu):
    kk = kv * kv.T
    k2 = (kv.T * kv)[0]
    return (L + 2 * Mu) * kk + Mu * (k2 * sp.eye(3) - kk)


def cosserat_A(kv, L, Mu, K, A_, B_, C_, s=1):
    """s = sign convention of the kappa coupling (Eringen: s = +1)."""
    kk = kv * kv.T
    k2 = (kv.T * kv)[0]
    Auu = (L + 2 * Mu + K) * kk + (Mu + K) * (k2 * sp.eye(3) - kk)
    Apu = (A_ + B_ + C_) * kk + C_ * (k2 * sp.eye(3) - kk) + 2 * K * sp.eye(3)
    off = -sp.I * s * K * cross_mat(kv)
    return sp.Matrix(sp.BlockMatrix([[Auu, off], [off, Apu]]))


# ================= G0: dispersion =================
print("== G0: Cauchy and Cosserat dispersion ==")
kz = sp.Matrix([0, 0, k])
Ac = cauchy_A(kz, lam, mu)
detc = sp.factor((Ac - rho * W * sp.eye(3)).det())
print("   Cauchy det(A - rho w^2) =", detc)
cl2, ct2 = (lam + 2 * mu) / rho, mu / rho
gate("G0a Cauchy branches w^2 = c_L^2 k^2 (x1), c_T^2 k^2 (x2), c_L^2=(lam+2mu)/rho, c_T^2=mu/rho",
     sp.simplify(detc - (-rho**3) * (W - cl2 * k**2) * (W - ct2 * k**2)**2) == 0)
Mm = sp.diag(rho, rho, rho, rho * j, rho * j, rho * j)
target = ((rho * W - (lam + 2 * mu + kap) * k**2) * (rho * j * W - (al + be + ga) * k**2 - 2 * kap)
          * ((rho * W - (mu + kap) * k**2) * (rho * j * W - ga * k**2 - 2 * kap) - kap**2 * k**2)**2)
for s in (1, -1):
    Ax = cosserat_A(kz, lam, mu, kap, al, be, ga, s)
    dd = sp.expand((Ax - W * Mm).det())
    gate(f"G0b Cosserat det = [L][Lphi][T]^2 (Step 7 forms), kappa-coupling sign s={s:+d}",
         sp.expand(dd - target) == 0)
    print("      hermitian:", sp.simplify(Ax - Ax.H) == sp.zeros(6, 6))
# limits need sign information: stable moduli mu, kappa, gamma, rho, j > 0 (positive dummies, substituted back)
pos = {s_: sp.Symbol(s_.name + '_p', positive=True) for s_ in (mu, kap, ga, rho, j, k)}
back = {v_: k_ for k_, v_ in pos.items()}
roots = [rt.xreplace(back) for rt in sp.solve(((rho * W - (mu + kap) * k**2) * (rho * j * W - ga * k**2 - 2 * kap) - kap**2 * k**2).xreplace(pos), W)]
lim = [sp.simplify(sp.limit((rt / k**2).xreplace(pos), pos[k], 0).xreplace(back)) for rt in roots]
print("   transverse branches: lim_{k->0} w^2/k^2 =", lim)
gate("G0c acoustic transverse long-wave speed c_T,ac^2 = (mu + kappa/2)/rho",
     any(sp.simplify(x - (mu + kap / 2) / rho) == 0 for x in lim))
gap = [sp.simplify(sp.limit(rt.xreplace(pos), pos[k], 0).xreplace(back)) for rt in roots]
print("   transverse branches at k=0: w^2 =", gap)
gate("G0d optical gap w0^2 = 2 kappa/(rho j) (transverse optical and longitudinal microrotation at k=0)",
     any(sp.simplify(x - 2 * kap / (rho * j)) == 0 for x in gap))

# numeric: random directions and moduli vs closed forms
f_cos = sp.lambdify((lam, mu, kap, al, be, ga, rho, j, k, sp.Symbol('kx'), sp.Symbol('ky'), sp.Symbol('kz')),
                    cosserat_A(sp.Matrix(sp.symbols('kx ky kz')), lam, mu, kap, al, be, ga), 'numpy')


def rand_moduli():
    # statically stable-looking sample: mu, kappa, gamma > 0; K = lam + 2mu/3 > 0; alpha+beta+gamma > 0
    m = 10 ** rng.uniform(-1, 1)
    Kb = m * 10 ** rng.uniform(-3, 1)
    kp = m * 10 ** rng.uniform(-2, 1)
    g_ = 10 ** rng.uniform(-1, 1)
    a_ = g_ * rng.uniform(-0.3, 1.0)
    b_ = g_ * rng.uniform(-0.3, 1.0)
    return dict(lam=Kb - 2 * m / 3, mu=m, kap=kp, al=a_, be=b_, ga=g_,
                rho=10 ** rng.uniform(-1, 1), j=10 ** rng.uniform(-1, 1))


maxerr = 0.0
samples = []
for _ in range(200):
    p = rand_moduli()
    kd = rng.normal(size=3)
    kd /= np.linalg.norm(kd)
    kmag = 10 ** rng.uniform(-2, 1)
    kv = kmag * kd
    A = np.array(f_cos(p['lam'], p['mu'], p['kap'], p['al'], p['be'], p['ga'], p['rho'], p['j'], kmag, *kv), dtype=complex)
    M6 = np.diag([p['rho']] * 3 + [p['rho'] * p['j']] * 3)
    w2, V = eigh(A, M6)
    # closed forms
    Lb = (p['lam'] + 2 * p['mu'] + p['kap']) * kmag**2 / p['rho']
    Lp = ((p['al'] + p['be'] + p['ga']) * kmag**2 + 2 * p['kap']) / (p['rho'] * p['j'])
    a2 = p['rho'] ** 2 * p['j']
    a1 = -(p['rho'] * (p['ga'] * kmag**2 + 2 * p['kap']) + p['rho'] * p['j'] * (p['mu'] + p['kap']) * kmag**2)
    a0 = (p['mu'] + p['kap']) * kmag**2 * (p['ga'] * kmag**2 + 2 * p['kap']) - p['kap'] ** 2 * kmag**2
    tr = np.roots([a2, a1, a0]).real
    closed = np.sort(np.array([Lb, Lp, tr[0], tr[0], tr[1], tr[1]]))
    err = np.max(np.abs(np.sort(w2) - closed) / np.maximum(1.0, np.abs(closed)))
    maxerr = max(maxerr, err)
    samples.append((p, kd, kmag, A, M6, w2, V))
gate("G0e numeric 6x6 eigenvalues (200 random moduli, random k) match the closed-form branches",
     maxerr < TOL, f"max rel err={maxerr:.2e}")
print("   all sampled w^2 > 0:", all(np.all(s_[5] > 0) for s_ in samples))

# ================= G1: helicity and plus/cross =================
print("\n== G1: helicity content and Eardley polarisation classes ==")
e1, e2, e3, q1, q2, q3 = sp.symbols('e1 e2 e3 q1 q2 q3')
evec, qvec = sp.Matrix([e1, e2, e3]), sp.Matrix([q1, q2, q3])
eps_sym = sp.I * (kz * evec.T + evec * kz.T) / 2            # strain (Cauchy; = symmetric part of Cosserat strain)
eps_cos = sp.I * evec * kz.T - sp.Matrix(3, 3, lambda i_, j_: sum(sp.LeviCivita(i_, j_, l_) * qvec[l_] for l_ in range(3)))
wry = sp.I * qvec * kz.T                                    # wryness kappa_ij = d_j phi_i
for nm, T_ in [("symmetric strain", eps_sym), ("Cosserat strain d_j u_i - eps_ijk phi_k", eps_cos), ("wryness d_j phi_i", wry)]:
    plus = sp.simplify((T_[0, 0] - T_[1, 1]) / 2)
    crs_s = sp.simplify((T_[0, 1] + T_[1, 0]) / 2)
    crs_a = sp.simplify((T_[0, 1] - T_[1, 0]) / 2)
    br = sp.simplify((T_[0, 0] + T_[1, 1]) / 2)
    print(f"   {nm}: plus={plus} cross(sym)={crs_s} xy-antisym={crs_a} breathing={br} zz={sp.simplify(T_[2, 2])} xz={T_[0, 2]} yz={T_[1, 2]} zx={T_[2, 0]} zy={T_[2, 1]}")
    gate(f"G1a symbolic: {nm} has plus = cross = 0 for ANY polarisation (k along z)", plus == 0 and crs_s == 0)


def to_z(kd):
    z = np.array([0, 0, 1.0])
    vv = np.cross(kd, z)
    s_, c_ = np.linalg.norm(vv), kd @ z
    if s_ < 1e-14:
        return np.eye(3) if c_ > 0 else np.diag([1, -1, -1.0])
    vx = np.array([[0, -vv[2], vv[1]], [vv[2], 0, -vv[0]], [-vv[1], vv[0], 0]])
    return np.eye(3) + vx + vx @ vx * ((1 - c_) / s_**2)


helis = set()
max_comm = max_pc = 0.0
for p, kd, kmag, A, M6, w2, V in samples:
    Jk = -1j * np.einsum('a,abc->bc', kd, np.array([[[float(sp.LeviCivita(a, b, c_)) for c_ in range(3)] for b in range(3)] for a in range(3)]))
    J6 = np.kron(np.eye(2), Jk)
    Minv = np.diag(1 / np.diag(M6))
    max_comm = max(max_comm, np.abs(Minv @ A @ J6 - J6 @ Minv @ A).max() / np.abs(A).max())
    # group degenerate eigenvalues, diagonalise J6 inside each eigenspace (M-orthonormal V)
    order = np.argsort(w2)
    groups, cur = [], [order[0]]
    for a_, b_ in zip(order[:-1], order[1:]):
        if abs(w2[b_] - w2[a_]) < 1e-8 * max(1, abs(w2[a_])):
            cur.append(b_)
        else:
            groups.append(cur)
            cur = [b_]
    groups.append(cur)
    Rz = to_z(kd)
    for gidx in groups:
        P = V[:, gidx]
        # vectors in the eigenspace: use plain inner product for J6 (J6 is block-diag, M is block-scalar)
        Q, _ = np.linalg.qr(P)
        h = np.linalg.eigvalsh(Q.conj().T @ J6 @ Q)
        helis.update(np.round(h, 8).tolist())
        for col in range(Q.shape[1]):
            u = Rz @ Q[:3, col]
            ph = Rz @ Q[3:, col]
            kzv = np.array([0, 0, kmag])
            eps = 1j * (np.outer(kzv, u) + np.outer(u, kzv)) / 2
            wr = 1j * np.outer(ph, kzv)
            for T_ in (eps, wr):
                max_pc = max(max_pc, abs(T_[0, 0] - T_[1, 1]) / 2, abs(T_[0, 1] + T_[1, 0]) / 2)
helis = sorted({0.0 if abs(x) < 1e-8 else x for x in helis})
print(f"   helicities found over 200 samples x 6 modes: {helis}")
print(f"   max |[M^-1 A, J_k]| / |A| = {max_comm:.2e};  max |plus|,|cross| over all modes (strain + wryness) = {max_pc:.2e}")
gate("G1b dynamical matrix commutes with rotations about k (helicity is a good label)", max_comm < TOL)
gate("G1c numeric helicity set is {-1, 0, +1}: no +-2", helis == [-1.0, 0.0, 1.0])
gate("G1d numeric plus/cross amplitude identically 0 for every mode and moduli sample", max_pc < 1e-12)

# ================= G2: speed ratio =================
print("\n== G2: c_L / c_T ==")
t6 = np.array([1, 1, 1, 0, 0, 0.0])
rmin, kmin = np.inf, None
ok_energy = True
for _ in range(20000):
    m = 10 ** rng.uniform(-2, 2)
    Kr = 10 ** rng.uniform(-8, 4)
    L = Kr * m - 2 * m / 3
    Q = L / 2 * np.outer(t6, t6) + m * np.eye(6)    # Lame energy, orthonormal basis of symmetric tensors
    ok_energy &= np.linalg.eigvalsh(Q).min() > 0
    ratio = np.sqrt((L + 2 * m) / m)
    if ratio < rmin:
        rmin, kmin = ratio, Kr
bound = 2 / np.sqrt(3)
print(f"   20000 stable samples (K/mu in [1e-8, 1e4]): min c_L/c_T = {rmin:.12f} at K/mu = {kmin:.3e};  2/sqrt3 = {bound:.12f}")
gate("G2a Lame energy positive definite on every sample (mu > 0, K > 0)", ok_energy)
gate("G2b c_L/c_T > 2/sqrt(3) on every stable sample, approaching it as K/mu -> 0+", rmin > bound and rmin - bound < 1e-6)
Kmu = sp.symbols('K_mu', positive=True)
expr = sp.simplify(((Kmu * mu - 2 * mu / 3) + 2 * mu) / mu)
print("   symbolic: c_L^2/c_T^2 =", expr, " -> limit K/mu->0:", sp.limit(expr, Kmu, 0))
# dynamical-only stability: mu > 0, lam + 2 mu > 0, K allowed negative
dyn = []
for _ in range(20000):
    m = 10 ** rng.uniform(-2, 2)
    L = m * rng.uniform(-2, 2)
    if L + 2 * m > 0:
        dyn.append(((L + 2 * m) / m, L + 2 * m / 3))
dyn = np.array(dyn)
neg = dyn[dyn[:, 1] < 0]
print(f"   [INFO] dynamically stable only (mu>0, lam+2mu>0): {len(dyn)} samples, {len(neg)} with K<0; "
      f"min c_L/c_T among K<0 = {np.sqrt(neg[:, 0].min()):.6f} (below 2/sqrt3: {np.sqrt(neg[:, 0].min()) < bound})")
Kp = sp.symbols("Kp")
ident = sp.simplify((lam + 2 * mu + kap) / (mu + kap / 2) - sp.Rational(4, 3) - (lam + (2 * mu + kap) / 3) / (mu + kap / 2))
print("   [INFO] Cosserat long-wave ratio c_1^2/c_T,ac^2 = 4/3 + (lam + (2mu+kappa)/3)/(mu + kappa/2); identity residual:", ident)

# ================= Q-B: Doran Kerr, definition-free =================
print("\n== Q-B (definition-free): Doran Kerr river, G = c = 1 ==")
t, r, th, ph, M, a = sp.symbols('t r theta phi M a', real=True)
X = [t, r, th, ph]
rh = sp.sqrt(r**2 + a**2 * sp.cos(th)**2)
R = sp.sqrt(r**2 + a**2)
beta = sp.sqrt(2 * M * r) / R
one = sp.Matrix([[(beta * R / rh), rh / R, 0, -(beta * R / rh) * a * sp.sin(th)**2]])   # the bracketed 1-form
g = sp.diag(-1, 0, rh**2, R**2 * sp.sin(th)**2) + one.T * one
gi = g.inv()
print("   g^tt =", sp.simplify(gi[0, 0]))
Gam = [[[sum(gi[al_, d] * (sp.diff(g[d, b], X[c_]) + sp.diff(g[d, c_], X[b]) - sp.diff(g[b, c_], X[d])) for d in range(4)) / 2
         for c_ in range(4)] for b in range(4)] for al_ in range(4)]
Ric = sp.Matrix(4, 4, lambda b, d: sum(sp.diff(Gam[al_][b][d], X[al_]) - sp.diff(Gam[al_][b][al_], X[d])
                                       + sum(Gam[al_][al_][e] * Gam[e][b][d] - Gam[al_][d][e] * Gam[e][b][al_] for e in range(4))
                                       for al_ in range(4)))
fR = sp.lambdify((r, th, M, a), Ric, 'numpy')
maxR, scale = 0.0, 0.0
for _ in range(12):
    Mv = 10 ** rng.uniform(-0.5, 0.5)
    av = Mv * rng.uniform(-0.99, 0.99)
    rv = Mv * 10 ** rng.uniform(-0.3, 1.5)
    tv = rng.uniform(0.2, np.pi - 0.2)
    Rv = np.array(fR(rv, tv, Mv, av), dtype=float)
    maxR = max(maxR, np.abs(Rv).max())
print(f"   max |Ricci| over 12 random (M, a, r, theta) points = {maxR:.2e}")
gate("QB0a Doran form with beta = sqrt(2Mr)/R is Ricci-flat (numeric, < 1e-9)", maxR < 1e-9)
g0 = sp.simplify(g.subs(a, 0))
gPG = sp.Matrix([[-1 + 2 * M / r, sp.sqrt(2 * M / r), 0, 0], [sp.sqrt(2 * M / r), 1, 0, 0], [0, 0, r**2, 0], [0, 0, 0, r**2 * sp.sin(th)**2]])
res0 = sp.simplify((g0 - gPG).subs({r: sp.Symbol('r', positive=True), M: sp.Symbol('M', positive=True)}))
gate("QB0b a = 0 gives PG: -dt^2 + (dr + sqrt(2M/r) dt)^2 + r^2 dOmega^2", res0 == sp.zeros(4, 4), f"residual={res0.tolist()}")

u_low = sp.Matrix([-1, 0, 0, 0])
norm = sp.simplify((u_low.T * gi * u_low)[0])
gate("QB1a infall congruence u = -dt is unit: g^{mn} u_m u_n = -1", sp.simplify(norm + 1) == 0, f"norm={norm}")
u_up = gi * u_low
acc_l = [sum(u_up[m_] * (-sum(Gam[l_][m_][n_] * u_low[l_] for l_ in range(4))) for m_ in range(4)) for n_ in range(4)]
facc = sp.lambdify((r, th, M, a), acc_l, 'numpy')
maxa = 0.0
for _ in range(12):
    Mv = 10 ** rng.uniform(-0.5, 0.5); av = Mv * rng.uniform(-0.99, 0.99)
    rv = Mv * 10 ** rng.uniform(-0.3, 1.5); tv = rng.uniform(0.2, np.pi - 0.2)
    maxa = max(maxa, np.abs(np.array(facc(rv, tv, Mv, av), dtype=float)).max())
gate("QB1b congruence is geodesic: u^m nabla_m u_n = 0 (numeric, < 1e-9)", maxa < 1e-9, f"max |a|={maxa:.2e}")
vort = sp.Matrix(4, 4, lambda m_, n_: sp.simplify(-sum((Gam[l_][m_][n_] - Gam[l_][n_][m_]) * u_low[l_] for l_ in range(4))))
gate("QB1c congruence vorticity nabla_[m u_n] = 0 exactly (u is a gradient)", vort == sp.zeros(4, 4))

x_ = sp.symbols('x', positive=True)   # x = 1/r
swirl = sp.simplify(u_up[3] / u_up[0])
print("   coordinate swirl dphi/dt = u^phi/u^t =", swirl)
ser = sp.series(swirl.subs(r, 1 / x_), x_, 0, 5).removeO()
print("   far-field series (x = 1/r):", sp.simplify(ser))
lt = 2 * M * a * x_**3
print("   Lense-Thirring rate for comparison: 2J/r^3 =", lt, "(J = M a; x = 1/r)")
print("   [INFO] QB2 exploratory: leading far-field term of dphi/dt =", sp.simplify(sp.series(swirl.subs(r, 1 / x_), x_, 0, 4).removeO()))


# ---- QB3 (added after the first dry run, NOT pre-registered; exploratory) ----
print("\n-- QB3 (post-hoc, exploratory): river velocity v^i = u^i/u^t in the t = const slice, its curl --")
Xs = [r, th, ph]
h = g[1:, 1:]
hi = h.inv()
Gs = [[[sum(hi[al_, d] * (sp.diff(h[d, b], Xs[c_]) + sp.diff(h[d, c_], Xs[b]) - sp.diff(h[b, c_], Xs[d])) for d in range(3)) / 2
        for c_ in range(3)] for b in range(3)] for al_ in range(3)]
Rs = sp.Matrix(3, 3, lambda b, d: sum(sp.diff(Gs[al_][b][d], Xs[al_]) - sp.diff(Gs[al_][b][al_], Xs[d])
                                      + sum(Gs[al_][al_][e] * Gs[e][b][d] - Gs[al_][d][e] * Gs[e][b][al_] for e in range(3))
                                      for al_ in range(3)))
fRs = sp.lambdify((r, th, M, a), Rs, 'numpy')
maxRs = 0.0
for _ in range(12):
    Mv = 10 ** rng.uniform(-0.5, 0.5); av = Mv * rng.uniform(-0.99, 0.99)
    rv = Mv * 10 ** rng.uniform(-0.3, 1.5); tv = rng.uniform(0.2, np.pi - 0.2)
    maxRs = max(maxRs, np.abs(np.array(fRs(rv, tv, Mv, av), dtype=float)).max())
print(f"   max |Ricci of the t=const slice metric| (3D: Ricci = 0 <=> flat) = {maxRs:.2e}  -> slice flat: {maxRs < 1e-9}")
v_up = sp.Matrix([u_up[1] / u_up[0], u_up[2] / u_up[0], u_up[3] / u_up[0]])
v_lo = h * v_up
print("   v^i =", [sp.simplify(c_) for c_ in v_up], ";  v_i + g_ti =", [sp.simplify(v_lo[i_] + g[0, i_ + 1]) for i_ in range(3)])
sqh = sp.sqrt(h.det())
curl = sp.Matrix([sum(sp.LeviCivita(i_, j_, k_) * sp.diff(v_lo[k_], Xs[j_]) for j_ in range(3) for k_ in range(3)) for i_ in range(3)]) / sqh
half_curl_a = [sp.simplify(sp.diff(c_ / 2, a).subs(a, 0)) for c_ in curl]       # first order in a
print("   d/da [ (1/2) curl v ]^i at a = 0  (coordinate components r, theta, phi):", half_curl_a)
w0 = sp.Matrix([c_ * a for c_ in half_curl_a])
h0 = h.subs(a, 0)
mag2 = sp.simplify((w0.T * h0 * w0)[0])
lt_mag2 = (M * a / r**3)**2 * (1 + 3 * sp.cos(th)**2)       # |J/r^3 (3(J.rhat)rhat - J)|^2, J = M a zhat
ratio = sp.simplify(sp.sqrt(mag2 / lt_mag2))
print("   |(1/2) curl v| / |(G/c^2 r^3)(3(J.rhat)rhat - J)| to first order in a =", ratio)
r_hat_comp = sp.simplify(w0[0] * sp.sqrt(h0[0, 0]))
th_hat_comp = sp.simplify(w0[1] * sp.sqrt(h0[1, 1]))
print("   orthonormal components of (1/2) curl v at O(a): r-hat =", r_hat_comp, ", theta-hat =", th_hat_comp)
print("   LT dipole (J = M a zhat) components: r-hat =", sp.simplify(2 * M * a * sp.cos(th) / r**3), ", theta-hat =", sp.simplify(M * a * sp.sin(th) / r**3))

print("\nSUMMARY:", "all gates pass" if not fails else f"FAILED: {fails}")
