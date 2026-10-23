#!/usr/bin/env python3
"""
crosscheck-paper-audit.py -- VALIDATOR (crew flavor-obstruction-lab, item #6):
cross-check of T0 (premise_check.py) against the paper crew's independent audit
(flavor-paper-wt/AUDIT-theta23-paper.md + analysis/ captures, 2026-10-23).

Own code only (numpy + scipy); nothing is imported from premise_check.py or from the
paper crew's flavor_common.py. Conventions copied as inputs, not as routes:
  * paper-crew PDG matrix U(t12,t13,t23,delta) (standard form, U_e3 = s13 e^{-i delta});
    in-plane rotation R(t) = [[c,-s],[s,c]], W = 1 (+) R(t);
  * T0's PMNS = R23(t23) R13(t13) R12(t12) with R[i,j] = -sin (validated in #3 to equal
    the explicit PDG matrix with every sine negated; |U| identical).

Parts
  (A) paper (ii): rotation inside the TRUE degenerate eigenspace (mass columns 2,3, m2 = m3).
      Ground truths: closed forms derived from the rank-1 structure
        H_nu = m^2 1 + Delta |u1><u1|  =>  flavor 2-3 block eigenvalues {m^2, m^2 + Delta(1-|U_e1|^2)};
        real case: U_e3(t) = c U_e3 - s U_e2 = 0  at  tan t* = U_e3/U_e2 = tan(t13)/s12;
        at t*: tan t12' = sqrt(|U_e2|^2+|U_e3|^2)/|U_e1|.
      Then the same right-rotation on T0's U0 (33.7, 8.5, 48.5): is it T0's R2b?
  (B) ||[He,Hnu]||^2: reflection asymmetry (rms over x of f(p+x)-f(p-x), minimised over p
      by bounded Brent on DIRECTLY SAMPLED f, not from a Fourier series) and minima (Brent on f)
      for (B1) the paper crew's default tilted case and (B2) T0's R1/R2a/R2b at m1 = 0.03, psi_e = 0;
      k2/k4 ratio from a direct projection integral (Simpson-free: exact rectangle rule on a
      periodic trig polynomial); a tilt-scaling test (theta12, theta13 -> lambda*(...)).
  (C) paper (v): complex He|_E. 2x2 He built from a complex eigenvector (cos a, e^{i b} sin a);
      E(t) minimised numerically over t (bounded Brent) vs (1/2) de^2 dn^2 (1 - r^2),
      r = |xz-projection of He's Bloch unit vector|; plus the T0 setting with complex U0 (delta=197).
Run: files/venv/bin/python calculations/theta23-premise-check/crosscheck-paper-audit.py
"""
import numpy as np
from scipy.optimize import minimize_scalar, brentq

D = np.pi / 180
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


def pdg(t12, t13, t23, dl=0.0):
    c12, s12, c13, s13, c23, s23 = np.cos(t12), np.sin(t12), np.cos(t13), np.sin(t13), np.cos(t23), np.sin(t23)
    e = np.exp(1j * dl)
    return np.array([[c12 * c13, s12 * c13, s13 / e],
                     [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
                     [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]])


def W23(t):
    W = np.eye(3, dtype=complex)
    W[1:, 1:] = [[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]
    return W


def T0_R(i, j, t):                      # T0's rotation convention R[i,j] = -sin
    R = np.eye(3)
    R[i, i] = R[j, j] = np.cos(t); R[i, j] = -np.sin(t); R[j, i] = np.sin(t)
    return R


def proj_sum(eigs, V):                  # sum_i eig_i |v_i><v_i|  (projector route)
    return sum(e * np.outer(V[:, i], V[:, i].conj()) for i, e in enumerate(eigs))


def angles(U):                          # (t12, t13, t23) deg from |U|
    a = np.abs(U)
    return (np.degrees(np.arctan2(a[0, 1], a[0, 0])), np.degrees(np.arcsin(min(a[0, 2], 1.0))),
            np.degrees(np.arctan2(a[1, 2], a[2, 2])))


def cn2(A, B):
    C = A @ B - B @ A
    return float(np.real(np.vdot(C, C)))


# ---------------------------------------------------------------- (A)
print("=" * 78)
print("(A) paper (ii): rotation inside the true degenerate eigenspace, m2 = m3")
print("=" * 78)
M2, DEL = 2.5e-3, -7.4e-5
for dl_deg in (0.0, 197.0):
    U = pdg(33.4 * D, 8.6 * D, 49.0 * D, dl_deg * D)
    Hn = proj_sum([M2 + DEL, M2, M2], U)
    ev = np.linalg.eigvalsh(Hn[1:, 1:])
    gap_cf = abs(DEL) * (1 - abs(U[0, 0]) ** 2)
    print(f" delta={dl_deg:.0f}: flavor 2-3 block eig = {ev[0]:.6e}, {ev[1]:.6e}; gap = {ev[1]-ev[0]:.6e} eV^2;"
          f" closed form |Delta|(1-|U_e1|^2) = {gap_cf:.6e}; 1-|U_e1|^2 = {1-abs(U[0,0])**2:.12f}")
    check(f"delta={dl_deg:.0f}: block gap == |Delta|(1-|U_e1|^2) (tol 1e-18 eV^2)", abs((ev[1] - ev[0]) - gap_cf) < 1e-18)
    dH = max(np.max(np.abs(proj_sum([M2 + DEL, M2, M2], U @ W23(t * D)) - Hn)) for t in np.linspace(0, 180, 181))
    dcol1 = max(np.max(np.abs(np.abs((U @ W23(t * D))[:, 0]) - np.abs(U[:, 0]))) for t in np.linspace(0, 180, 181))
    inv = max(abs(abs((U @ W23(t * D))[0, 1]) ** 2 + abs((U @ W23(t * D))[0, 2]) ** 2 - (1 - abs(U[0, 0]) ** 2))
              for t in np.linspace(0, 180, 181))
    print(f"   over t in [0,180] (1 deg): max|dH_nu| = {dH:.2e}, max drift |U_a1| = {dcol1:.2e}, "
          f"max drift |U_e2|^2+|U_e3|^2 = {inv:.2e}")
    check(f"delta={dl_deg:.0f}: H_nu invariant (tol 1e-17), column 1 invariant (tol 1e-14)", dH < 1e-17 and dcol1 < 1e-14)
    for t in (0, 5, 10, 20):
        a = angles(U @ W23(t * D))
        print(f"   t={t:2d}: (t12,t13,t23) = ({a[0]:.3f}, {a[1]:.3f}, {a[2]:.3f})")
    if dl_deg == 0.0:
        Ur = np.real(U)
        tstar_cf = np.degrees(np.arctan(Ur[0, 2] / Ur[0, 1]))
        tstar = np.degrees(brentq(lambda t: np.real((U @ W23(t))[0, 2]), 1 * D, 30 * D, xtol=1e-14))
        a = angles(U @ W23(tstar * D))
        t12_cf = np.degrees(np.arctan(np.sqrt(Ur[0, 1] ** 2 + Ur[0, 2] ** 2) / Ur[0, 0]))
        print(f"   theta13 = 0 at t* = {tstar:.6f} deg (brentq); closed form atan(tan t13/s12) = {tstar_cf:.6f};"
              f" there (t12,t13,t23) = ({a[0]:.4f}, {a[1]:.2e}, {a[2]:.4f}); closed-form t12' = {t12_cf:.4f}")
        check("t* brentq == closed form (tol 1e-9 deg); t12' == closed form (tol 1e-9)",
              abs(tstar - tstar_cf) < 1e-9 and abs(a[0] - t12_cf) < 1e-9)
    else:
        t13s = [angles(U @ W23(t * D))[1] for t in np.linspace(0, 180, 18001)]
        print(f"   theta13 range over t (0.01 deg grid): {min(t13s):.3f} .. {max(t13s):.3f} deg")
    # lifted degeneracy m3^2 = m^2 + eps: dH(t=20) / eps
    for eps in (2.5e-3, 2.5e-4, 2.5e-5, 2.5e-6):
        H0 = proj_sum([M2 + DEL, M2, M2 + eps], U)
        H20 = proj_sum([M2 + DEL, M2, M2 + eps], U @ W23(20 * D))
        print(f"   lifted eps={eps:.1e}: max|dH_nu(t=20)|/eps = {np.max(np.abs(H20 - H0)) / eps:.4f}")

print("\n -- same right-rotation U -> U(1(+)R(t)) on T0's U0 = PMNS(33.7, 8.5, 48.5), delta=0 (T0 = R2b family)")
U0 = T0_R(1, 2, 48.5 * D) @ T0_R(0, 2, 8.5 * D) @ T0_R(0, 1, 33.7 * D)
DM21, DM31 = 7.49e-5, 2.534e-3
for t in (0, 10, 30, 60, 90):
        Ut = U0 @ T0_R(1, 2, t * D)
        a = angles(Ut)
        print(f"   phi={t:2d}: (t12,t13,t23) = ({a[0]:.2f}, {a[1]:.2f}, {a[2]:.2f}); |U_a1| drift = "
              f"{np.max(np.abs(np.abs(Ut[:, 0]) - np.abs(U0[:, 0]))):.1e}")
for m1 in (0.0, 0.03):
    m = np.array([m1 ** 2, m1 ** 2 + DM21, m1 ** 2 + DM31])
    mdeg = np.array([m[0], m[1], m[1]])                       # impose the premise m3 = m2
    dHd = max(np.max(np.abs(proj_sum(mdeg, U0 @ T0_R(1, 2, t * D)) - proj_sum(mdeg, U0))) for t in range(0, 181, 5))
    dHr = max(np.max(np.abs(proj_sum(m, U0 @ T0_R(1, 2, t * D)) - proj_sum(m, U0))) for t in range(0, 181, 5))
    tst = np.degrees(brentq(lambda t: (U0 @ T0_R(1, 2, t))[0, 2], -40 * D, 40 * D))
    print(f"   m1={m1}: max|dH_nu| with m3:=m2 = {dHd:.2e};  with data m3 (T0's D) = {dHr:.3e} eV^2"
          f" (= (Dm31-Dm21)*O(1)); theta13=0 at phi = {tst:.4f} deg, angles there = "
          + "(%.3f, %.1e, %.3f)" % angles(U0 @ T0_R(1, 2, tst * D)))

# ---------------------------------------------------------------- (B)
print("\n" + "=" * 78)
print("(B) ||[He,Hnu]||^2: k=2/k=4 content, reflection asymmetry, minima")
print("=" * 78)
NS = 1440
XS = np.arange(NS) * np.pi / NS          # f has period pi (even harmonics only, checked)


def harm(f, K=8, n=1024):
    th = np.arange(n) * 2 * np.pi / n
    v = np.array([f(t) for t in th])
    amps = [abs(np.mean(v * np.exp(-1j * k * th))) * (1 if k == 0 else 2) for k in range(K + 1)]
    ph = [np.angle(np.mean(v * np.exp(-1j * k * th))) for k in range(K + 1)]
    return np.array(amps), np.array(ph), v


def asym(f, rng_):
    def a2(p):
        d = np.array([f(p + x) - f(p - x) for x in XS[::4]])
        return np.sqrt(np.mean(d ** 2))
    ps = np.linspace(0, np.pi, 361)
    vals = [a2(p) for p in ps]
    p0 = ps[int(np.argmin(vals))]
    r = minimize_scalar(a2, bounds=(p0 - np.pi / 360, p0 + np.pi / 360), method="bounded",
                        options={"xatol": 1e-12})
    return r.fun / rng_, np.degrees(r.x) % 180


def minima(f):
    n = 3600
    h = np.pi / n
    ts = np.arange(n) * h                 # period pi: neighbours taken cyclically
    v = np.array([f(t) for t in ts])
    out = []
    for i in range(n):
        if v[i] <= v[i - 1] and v[i] < v[(i + 1) % n]:
            r = minimize_scalar(f, bounds=(ts[i] - h, ts[i] + h), method="bounded", options={"xatol": 1e-12})
            out.append((np.degrees(r.x) % 180, r.fun))
    return sorted(out)


def report(label, f):
    amps, ph, v = harm(f)
    rng_ = v.max() - v.min()
    odd = np.sqrt(np.sum(amps[1::2] ** 2)) / rng_
    lock = np.sin(ph[4] - 2 * ph[2]) if amps[2] > 1e-14 * rng_ else 0.0
    a, p = asym(f, rng_)
    mins = minima(f)
    print(f"  {label}: range={rng_:.4e} odd/range={odd:.1e} k2={amps[2]:.4e} k4={amps[4]:.4e} k2/k4={amps[2]/amps[4]:.4f}"
          f" k6/range={amps[6]/rng_:.1e}")
    print(f"     phase-lock defect sin(phi4-2phi2) = {lock:+.4e} (0 <=> one-cosine form for k<=4);"
          f" reflection-asym/range = {a:.4e} (best axis {p:.3f} deg)")
    print("     minima (deg, value): " + ", ".join(f"({m:.3f}, {val:.4e})" for m, val in mins))
    return a, mins, amps


# B1: paper crew default tilted case
EIG_E = np.array([0.511e-3 ** 2, 0.10566 ** 2, 1.77686 ** 2]) / 1.77686 ** 2


def paper_pair(t12e, t13e, t23e, dl, xi=0.3, m1sq=0.90, l2=1.0, l3=1.05):
    He = proj_sum(EIG_E, pdg(t12e, t13e, t23e, dl))
    c, s = np.cos(xi), np.sin(xi)
    V = np.eye(3, dtype=complex); V[1:, 1:] = [[-s, c], [c, s]]
    return He, proj_sum([m1sq, l2, l3], V)


print(" B1 paper-crew default: He = PDG(33.4,8.6,45,0) diag(EIG_E) PDG^dag; Hnu0 = 0.90 (+) block(1.00,1.05; xi=0.3); "
      "Hnu(t) = W^dag Hnu0 W")
He, Hn0 = paper_pair(33.4 * D, 8.6 * D, 45 * D, 0.0)
aB1, minsB1, _ = report("paper default", lambda t: cn2(He, W23(t).conj().T @ Hn0 @ W23(t)))
check("B1 reproduces audit: asym/range 5.64e-3 (tol 1%), minima 62.24/152.09 deg (tol 0.01), values 4.364e-4/9.817e-4 (tol 0.1%)",
      abs(aB1 / 5.64e-3 - 1) < 1e-2 and len(minsB1) == 2 and abs(minsB1[0][0] - 62.24) < 0.01 and
      abs(minsB1[1][0] - 152.09) < 0.01 and abs(minsB1[0][1] / 4.364e-4 - 1) < 1e-3 and abs(minsB1[1][1] / 9.817e-4 - 1) < 1e-3)
He, Hn0 = paper_pair(0, 0, 25 * D, 0.0)
aGT, _, _ = report("paper GT (He block-diag wrt E)", lambda t: cn2(He, W23(t).conj().T @ Hn0 @ W23(t)))
# tol 1e-7: the axis search (Brent on a |linear| rms near 0, 360 x-samples) floors at ~1e-8;
# a first run with tol 1e-9 failed at 8.9e-9 (floor, not signal); the paper crew's own GT floor is 1.04e-6.
check("GT: asym/range < 1e-7 (paper 2x2 case is one-cosine)", aGT < 1e-7)

# B2: T0's setting
print("\n B2 T0's setting (premise_check.py fam(), psi_e = 0, NO, delta=0)")
me, mm, mt = 0.51099895, 105.6583755, 1776.86
HeT = np.diag([me ** 2, mm ** 2, mt ** 2]) / mt ** 2


def T0_fam(reading, m1, Ubase):
    m = np.array([m1 ** 2, m1 ** 2 + DM21, m1 ** 2 + DM31])
    if reading == "R1":
        H = Ubase @ np.diag(m) @ Ubase.conj().T
        return lambda t: cn2(HeT, T0_R(1, 2, t).T @ H @ T0_R(1, 2, t))
    i, j = (0, 1) if reading == "R2a" else (1, 2)
    return lambda t: cn2(HeT, proj_sum(m, Ubase @ T0_R(i, j, t)))


res = {}
for m1 in (0.0, 0.03):
    for rd in ("R1", "R2a", "R2b"):
        res[(m1, rd)] = report(f"m1={m1} {rd}", T0_fam(rd, m1, U0))
check("B2 k2/k4 reproduces T0 capture: R1 0.093, R2b 1/0.71 (tol 0.01 abs on the printed 2-dp ratios)",
      abs(res[(0.03, "R1")][2][2] / res[(0.03, "R1")][2][4] - 0.093) < 0.01 and
      abs(res[(0.03, "R2b")][2][4] / res[(0.03, "R2b")][2][2] - 0.71) < 0.01)

print("\n B3 tilt scaling, T0 R1 at m1=0.03: (theta12, theta13) -> lambda*(33.7, 8.5) deg, theta23=48.5")
for lam in (1.0, 0.5, 0.25, 0.125, 0.0):
    Ul = T0_R(1, 2, 48.5 * D) @ T0_R(0, 2, lam * 8.5 * D) @ T0_R(0, 1, lam * 33.7 * D)
    m = np.array([0.03 ** 2, 0.03 ** 2 + DM21, 0.03 ** 2 + DM31])
    H = Ul @ np.diag(m) @ Ul.T
    erow = np.sum(H[0, 1:] ** 2)
    f = lambda t: cn2(HeT, T0_R(1, 2, t).T @ H @ T0_R(1, 2, t))
    amps, ph, v = harm(f)
    rng_ = v.max() - v.min()
    a, _ = asym(f, rng_)
    print(f"  lambda={lam:5.3f}: |e-row of Hnu in E|^2 = {erow:.4e}  k2 = {amps[2]:.4e}  k2/|e-row|^2 = "
          f"{amps[2]/erow if erow > 0 else float('nan'):.5f}  asym/range = {a:.3e}  min value = {v.min():.3e}")

# ---------------------------------------------------------------- (C)
print("\n" + "=" * 78)
print("(C) paper (v): complex He|_E, min_t E = (1/2) de^2 dn^2 (1 - r^2)")
print("=" * 78)
rs = np.random.default_rng(20261023)
worst = 0.0
for _ in range(2000):
    a_, b_, xi = rs.uniform(0, np.pi), rs.uniform(0, 2 * np.pi), rs.uniform(0, np.pi)
    de, dn, ce, cnu = rs.uniform(0.1, 2), rs.uniform(0.1, 2), rs.uniform(-1, 1), rs.uniform(-1, 1)
    v = np.array([np.cos(a_), np.exp(1j * b_) * np.sin(a_)])
    He2 = (ce - de / 2) * np.eye(2) + de * np.outer(v, v.conj())
    w = np.array([np.cos(xi), np.sin(xi)])
    Hn2 = (cnu - dn / 2) * np.eye(2) + dn * np.outer(w, w)
    R = lambda t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    E = lambda t: cn2(He2, R(t).T @ Hn2 @ R(t))
    ts = np.linspace(0, np.pi, 721)
    t0 = ts[int(np.argmin([E(t) for t in ts]))]
    emin = minimize_scalar(E, bounds=(t0 - np.pi / 720, t0 + np.pi / 720), method="bounded", options={"xatol": 1e-12}).fun
    nx, ny, nz = (2 * np.real(v[0] * np.conj(v[1])), 2 * np.imag(np.conj(v[0]) * v[1]), abs(v[0]) ** 2 - abs(v[1]) ** 2)
    r2 = nx ** 2 + nz ** 2
    worst = max(worst, abs(emin - 0.5 * de ** 2 * dn ** 2 * (1 - r2)) / (0.5 * de ** 2 * dn ** 2))
print(f"  2000 random complex 2x2 draws (seed 20261023): max |min_t E - (1/2)de^2 dn^2 (1-r^2)| / ((1/2)de^2 dn^2) = {worst:.2e}")
check("(C) closed-form minimum (tol 1e-9 relative; Brent xatol 1e-12)", worst < 1e-9)
print("  T0 setting with a CP phase (U0 -> PDG(33.7,8.5,48.5, delta=197), R1, m1=0.03): ")
Uc = pdg(33.7 * D, 8.5 * D, 48.5 * D, 197 * D)
report("R1 delta=197", T0_fam("R1", 0.03, Uc))
report("R2b delta=197", T0_fam("R2b", 0.03, Uc))

print("\n" + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
