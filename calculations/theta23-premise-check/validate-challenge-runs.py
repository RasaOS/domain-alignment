#!/usr/bin/env python3
"""
validate-challenge-runs.py -- VALIDATOR (crew flavor-obstruction-lab, item #7): the new runs
the adversary challenge (files/R1-T0-challenge.md, items 2, 5, 6, 7) asks for on T0.

T0 inputs, unchanged (premise_check.py): NuFIT theta12 = 33.7, theta13 = 8.5, theta23 = 48.5 deg;
Dm21 = 7.49e-5, Dm31 = 2.534e-3 (NO), |Dm32| = 2.510e-3 (IO) eV^2 (relayed, arXiv:2410.05380v2);
H_e = R23(psi_e) diag(m_e^2, m_mu^2, m_tau^2)/m_tau^2 R23(psi_e)^T; T0's rotation convention
R[i,j] = -sin; PMNS = R23 R13 R12 (with a CP phase: R23 . U13(delta) . R12, U13 the standard
delta-carrying 1-3 rotation).  Own code; nothing imported from premise_check.py.

Parts
  (2) wider functional class. Seven invariants of (H_e, H_nu(theta)):
        f1 Tr(HeHn)  f2 Tr(He^2Hn)  f3 Tr(HeHn^2)  f4 ||[He,Hn]||^2      (T0's four)
        f5 Tr(He^2Hn^2)  f6 ||[He Hn He, Hn]||^2  f7 Im Tr([He,Hn]^3)   (added; f7 is CP-odd)
      readings R1/R2a/R2b, m1 = 0.03, delta in {0, 197 deg}, psi_e in {0, 0.3, 0.7, 1.1}:
      minimiser theta* (3600-pt grid + bounded Brent) and PMNS (theta12,theta13,theta23) = angles of U_e^dag U(theta*).
      Ground truth: at delta = 0, f1..f4 minimisers reproduce T0's capture (R1 theta23 ~ 90).
  (5) solar test extended by U -> U R13(phi): angles and |U_a3| for phi = 0,10,30,60,90 deg, both
      rotation-sign conventions (adversary hand number at phi=10: th23 48.5 -> 42.7, th13 -> 16.8,
      |Umu3| = 0.650, |Utau3| = 0.703).
  (6) inverted mass table: for each bound B (0.12, 0.072, 0.064 eV; LCDM, relayed) and ordering,
      m_lightest with Sum m = B (brentq), and the eps = |m_j - m_i|/mean for each pair there;
      eps is monotone decreasing in m_lightest, so B allows only eps >= that value.
      Ground truth: at m_lightest = 0 the NO/IO sums equal T0's 0.05899 / 0.10094 eV.
  (7) cosmology-independent bound: m_beta = sqrt(sum_i |U_ei|^2 m_i^2) (NO, IO) for T0's eps rows and
      the eps at which m_beta = 0.45 eV (KATRIN 2024, arXiv:2406.13516, 90% CL; relayed, not re-fetched).
Run: files/venv/bin/python calculations/theta23-premise-check/validate-challenge-runs.py
"""
import numpy as np
from scipy.optimize import minimize_scalar, brentq

D = np.pi / 180
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


def R(i, j, t, sgn=-1):
    M = np.eye(3, dtype=complex)
    M[i, i] = M[j, j] = np.cos(t); M[i, j] = sgn * np.sin(t); M[j, i] = -sgn * np.sin(t)
    return M


def pmns(t12, t13, t23, dl=0.0, sgn=-1):
    U13 = R(0, 2, t13, sgn)
    U13[0, 2] *= np.exp(-1j * dl); U13[2, 0] *= np.exp(1j * dl)
    return R(1, 2, t23, sgn) @ U13 @ R(0, 1, t12, sgn)


def angles(U):
    a = np.abs(U)
    return (np.degrees(np.arctan2(a[0, 1], a[0, 0])), np.degrees(np.arcsin(min(a[0, 2], 1.0))),
            np.degrees(np.arctan2(a[1, 2], a[2, 2])))


DM21, DM31, DM32IO = 7.49e-5, 2.534e-3, 2.510e-3
me, mm, mt = 0.51099895, 105.6583755, 1776.86
HeD = np.diag([me ** 2, mm ** 2, mt ** 2]).astype(complex) / mt ** 2


def comm(A, B):
    return A @ B - B @ A


def fro2(C):
    return float(np.real(np.vdot(C, C)))


NAMES = ["Tr(HeHn)", "Tr(He2Hn)", "Tr(HeHn2)", "||[He,Hn]||2", "Tr(He2Hn2)", "||[HeHnHe,Hn]||2", "ImTr([He,Hn]^3)"]
FUNCS = [lambda e, n: np.real(np.trace(e @ n)),
         lambda e, n: np.real(np.trace(e @ e @ n)),
         lambda e, n: np.real(np.trace(e @ n @ n)),
         lambda e, n: fro2(comm(e, n)),
         lambda e, n: np.real(np.trace(e @ e @ n @ n)),
         lambda e, n: fro2(comm(e @ n @ e, n)),
         lambda e, n: np.imag(np.trace(np.linalg.matrix_power(comm(e, n), 3)))]


def family(reading, U0, m, psi):
    Ue = R(1, 2, psi)
    He = Ue @ HeD @ Ue.conj().T
    Dm = np.diag(m).astype(complex)
    def at(t):
        if reading == "R1":
            U = R(1, 2, t).conj().T @ U0
        elif reading == "R2a":
            U = U0 @ R(0, 1, t)
        else:
            U = U0 @ R(1, 2, t)
        return He, U @ Dm @ U.conj().T, Ue.conj().T @ U
    return at


def minimiser(fn, at):
    ts = np.arange(3600) * np.pi / 3600
    v = np.array([fn(*at(t)[:2]) for t in ts])
    i = int(np.argmin(v))
    r = minimize_scalar(lambda t: fn(*at(t)[:2]), bounds=(ts[i] - np.pi / 3600, ts[i] + np.pi / 3600),
                        method="bounded", options={"xatol": 1e-10})
    return r.x, r.fun, v.max() - v.min()


print("=" * 78)
print("(2) wider functional class: minimiser theta* and PMNS angles there (m1 = 0.03, NO)")
print("=" * 78)
m1 = 0.03
m = np.array([m1 ** 2, m1 ** 2 + DM21, m1 ** 2 + DM31])
T0_R1_t23 = []
for dl in (0.0, 197.0):
    U0 = pmns(33.7 * D, 8.5 * D, 48.5 * D, dl * D)
    print(f"\n delta = {dl:.0f} deg; U0 unitary: {np.max(np.abs(U0 @ U0.conj().T - np.eye(3))):.1e}")
    for rd in ("R1", "R2a", "R2b"):
        print(f"  reading {rd}")
        for k, (nm, fn) in enumerate(zip(NAMES, FUNCS)):
            row = []
            for psi in (0.0, 0.3, 0.7, 1.1):
                at = family(rd, U0, m, psi)
                ts, fv, rg = minimiser(fn, at)
                a = angles(at(ts)[2])
                row.append((psi, np.degrees(ts), a, rg))
                if dl == 0.0 and rd == "R1" and k < 4:
                    T0_R1_t23.append(a[2])
            flat = max(r[3] for r in row)
            t23s = [r[2][2] for r in row]
            print(f"    {nm:18s} range={flat:.2e} " + " ".join(
                f"psi={p:.1f}:th*={t:6.2f}({a[0]:5.2f},{a[1]:5.2f},{a[2]:5.2f})" for p, t, a, _ in row)
                + f"  | th23 spread {max(t23s)-min(t23s):.3f}")
check("ground truth: delta=0 R1, T0's four invariants -> PMNS theta23 in [89.85, 90.00] for every psi_e (T0 capture 89.88-90.00)",
      all(89.85 <= x <= 90.0001 for x in T0_R1_t23))

print("\n" + "=" * 78)
print("(5) solar test extended: U -> U R13(phi), U0 = PMNS(33.7, 8.5, 48.5), delta = 0")
print("=" * 78)
for sgn, lab in ((-1, "T0 convention R[i,j]=-sin"), (+1, "opposite sign R[i,j]=+sin")):
    U0 = pmns(33.7 * D, 8.5 * D, 48.5 * D, 0.0, sgn=-1)
    print(f" rotation {lab} (U0 always T0's)")
    for phi in (0, 10, 30, 60, 90):
        U = U0 @ R(0, 2, phi * D, sgn)
        a = angles(U); c3 = np.abs(U[:, 2])
        print(f"   phi={phi:2d}: (th12,th13,th23)=({a[0]:6.2f},{a[1]:6.2f},{a[2]:6.2f})  |U_e3|,|U_mu3|,|U_tau3| = "
              f"{c3[0]:.4f}, {c3[1]:.4f}, {c3[2]:.4f}  |U_a2| drift = {np.max(np.abs(np.abs(U[:,1])-np.abs(U0[:,1]))):.1e}")
print(" adversary hand number (phi=10): th23 42.7, th13 16.8, |Umu3| 0.650, |Utau3| 0.703. All four sign combinations:")
for su in (-1, +1):
    for sr in (-1, +1):
        U = pmns(33.7 * D, 8.5 * D, 48.5 * D, 0.0, sgn=su) @ R(0, 2, 10 * D, sr)
        a = angles(U)
        print(f"   U0 sines {'negated (T0)' if su < 0 else 'PDG +    '} , R13 sign {sr:+d}: th12 {a[0]:.2f} th13 {a[1]:.2f} th23 {a[2]:.2f}"
              f"  |Umu3| {abs(U[1,2]):.3f} |Utau3| {abs(U[2,2]):.3f}")

print("\n" + "=" * 78)
print("(6) inverted table: m_lightest at Sum m = bound, and eps per pair there (LCDM bounds, relayed)")
print("=" * 78)


def masses(ml, order):
    if order == "NO":
        return np.array([ml, np.sqrt(ml ** 2 + DM21), np.sqrt(ml ** 2 + DM31)])
    m3 = ml; m2 = np.sqrt(m3 ** 2 + DM32IO); m1_ = np.sqrt(m2 ** 2 - DM21)
    return np.array([m1_, m2, m3])


def eps(a, b):
    return abs(a - b) / ((a + b) / 2)


s0 = {o: masses(0.0, o).sum() for o in ("NO", "IO")}
print(f" Sum at m_lightest = 0: NO {s0['NO']:.5f}, IO {s0['IO']:.5f} eV")
io_cf = np.sqrt(DM32IO) + np.sqrt(DM32IO - DM21)          # m2 + m1 with m1^2 = m2^2 - Dm21 (IO: m1 < m2)
io_T0 = np.sqrt(DM32IO) + np.sqrt(DM32IO + DM21)          # T0 capture's sanity line (premise_check.py:255)
print(f" closed forms: NO sqrt(Dm21)+sqrt(Dm31) = {np.sqrt(DM21)+np.sqrt(DM31):.5f}; IO sqrt|Dm32| + sqrt(|Dm32|-Dm21) = {io_cf:.5f};"
      f" T0's IO sanity line uses +Dm21: {io_T0:.5f} (inconsistent with its own eps-table m1^2 = m2^2 - Dm21)")
check("ground truth: NO hierarchical sum equals T0 capture 0.05899 (5 dp); IO equals the closed form (1e-15)",
      round(s0["NO"], 5) == 0.05899 and abs(s0["IO"] - io_cf) < 1e-15)
for o in ("NO", "IO"):
    mm0 = masses(0.0, o)
    print(f" {o} at m_lightest=0: eps12={eps(mm0[0],mm0[1]):.4f} eps23={eps(mm0[1],mm0[2]):.4f} eps13={eps(mm0[0],mm0[2]):.4f}")
    for B in (0.12, 0.072, 0.064):
        if s0[o] >= B:
            print(f"   {o} bound {B}: no solution (Sum at m_lightest=0 is {s0[o]:.5f} >= {B}) -> ordering excluded by this bound")
            continue
        ml = brentq(lambda x: masses(x, o).sum() - B, 0.0, 1.0, xtol=1e-15)
        mm_ = masses(ml, o)
        print(f"   {o} bound {B}: m_lightest = {ml:.5f} eV, masses = {mm_[0]:.5f}, {mm_[1]:.5f}, {mm_[2]:.5f};"
              f" min allowed eps12={eps(mm_[0],mm_[1]):.4f} eps23={eps(mm_[1],mm_[2]):.4f} eps13={eps(mm_[0],mm_[2]):.4f}")

print("\n" + "=" * 78)
print("(7) KATRIN 2024: m_beta < 0.45 eV (relayed). m_beta for T0's eps rows (pair nu2-nu3)")
print("=" * 78)
Ue2 = np.abs(pmns(33.7 * D, 8.5 * D, 48.5 * D)[0]) ** 2


def mbeta(ml, o):
    return np.sqrt(np.sum(Ue2 * masses(ml, o) ** 2))


def ml_for_eps23(e, o):
    return brentq(lambda x: eps(*masses(x, o)[1:]) - e, 1e-9, 100.0, xtol=1e-15)


for o in ("NO", "IO"):
    for e in (0.1, 0.03, 0.01, 0.001):
        ml = ml_for_eps23(e, o)
        mb = mbeta(ml, o)
        print(f"   {o} eps23={e:<6}: m_lightest={ml:.5f} Sum={masses(ml,o).sum():.5f} m_beta={mb:.5f} eV -> "
              f"{'allowed' if mb < 0.45 else 'EXCLUDED'} by m_beta<0.45")
    mlK = brentq(lambda x: mbeta(x, o) - 0.45, 0.0, 10.0, xtol=1e-15)
    mmK = masses(mlK, o)
    print(f"   {o}: m_beta = 0.45 at m_lightest={mlK:.5f}, Sum={mmK.sum():.5f}; eps23 there = {eps(mmK[1],mmK[2]):.5f}"
          f" (KATRIN allows eps23 >= this)")

print("\n" + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
