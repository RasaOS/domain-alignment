#!/usr/bin/env python3
"""
rg_running.py -- R1-T1 (D1, RG scale): does one-loop running of the Weinberg
operator kappa from a mu-tau-symmetric m_nu at the seesaw scale down to M_Z
(SM; MSSM with tan beta in {5,10,30,50}) generate theta23 - 45 deg of a sign and
size fixed by data, scorable against NuFIT 6.0?

Source for the RGE and the analytic gate: Antusch, Kersten, Lindner, Ratz,
Nucl. Phys. B674 (2003) 401, arXiv:hep-ph/0305273 (equation numbers as in the
arXiv PDF):
  Eq. (3)  16 pi^2 dkappa/dt = C (Ye^+ Ye)^T kappa + C kappa (Ye^+ Ye) + alpha kappa
  Eq. (4)  C = 1 (MSSM), C = -3/2 (SM)
  Eq. (6)  U_MNS = V(th12,th13,th23,delta) diag(e^{-i phi1/2}, e^{-i phi2/2}, 1)
  App. B   U^T kappa U = D  (i.e. kappa ~ U* D U^+)
  Eq. (8)  dth12/dt = -C ytau^2/(32pi^2) sin2th12 s23^2 |m1 e^{i phi1}+m2 e^{i phi2}|^2/dm2sol + O(th13)
  Eq. (9)  dth13/dt =  C ytau^2/(32pi^2) sin2th12 sin2th23 m3/(dm2atm(1+zeta))
                       x [m1 cos(phi1-delta) - (1+zeta) m2 cos(phi2-delta) - zeta m3 cos delta] + O(th13)
  Eq. (10) dth23/dt = -C ytau^2/(32pi^2) sin2th23 /dm2atm
                       x [c12^2 |m2 e^{i phi2}+m3|^2 + s12^2 |m1 e^{i phi1}+m3|^2/(1+zeta)] + O(th13)
  Eq. (15c) 16pi^2 dm3/dt = (alpha + 2 C ytau^2 c13^2 c23^2) m3
  dm2sol = m2^2-m1^2, dm2atm = m3^2-m2^2, zeta = dm2sol/dm2atm; ye, ymu neglected.

Sections (gate order; no novel number before every gate passes):
  GATE A : one-loop gauge running vs the closed form 1/g^2(t) = 1/g^2(0) - 2 b t/(16 pi^2).
  GATE B : universal alpha factors out: angles identical with/without alpha;
           masses scale by exp(int alpha / 16pi^2).
  GATE C : solve_ivp of the full kappa ODE (running ytau(t)) vs the exact solution
           kappa(t) = E kappa0 E, E = diag(exp(int C y_f^2 dt/16pi^2)) (Ye diagonal).
  GATE D : Eqs. (8), (10), (15c) at th13 = 0 and Eq. (9) at th13 = 1e-4 rad, against
           the numerical derivative of the matrix RGE (ye = ymu = 0), SM and MSSM C.
  GATE E : order-of-magnitude inputs, paper Eqs. (19)-(20).
  PART 1 : mu-tau-symmetric seed at M1, shot so that at M_Z: theta12 = 33.7 deg and
           (m_lightest, dm21, dm31 [NO] / dm32 [IO]) = data. theta23(M_Z)-45, theta13(M_Z),
           theta12(M1)-theta12(M_Z) (solar pair, R2a), phases phi1, phi2 scanned at M1.
  PART 2 : M1 scan {1e10, 1e12, 1e14, 1e16} GeV.
  PART 3 : criteria (a)-(c): Q = C Ye^+Ye on E = span(nu2,nu3) and on the solar pair.
  PART 4 : NULL (criterion d): random mu-tau-ODD seeds at M1 with the Frobenius norm of the
           RG-induced mu-tau breaking at M_Z, run down by the same RG.
  PART 5 : input sensitivity (mt, mb +-10%, M_SUSY 1 vs 3 TeV).

Inputs (stated, not fetched by this script):
  NuFIT 6.0 (arXiv:2410.05380v2 Table 1, as relayed in files/R1-plan.md): th12 = 33.7,
  th13 ~ 8.5, th23 = 48.5 +0.7/-0.9 (NO IC19 w/o SK), 43.3 (NO IC24 w/ SK), 48.6 (IO IC19);
  dm21 = 7.49e-5, dm31 = +2.534e-3 (NO), dm32 = -2.510e-3 (IO) eV^2.
  Cosmology Sum m_nu < 0.12 / 0.072 / 0.064 eV (Planck18+BAO / DESI DR1+CMB / DESI DR2+CMB);
  KATRIN m_beta < 0.45 eV.
  M_Z-scale SM couplings: alpha_em^-1(MZ) = 127.95, sin^2 thW = 0.2312, alpha_s = 0.1181;
  running masses at MZ mt = 172.1, mb = 2.89, mtau = 1.746, mmu = 0.1027, me = 0.000487 GeV
  (Xing-Zhang-Zhou 2008, arXiv:0712.1419, transcribed); v = 246 GeV. M_SUSY = 1 TeV
  (the paper's choice). One-loop Yukawa/gauge RGEs: Machacek-Vaughn (SM),
  Martin-Vaughn hep-ph/9311340 (MSSM); third generation + ye, ymu at fixed ratio to ytau.
Deterministic: numpy rng seed 20261023.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, fsolve

D2R = np.pi / 180.0
K16 = 16 * np.pi ** 2
ok_all = True


def check(name, val, tol):
    global ok_all
    ok = val < tol
    ok_all &= ok
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {val:.3e} (tol {tol:.2g})")


# ---------------------------------------------------------------- inputs
MZ = 91.1876
V_EW = 246.0
ALPHA_EM_INV, SW2, ALPHA_S = 127.95, 0.2312, 0.1181
MT, MB, MTAU, MMU, ME = 172.1, 2.89, 1.746, 0.1027, 0.000487
TH12, TH13_DATA = 33.7, 8.5
DM21, DM31_NO, DM32_IO = 7.49e-5, 2.534e-3, -2.510e-3
TH23_NUFIT = {"NO IC19 w/o SK": (48.5, +0.7, -0.9), "NO IC24 w/ SK": (43.3, None, None),
              "IO IC19": (48.6, None, None)}
COSMO = {"Planck18+BAO": 0.12, "DESI DR1+CMB": 0.072, "DESI DR2+CMB": 0.064}
KATRIN_MBETA = 0.45
MSUSY = 1000.0
TARGET = TH23_NUFIT["NO IC19 w/o SK"][0] - 45          # d23 target (computed, not typed)
WIN = (TARGET + TH23_NUFIT["NO IC19 w/o SK"][2], TARGET + TH23_NUFIT["NO IC19 w/o SK"][1])


def gauge_at_mz():
    e = np.sqrt(4 * np.pi / ALPHA_EM_INV)
    gp = e / np.sqrt(1 - SW2)
    g2 = e / np.sqrt(SW2)
    g1 = np.sqrt(5.0 / 3.0) * gp          # GUT normalization
    g3 = np.sqrt(4 * np.pi * ALPHA_S)
    return g1, g2, g3


B_SM = np.array([41 / 10, -19 / 6, -7.0])
B_MSSM = np.array([33 / 5, 1.0, -3.0])


def beta_couplings(y, model):
    """one-loop; y = [g1,g2,g3,yt,yb,ytau]; returns dy/dt (t = ln mu)."""
    g1, g2, g3, yt, yb, yta = y
    gs = np.array([g1, g2, g3])
    b = B_SM if model == "SM" else B_MSSM
    dg = b * gs ** 3 / K16
    if model == "SM":
        T = 3 * yt ** 2 + 3 * yb ** 2 + yta ** 2
        dyt = yt * (1.5 * (yt ** 2 - yb ** 2) + T - 17 / 20 * g1 ** 2 - 9 / 4 * g2 ** 2 - 8 * g3 ** 2)
        dyb = yb * (1.5 * (yb ** 2 - yt ** 2) + T - 1 / 4 * g1 ** 2 - 9 / 4 * g2 ** 2 - 8 * g3 ** 2)
        dyta = yta * (1.5 * yta ** 2 + T - 9 / 4 * g1 ** 2 - 9 / 4 * g2 ** 2)
    else:
        dyt = yt * (6 * yt ** 2 + yb ** 2 - 13 / 15 * g1 ** 2 - 3 * g2 ** 2 - 16 / 3 * g3 ** 2)
        dyb = yb * (yt ** 2 + 6 * yb ** 2 + yta ** 2 - 7 / 15 * g1 ** 2 - 3 * g2 ** 2 - 16 / 3 * g3 ** 2)
        dyta = yta * (3 * yb ** 2 + 4 * yta ** 2 - 9 / 5 * g1 ** 2 - 3 * g2 ** 2)
    return np.concatenate([dg, np.array([dyt, dyb, dyta]) / K16])


class Couplings:
    """ytau(t) from M_Z up to M1: SM below M_SUSY (or all the way for 'SM'), MSSM above.
    Also returns J_f = int_{tZ}^{t1} C(t) y_f(t)^2 dt / 16pi^2 (f = e, mu, tau), with
    ye, ymu = ytau * (me, mmu)/mtau (fixed ratio)."""

    def __init__(self, model, tanb=None, M1=1e14, mt=MT, mb=MB, msusy=MSUSY):
        self.model, self.tanb, self.M1 = model, tanb, M1
        g1, g2, g3 = gauge_at_mz()
        y0 = np.array([g1, g2, g3, np.sqrt(2) * mt / V_EW, np.sqrt(2) * mb / V_EW,
                       np.sqrt(2) * MTAU / V_EW])
        tZ, t1 = np.log(MZ), np.log(M1)
        self.segments = []      # (ta, tb, sol, C)
        if model == "SM":
            s = solve_ivp(lambda t, y: beta_couplings(y, "SM"), (tZ, t1), y0, rtol=1e-11,
                          atol=1e-13, dense_output=True)
            self.segments.append((tZ, t1, s, -1.5))
        else:
            tS = np.log(msusy)
            s1 = solve_ivp(lambda t, y: beta_couplings(y, "SM"), (tZ, tS), y0, rtol=1e-11,
                           atol=1e-13, dense_output=True)
            yS = s1.y[:, -1].copy()
            cb = 1 / np.sqrt(1 + tanb ** 2)
            sb = tanb * cb
            yS[3] /= sb
            yS[4] /= cb
            yS[5] /= cb
            s2 = solve_ivp(lambda t, y: beta_couplings(y, "MSSM"), (tS, t1), yS, rtol=1e-11,
                           atol=1e-13, dense_output=True)
            self.segments += [(tZ, tS, s1, -1.5), (tS, t1, s2, 1.0)]
        self.ymax = max(np.max(np.abs(seg[2].y[3:6])) for seg in self.segments)
        # J integrals by quadrature on the dense solution
        J = 0.0
        for ta, tb, sol, C in self.segments:
            tt = np.linspace(ta, tb, 4001)
            yt2 = sol.sol(tt)[5] ** 2
            J += C * np.trapezoid(yt2, tt) / K16
        self.Jtau = J
        r = np.array([ME / MTAU, MMU / MTAU, 1.0]) ** 2
        self.J = J * r                      # [Je, Jmu, Jtau]

    def P(self, t):
        """C(t) diag(ye^2, ymu^2, ytau^2) at t."""
        for ta, tb, sol, C in self.segments:
            if ta - 1e-12 <= t <= tb + 1e-12:
                yt2 = sol.sol(t)[5] ** 2
                return C * yt2 * np.array([ME / MTAU, MMU / MTAU, 1.0]) ** 2
        raise ValueError(t)


# ---------------------------------------------------------------- mixing
def V_pdg(t12, t13, t23, d):
    s12, c12, s13, c13, s23, c23 = (np.sin(t12), np.cos(t12), np.sin(t13), np.cos(t13),
                                    np.sin(t23), np.cos(t23))
    ed = np.exp(1j * d)
    return np.array([
        [c12 * c13, s12 * c13, s13 / ed],
        [-c23 * s12 - s23 * s13 * c12 * ed, c23 * c12 - s23 * s13 * s12 * ed, s23 * c13],
        [s23 * s12 - c23 * s13 * c12 * ed, -s23 * c12 - c23 * s13 * s12 * ed, c23 * c13]])


def kappa_from(m, t12, t13, t23, d, p1, p2):
    """kappa = U* diag(m) U^+ (paper App. B: U^T kappa U = D), in mass units."""
    U = V_pdg(t12, t13, t23, d) @ np.diag([np.exp(-0.5j * p1), np.exp(-0.5j * p2), 1.0])
    return U.conj() @ np.diag(m) @ U.conj().T


def observables(kap, ordering="NO"):
    """masses (m1,m2,m3) and |U|-angles (deg) from kappa via H = kappa^+ kappa = U D^2 U^+."""
    H = kap.conj().T @ kap
    w, U = np.linalg.eigh(H)
    idx = [0, 1, 2] if ordering == "NO" else [1, 2, 0]
    w, U = w[idx], U[:, idx]
    m = np.sqrt(np.clip(w, 0, None))
    A = np.abs(U)
    th13 = np.arcsin(min(A[0, 2], 1.0))
    th12 = np.arctan2(A[0, 1], A[0, 0])
    th23 = np.arctan2(A[1, 2], A[2, 2])
    return m, np.array([th12, th13, th23]) / D2R, U


def run_exact(kap, J):
    """kappa(M_Z) from kappa(M1): running DOWN by int C y^2/16pi^2 = J (alpha factored out)."""
    E = np.diag(np.exp(-J))
    return E @ kap @ E


def masses_for(mlight, ordering):
    if ordering == "NO":
        m1 = mlight
        return np.array([m1, np.sqrt(m1 ** 2 + DM21), np.sqrt(m1 ** 2 + DM31_NO)])
    m3 = mlight
    m2 = np.sqrt(m3 ** 2 - DM32_IO)
    return np.array([np.sqrt(m2 ** 2 - DM21), m2, m3])


def mlight_for_sum(S, ordering):
    f = lambda x: masses_for(x, ordering).sum() - S
    if f(0.0) > 0:
        return None
    return brentq(f, 0.0, S, xtol=1e-15)


def mlight_for_mbeta(mb, ordering):
    U = V_pdg(TH12 * D2R, TH13_DATA * D2R, 45 * D2R, 0)
    f = lambda x: np.sqrt(np.sum(np.abs(U[0]) ** 2 * masses_for(x, ordering) ** 2)) - mb
    return brentq(f, 0.0, mb, xtol=1e-15)


def shoot(mtarget, J, p1, p2, ordering):
    """mu-tau-symmetric seed at M1 (th23=45, th13=0) such that at M_Z: masses = mtarget,
    theta12 = 33.7. Unknowns: (m1,m2,m3,th12) at M1. Returns kappa(M1), kappa(MZ), info."""
    def F(x):
        if not np.all(np.isfinite(x)):
            return np.full(4, 1e3)
        kh = kappa_from(x[:3], x[3] * D2R, 0.0, 45 * D2R, 0.0, p1, p2)
        try:
            m, ang, _ = observables(run_exact(kh, J), ordering)
        except np.linalg.LinAlgError:
            return np.full(4, 1e3)
        return np.concatenate([(m - mtarget) / mtarget.max(), [(ang[0] - TH12) / 45.0]])
    x0 = np.concatenate([mtarget, [TH12]])
    x, info, ier, msg = fsolve(F, x0, full_output=True, xtol=1e-13)
    res = np.max(np.abs(F(x)))
    if not np.isfinite(res):
        res = np.inf
    kh = kappa_from(x[:3], x[3] * D2R, 0.0, 45 * D2R, 0.0, p1, p2)
    return kh, run_exact(kh, J), x, res


# mu-tau reflection in the PDG phase convention: with th23 = 45, th13 = 0 the seed has
# m_mumu = m_tautau and m_emu = -m_etau, i.e. it is invariant under the swap combined with
# the rephasing tau -> -tau (checked numerically below, PART 1).
P23 = np.array([[1, 0, 0], [0, 0, -1], [0, -1, 0]], float)


def mutau_odd(k):
    return 0.5 * (k - P23 @ k @ P23.T)


# ================================================================ GATES
print("=" * 72)
print("GATE A: one-loop gauge running vs closed form (Yukawas off)")
for model, b in (("SM", B_SM), ("MSSM", B_MSSM)):
    g0 = np.array(gauge_at_mz())
    y0 = np.concatenate([g0, [0, 0, 0]])
    tZ, t1 = np.log(MZ), np.log(1e16)
    s = solve_ivp(lambda t, y: beta_couplings(y, model), (tZ, t1), y0, rtol=1e-12, atol=1e-14)
    g_num = s.y[:3, -1]
    g_cf = 1 / np.sqrt(1 / g0 ** 2 - 2 * b * (t1 - tZ) / K16)
    check(f"{model} max|g_num - g_closed| at 1e16 GeV", np.max(np.abs(g_num - g_cf)), 1e-9)

print("GATE B: universal alpha factors out of angles")
rng = np.random.default_rng(20261023)
k0 = kappa_from(np.array([0.02, 0.022, 0.054]), 0.6, 0.15, 0.8, 1.1, 0.7, 2.2)
Pc = -1.5 * np.array([1e-8, 4e-5, 1e-4])
alpha = -0.35
T_ = 28.0


def kode(t, z, alph):
    k = (z[:9] + 1j * z[9:]).reshape(3, 3)
    dk = (np.diag(Pc) @ k + k @ np.diag(Pc) + alph * k) / K16
    return np.concatenate([dk.real.ravel(), dk.imag.ravel()])


z0 = np.concatenate([k0.real.ravel(), k0.imag.ravel()])
sa = solve_ivp(kode, (0, T_), z0, args=(alpha,), rtol=1e-12, atol=1e-16)
sb = solve_ivp(kode, (0, T_), z0, args=(0.0,), rtol=1e-12, atol=1e-16)
ka = (sa.y[:9, -1] + 1j * sa.y[9:, -1]).reshape(3, 3)
kb = (sb.y[:9, -1] + 1j * sb.y[9:, -1]).reshape(3, 3)
ma, aa, _ = observables(ka)
mb_, ab, _ = observables(kb)
check("max|angles(alpha) - angles(0)| deg", np.max(np.abs(aa - ab)), 1e-9)
check("max|m(alpha)/m(0) - exp(alpha T/16pi^2)|", np.max(np.abs(ma / mb_ - np.exp(alpha * T_ / K16))),
      1e-9)

print("GATE C: solve_ivp of the kappa ODE with running ytau(t) vs exact E kappa0 E")
for model, tb in (("SM", None), ("MSSM", 50)):
    cpl = Couplings(model, tb, 1e14)
    t1, tZ = np.log(1e14), np.log(MZ)

    def kode2(t, z):
        k = (z[:9] + 1j * z[9:]).reshape(3, 3)
        P = np.diag(cpl.P(t))
        dk = (P @ k + k @ P) / K16
        return np.concatenate([dk.real.ravel(), dk.imag.ravel()])
    s = solve_ivp(kode2, (t1, tZ), z0, rtol=1e-12, atol=1e-16)
    kn = (s.y[:9, -1] + 1j * s.y[9:, -1]).reshape(3, 3)
    ke = run_exact(k0, cpl.J)
    check(f"{model}{'' if tb is None else ' tb=50'} max|kappa_ode - kappa_exact|/max|kappa|",
          np.max(np.abs(kn - ke)) / np.max(np.abs(ke)), 1e-8)

print("GATE D: analytic Eqs. (8),(9),(10),(15c) vs numerical derivative of the matrix RGE")
print("        (ye = ymu = 0, constant ytau; derivative by central difference of the exact")
print("         solution kappa(h) = E kappa0 E; th13 = 0 for (8),(10),(15c); th13 -> 0 for (9),")
print("         step h = 1e-3, and h = 10 th13 for (9))")
ytau = 0.3
h = 1e-3
worst = {"th12 (8)": 0.0, "th23 (10)": 0.0, "m3 (15c)": 0.0}
w13 = {1e-4: 0.0, 1e-5: 0.0, 1e-6: 0.0}
T13S = (1e-4, 1e-5, 1e-6)
for C in (-1.5, 1.0):
    p = C * np.array([0.0, 0.0, ytau ** 2])
    for trial in range(20):
        m1 = rng.uniform(0.0, 0.1)
        m = masses_for(m1, "NO")
        t12 = rng.uniform(25, 40) * D2R
        t23 = rng.uniform(35, 55) * D2R
        p1, p2 = rng.uniform(0, 2 * np.pi, 2)
        dl = rng.uniform(0, 2 * np.pi)
        for t13 in (0.0,) + T13S:
            # delta runs as 1/th13 (paper Eq. 11), so the step must be small against th13
            h = 1e-3 if t13 == 0.0 else 10 * t13
            k0g = kappa_from(m, t12, t13, t23, dl, p1, p2)
            kp = run_exact(k0g, -p * h / K16)     # run UP by h: J = -C y^2 h/16pi^2
            km = run_exact(k0g, +p * h / K16)
            mp, ap, _ = observables(kp)
            mm, am, _ = observables(km)
            dang = (ap - am) / (2 * h) * D2R       # rad per unit t
            dm3 = (mp[2] - mm[2]) / (2 * h)
            z = DM21 / (m[2] ** 2 - m[1] ** 2)
            dsol, datm = DM21, m[2] ** 2 - m[1] ** 2
            pref = C * ytau ** 2 / (32 * np.pi ** 2)
            e1, e2 = np.exp(1j * p1), np.exp(1j * p2)
            a12 = -pref * np.sin(2 * t12) * np.sin(t23) ** 2 * abs(m[0] * e1 + m[1] * e2) ** 2 / dsol
            a23 = -pref * np.sin(2 * t23) / datm * (np.cos(t12) ** 2 * abs(m[1] * e2 + m[2]) ** 2
                                                   + np.sin(t12) ** 2 * abs(m[0] * e1 + m[2]) ** 2 / (1 + z))
            a13 = pref * np.sin(2 * t12) * np.sin(2 * t23) * m[2] / (datm * (1 + z)) * (
                m[0] * np.cos(p1 - dl) - (1 + z) * m[1] * np.cos(p2 - dl) - z * m[2] * np.cos(dl))
            am3 = 2 * C * ytau ** 2 * np.cos(t13) ** 2 * np.cos(t23) ** 2 * m[2] / K16
            if t13 == 0.0:
                worst["th12 (8)"] = max(worst["th12 (8)"], abs(dang[0] - a12) / abs(a12))
                worst["th23 (10)"] = max(worst["th23 (10)"], abs(dang[2] - a23) / abs(a23))
                worst["m3 (15c)"] = max(worst["m3 (15c)"], abs(dm3 - am3) / abs(am3))
            else:
                w13[t13] = max(w13[t13], abs(dang[1] - a13) / abs(a13))
for k_, v_ in worst.items():
    check(f"max rel. dev. {k_} over 40 random points (SM+MSSM C)", v_, 1e-6)
print("  Eq. (9) carries an O(th13) remainder; it must vanish linearly as th13 -> 0:")
for t13 in T13S:
    print(f"    th13 = {t13:.0e} rad: max rel. dev. Eq. (9) = {w13[t13]:.3e}")
check("Eq. (9) at th13=1e-6 rad", w13[1e-6], 1e-3)
check("linearity |dev(1e-4)/dev(1e-5) - 10|/10", abs(w13[1e-4] / w13[1e-5] - 10) / 10, 0.05)
h = 1e-3

# informational: size of the O(th13) correction to Eq. (10) at th13 = 8.5 deg
C = 1.0
p = C * np.array([0.0, 0.0, ytau ** 2])
m = masses_for(0.05, "NO")
k0g = kappa_from(m, TH12 * D2R, TH13_DATA * D2R, 45 * D2R, 0.0, 0.0, 0.0)
_, ap, _ = observables(run_exact(k0g, -p * h / K16))
_, am, _ = observables(run_exact(k0g, +p * h / K16))
num = (ap[2] - am[2]) / (2 * h) * D2R
z = DM21 / DM31_NO
a23 = -C * ytau ** 2 / (32 * np.pi ** 2) / (m[2] ** 2 - m[1] ** 2) * (
    np.cos(TH12 * D2R) ** 2 * (m[1] + m[2]) ** 2 + np.sin(TH12 * D2R) ** 2 * (m[0] + m[2]) ** 2 / (1 + z))
print(f"  [info] Eq.(10) at th13=8.5 deg, m1=0.05, phases 0, th23=45: numeric/analytic = {num / a23:.6f}")

print("GATE E: paper Eqs. (19)-(20) order-of-magnitude factors at M_Z")
yt_sm = np.sqrt(2) * MTAU / V_EW
f19 = 3 * yt_sm ** 2 / (64 * np.pi ** 2)
f20 = yt_sm ** 2 / (32 * np.pi ** 2)  # times (1+tan^2 b) since ytau_MSSM = ytau_SM/cos b
print(f"  ytau_SM(MZ) = {yt_sm:.5f}; 3y^2/64pi^2 = {f19:.3e} (paper: ~0.5e-6); "
      f"y^2/32pi^2 = {f20:.3e} x (1+tan^2 b) (paper: ~0.3e-6 x (1+tan^2 b))")
check("|f19/0.5e-6 - 1| (paper quotes 1 digit)", abs(f19 / 0.5e-6 - 1), 0.25)
check("|f20/0.3e-6 - 1| (paper quotes 1 digit)", abs(f20 / 0.3e-6 - 1), 0.25)

print(f"\nALL GATES: {'PASS' if ok_all else 'FAIL'}")
if not ok_all:
    raise SystemExit(1)

# ================================================================ PART 1
print("\n" + "=" * 72)
print("PART 1: mu-tau-symmetric seed at M1 = 1e14 GeV, run to M_Z, shot to data at M_Z")
MODELS = [("SM", None), ("MSSM", 5), ("MSSM", 10), ("MSSM", 30), ("MSSM", 50)]
PH = np.arange(0, 360, 45) * D2R
mass_cases = []
for ordg in ("NO", "IO"):
    lab = "m_light=0"
    ml = 0.0
    mass_cases.append((ordg, lab, ml))
    for nm, S in COSMO.items():
        ml = mlight_for_sum(S, ordg)
        mass_cases.append((ordg, f"Sum={S} ({nm})", ml))
    mass_cases.append((ordg, "KATRIN-only m_light=0.2", 0.2))
    mass_cases.append((ordg, f"KATRIN-only m_beta={KATRIN_MBETA}", mlight_for_mbeta(KATRIN_MBETA, ordg)))
print("mass cases (m_light from brentq; None = bound below the ordering's minimum Sum):")
for ordg, lab, ml in mass_cases:
    if ml is None:
        print(f"  {ordg:2s} {lab:34s} EXCLUDED (minimum Sum {masses_for(0, ordg).sum():.5f} eV)")
    else:
        print(f"  {ordg:2s} {lab:34s} m_light = {ml:.5f}  masses = {np.round(masses_for(ml, ordg), 5)}"
              f"  Sum = {masses_for(ml, ordg).sum():.5f}")

cpl_cache = {}
POINTS = []   # (model, tb, ordering, mass label, d23, th13) for every converged phase point
for model, tb in MODELS:
    c = Couplings(model, tb, 1e14)
    cpl_cache[(model, tb, 1e14)] = c
    print(f"  {model}{'' if tb is None else f' tanb={tb}'}: J_tau = int C ytau^2 dt/16pi^2 = {c.Jtau:+.4e}"
          f"   max Yukawa on path = {c.ymax:.3f}")

print("\nResults: th23(MZ)-45 deg over the 8x8 (phi1,phi2) grid at M1 (0..315 step 45);"
      " th13(MZ) [seed th13 = 0; data 8.5];")
print("solar-pair shift d12 = th12(M1)-th12(MZ) = th12(M1)-33.7 (|U| angles); max shoot residual;"
      " odd(M1) = max ||mutau_odd(seed)||/||seed|| (must be ~0)")
print(f"{'model':12s} {'ord':3s} {'mass case':34s} {'d23 min':>9s} {'d23 max':>9s} {'d23(0,0)':>9s} "
      f"{'sign':>5s} {'th13 max':>8s} {'d12 min':>8s} {'d12 max':>8s} {'res':>8s} {'odd(M1)':>8s}")
for model, tb in MODELS:
    cpl = cpl_cache[(model, tb, 1e14)]
    for ordg, lab, ml in mass_cases:
        if ml is None:
            continue
        mt_ = masses_for(ml, ordg)
        d23, t13s, d12s, ress, fails = [], [], [], [], 0
        d23_00 = None
        odd_seed = 0.0
        for p1 in PH:
            for p2 in PH:
                kh, kz, x, res = shoot(mt_, cpl.J, p1, p2, ordg)
                if res > 1e-8:
                    fails += 1
                    continue
                _, ang, _ = observables(kz, ordg)
                odd_seed = max(odd_seed, np.linalg.norm(mutau_odd(kh)) / np.linalg.norm(kh))
                d23.append(ang[2] - 45)
                t13s.append(ang[1])
                POINTS.append((model, tb, ordg, lab, ang[2] - 45, ang[1]))
                d12s.append(observables(kh, ordg)[1][0] - TH12)
                ress.append(res)
                if p1 == 0 and p2 == 0:
                    d23_00 = ang[2] - 45
        d23 = np.array(d23)
        name = model + ("" if tb is None else f" tb={tb}")
        if d23.size == 0:
            print(f"{name:12s} {ordg:3s} {lab:34s}  shooting failed at all 64 phase points")
            continue
        t13s = np.array(t13s)
        sgn = "+" if np.all(d23 > 0) else ("-" if np.all(d23 < 0) else "mixed")
        hi13 = t13s >= TH13_DATA
        joint = (f"  [th13>=8.5 at {hi13.sum()} pts, d23 there {d23[hi13].min():+.2f}..{d23[hi13].max():+.2f}]"
                 if hi13.any() else "")
        s00 = f"{d23_00:+9.4f}" if d23_00 is not None else "     fail"
        print(f"{name:12s} {ordg:3s} {lab:34s} {d23.min():+9.4f} {d23.max():+9.4f} {s00} {sgn:>5s} "
              f"{max(t13s):8.4f} {min(d12s):+8.3f} {max(d12s):+8.3f} {max(ress):8.1e} {odd_seed:8.1e}"
              + (f"  [{fails}/64 phase points: shooting failed]" if fails else "") + joint)

print("\nTargets th23 - 45 (deg): " + "; ".join(f"{k} {v[0] - 45:+.1f}" for k, v in TH23_NUFIT.items())
      + f"; NO IC19 1-sigma window for d23 = [{WIN[0]:+.1f}, {WIN[1]:+.1f}]")

# ================================================================ PART 2
print("\n" + "=" * 72)
print("PART 2: M1 scan, phases (0,0), NO Sum=0.12 and NO KATRIN m_beta=0.45")
ml12 = mlight_for_sum(0.12, "NO")
mlK = mlight_for_mbeta(KATRIN_MBETA, "NO")
print(f"{'model':12s} {'M1':>8s} {'J_tau':>11s} {'d23 Sum0.12':>12s} {'d23 KATRIN':>11s}")
for model, tb in MODELS:
    for M1 in (1e10, 1e12, 1e14, 1e16):
        c = Couplings(model, tb, M1)
        out = []
        for ml in (ml12, mlK):
            kh, kz, x, res = shoot(masses_for(ml, "NO"), c.J, 0.0, 0.0, "NO")
            out.append(observables(kz)[1][2] - 45 if res < 1e-8 else np.nan)
        name = model + ("" if tb is None else f" tb={tb}")
        print(f"{name:12s} {M1:8.0e} {c.Jtau:+11.4e} {out[0]:+12.5f} {out[1]:+11.5f}")

# ================================================================ PART 3
print("\n" + "=" * 72)
print("PART 3: criteria (a)-(c). Q = C Ye^+Ye at M_Z in the M_Z mass basis, restricted to")
print("        E = span(nu2,nu3) (atmospheric pair) and span(nu1,nu2) (solar pair, R2a).")
print("        Rotation induced by running inside each pair: angle of the M1 eigenvector")
print("        nu3(M1) [nu2(M1)] within the M_Z (nu2,nu3) [(nu1,nu2)] plane.")
for model, tb in MODELS:
    cpl = cpl_cache[(model, tb, 1e14)]
    for lab, ml in (("Sum=0.12", ml12), ("KATRIN mb=0.45", mlK)):
        kh, kz, x, res = shoot(masses_for(ml, "NO"), cpl.J, 0.0, 0.0, "NO")
        _, angz, Uz = observables(kz)
        _, angh, Uh = observables(kh)
        Q = np.diag(cpl.P(np.log(MZ)))
        Qm = Uz.conj().T @ Q @ Uz
        out = []
        for (i, j) in ((1, 2), (0, 1)):
            blk = Qm[np.ix_([i, j], [i, j])]
            ev = np.linalg.eigvalsh(blk)
            spl = (ev[1] - ev[0]) / max(abs(ev).max(), 1e-300)
            # rotation inside the pair: overlap of the M1 eigenvector j with the M_Z pair (i,j)
            v = Uh[:, j]
            a_i, a_j = abs(np.vdot(Uz[:, i], v)), abs(np.vdot(Uz[:, j], v))
            out.append((spl, np.degrees(np.arctan2(a_i, a_j))))
        name = model + ("" if tb is None else f" tb={tb}")
        print(f"  {name:12s} {lab:15s} (a) Q|E23 split/max = {out[0][0]:.4f}, Q|E12 = {out[1][0]:.4f};"
              f" (c) rotation in (nu2,nu3) = {out[0][1]:.5f} deg, in (nu1,nu2) = {out[1][1]:.5f} deg;"
              f" th23(MZ)-45 = {angz[2] - 45:+.5f}")
print("  (b) Q's flavor eigenvector is e_tau (charged-lepton mass ordering y_tau >> y_mu, y_e)"
      " for every model; its sign C: SM -3/2, MSSM +1 (paper Eq. 4).")

# ================================================================ PART 4
print("\n" + "=" * 72)
print("PART 4: NULL (criterion d). Random mu-tau-odd complex symmetric matrices A, Frobenius norm")
print("        matched to the RG-induced breaking: ||A||/||seed|| = ||mutau_odd(kappa_RG(MZ))||/||kappa_RG(MZ)||.")
print("        null-R (replace): seed + A at M1, NO running -- random breaking instead of the RG's.")
print("        null-A (add):     seed + A at M1, run down by the same RG.")
print("        N = 2000 per row, phases (0,0), NO. Score: P(d23 > 0) [upper octant, NO IC19 side];")
print(f"        P(|d23 - T| <= |d23_RG - T|), T = {TARGET:+.1f} [null at least as close to NO IC19 as the RG].")
N = 2000
print(f"{'model':12s} {'mass':15s} {'RG d23':>9s} {'|odd|/|k|':>10s} | {'R mean':>8s} {'R sd':>7s} {'R P>0':>6s}"
      f" {'R closer':>8s} | {'A mean':>8s} {'A sd':>7s} {'A P>0':>6s} {'A closer':>8s}")
for model, tb in MODELS:
    cpl = cpl_cache[(model, tb, 1e14)]
    for lab, ml in (("Sum=0.12", ml12), ("KATRIN mb=0.45", mlK)):
        kh, kz, x, res = shoot(masses_for(ml, "NO"), cpl.J, 0.0, 0.0, "NO")
        rg = observables(kz)[1][2] - 45
        rel = np.linalg.norm(mutau_odd(kz)) / np.linalg.norm(kz)
        vr, va = np.empty(N), np.empty(N)
        for n in range(N):
            A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            A = mutau_odd(A + A.T)
            A *= rel * np.linalg.norm(kh) / np.linalg.norm(A)
            vr[n] = observables(kh + A)[1][2] - 45
            va[n] = observables(run_exact(kh + A, cpl.J))[1][2] - 45
        name = model + ("" if tb is None else f" tb={tb}")
        cl = lambda v: np.mean(np.abs(v - TARGET) <= abs(rg - TARGET))
        print(f"{name:12s} {lab:15s} {rg:+9.4f} {rel:10.3e} | {vr.mean():+8.4f} {vr.std():7.4f} {np.mean(vr > 0):6.3f}"
              f" {cl(vr):8.3f} | {va.mean():+8.4f} {va.std():7.4f} {np.mean(va > 0):6.3f} {cl(va):8.3f}")

# ================================================================ PART 5
print("\n" + "=" * 72)
print("PART 5: input sensitivity, MSSM tanb=50 and SM, NO Sum=0.12, phases (0,0), M1=1e14")
for model, tb in (("SM", None), ("MSSM", 50)):
    for lab, kw in (("nominal", {}), ("mt x1.1", {"mt": MT * 1.1}), ("mt x0.9", {"mt": MT * 0.9}),
                    ("mb x1.1", {"mb": MB * 1.1}), ("mb x0.9", {"mb": MB * 0.9}),
                    ("M_SUSY 3 TeV", {"msusy": 3000.0})):
        if model == "SM" and lab == "M_SUSY 3 TeV":
            continue
        c = Couplings(model, tb, 1e14, **kw)
        kh, kz, x, res = shoot(masses_for(ml12, "NO"), c.J, 0.0, 0.0, "NO")
        name = model + ("" if tb is None else f" tb={tb}")
        print(f"  {name:12s} {lab:13s} J_tau = {c.Jtau:+.5e}  th23(MZ)-45 = {observables(kz)[1][2] - 45:+.5f}")

# ================================================================ PART 6
print("\n" + "=" * 72)
print("PART 6: summary over PART 1 phase points (M1 = 1e14), per bound, NO")
print(f"  NO IC19 1-sigma window for d23: [{WIN[0]:+.2f}, {WIN[1]:+.2f}] deg; data th13 = {TH13_DATA}")
for lab in [c[1] for c in mass_cases if c[0] == "NO" and c[2] is not None]:
    sel = [pt for pt in POINTS if pt[2] == "NO" and pt[3] == lab]
    for model, tb in MODELS:
        ss = [pt for pt in sel if pt[0] == model and pt[1] == tb]
        d = np.array([pt[4] for pt in ss])
        t = np.array([pt[5] for pt in ss])
        inw = (d >= WIN[0]) & (d <= WIN[1])
        both = inw & (t >= TH13_DATA)
        name = model + ("" if tb is None else f" tb={tb}")
        print(f"  {lab:34s} {name:12s} max d23 = {d.max():+8.4f}  pts in window {inw.sum():2d}/{d.size}"
              f"  max th13 = {t.max():7.4f}  max th13 in window = "
              f"{(t[inw].max() if inw.any() else float('nan')):7.4f}  window & th13>=8.5: {both.sum()}")
allowed = [pt for pt in POINTS if pt[2] == "NO" and pt[3].startswith("Sum=")] + \
          [pt for pt in POINTS if pt[2] == "NO" and pt[3] == "m_light=0"]
print(f"  cosmology-allowed NO (Sum <= 0.12, all models, all phases): max th13(MZ) = "
      f"{max(pt[5] for pt in allowed):.4f} deg vs data {TH13_DATA}")

print("\nDONE")
