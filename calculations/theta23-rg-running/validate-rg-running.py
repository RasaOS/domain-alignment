#!/usr/bin/env python3
"""
validate-rg-running.py -- VALIDATOR (crew flavor-obstruction-lab, item #10): independent
reproduction of rg_running.py (calculator-2, item #8 / R1-T1).

Different route from rg_running.py:
  * Couplings: own one-loop beta functions, own fixed-step RK4 (no solve_ivp), run UP to M1,
    then the coupled system (couplings + a full 3x3 kappa) integrated DOWN from M1 to M_Z,
    matching back at M_SUSY. kappa is not taken from the exact E kappa E solution: the RK4
    transport of a unit 3x3 matrix gives the elementwise transfer factors F_ij, and
    kappa(M_Z) = F o kappa(M1) (Hadamard), valid because the one-loop RGE with diagonal
    Ye^+Ye is linear and element-local. alpha is dropped (it rescales all masses and the
    shooting re-matches the masses at M_Z; the calculator's gate B shows it leaves angles).
  * Shooting: scipy least_squares (trust region) in log-mass variables; for m_light = 0 the
    lightest seed mass is fixed to 0 exactly (rank is preserved by the running) and 3 unknowns
    are solved (the calculator solves 4 with fsolve).
  * Angles from the eigenvectors of kappa kappa^dag (calculator: kappa^dag kappa).
  * Null: own mu-tau reflection, own RNG (seed 7), N = 4000.
Shared by construction (inputs, not routes): M_Z couplings and masses as transcribed in
rg_running.py (Xing-Zhang-Zhou 2008), v = 246 GeV, M_SUSY = 1 TeV, tree-level matching
y_tau,b -> y/cos b, y_t -> y/sin b; C = -3/2 (SM), +1 (MSSM) [Antusch et al. hep-ph/0305273 Eq. (4)];
seed convention U = V(th12, 0, 45, 0) diag(e^{-i phi1/2}, e^{-i phi2/2}, 1), kappa = U* D U^dag;
NuFIT / cosmology numbers as relayed.
Run: files/venv/bin/python calculations/theta23-rg-running/validate-rg-running.py
"""
import numpy as np
from scipy.optimize import least_squares

D2R = np.pi / 180
K16 = 16 * np.pi ** 2
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


MZ, V_EW, MSUSY = 91.1876, 246.0, 1000.0
AEM_INV, SW2, AS = 127.95, 0.2312, 0.1181
MT, MB, MTAU, MMU, ME = 172.1, 2.89, 1.746, 0.1027, 0.000487
DM21, DM31, DM32IO = 7.49e-5, 2.534e-3, -2.510e-3
TH12 = 33.7
WIN = (48.5 - 0.9 - 45, 48.5 + 0.7 - 45)
RAT2 = np.array([ME / MTAU, MMU / MTAU, 1.0]) ** 2


def g_mz():
    e = np.sqrt(4 * np.pi / AEM_INV)
    return np.array([np.sqrt(5 / 3) * e / np.sqrt(1 - SW2), e / np.sqrt(SW2), np.sqrt(4 * np.pi * AS)])


def beta(y, model):
    g1, g2, g3, yt, yb, ya = y
    if model == "SM":
        b = np.array([41 / 10, -19 / 6, -7])
        bt = yt * (9 / 2 * yt**2 + 3 / 2 * yb**2 + ya**2 - 17 / 20 * g1**2 - 9 / 4 * g2**2 - 8 * g3**2)
        bb = yb * (3 / 2 * yt**2 + 9 / 2 * yb**2 + ya**2 - 1 / 4 * g1**2 - 9 / 4 * g2**2 - 8 * g3**2)
        ba = ya * (3 * yt**2 + 3 * yb**2 + 5 / 2 * ya**2 - 9 / 4 * g1**2 - 9 / 4 * g2**2)
    else:
        b = np.array([33 / 5, 1.0, -3.0])
        bt = yt * (6 * yt**2 + yb**2 - 13 / 15 * g1**2 - 3 * g2**2 - 16 / 3 * g3**2)
        bb = yb * (yt**2 + 6 * yb**2 + ya**2 - 7 / 15 * g1**2 - 3 * g2**2 - 16 / 3 * g3**2)
        ba = ya * (3 * yb**2 + 4 * ya**2 - 9 / 5 * g1**2 - 3 * g2**2)
    return np.concatenate([b * np.array([g1, g2, g3]) ** 3, [bt, bb, ba]]) / K16


def rk4(f, y, ta, tb, n):
    h = (tb - ta) / n
    t = ta
    for _ in range(n):
        k1 = f(t, y); k2 = f(t + h / 2, y + h / 2 * k1); k3 = f(t + h / 2, y + h / 2 * k2); k4 = f(t + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); t += h
    return y


def transfer(model, tanb=None, M1=1e14, mt=MT, mb=MB, nper=4000):
    """Return (F 3x3 transfer factors kappa_ij(MZ)/kappa_ij(M1), y(MZ) after the round trip, y0)."""
    y0 = np.concatenate([g_mz(), np.sqrt(2) * np.array([mt, mb, MTAU]) / V_EW])
    tZ, t1, tS = np.log(MZ), np.log(M1), np.log(MSUSY)
    if model == "SM":
        segs = [("SM", tZ, t1, -1.5)]
    else:
        segs = [("SM", tZ, tS, -1.5), ("MSSM", tS, t1, 1.0)]
        cb = 1 / np.sqrt(1 + tanb**2); sb = tanb * cb
    y = y0.copy()
    for k, (mdl, a, b_, C) in enumerate(segs):            # up
        y = rk4(lambda t, z: beta(z, mdl), y, a, b_, max(200, int(nper * (b_ - a) / 10)))
        if model != "SM" and k == 0:
            y = y / np.array([1, 1, 1, sb, cb, cb])
    # down: state = couplings (6) + kappa (9 complex -> 18 real)
    def fdown(mdl, C):
        def f(t, z):
            yc = z[:6]
            P = C * yc[5] ** 2 * RAT2 / K16
            Kr = z[6:15].reshape(3, 3); Ki = z[15:].reshape(3, 3)
            G = P[:, None] + P[None, :]
            return np.concatenate([beta(yc, mdl), (G * Kr).ravel(), (G * Ki).ravel()])
        return f
    z = np.concatenate([y, np.ones(9), np.zeros(9)])
    for k, (mdl, a, b_, C) in reversed(list(enumerate(segs))):
        z = rk4(fdown(mdl, C), z, b_, a, max(200, int(nper * (b_ - a) / 10)))
        if model != "SM" and k == 1:
            z[:6] = z[:6] * np.array([1, 1, 1, sb, cb, cb])
    F = z[6:15].reshape(3, 3) + 1j * z[15:].reshape(3, 3)
    return F, z[:6], y0


def Vpdg0(t12):                       # V(t12, 0, 45 deg, 0)
    c, s, r = np.cos(t12), np.sin(t12), np.sqrt(0.5)
    return np.array([[c, s, 0], [-r * s, r * c, r], [r * s, -r * c, r]], dtype=complex)


def seed(m, t12, p1, p2):
    U = Vpdg0(t12) @ np.diag([np.exp(-0.5j * p1), np.exp(-0.5j * p2), 1.0])
    return U.conj() @ np.diag(m) @ U.conj().T


def obs(k, order):
    w, V = np.linalg.eigh(k @ k.conj().T)
    idx = [0, 1, 2] if order == "NO" else [1, 2, 0]
    w, V = w[idx], V[:, idx]
    A = np.abs(V)
    return (np.sqrt(np.clip(w, 0, None)),
            np.degrees([np.arctan2(A[0, 1], A[0, 0]), np.arcsin(min(A[0, 2], 1)), np.arctan2(A[1, 2], A[2, 2])]))


def targets(order, ml):
    if order == "NO":
        return np.array([ml, np.sqrt(ml**2 + DM21), np.sqrt(ml**2 + DM31)])
    m3 = ml; m2 = np.sqrt(m3**2 - DM32IO)
    return np.array([np.sqrt(m2**2 - DM21), m2, m3])


def ml_for_sum(S, order):
    lo, hi = 0.0, S
    if targets(order, 0).sum() > S:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if targets(order, mid).sum() < S else (lo, mid)
    return (lo + hi) / 2


def shoot(F, tgt, order, p1, p2):
    zero = tgt.min() == 0.0
    il = int(np.argmin(tgt))
    def build(x):
        m = np.exp(x[:3]) if not zero else np.insert(np.exp(x[:2]), il, 0.0)
        t12 = x[-1]
        return seed(m, t12 * D2R, p1, p2), m, t12
    def res(x):
        k, _, _ = build(x)
        m, a = obs(F * k, order)
        return np.concatenate([(m - tgt) / tgt.max(), [(a[0] - TH12) / 45]])
    x0 = np.concatenate([np.log(np.delete(tgt, il) if zero else tgt), [TH12]])
    r = least_squares(res, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15, method="trf")
    k, m, t12 = build(r.x)
    return k, F * k, np.max(np.abs(res(r.x))), t12


# ----------------------------------------------------------------- gates
print("=" * 76)
print("GATES")
g0 = g_mz()
for mdl, b in (("SM", np.array([41 / 10, -19 / 6, -7])), ("MSSM", np.array([33 / 5, 1.0, -3.0]))):
    T = np.log(1e16) - np.log(MZ)
    yN = rk4(lambda t, z: beta(z, mdl), np.concatenate([g0, [0, 0, 0]]), 0, T, 4000)
    gcf = 1 / np.sqrt(1 / g0**2 - 2 * b * T / K16)
    d = np.max(np.abs(yN[:3] - gcf))
    print(f"  {mdl}: RK4 gauge at 1e16 vs closed form: {d:.2e}")
    check(f"{mdl} gauge closed form (tol 1e-9)", d < 1e-9)
ya = np.sqrt(2) * MTAU / V_EW
f19, f20 = 3 * ya**2 / (4 * K16), ya**2 / (2 * K16)
print(f"  y_tau(MZ) = {ya:.5f}; 3y^2/64pi^2 = {f19:.4e} (capture 4.785e-07); y^2/32pi^2 = {f20:.4e} (capture 3.190e-07)")
check("Eq.(19)/(20) prefactors equal capture (4 s.f.)", f"{f19:.3e}" == "4.785e-07" and f"{f20:.3e}" == "3.190e-07")
CAP_J = {("SM", None): -2.8014e-05, ("MSSM", 5): 3.3201e-04, ("MSSM", 10): 1.3068e-03,
         ("MSSM", 30): 1.2807e-02, ("MSSM", 50): 4.5517e-02}
MODELS = list(CAP_J)
Fc = {}
for key in MODELS:
    F, yback, y0 = transfer(*key)
    Fc[key] = F
    J = -np.log(F[2, 2].real) / 2
    fact = np.max(np.abs(F - np.sqrt(np.outer(np.diag(F), np.diag(F)))))
    print(f"  {key[0]}{'' if key[1] is None else ' tb=' + str(key[1])}: J_tau = -ln F_tautau/2 = {J:+.5e} (capture {CAP_J[key]:+.4e},"
          f" rel {abs(J/CAP_J[key]-1):.1e}); max|F_ij - sqrt(F_ii F_jj)| = {fact:.1e}; round-trip |y(MZ)-y0| = {np.max(np.abs(yback-y0)):.1e};"
          f" Im F max {np.max(np.abs(F.imag)):.1e}")
    check(f"  J_tau matches capture (tol 1e-4 rel; capture printed to 5 s.f.)", abs(J / CAP_J[key] - 1) < 1e-4)
# step-size check on the hardest case
F2, _, _ = transfer("MSSM", 50, nper=8000)
dF = np.max(np.abs(F2 - Fc[("MSSM", 50)]))
print(f"  RK4 step halving, MSSM tb=50: max|dF| = {dF:.1e}")
check("RK4 converged (tol 1e-10)", dF < 1e-10)
k = seed(np.array([0.01, 0.02, 0.05]), 0.6, 0.7, 2.1)
S = np.array([[1, 0, 0], [0, 0, -1], [0, -1, 0]])
print(f"  seed mu-tau reflection (swap + tau -> -tau): max|k - S k S| = {np.max(np.abs(k - S @ k @ S)):.1e}")
check("seed is reflection-even (tol 1e-15)", np.max(np.abs(k - S @ k @ S)) < 1e-15)

# ----------------------------------------------------------------- sweep
print("\n" + "=" * 76)
print("SWEEP: 8x8 phases (0..315 step 45) at M1 = 1e14 GeV; d23 = th23(MZ) - 45 deg; converged = residual < 1e-8")
PH = np.arange(0, 360, 45) * D2R
cases = [("NO", "m_light=0", 0.0), ("NO", "Sum=0.12", ml_for_sum(0.12, "NO")), ("NO", "Sum=0.072", ml_for_sum(0.072, "NO")),
         ("NO", "Sum=0.064", ml_for_sum(0.064, "NO")), ("IO", "m_light=0", 0.0), ("IO", "Sum=0.12", ml_for_sum(0.12, "IO"))]
R = {}
sign_ok = True
for key in MODELS:
    C_hi = -1.5 if key[0] == "SM" else 1.0
    for order, lab, ml in cases:
        tgt = targets(order, ml)
        d23, t13, conv = [], [], 0
        for p1 in PH:
            for p2 in PH:
                kh, kz, res, _ = shoot(Fc[key], tgt, order, p1, p2)
                if res < 1e-8:
                    conv += 1
                    _, a = obs(kz, order)
                    d23.append(a[2] - 45); t13.append(a[1])
        d23, t13 = np.array(d23), np.array(t13)
        R[(key, order, lab)] = (d23, t13)
        # d23 = th23(MZ) - th23(M1) = -int (dth23/dt) dt over the upward t-range, so the record's rule for
        # dth23/dt, -sign(C) sign(Dm2_atm), predicts sign(d23) = +sign(C) sign(Dm2_atm). Test that, and count the
        # literal reading (sign(d23) = -sign(C) sign(Dm2_atm)) separately.
        expect = +np.sign(C_hi) * (1 if order == "NO" else -1)
        lit_hits = int(np.sum(np.sign(d23) == -expect))
        sgn_here = np.all(np.sign(d23) == expect)
        sign_ok &= bool(sgn_here)
        inwin = np.sum((d23 >= WIN[0]) & (d23 <= WIN[1]))
        name = key[0] + ("" if key[1] is None else f" tb={key[1]}")
        print(f"  {name:12s} {order} {lab:10s} conv {conv:2d}/64  d23 {d23.min():+9.4f} .. {d23.max():+9.4f}"
              f"  sign {'+' if expect > 0 else '-'} all: {sgn_here} (literal-reading hits {lit_hits})  in [{WIN[0]:+.1f},{WIN[1]:+.1f}]: {inwin:2d}  max th13 {t13.max():.4f}")
check("sign(dth23/dt) = -sign(C) sign(Dm2_atm), i.e. sign(th23(MZ)-45) = +sign(C) sign(Dm2_atm), at every converged point"
      " (SM/MSSM x NO/IO); literal 'sign(th23-45) = -sign(C) sign(Dm2_atm)' holds at 0 points", sign_ok)
sm_max = max(np.max(np.abs(R[(("SM", None), "NO", l)][0])) for l in ("m_light=0", "Sum=0.12", "Sum=0.072", "Sum=0.064"))
print(f"  SM NO max |d23| over m_light=0 and the three LCDM bounds: {sm_max:.5f} deg (capture 0.0026)")
check("SM max|d23| == capture 0.0026 to 4 dp", round(sm_max, 4) == 0.0026)
d, _ = R[(("MSSM", 50), "NO", "Sum=0.12")]
n_in = int(np.sum((d >= WIN[0]) & (d <= WIN[1])))
print(f"  MSSM tb=50 NO Sum=0.12: d23 {d.min():+.4f} .. {d.max():+.4f}, in window {n_in}/{len(d)} (capture +0.4020 .. +4.2125, 23/64)")
check("MSSM tb50 Sum0.12 range (tol 1e-3 deg) and window count 23/64", abs(d.min() - 0.4020) < 1e-3 and abs(d.max() - 4.2125) < 1e-3 and n_in == 23 and len(d) == 64)
m72 = R[(("MSSM", 50), "NO", "Sum=0.072")][0].max(); m64 = R[(("MSSM", 50), "NO", "Sum=0.064")][0].max()
print(f"  MSSM tb=50 max d23: DESI DR1 (0.072) {m72:+.4f}, DR2 (0.064) {m64:+.4f} (capture +2.0308 / +1.7860)")
check("DESI maxima (tol 1e-3 deg)", abs(m72 - 2.0308) < 1e-3 and abs(m64 - 1.7860) < 1e-3)
t13max = max(R[(key, "NO", l)][1].max() for key in MODELS for l in ("m_light=0", "Sum=0.12", "Sum=0.072", "Sum=0.064"))
print(f"  max th13(MZ) over all LCDM-allowed NO points: {t13max:.4f} deg (capture 1.7847)")
check("th13 max (tol 1e-3 deg)", abs(t13max - 1.7847) < 1e-3)
t13io = max(R[(key, "IO", l)][1].max() for key in MODELS for l in ("m_light=0", "Sum=0.12"))
print(f"  (also IO, LCDM-allowed: max th13(MZ) = {t13io:.4f} deg)")

# ----------------------------------------------------------------- null
print("\n" + "=" * 76)
print("NULL-R (own): seed(phases 0) + random mu-tau-odd complex symmetric A, ||A||/||seed|| = ||odd(k_MZ)||/||k_MZ||;"
      " no running. N = 4000, rng seed 7. Target +3.5.")
rng = np.random.default_rng(7)
odd = lambda k: 0.5 * (k - S @ k @ S)
CAPN = {("SM", None): (0.512, 1.000), ("MSSM", 50): (0.510, 0.103), ("MSSM", 30): (0.524, 0.000)}
for key in (("SM", None), ("MSSM", 30), ("MSSM", 50)):
    tgt = targets("NO", ml_for_sum(0.12, "NO"))
    kh, kz, res, _ = shoot(Fc[key], tgt, "NO", 0.0, 0.0)
    rg = obs(kz, "NO")[1][2] - 45
    rel = np.linalg.norm(odd(kz)) / np.linalg.norm(kz)
    N = 4000
    v = np.empty(N)
    for n in range(N):
        A = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        A = odd(A + A.T)
        A *= rel * np.linalg.norm(kh) / np.linalg.norm(A)
        v[n] = obs(kh + A, "NO")[1][2] - 45
    pp, cl = np.mean(v > 0), np.mean(np.abs(v - 3.5) <= abs(rg - 3.5))
    sd = np.sqrt(max(CAPN[key][1] * (1 - CAPN[key][1]), 0.25 / N) * (1 / N + 1 / 2000))
    sdp = np.sqrt(0.25 * (1 / N + 1 / 2000))
    print(f"  {key[0]}{'' if key[1] is None else ' tb=' + str(key[1])}: RG d23 = {rg:+.4f}, |odd|/|k| = {rel:.3e};"
          f" null P(d23>0) = {pp:.3f} (capture {CAPN[key][0]:.3f}); P(closer than RG) = {cl:.3f} (capture {CAPN[key][1]:.3f})")
    check(f"  null agrees with capture within 4 sigma (binomial, both samples)",
          abs(pp - CAPN[key][0]) < 4 * sdp and abs(cl - CAPN[key][1]) < max(4 * sd, 1e-12))

print("\n" + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
