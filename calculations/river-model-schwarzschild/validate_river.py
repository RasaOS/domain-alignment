"""Validator for river-model-schwarzschild (crew crystal-spacetime, item #5, R1).

Independent route to river_model.py, pre-registered in README.md
("Independent reproduction"):
  - Cartesian coordinates (t, x, y, z); no spherical metric, no pullback.
  - Curvature of the PG metric by nested central finite differences of the
    metric at 60-digit precision (mpmath), not by symbolic simplification.
  - Curvature of the conformal (continuity-consistent) metric by the
    closed-form identity  R~ = -6 Omega^-3 box Omega  (g~ = Omega^2 g, R[g] = 0).
  - Free fall by numerical geodesic integration vs the closed-form r(tau).
  - FRW by the symbolic Cartesian river metric v^i = H(t) x^i, compared to
    coordinate-invariant flat-FRW values.
Signature (-,+,+,+).  No projector, no allowed-mode set: no selection context.
"""
import itertools
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

mp.mp.dps = 60
FD_TOL = mp.mpf('1e-15')
ODE_TOL = 1e-8
H1, H2 = mp.mpf('1e-20'), mp.mpf('1e-12')   # inner (metric) and outer (Christoffel) steps
fails = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(name)


# ---------- numerical (mpmath) curvature by finite differences ----------
def pg_metric(GM, c, conf=None):
    """Cartesian PG metric: g_tt = -c^2 + v^2, g_ti = -v_i, g_ij = delta_ij,
    v_i = -sqrt(2GM/r) x_i/r.  conf(r) multiplies the whole metric if given."""
    def g(X):
        x = X[1:]
        r = mp.sqrt(sum(xi**2 for xi in x))
        v = [-mp.sqrt(2 * GM / r) * xi / r for xi in x]
        m = mp.zeros(4, 4)
        m[0, 0] = -c**2 + sum(vi**2 for vi in v)
        for i in range(3):
            m[0, i + 1] = m[i + 1, 0] = -v[i]
            m[i + 1, i + 1] = 1
        return m * conf(r) if conf else m
    return g


def shift(X, k, h):
    Y = list(X)
    Y[k] += h
    return Y


def dmetric(g, X, h=H1):
    return [(g(shift(X, k, h)) - g(shift(X, k, -h))) / (2 * h) for k in range(4)]


def christoffel_num(g, X):
    gi = g(X) ** -1
    dg = dmetric(g, X)
    return [[[sum(gi[a, d] * (dg[cc][d, b] + dg[b][d, cc] - dg[d][b, cc]) for d in range(4)) / 2
              for cc in range(4)] for b in range(4)] for a in range(4)]


def riemann_num(g, X):
    """R^a_{bcd} = d_c Gam^a_{db} - d_d Gam^a_{cb} + Gam^a_{ce} Gam^e_{db} - Gam^a_{de} Gam^e_{cb}."""
    Gam = christoffel_num(g, X)
    dG = []
    for k in range(4):
        Gp, Gm = christoffel_num(g, shift(X, k, H2)), christoffel_num(g, shift(X, k, -H2))
        dG.append([[[(Gp[a][b][cc] - Gm[a][b][cc]) / (2 * H2) for cc in range(4)]
                    for b in range(4)] for a in range(4)])
    R = {}
    for a, b, cc, d in itertools.product(range(4), repeat=4):
        R[a, b, cc, d] = (dG[cc][a][d][b] - dG[d][a][cc][b]
                          + sum(Gam[a][cc][e] * Gam[e][d][b] - Gam[a][d][e] * Gam[e][cc][b] for e in range(4)))
    return R


def ricci_num(R):
    return mp.matrix([[sum(R[a, b, a, d] for a in range(4)) for d in range(4)] for b in range(4)])


def kretschmann_num(R, gm):
    """K = R_{abcd} R^{abcd}: lower the first index, then raise all four one at a time."""
    gi = gm ** -1
    low = {k: sum(gm[k[0], e] * R[e, k[1], k[2], k[3]] for e in range(4)) for k in R}   # R_{abcd}
    T = dict(low)
    for slot in range(4):
        T = {k: sum(gi[k[slot], e] * T[k[:slot] + (e,) + k[slot + 1:]] for e in range(4)) for k in T}
    return sum(low[k] * T[k] for k in low)


points = [[mp.mpf(0), mp.mpf('3.1'), mp.mpf('-1.7'), mp.mpf('2.3')],
          [mp.mpf('0.4'), mp.mpf('0.9'), mp.mpf('1.3'), mp.mpf('-0.6')],    # inside r_s for GM=1,c=1
          [mp.mpf(0), mp.mpf('-7.0'), mp.mpf('2.0'), mp.mpf('5.5')]]
params = [(mp.mpf(1), mp.mpf(1)), (mp.mpf('1.3'), mp.mpf('1.7'))]

print("== V1: Cartesian PG is vacuum with Schwarzschild curvature (finite differences, 60 digits) ==")
print("   point (t,x,y,z)            GM    c     r       max|Ric|      K_FD                  48GM^2/(c^4 r^6)      rel")
for GM, c in params:
    g = pg_metric(GM, c)
    for X in points:
        r = mp.sqrt(sum(xi**2 for xi in X[1:]))
        R = riemann_num(g, X)
        Ric = ricci_num(R)
        ricmax = max(abs(Ric[i, j]) for i in range(4) for j in range(4))
        K = kretschmann_num(R, g(X))
        K0 = 48 * GM**2 / (c**4 * r**6)
        rel = abs(K - K0) / K0
        print(f"   {[float(xi) for xi in X]}  {float(GM):.1f}  {float(c):.1f}  {float(r):.4f}  "
              f"{mp.nstr(ricmax, 3):>10}  {mp.nstr(K, 18):>20}  {mp.nstr(K0, 18):>20}  {mp.nstr(rel, 3)}")
        check(f"V1 GM={float(GM)} c={float(c)} r={float(r):.3f}: Ric=0 and K=48G^2M^2/(c^4r^6)",
              ricmax / K0 < FD_TOL and rel < FD_TOL)

print("   ds^2 equality, PG vs Schwarzschild, displacement mapped by dT = dt + v/(c^2-v^2) dr:")
mp.mp.dps = 30
rng = np.random.default_rng(20261026)
for GM, c in params:
    rs = 2 * GM / c**2
    worst = mp.mpf(0)
    for _ in range(20):
        x = [mp.mpf(float(u)) for u in rng.uniform(-6, 6, 3)]
        r = mp.sqrt(sum(xi**2 for xi in x))
        if r < 1.2 * rs:
            continue
        dX = [mp.mpf(float(u)) for u in rng.normal(size=4)]
        v = -mp.sqrt(2 * GM / r)
        gpg = pg_metric(GM, c)([0] + x)
        ds_pg = sum(gpg[a, b] * dX[a] * dX[b] for a in range(4) for b in range(4))
        dr = sum(x[i] * dX[i + 1] for i in range(3)) / r
        dT = dX[0] + v / (c**2 - v**2) * dr
        f = 1 - rs / r
        dx2 = sum(d**2 for d in dX[1:])
        ds_s = -f * c**2 * dT**2 + dr**2 / f + (dx2 - dr**2)          # r^2 dOmega^2 = |dx|^2 - dr^2
        worst = max(worst, abs(ds_pg - ds_s) / (abs(ds_s) + abs(dx2)))
    print(f"   GM={float(GM)} c={float(c)}: max rel |ds2_PG - ds2_Schw| over samples = {mp.nstr(worst, 3)}")
    check(f"V1 ds^2 equality GM={float(GM)} c={float(c)}", worst < mp.mpf('1e-25'))
mp.mp.dps = 60

# ---------- V2: continuity and the conformal metric ----------
print("\n== V2: continuity in Cartesian and the conformal (rho ~ r^-3/2) metric ==")
t, x, y, z = sp.symbols('t x y z', real=True)
G_, M_, c_ = sp.symbols('G M c', positive=True)
Xs = [t, x, y, z]
rr = sp.sqrt(x**2 + y**2 + z**2)
vvec = [-sp.sqrt(2 * G_ * M_ / rr) * q / rr for q in (x, y, z)]
for label, rho in (("rho = 1", sp.Integer(1)), ("rho = r^(-3/2)", rr**sp.Rational(-3, 2))):
    div = sp.simplify(sum(sp.diff(rho * vvec[i], Xs[i + 1]) for i in range(3)) / rho)
    print(f"   {label}: div(rho v)/rho = {div}")
    if label == "rho = 1":
        check("V2a constant rho fails continuity (div != 0)", div != 0)
    else:
        check("V2b rho = r^(-3/2) satisfies continuity (div = 0)", div == 0)

g_pg = sp.Matrix(4, 4, lambda a, b: 0)
g_pg[0, 0] = -c_**2 + sum(q**2 for q in vvec)
for i in range(3):
    g_pg[0, i + 1] = g_pg[i + 1, 0] = -vvec[i]
    g_pg[i + 1, i + 1] = 1
# ADM form: lapse c, flat spatial slices => inverse g^tt = -1/c^2, g^ti = -v^i/c^2, g^ij = delta - v^i v^j/c^2,
# det = -c^2.  Both verified exactly rather than assumed.
gin = sp.Matrix(4, 4, lambda a, b: 0)
gin[0, 0] = -1 / c_**2
for i in range(3):
    gin[0, i + 1] = gin[i + 1, 0] = -vvec[i] / c_**2
    for j in range(3):
        gin[i + 1, j + 1] = sp.KroneckerDelta(i, j) - vvec[i] * vvec[j] / c_**2
idres = (gin * g_pg - sp.eye(4)).applyfunc(sp.simplify)
detg = sp.simplify(sp.expand(g_pg.det(method='berkowitz')))
check("V2c0 ADM inverse and det = -c^2 verified", idres == sp.zeros(4, 4) and sp.simplify(detg + c_**2) == 0, f"det={detg}")
Om = rr**sp.Rational(-3, 4)                       # Omega^2 = rho/c_s with rho = r^-3/2 (C1 = 1), c_s = c const
sq = c_                                           # sqrt(-det g)
boxexpr = sum(sp.diff(sq * gin[m, n] * sp.diff(Om, Xs[n]), Xs[m]) for m in range(4) for n in range(4)) / sq
Rconf = -6 * boxexpr / Om**3
r_ = sp.Symbol('r', positive=True)
Rconf_r = sp.simplify(Rconf.subs({y: 0, z: 0}).subs(x, r_))
record = 9 * (6 * G_ * M_ + c_**2 * r_) / (8 * c_**2 * r_**sp.Rational(3, 2))
print(f"   Ricci scalar by conformal identity, on the x-axis: {Rconf_r}")
print(f"   record's value: {record}")
check("V2c conformal identity reproduces the record's Ricci scalar exactly", sp.simplify(Rconf_r - record) == 0)
# isotropy: the same value off-axis
off = sp.nsimplify(sp.simplify(Rconf.subs({x: 1, y: 2, z: 2}) - record.subs(r_, 3)))
check("V2c' same value off-axis (x,y,z) = (1,2,2)", off == 0, f"residual={off}")
# finite-difference cross-check of the conformal metric's Ricci scalar
for GM, c in params:
    gc = pg_metric(GM, c, conf=lambda r: r ** mp.mpf(-1.5))
    X = points[0]
    r = mp.sqrt(sum(xi**2 for xi in X[1:]))
    R = riemann_num(gc, X)
    Ric = ricci_num(R)
    gi = gc(X) ** -1
    Rs = sum(gi[a, b] * Ric[a, b] for a in range(4) for b in range(4))
    R0 = 9 * (6 * GM + c**2 * r) / (8 * c**2 * r**mp.mpf(1.5))
    rel = abs(Rs - R0) / abs(R0)
    print(f"   FD Ricci scalar GM={float(GM)} c={float(c)} r={float(r):.4f}: {mp.nstr(Rs, 20)} vs {mp.nstr(R0, 20)}  rel {mp.nstr(rel, 3)}")
    check(f"V2d FD Ricci scalar of r^-3/2 g_PG matches (GM={float(GM)}, c={float(c)}), nonzero", rel < FD_TOL and abs(Rs) > 0)

# ---------- V3: horizon ----------
print("\n== V3: horizon by root-finding g_tt along a ray ==")
for GM, c in params:
    g = pg_metric(GM, c)
    n = [mp.mpf(2) / 3, mp.mpf(-1) / 3, mp.mpf(2) / 3]
    root = mp.findroot(lambda s: g([0] + [s * q for q in n])[0, 0], mp.mpf('0.7') * 2 * GM / c**2 + mp.mpf('0.1'))
    rel = abs(root - 2 * GM / c**2) / (2 * GM / c**2)
    vmag = mp.sqrt(2 * GM / root)
    print(f"   GM={float(GM)} c={float(c)}: g_tt root r = {mp.nstr(root, 25)}  2GM/c^2 = {mp.nstr(2 * GM / c**2, 25)}  |v|/c there = {mp.nstr(vmag / c, 20)}")
    check(f"V3 GM={float(GM)} c={float(c)} horizon at 2GM/c^2 where |v| = c", rel < FD_TOL and abs(vmag / c - 1) < FD_TOL)

# ---------- V4: river acceleration and geodesic free fall ----------
print("\n== V4: convective acceleration (vector form) and geodesic free fall ==")
conv = [sp.simplify(sum(vvec[j] * sp.diff(vvec[i], Xs[j + 1]) for j in range(3)) + G_ * M_ * Xs[i + 1] / rr**3)
        for i in range(3)]
check("V4a (v.grad)v + GM x/r^3 = 0 componentwise", all(q == 0 for q in conv), f"residual={conv}")


def christoffel_sym(g, X, gi):
    return [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b]) - sp.diff(g[b, cc], X[d]))
                              for d in range(4)) / 2) for cc in range(4)] for b in range(4)] for a in range(4)]


g1 = g_pg.subs({G_: 1, M_: 1, c_: 1})
g1i = gin.subs({G_: 1, M_: 1, c_: 1})          # ADM inverse, verified in V2c0
Gam_s = [[[sum(g1i[a, d] * (sp.diff(g1[d, b], Xs[cc]) + sp.diff(g1[d, cc], Xs[b]) - sp.diff(g1[b, cc], Xs[d]))
            for d in range(4)) / 2 for cc in range(4)] for b in range(4)] for a in range(4)]
Gam_f = sp.lambdify(Xs, Gam_s, 'numpy')


def geo(tau, Y):
    X, U = Y[:4], Y[4:]
    Gm = np.array(Gam_f(*X), dtype=float)
    return np.concatenate([U, -np.einsum('abc,b,c->a', Gm, U, U)])


r0 = 10.0
n0 = np.array([0.6, -0.48, 0.64])
x0 = r0 * n0
v0 = -np.sqrt(2.0 / r0) * n0
sol = solve_ivp(geo, (0, 14.0), np.concatenate([[0.0], x0, [1.0], v0]), rtol=1e-12, atol=1e-14, dense_output=True)
print("   GM = c = 1, r0 = 10, river initial velocity; closed form r(tau) = (r0^(3/2) - (3/2) sqrt(2) tau)^(2/3)")
worst = 0.0
for tau in (2.0, 7.0, 12.0, 14.0):
    Y = sol.sol(tau)
    rn = np.linalg.norm(Y[1:4])
    rc = (r0**1.5 - 1.5 * np.sqrt(2.0) * tau) ** (2.0 / 3.0)
    dirdev = np.linalg.norm(Y[1:4] / rn - n0)
    worst = max(worst, abs(rn - rc) / rc, abs(Y[0] - tau) / tau, dirdev)
    print(f"   tau={tau:5.1f}  r_geo={rn:.14f}  r_closed={rc:.14f}  t-tau={Y[0] - tau:+.2e}  radial dev={dirdev:.1e}")
check("V4b geodesic from river data follows closed-form free fall, t = tau, stays radial", worst < ODE_TOL, f"worst rel={worst:.2e}")
tau_s = sp.Symbol('tau')
rcl = (sp.Symbol('r0', positive=True)**sp.Rational(3, 2) - sp.Rational(3, 2) * sp.sqrt(2 * G_ * M_) * tau_s)**sp.Rational(2, 3)
acc = sp.simplify(sp.diff(rcl, tau_s, 2) + G_ * M_ / rcl**2)
check("V4c closed-form r(tau) has d2r/dtau2 = -GM/r^2", acc == 0, f"residual={acc}")

# ---------- V5: radial null speeds ----------
print("\n== V5: radial null speeds as numerical roots of the null quadratic (GM = c = 1, r_s = 2) ==")
print("   r/r_s   w_out        w_in         v+c          v-c")
ok5 = True
for q in (0.25, 0.5, 1.0, 2.0, 4.0):
    r = 2 * q
    v = -np.sqrt(2.0 / r)
    # radial: g_tt + 2 g_tr w + g_rr w^2 = 0 with g_tt = -1 + v^2, g_tr = -v, g_rr = 1
    w = np.sort(np.roots([1.0, -2 * v, -1 + v**2]).real)
    ok5 &= abs(w[1] - (v + 1)) < 1e-12 and abs(w[0] - (v - 1)) < 1e-12
    print(f"   {q:5.2f}  {w[1]:+.9f}  {w[0]:+.9f}  {v + 1:+.9f}  {v - 1:+.9f}")
check("V5 roots are v +/- c; outgoing > 0 outside, 0 at, < 0 inside r_s", ok5)

# ---------- V6: FRW as the Hubble flow, Cartesian ----------
print("\n== V6: river metric v^i = H(t) x^i (Cartesian) vs flat-FRW invariants ==")
H = sp.Function('H')(t)
gF = sp.Matrix(4, 4, lambda a, b: 0)
vf = [H * x, H * y, H * z]
gF[0, 0] = -c_**2 + sum(q**2 for q in vf)
for i in range(3):
    gF[0, i + 1] = gF[i + 1, 0] = -vf[i]
    gF[i + 1, i + 1] = 1
gFi = sp.Matrix(4, 4, lambda a, b: 0)            # ADM inverse with v^i = H x^i, verified next
gFi[0, 0] = -1 / c_**2
for i in range(3):
    gFi[0, i + 1] = gFi[i + 1, 0] = -vf[i] / c_**2
    for j in range(3):
        gFi[i + 1, j + 1] = sp.KroneckerDelta(i, j) - vf[i] * vf[j] / c_**2
check("V6 ADM inverse of the FRW river metric verified", (gFi * gF - sp.eye(4)).applyfunc(sp.simplify) == sp.zeros(4, 4))
Gam = christoffel_sym(gF, Xs, gFi)


def ricci_sym(Gam, X):
    return sp.Matrix(4, 4, lambda b, d: sp.simplify(sum(
        sp.diff(Gam[a][d][b], X[a]) - sp.diff(Gam[a][a][b], X[d])
        + sum(Gam[a][a][e] * Gam[e][d][b] - Gam[a][d][e] * Gam[e][a][b] for e in range(4))
        for a in range(4))))


RicF = ricci_sym(Gam, Xs)
Rsc = sp.simplify(sum(gFi[a, b] * RicF[a, b] for a in range(4) for b in range(4)))
Hd = sp.diff(H, t)
check("V6a Ricci scalar = 6(H' + 2H^2)/c^2 (flat FRW: 6(a''/a + H^2)/c^2)", sp.simplify(Rsc - 6 * (Hd + 2 * H**2) / c_**2) == 0, f"R={Rsc}")
u = sp.Matrix([1] + vf)
Ein = RicF - Rsc * gF / 2
rho_eff = sp.simplify((u.T * Ein * u)[0])
check("V6b G_mn u^m u^n = 3H^2 along the flow (Friedmann)", sp.simplify(rho_eff - 3 * H**2) == 0, f"G(u,u)={rho_eff}")
check("V6c flow worldline u = (1, Hx) has g(u,u) = -c^2", sp.simplify((u.T * gF * u)[0] + c_**2) == 0)
H0 = sp.Symbol('H0', positive=True)
dS = sp.simplify((RicF - 3 * H**2 / c_**2 * gF).subs(H, H0).doit())
check("V6d constant H (de Sitter): R_mn = (3H^2/c^2) g_mn", dS == sp.zeros(4, 4), f"residual={dS.tolist()}")

print("\nSUMMARY:", "all checks pass" if not fails else f"FAILED: {fails}")
