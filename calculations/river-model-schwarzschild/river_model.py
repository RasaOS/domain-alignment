"""river-model-schwarzschild: is Schwarzschild flat space + a Newtonian inflow,
and is flat FRW the Hubble flow?  (crew crystal-spacetime, item #3, R1)

Gates G1-G6 are pre-registered in README.md.  Every symbolic gate prints its
residual, which must simplify to 0; every numerical gate prints the relative
error against a closed form, which must be < 1e-8.

Signature (-,+,+,+).  Symbols G, M, c kept explicit; r_s = 2GM/c^2.
No projector, no allowed-mode set: this topic has no selection context.
"""
import sympy as sp
import numpy as np
from scipy.integrate import quad, solve_ivp

TOL = 1e-8
fails = []


def gate(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def christoffel(g, X):
    n = len(X)
    gi = sp.simplify(g.inv())
    return [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b])
                                          - sp.diff(g[b, cc], X[d])) for d in range(n)) / 2)
              for cc in range(n)] for b in range(n)] for a in range(n)]


def riemann(Gam, X):
    # R^a_{bcd}
    n = len(X)
    R = [[[[0] * n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c_ in range(n):
                for d in range(n):
                    expr = (sp.diff(Gam[a][b][d], X[c_]) - sp.diff(Gam[a][b][c_], X[d])
                            + sum(Gam[a][c_][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][c_]
                                  for e in range(n)))
                    R[a][b][c_][d] = sp.simplify(expr)
    return R


def ricci(R, n):
    return sp.Matrix(n, n, lambda b, d: sp.simplify(sum(R[a][b][a][d] for a in range(n))))


def kretschmann(R, g, n):
    gi = sp.simplify(g.inv())
    # lower first index: R_{abcd}
    Rl = [[[[sp.simplify(sum(g[a, e] * R[e][b][c_][d] for e in range(n)))
             for d in range(n)] for c_ in range(n)] for b in range(n)] for a in range(n)]
    # raise all: R^{abcd} = g^{aa'} g^{bb'} g^{cc'} g^{dd'} R_{a'b'c'd'}; metrics here are block-diag in angles
    K = 0
    for a in range(n):
        for b in range(n):
            for c_ in range(n):
                for d in range(n):
                    if Rl[a][b][c_][d] == 0:
                        continue
                    up = 0
                    for a2 in range(n):
                        if gi[a, a2] == 0:
                            continue
                        for b2 in range(n):
                            if gi[b, b2] == 0:
                                continue
                            for c2 in range(n):
                                if gi[c_, c2] == 0:
                                    continue
                                for d2 in range(n):
                                    if gi[d, d2] == 0:
                                        continue
                                    up += gi[a, a2] * gi[b, b2] * gi[c_, c2] * gi[d, d2] * Rl[a2][b2][c2][d2]
                    K += Rl[a][b][c_][d] * up
    return sp.simplify(K)


def pullback(g_old, X_old, old_of_new, X_new):
    J = sp.Matrix([[sp.diff(o, x) for x in X_new] for o in old_of_new])
    g_at = g_old.subs(dict(zip(X_old, old_of_new)), simultaneous=True)
    return sp.simplify(J.T * g_at * J)


t, th, ph = sp.symbols('t theta phi', real=True)
r = sp.symbols('r', positive=True)
G, M, c = sp.symbols('G M c', positive=True)
rs = 2 * G * M / c**2
X = [t, r, th, ph]
v = -sp.sqrt(2 * G * M / r)          # river velocity (inflow)

g_PG = sp.Matrix([[-(c**2 - v**2), -v, 0, 0],
                  [-v, 1, 0, 0],
                  [0, 0, r**2, 0],
                  [0, 0, 0, r**2 * sp.sin(th)**2]])
print("PG metric ds^2 = -c^2 dt^2 + (dr - v dt)^2 + r^2 dOmega^2, v = -sqrt(2GM/r)")
print("g_PG =", g_PG.tolist())

# ---------- G1: PG = Schwarzschild ----------
print("\n== G1: PG = Schwarzschild ==")
T = sp.symbols('T', real=True)
f = 1 - rs / r
g_S = sp.diag(-f * c**2, 1 / f, r**2, r**2 * sp.sin(th)**2)   # coords (T, r, th, ph)
fprime = v / (c**2 - v**2)                                      # dT/dr at fixed t: T = t + int v/(c^2-v^2) dr
F = sp.Function('F')(r)
pb = pullback(g_S, [T, r, th, ph], [t + F, r, th, ph], X).subs(sp.Derivative(F, r), fprime)
res = sp.simplify(pb - g_PG)
gate("G1a Schwarzschild pulled back by T = t + int v/(c^2-v^2) dr equals g_PG", res == sp.zeros(4, 4), f"residual={res.tolist()}")
# closed form of the time shift (textbook, with c explicit): F(r) = -(1/c)[2 sqrt(r r_s) + r_s ln|(sqrt r - sqrt r_s)/(sqrt r + sqrt r_s)|]
Fcl = -(2 * sp.sqrt(r * rs) + rs * sp.log((sp.sqrt(r) - sp.sqrt(rs)) / (sp.sqrt(r) + sp.sqrt(rs)))) / c
dres = sp.simplify(sp.diff(Fcl, r) - fprime)
gate("G1b closed-form shift F(r) has F' = v/(c^2-v^2) (r > r_s branch)", dres == 0, f"residual={dres}")
Gam = christoffel(g_PG, X)
R = riemann(Gam, X)
Ric = ricci(R, 4)
gate("G1c Ricci(g_PG) = 0 (vacuum)", Ric == sp.zeros(4, 4), f"Ric={Ric.tolist()}")
K = kretschmann(R, g_PG, 4)
Kres = sp.simplify(K - 48 * G**2 * M**2 / (c**4 * r**6))
gate("G1d Kretschmann(g_PG) = 48 G^2 M^2 / (c^4 r^6)", Kres == 0, f"K={K}")

# ---------- G2: acoustic metric form ----------
print("\n== G2: acoustic (Unruh-Visser) form ==")
x, y, z = sp.symbols('x y z', real=True)
rc = sp.sqrt(x**2 + y**2 + z**2)
vc = (-sp.sqrt(2 * G * M / rc)) * sp.Matrix([x, y, z]) / rc     # v_i = v(r) x_i / r
cs = c
g_ac = sp.zeros(4, 4)
g_ac[0, 0] = -(cs**2 - (vc.T * vc)[0])
for i in range(3):
    g_ac[0, i + 1] = g_ac[i + 1, 0] = -vc[i]
    g_ac[i + 1, i + 1] = 1
# PG pulled back to Cartesian: (r,th,ph) as functions of (x,y,z)
thc = sp.acos(z / rc)
phc = sp.atan2(y, x)
pbc = pullback(g_PG, X, [t, rc, thc, phc], [t, x, y, z])
resc = sp.simplify(pbc - g_ac)
gate("G2a g_PG in Cartesian = acoustic metric with c_s = c, rho/c_s = 1", resc == sp.zeros(4, 4), f"residual={resc.tolist()}")
rho = sp.Function('rho')(r)
div_const = sp.simplify(sp.diff(r**2 * 1 * v, r) / r**2)
print("   continuity with rho = const: div(rho v) / rho =", div_const)
print(f"[INFO] G2b question: constant-rho PG flow satisfies continuity? {div_const == 0}")
sol = sp.dsolve(sp.Eq(sp.diff(r**2 * rho * v, r), 0), rho)
print("   continuity solution rho(r) =", sol.rhs)
C1 = sp.Symbol('C1')
rho_req = sp.simplify(sol.rhs)
ratio = sp.simplify(rho_req / r**sp.Rational(-3, 2))
gate("G2c continuity requires rho proportional to r^(-3/2)", sp.diff(ratio, r) == 0, f"rho*r^(3/2)={ratio}")
g_conf = sp.simplify(r**sp.Rational(-3, 2) * g_PG)          # acoustic metric with that rho (c_s = c const)
Ric_conf = ricci(riemann(christoffel(g_conf, X), X), 4)
Rs_conf = sp.simplify(sum(sp.simplify(g_conf.inv())[a, b] * Ric_conf[a, b] for a in range(4) for b in range(4)))
print("   Ricci scalar of (r^-3/2) g_PG =", Rs_conf)
print(f"[INFO] G2d question: acoustic metric with continuity-consistent rho is Ricci-flat? {Ric_conf == sp.zeros(4, 4)}")

# ---------- G3: horizon ----------
print("\n== G3: horizon ==")
roots = sp.solve(sp.Eq(g_PG[0, 0], 0), r)
print("   g_tt = -(c^2 - v^2) = 0 at r =", roots, "; |v| = c at r =", sp.solve(sp.Eq(v**2, c**2), r))
gate("G3 g_tt = 0 exactly at r = 2GM/c^2, where |v| = c", roots == [rs] and sp.solve(sp.Eq(v**2, c**2), r) == [rs])

# ---------- G4: river acceleration ----------
print("\n== G4: river acceleration and free fall ==")
acc = sp.simplify(sp.diff(v, t) + v * sp.diff(v, r))
gate("G4a Dv/Dt = d_t v + v d_r v = -GM/r^2 exactly", sp.simplify(acc + G * M / r**2) == 0, f"Dv/Dt={acc}")
u = [1, v, 0, 0]
norm = sp.simplify(sum(g_PG[a, b] * u[a] * u[b] for a in range(4) for b in range(4)))
gate("G4b river worldline u = (1, v, 0, 0) has g(u,u) = -c^2 (t is proper time)", sp.simplify(norm + c**2) == 0, f"g(u,u)={norm}")
dudtau = [0, v * sp.diff(v, r), 0, 0]
geo = [sp.simplify(dudtau[a] + sum(Gam[a][b][d] * u[b] * u[d] for b in range(4) for d in range(4))) for a in range(4)]
gate("G4c river worldline is a geodesic of g_PG", all(e == 0 for e in geo), f"residual={geo}")
# numerical: free-fall time r0 -> 0, closed form tau = (2/3) r0^(3/2) / sqrt(2GM)   (GM = 1, c = 1)
r0 = 10.0
tau_cl = (2.0 / 3.0) * r0**1.5 / np.sqrt(2.0)
tau_q, _ = quad(lambda rr: 1.0 / np.sqrt(2.0 / rr), 0.0, r0, epsabs=0, epsrel=1e-13)
# solve_ivp stops at r_f = 1e-3 r0 (steps would overshoot r = 0); closed form to r_f: (2/3)(r0^1.5 - r_f^1.5)/sqrt(2GM)
rf_ = 1e-3 * r0
tau_f_cl = (2.0 / 3.0) * (r0**1.5 - rf_**1.5) / np.sqrt(2.0)
ev = lambda tt, yy: yy[0] - rf_
ev.terminal = True
sol_ivp = solve_ivp(lambda tt, yy: [-np.sqrt(2.0 / yy[0])], [0, 2 * tau_cl], [r0], method='DOP853', events=ev, rtol=1e-13, atol=1e-15)
tau_ivp = sol_ivp.t_events[0][0]
e1, e2 = abs(tau_q - tau_cl) / tau_cl, abs(tau_ivp - tau_f_cl) / tau_f_cl
print(f"   free fall r0={r0} (GM=c=1): closed(0) {tau_cl:.15f}  quad(0) {tau_q:.15f}")
print(f"   to r_f={rf_}: closed {tau_f_cl:.15f}  solve_ivp {tau_ivp:.15f}")
gate("G4d free-fall time matches (2/3) r0^(3/2)/sqrt(2GM)", e1 < TOL and e2 < TOL, f"rel err quad={e1:.2e} ivp={e2:.2e}")

# ---------- G5: light-cone tipping ----------
print("\n== G5: radial light cones ==")
w = sp.symbols('w')
null = sp.solve(sp.Eq(g_PG[0, 0] + 2 * g_PG[0, 1] * w + g_PG[1, 1] * w**2, 0), w)
expect = {sp.simplify(v + c), sp.simplify(v - c)}
gate("G5a radial null speeds dr/dt = v +/- c", {sp.simplify(n_) for n_ in null} == expect, f"roots={null}")
out = sp.simplify(v + c)
print("   r/r_s   dr/dt_out/c   dr/dt_in/c   (GM = c = 1, r_s = 2)")
signs = []
for q in [0.25, 0.5, 1.0, 2.0, 4.0]:
    rv = q * 2.0
    o = float(out.subs({G: 1, M: 1, c: 1, r: rv}))
    i_ = float((v - c).subs({G: 1, M: 1, c: 1, r: rv}))
    signs.append((q, np.sign(round(o, 14))))
    print(f"   {q:5.2f}   {o:+.12f}   {i_:+.12f}")
gate("G5b outgoing speed > 0 outside, = 0 at, < 0 inside r_s",
     [s for _, s in signs] == [-1, -1, 0, 1, 1])
# numerical: ingoing ray from 2 r_s to r_s(1+eps): Schwarzschild time T diverges, PG time t stays finite
print("   ingoing ray from r = 2 r_s to r = r_s(1+eps), GM = c = 1:")
rs_n = 2.0
okT = True
for eps in [1e-2, 1e-4, 1e-6]:
    rf = rs_n * (1 + eps)
    T_cl = (2 * rs_n - rf) + rs_n * np.log((2 * rs_n - rs_n) / (rf - rs_n))
    T_q, _ = quad(lambda rr: 1.0 / (1 - rs_n / rr), rf, 2 * rs_n, epsabs=0, epsrel=1e-13, limit=200)
    t_q, _ = quad(lambda rr: 1.0 / (1 + np.sqrt(2.0 / rr)), rf, 2 * rs_n, epsabs=0, epsrel=1e-13)
    eT = abs(T_q - T_cl) / T_cl
    okT &= eT < TOL
    print(f"   eps={eps:.0e}  T_Schw closed={T_cl:.12f} quad={T_q:.12f} (rel {eT:.1e})   t_PG={t_q:.12f}")
t_cross, _ = quad(lambda rr: 1.0 / (1 + np.sqrt(2.0 / rr)), 0.5 * rs_n, 2 * rs_n, epsabs=0, epsrel=1e-13)
t_cross_cl = float(sp.integrate(1 / (1 + sp.sqrt(2 / r)), (r, sp.Rational(1), sp.Rational(4))))
e3 = abs(t_cross - t_cross_cl) / t_cross_cl
print(f"   PG coordinate time for ingoing light 2 r_s -> r_s/2: quad {t_cross:.12f}  sympy {t_cross_cl:.12f}")
gate("G5c Schwarzschild T matches closed log form; PG crossing of r_s finite and matches exact integral", okT and e3 < TOL)

# ---------- G6: FRW as Hubble flow ----------
print("\n== G6: flat FRW as Hubble flow ==")
a = sp.Function('a', positive=True)(t)
rcm, Rp = sp.symbols('r_c R', positive=True)
g_FRW = sp.diag(-c**2, a**2, a**2 * rcm**2, a**2 * rcm**2 * sp.sin(th)**2)   # coords (t, r_c, th, ph)
Hexpr = sp.diff(a, t) / a
pbF = pullback(g_FRW, [t, rcm, th, ph], [t, Rp / a, th, ph], [t, Rp, th, ph])
vH = Hexpr * Rp
g_riv = sp.Matrix([[-(c**2 - vH**2), -vH, 0, 0], [-vH, 1, 0, 0], [0, 0, Rp**2, 0], [0, 0, 0, Rp**2 * sp.sin(th)**2]])
resF = sp.simplify(pbF - g_riv)
gate("G6a flat FRW in proper radius R = a r_c equals -c^2dt^2 + (dR - H R dt)^2 + R^2 dOmega^2", resF == sp.zeros(4, 4), f"residual={resF.tolist()}")
accF = sp.simplify(sp.diff(vH, t) + vH * sp.diff(vH, Rp))
gate("G6b river acceleration D(HR)/Dt = (a''/a) R", sp.simplify(accF - sp.diff(a, t, 2) / a * Rp) == 0, f"Dv/Dt={accF}")
gate("G6c g_tt = 0 where |v| = c, i.e. R = c/H (Hubble sphere)",
     sp.simplify(g_riv[0, 0].subs(Rp, c / Hexpr)) == 0)
Hf = sp.Function('H')(t)
XF = [t, Rp, th, ph]
g_rivH = sp.Matrix([[-(c**2 - (Hf * Rp)**2), -Hf * Rp, 0, 0], [-Hf * Rp, 1, 0, 0], [0, 0, Rp**2, 0], [0, 0, 0, Rp**2 * sp.sin(th)**2]])
RicH = ricci(riemann(christoffel(g_rivH, XF), XF), 4)
giH = sp.simplify(g_rivH.inv())
RsH = sp.simplify(sum(giH[i, j] * RicH[i, j] for i in range(4) for j in range(4)))
Gmix = sp.simplify(giH * (RicH - RsH * g_rivH / 2))
Gtt_ok = sp.simplify(Gmix[0, 0] + 3 * Hf**2 / c**2) == 0
GRR_ok = sp.simplify(Gmix[1, 1] + (2 * sp.diff(Hf, t) + 3 * Hf**2) / c**2) == 0
print("   G^t_t =", Gmix[0, 0], "   G^R_R =", Gmix[1, 1])
gate("G6d Friedmann: G^t_t = -3H^2/c^2, G^R_R = -(2H' + 3H^2)/c^2 in river coordinates", Gtt_ok and GRR_ok)
H0 = sp.symbols('H_0', positive=True)
g_dS = g_rivH.subs(Hf, H0)
Ric_dS = sp.simplify(RicH.subs(sp.Derivative(Hf, t), 0).subs(Hf, H0))
res_dS = sp.simplify(Ric_dS - 3 * H0**2 / c**2 * g_dS)
gate("G6e constant H (de Sitter): R_mn = Lambda g_mn, Lambda = 3H^2/c^2", res_dS == sp.zeros(4, 4), f"residual={res_dS.tolist()}")

print("\nSUMMARY:", "all gates pass" if not fails else f"FAILED: {fails}")
