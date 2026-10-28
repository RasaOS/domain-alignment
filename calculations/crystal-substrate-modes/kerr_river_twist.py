"""crystal-substrate-modes, Q-B addendum (item #12): the Hamilton-Lisle Kerr twist zeta.

Definitions (Hamilton & Lisle, gr-qc/0411060, as sourced in the crew file R1-literature-G7-A3.md):
  Doran-Cartesian x = R sin(th) cos(ph), y = R sin(th) sin(ph), z = r cos(th), flat background eta = diag(-1,1,1,1)
  R^2 = r^2 + a^2,  rho^2 = r^2 + a^2 z^2 / r^2,  beta = sqrt(2 M r) / R          (eq 24, 29; Q = 0)
  alpha_mu = (1, a y/R^2, -a x/R^2, 0)                                           (eq 32)
  beta^mu  = (beta R/rho) (0, -x r/(R rho), -y r/(R rho), -z R/(r rho))           (eq 31)
  e_m^mu   = delta_m^mu + alpha_m beta^mu                                         (eq 36)
  Gamma_kmn = -d omega_km / dx^n,  omega_km = alpha_k beta_m - alpha_m beta_k + eps_0kmi zeta^i   (eq 71, 72)
  zeta^i = (0, 0, 0, zeta),  zeta = a int_r^inf beta dr / R^2                     (eq 73)
  beta_i = -d psi / dx^i,  psi = -int_r^inf beta dr                               (eq 76)
G = c = 1.  Gates T0-T5 pre-registered in README.md (Q-B addendum).
No projector or allowed-mode set appears: this topic has no selection context.
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad

rng = np.random.default_rng(20261027)
TOL = 1e-9
fails = []


def gate(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(name)


x, y, z, r, M, a = sp.symbols('x y z r M a', real=True)
t = sp.Symbol('t', real=True)
Xc = [t, x, y, z]
R2 = r**2 + a**2
R = sp.sqrt(R2)
rho = sp.sqrt(r**2 + a**2 * z**2 / r**2)
beta = sp.sqrt(2 * M * r) / R

# r(x, y, z) is defined implicitly by the oblate-spheroid relation F = 0; its gradient by implicit differentiation
Fimp = (x**2 + y**2) / R2 + z**2 / r**2 - 1
dr = {xi: sp.simplify(-sp.diff(Fimp, xi) / sp.diff(Fimp, r)) for xi in (x, y, z)}
dr[t] = sp.Integer(0)
s_ = x**2 + y**2 + z**2
r_explicit = sp.sqrt(((s_ - a**2) + sp.sqrt((s_ - a**2)**2 + 4 * a**2 * z**2)) / 2)
f_r = sp.lambdify((x, y, z, a), r_explicit, 'numpy')


def D(expr, xi):
    """total partial derivative d/dxi with r = r(x, y, z)."""
    return sp.diff(expr, xi) + sp.diff(expr, r) * dr[xi]


def rand_point():
    Mv = 10 ** rng.uniform(-0.3, 0.3)
    av = Mv * rng.uniform(-0.95, 0.95)
    rv = Mv * 10 ** rng.uniform(0.0, 1.3)
    th = rng.uniform(0.2, np.pi - 0.2)
    ph = rng.uniform(0, 2 * np.pi)
    Rv = np.sqrt(rv**2 + av**2)
    return dict(x=Rv * np.sin(th) * np.cos(ph), y=Rv * np.sin(th) * np.sin(ph), z=rv * np.cos(th), r=rv, M=Mv, a=av, th=th, ph=ph)


# check the implicit gradient against the explicit r(x, y, z) by finite differences
mx = 0.0
f_dr = sp.lambdify((x, y, z, r, a), [dr[x], dr[y], dr[z]], 'numpy')
for _ in range(10):
    p = rand_point()
    h = 1e-6
    num = [(f_r(p['x'] + h * (i == 0), p['y'] + h * (i == 1), p['z'] + h * (i == 2), p['a'])
            - f_r(p['x'] - h * (i == 0), p['y'] - h * (i == 1), p['z'] - h * (i == 2), p['a'])) / (2 * h) for i in range(3)]
    an = f_dr(p['x'], p['y'], p['z'], p['r'], p['a'])
    mx = max(mx, max(abs(np.array(num) - np.array(an))))
    assert abs(f_r(p['x'], p['y'], p['z'], p['a']) - p['r']) < 1e-10
print("grad r (implicit):", [dr[x], dr[y], dr[z]])
gate("pre: implicit grad r matches central differences of explicit r(x,y,z)", mx < 1e-7, f"max diff={mx:.1e}")

eta = sp.diag(-1, 1, 1, 1)
alpha_lo = sp.Matrix([1, a * y / R2, -a * x / R2, 0])
beta_up = (beta * R / rho) * sp.Matrix([0, -x * r / (R * rho), -y * r / (R * rho), -z * R / (r * rho)])
beta_lo = eta * beta_up
E = sp.Matrix(4, 4, lambda m, mu: sp.KroneckerDelta(m, mu) + alpha_lo[m] * beta_up[mu])   # E[m, mu] = e_m^mu
ginv = E.T * eta.inv() * E                                                      # g^{mu nu} = eta^{mn} e_m^mu e_n^nu

# ================= T1 =================
print("\n== T1: velocity is a gradient ==")
# residuals vanish only on the constraint surface F = 0: impose it by the spheroidal parametrisation
rq, thq, phq, Mq, aq = sp.symbols('r_q theta_q phi_q M_q a_q', positive=True)
on_surf = {x: sp.sqrt(rq**2 + aq**2) * sp.sin(thq) * sp.cos(phq), y: sp.sqrt(rq**2 + aq**2) * sp.sin(thq) * sp.sin(phq),
           z: rq * sp.cos(thq), r: rq, M: Mq, a: aq}
res1 = [beta_lo[i] + beta * dr[Xc[i]] for i in (1, 2, 3)]
res1s = [sp.simplify(e.subs(on_surf, simultaneous=True)) for e in res1]
curl = [D(beta_lo[3], y) - D(beta_lo[2], z), D(beta_lo[1], z) - D(beta_lo[3], x), D(beta_lo[2], x) - D(beta_lo[1], y)]
curls = [sp.simplify(e.subs(on_surf, simultaneous=True)) for e in curl]
f_chk = sp.lambdify((x, y, z, r, M, a), res1 + curl + [beta_lo[1], beta_lo[2], beta_lo[3]], 'numpy')
mx1 = 0.0
for _ in range(20):
    p = rand_point()
    vals = np.array(f_chk(p['x'], p['y'], p['z'], p['r'], p['M'], p['a']), dtype=float)
    mx1 = max(mx1, np.abs(vals[:6]).max() / np.abs(vals[6:]).max())
print(f"   on-surface symbolic residuals: grad {res1s}, curl {curls};  numeric max rel (20 points) = {mx1:.1e}")
gate("T1a beta_i = -d psi/dx^i with d psi/dr = beta (eq 76), on the spheroid surface", all(e == 0 for e in res1s) and mx1 < TOL)
gate("T1b flat-background curl of beta is 0", all(e == 0 for e in curls) and mx1 < TOL)

# ================= T0 =================
print("\n== T0: eq-36 vierbein metric = Doran metric ==")
f_ginv = sp.lambdify((x, y, z, r, M, a), ginv, 'numpy')
rr, th_, ph_ = sp.symbols('rr th ph', real=True)
rh_s = sp.sqrt(rr**2 + a**2 * sp.cos(th_)**2)
R_s = sp.sqrt(rr**2 + a**2)
one = sp.Matrix([[sp.sqrt(2 * M * rr) / rh_s, rh_s / R_s, 0, -(sp.sqrt(2 * M * rr) / rh_s) * a * sp.sin(th_)**2]])
g_doran = sp.diag(-1, 0, rh_s**2, R_s**2 * sp.sin(th_)**2) + one.T * one     # QB0-validated form
f_gd = sp.lambdify((rr, th_, M, a), g_doran, 'numpy')
cart = sp.Matrix([t, R_s * sp.sin(th_) * sp.cos(ph_), R_s * sp.sin(th_) * sp.sin(ph_), rr * sp.cos(th_)])
J = cart.jacobian([t, rr, th_, ph_])
f_J = sp.lambdify((rr, th_, ph_, a), J, 'numpy')
mx0 = 0.0
for _ in range(12):
    p = rand_point()
    gc = np.linalg.inv(np.array(f_ginv(p['x'], p['y'], p['z'], p['r'], p['M'], p['a']), dtype=float))
    Jn = np.array(f_J(p['r'], p['th'], p['ph'], p['a']), dtype=float)
    gs = Jn.T @ gc @ Jn
    mx0 = max(mx0, np.abs(gs - np.array(f_gd(p['r'], p['th'], p['M'], p['a']), dtype=float)).max())
gate("T0 vierbein metric pulled back to (t, r, theta, phi) equals the Doran metric", mx0 < TOL, f"max diff={mx0:.2e}")

# ================= T2: eq 71-73 =================
print("\n== T2: tetrad connection vs -d omega / dx ==")
dginv = [[[D(ginv[m, n], Xc[l]) for l in range(4)] for n in range(4)] for m in range(4)]
f_dginv = sp.lambdify((x, y, z, r, M, a), dginv, 'numpy')   # g_mn and d g_mn are formed numerically: d g = -g (d g^-1) g
f_E = sp.lambdify((x, y, z, r, M, a), E, 'numpy')
dE = [[[D(E[m, mu], Xc[l]) for l in range(4)] for mu in range(4)] for m in range(4)]
f_dE = sp.lambdify((x, y, z, r, M, a), dE, 'numpy')
zeta_grad = [sp.Integer(0)] + [-(a * beta / R2) * dr[xi] for xi in (x, y, z)]       # d zeta/dx^n from eq 73


def omega_grad(seps):
    """d omega_km / dx^n as nested list [k][m][n]."""
    out = [[[None] * 4 for _ in range(4)] for _ in range(4)]
    for k in range(4):
        for m in range(4):
            for n in range(4):
                val = D(alpha_lo[k] * beta_lo[m] - alpha_lo[m] * beta_lo[k], Xc[n])
                if (k, m) == (1, 2):
                    val += seps * zeta_grad[n]
                if (k, m) == (2, 1):
                    val -= seps * zeta_grad[n]
                out[k][m][n] = val
    return out


f_om = {s: sp.lambdify((x, y, z, r, M, a), omega_grad(s), 'numpy') for s in (1, -1)}
pts = [rand_point() for _ in range(12)]
best = {}
anti = 0.0
for p in pts:
    args = (p['x'], p['y'], p['z'], p['r'], p['M'], p['a'])
    gi = np.array(f_ginv(*args), dtype=float)
    g = np.linalg.inv(gi)
    dgi = np.array(f_dginv(*args), dtype=float)          # [m][n][l] = d_l g^mn
    dgn = -np.einsum('ma,abl,bn->mnl', g, dgi, g)         # [m][n][l] = d_l g_mn
    Chr = 0.5 * (np.einsum('ad,dbc->abc', gi, np.transpose(dgn, (0, 1, 2)))
                 + np.einsum('ad,dcb->abc', gi, dgn) - np.einsum('ad,bcd->abc', gi, dgn))
    # Chr[a][b][c] = Gamma^a_{bc} = 1/2 g^{ad}(d_c g_db + d_b g_dc - d_d g_bc)
    En = np.array(f_E(*args), dtype=float)
    dEn = np.array(f_dE(*args), dtype=float)              # [m][mu][l] = d_l e_m^mu
    # nabla_lam e_m^nu = d_lam e_m^nu + Gamma^nu_{lam sig} e_m^sig
    nab = np.einsum('mnl->mln', dEn) + np.einsum('nls,ms->mln', Chr, En)   # [m][lam][nu]
    # Gamma_kmn = g_{nu rho} e_k^rho e_n^lam nabla_lam e_m^nu
    Gam = np.einsum('vr,kr,nl,mlv->kmn', g, En, En, nab)
    anti = max(anti, np.abs(Gam + np.transpose(Gam, (1, 0, 2))).max())
    for s in (1, -1):
        om = np.array(f_om[s](*args), dtype=float)       # [k][m][n] coordinate derivative
        om_dir = np.einsum('kml,nl->kmn', om, En)         # derivative along e_n
        for sign in (1, -1):
            for kind, O in (("coord", om), ("tetrad", om_dir)):
                key = (s, sign, kind)
                best[key] = max(best.get(key, 0.0), np.abs(Gam - sign * (-O)).max() / max(1e-300, np.abs(Gam).max()))
gate("T2-pre tetrad connection antisymmetric in (k, m) (metric compatibility)", anti < TOL, f"max={anti:.1e}")
print("   max rel |Gamma_kmn - sign*(-d omega_km/dx^n)| over 12 points, by convention (eps_0123 sign, overall sign, derivative):")
for key, val in sorted(best.items(), key=lambda kv: kv[1]):
    print(f"     eps_0123={key[0]:+d} sign={key[1]:+d} d/dx^n along {key[2]:6s}: {val:.3e}")
match = [k_ for k_, v_ in best.items() if v_ < TOL]
gate("T2 eq 71-73 reproduced in at least one convention", len(match) > 0, f"matching conventions={match}")

# ================= T3: far field =================
print("\n== T3: zeta far field ==")
u_ = sp.symbols('u', positive=True)  # u = 1/r'
Mp, ap, rp = sp.symbols('M_p a_p r_p', positive=True)
integrand = (sp.sqrt(2 * Mp * rp) / (rp**2 + ap**2)**sp.Rational(3, 2))
ser_int = sp.series(integrand.subs(rp, 1 / u_), u_, 0, 8).removeO()          # in powers of u = 1/r'
# int_r^inf f(r') dr' = int_0^{1/r} f(1/u) u^-2 du
zeta_ser = sp.simplify(ap * sp.integrate(sp.expand(ser_int / u_**2), (u_, 0, 1 / rp)))
print("   zeta(r) series =", sp.expand(zeta_ser))
lead_ = sp.limit(zeta_ser * rp**sp.Rational(3, 2), rp, sp.oo)
gate("T3a leading term zeta ~ (2/3) a sqrt(2M) r^(-3/2)", sp.simplify(lead_ - sp.Rational(2, 3) * ap * sp.sqrt(2 * Mp)) == 0, f"lead coeff={lead_}")
f_int = sp.lambdify((rp, Mp, ap), integrand, 'numpy')
f_ser = sp.lambdify((rp, Mp, ap), zeta_ser, 'numpy')
print("   r/M     zeta(quad)            series              (2/3)a sqrt(2M) r^-1.5   (M = 1, a = 0.7)")
ok3 = True
for rv in [10.0, 30.0, 100.0, 1000.0]:
    zq, _ = quad(lambda q: f_int(q, 1.0, 0.7), rv, np.inf, epsabs=0, epsrel=1e-13)
    zq *= 0.7
    zs = f_ser(rv, 1.0, 0.7)
    zl = (2 / 3) * 0.7 * np.sqrt(2) * rv**-1.5
    print(f"   {rv:7.0f}  {zq:.15e}  {zs:.15e}  {zl:.15e}")
    if rv >= 100:
        ok3 &= abs(zs - zq) / zq < TOL
gate("T3b series matches quadrature of eq 73 at r >= 100 M (rel < 1e-9)", ok3)

# ================= T4: I1 vs I2 =================
print("\n== T4: I1 vs I2 ==")
print("   flat-background (1/2) curl v = 0 (T1b)  ->  I2: w - (1/2)curl v = w  ->  I1 and I2 coincide, w = zeta z-hat")
f_zg = sp.lambdify((x, y, z, r, M, a), zeta_grad, 'numpy')
gate("T4 zeta != (1/2) curl v (= 0) at every sampled point with a != 0 (zeta > 0 there)",
     all(quad(lambda q: np.sqrt(2 * p['M'] * q) / (q**2 + p['a']**2)**1.5, p['r'], np.inf)[0] * abs(p['a']) > 0 for p in pts))

# ================= T5: micropolar spin balance =================
print("\n== T5 (exploratory): steady micropolar spin balance, l = 0, w = zeta z-hat, flat derivatives ==")
zg = zeta_grad[1:]
F1 = sum(beta_up[i + 1] * zg[i] for i in range(3))                       # (v.grad) zeta  (z-component only)
lap = sum(D(zg[i], Xc[i + 1]) for i in range(3))                        # laplacian of zeta
graddiv = [D(zg[2], Xc[i + 1]) for i in range(3)]                       # grad (d_z zeta)
f_F = sp.lambdify((x, y, z, r, M, a), [F1, lap, graddiv[0], graddiv[1], graddiv[2]], 'numpy')
rows = []
for _ in range(40):
    p = rand_point()
    args = (p['x'], p['y'], p['z'], p['r'], p['M'], p['a'])
    F1v, lapv, gx, gy, gz = [float(q_) for q_ in f_F(*args)]
    zv = p['a'] * quad(lambda q: np.sqrt(2 * p['M'] * q) / (q**2 + p['a']**2)**1.5, p['r'], np.inf, epsrel=1e-13)[0]
    # unknowns c = (rho j, gamma_v, alpha_v+beta_v, kappa_v):  rho j (v.grad)w - gamma lap w - (al+be) grad div w + 2 kappa w = 0
    rows.append([0.0, 0.0, -gx, 0.0])
    rows.append([0.0, 0.0, -gy, 0.0])
    rows.append([F1v, -lapv, -gz, 2 * zv])
A = np.array(rows)
A /= np.linalg.norm(A, axis=0, keepdims=True)
sv = np.linalg.svd(A, compute_uv=False)
print("   column-normalised singular values:", np.array2string(sv, precision=3))
_, _, Vt = np.linalg.svd(A)
null = Vt[-1]
print("   least-singular direction (rho j, gamma_v, alpha_v+beta_v, kappa_v) [normalised columns]:", np.array2string(null, precision=4))
print(f"   [INFO] T5: smallest singular value {sv[-1]:.3e}; null space {'nontrivial' if sv[-1] < 1e-8 else 'trivial: only all-zero coefficients'}")
lapz = sp.lambdify((x, y, z, r, M, a), lap, 'numpy')
print("   [INFO] laplacian of zeta at 3 points:", [f"{float(lapz(p['x'], p['y'], p['z'], p['r'], p['M'], p['a'])):.3e}" for p in pts[:3]])

print("\nNOT RUN: H-L eq 77-79 frame dragging from gradients of omega (equation text not sourced).")
print("\nSUMMARY:", "all gates pass" if not fails else f"FAILED: {fails}")
