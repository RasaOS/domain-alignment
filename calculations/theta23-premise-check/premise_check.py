#!/usr/bin/env python3
"""
premise_check.py -- does the theta23 obstruction (paper v2) survive when E is
(R1) the exact mu-tau flavor plane, vs (R2) a near-degenerate eigenspace of
H_nu = U diag(m^2) U^T with measured theta12, theta13?

Sections (the order is the gate order; no novel number before GATE passes):
  GATE   : closed forms (paper v2 tex:293-297, 343-344) to < 1e-12 on the paper's
           own 2x2 operators; E == 0 at exact degeneracy; the 3x3 code reproduces
           the same closed forms when H_nu is block-decoupled.
  PART 2 : harmonic spectra (k<=8) of Tr(He Hnu), Tr(He^2 Hnu), Tr(He Hnu^2),
           ||[He,Hnu]||^2 under R1 / R2a (E=span(nu1,nu2)) / R2b (E=span(nu2,nu3));
           stationary points vs the H_e orientation psi_e (the external input).
  PART 3 : solar-pair test, U -> U R12(phi) vs U -> U R23(phi).
  PART 4 : m2 ~ m3 : m_lightest and Sum m_nu vs cosmological bounds.

Deterministic, numpy only. delta_CP = 0 throughout (real PMNS) -- stated choice.
Inputs (NuFIT 6.0, arXiv:2410.05380v2 Table 1 as relayed by the manager):
theta12=33.7, theta13=8.5, theta23=48.5 deg (NO IC19 w/o SK), dm21=7.49e-5 eV^2,
dm31=+2.534e-3 (NO), dm32=-2.510e-3 (IO). Cosmology: 0.12 (Planck18+BAO),
0.072 (DESI DR1+CMB), 0.064 eV (DESI DR2+CMB, arXiv:2503.14738).
"""
import numpy as np

D2R = np.pi / 180.0
SX = np.array([[0, 1], [1, 0]], float)
SZ = np.array([[1, 0], [0, -1]], float)
ok_all = True


def rot2(t):
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])


def herm2(gap, xi, c):
    n = np.cos(2 * xi) * SZ + np.sin(2 * xi) * SX
    return c * np.eye(2) + (gap / 2.0) * n


def R3(i, j, t):
    """3x3 rotation in the (i,j) plane (0-indexed)."""
    R = np.eye(3)
    R[i, i] = R[j, j] = np.cos(t)
    R[i, j] = -np.sin(t)
    R[j, i] = np.sin(t)
    return R


def R12(t): return R3(0, 1, t)
def R13(t): return R3(0, 2, t)
def R23(t): return R3(1, 2, t)


def pmns(t12, t13, t23):
    return R23(t23) @ R13(t13) @ R12(t12)


def angles(U):
    """(theta12, theta13, theta23) in degrees from |U| (standard parametrization)."""
    s13 = abs(U[0, 2])
    c13 = np.sqrt(1 - s13 ** 2)
    return (np.degrees(np.arcsin(abs(U[0, 1]) / c13)), np.degrees(np.arcsin(s13)),
            np.degrees(np.arcsin(abs(U[1, 2]) / c13)))


def cn2(A, B):
    C = A @ B - B @ A
    return float(np.sum(C ** 2))


def invariants(He, Hn):
    return np.array([np.trace(He @ Hn), np.trace(He @ He @ Hn),
                     np.trace(He @ Hn @ Hn), cn2(He, Hn)])


INV_NAMES = ["Tr(He Hnu)", "Tr(He^2 Hnu)", "Tr(He Hnu^2)", "||[He,Hnu]||^2"]


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


# ============================== GATE ========================================
print("=" * 78)
print("GATE: paper-v2 closed forms on the paper's 2x2 operators (tol 1e-12)")
print("=" * 78)
de, dnu, xi_e, xi_nu, c_e, c_nu = 3.0, 1.7, 0.35, 0.9, 1.0, 0.5   # verifier's choices
psi0 = xi_e - xi_nu
He2, Hnu0 = herm2(de, xi_e, c_e), herm2(dnu, xi_nu, c_nu)
TH = np.linspace(-np.pi / 2, np.pi / 2, 20001)
Hnu2 = lambda t: rot2(t).T @ Hnu0 @ rot2(t)
tr_num = np.array([np.trace(He2 @ Hnu2(t)) for t in TH])
tr_cf = 2 * c_e * c_nu + 0.5 * de * dnu * np.cos(2 * (psi0 + TH))
E_num = np.array([cn2(He2, Hnu2(t)) for t in TH])
E_cf = 0.5 * de ** 2 * dnu ** 2 * np.sin(2 * (psi0 + TH)) ** 2
d1, d2 = np.max(np.abs(tr_num - tr_cf)), np.max(np.abs(E_num - E_cf))
print(f"  max|Tr(He Hnu(t)) - closed form (tex:293-297)| = {d1:.3e}")
check("trace closed form < 1e-12", d1 < 1e-12)
print(f"  max|E(t) - (1/2)de^2 dnu^2 sin^2 2(t+psi0) (tex:343-344)| = {d2:.3e}")
check("commutator closed form < 1e-12", d2 < 1e-12)
Edeg = max(cn2(He2, 2.5 * np.eye(2)) for _ in range(1))
print(f"  E at exact degeneracy (Hnu = 2.5*1) = {Edeg:.3e}")
check("E == 0 at degeneracy", Edeg == 0.0)

# 3x3 code consistency: H_e = h_e (+) He2 , H_nu = h_n (+) Hnu0 on (e | mu,tau),
# R(t) acts on the mu-tau plane. Must give the same closed forms (+ the e*e term).
h_e, h_n = 0.7, 1.9
He3 = np.zeros((3, 3)); He3[0, 0] = h_e; He3[1:, 1:] = He2
Hn3 = lambda t: R23(t).T @ (np.block([[np.array([[h_n]]), np.zeros((1, 2))],
                                       [np.zeros((2, 1)), Hnu0]])) @ R23(t)
tr3 = np.array([np.trace(He3 @ Hn3(t)) for t in TH])
E3 = np.array([cn2(He3, Hn3(t)) for t in TH])
d3a = np.max(np.abs(tr3 - (h_e * h_n + tr_cf)))
d3b = np.max(np.abs(E3 - E_cf))
print(f"  3x3 embed: max|Tr - (h_e h_n + closed form)| = {d3a:.3e}; max|E - closed form| = {d3b:.3e}")
check("3x3 embedding reproduces the closed forms < 1e-12", d3a < 1e-12 and d3b < 1e-12)
if not ok_all:
    print("\nGATE FAILED -- no novel numbers quoted.")
    raise SystemExit(1)
print("\nGATE PASSED (the unmodified verifier is run separately; see capture).")

# ============================== inputs ======================================
T12, T13, T23 = 33.7 * D2R, 8.5 * D2R, 48.5 * D2R
DM21, DM31, DM32_IO = 7.49e-5, 2.534e-3, -2.510e-3
U0 = pmns(T12, T13, T23)
# charged-lepton H_e: diag(m_e^2, m_mu^2, m_tau^2)/m_tau^2 (PDG masses MeV: 0.51099895, 105.6583755, 1776.86)
me, mm, mt = 0.51099895, 105.6583755, 1776.86
He_diag = np.diag([me ** 2, mm ** 2, mt ** 2]) / mt ** 2


def nu_masses_NO(m1):
    return np.array([m1, np.sqrt(m1 ** 2 + DM21), np.sqrt(m1 ** 2 + DM31)])


def fam(reading, D, t, psi_e):
    """(He, Hnu(t), U_e) for a reading; He = R23(psi_e) He_diag R23(psi_e)^T, U_e = R23(psi_e)."""
    Ue = R23(psi_e)
    He = Ue @ He_diag @ Ue.T
    if reading == "R1":                      # E = flavor mu-tau plane, rotate nu-sector inside E
        Hn = R23(t).T @ (U0 @ D @ U0.T) @ R23(t)
        U = R23(t).T @ U0
    elif reading == "R2a":                   # E = span(nu1,nu2): U -> U R12(t)
        U = U0 @ R12(t); Hn = U @ D @ U.T
    elif reading == "R2b":                   # E = span(nu2,nu3): U -> U R23(t)
        U = U0 @ R23(t); Hn = U @ D @ U.T
    return He, Hn, Ue, U


def harmonics(f, K=8, n=512):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    y = np.array([f(x) for x in t])
    cols = [np.ones(n)]
    for k in range(1, K + 1):
        cols += [np.cos(k * t), np.sin(k * t)]
    A = np.array(cols).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    amp = [abs(coef[0])] + [np.hypot(coef[2 * k - 1], coef[2 * k]) for k in range(1, K + 1)]
    return np.array(amp), float(np.max(np.abs(A @ coef - y)))


# ============================== PART 2 ======================================
print("\n" + "=" * 78)
print("PART 2: harmonic spectra (amplitude of cos/sin k*theta, k=0..8), psi_e = 0")
print("        amp_k = sqrt(a_k^2+b_k^2); spectra normalised to the largest amp")
print("=" * 78)
for m1 in (0.0, 0.03):
    D = np.diag(nu_masses_NO(m1) ** 2)
    print(f"\n-- NO, m1 = {m1} eV, m^2 = {np.diag(D)}")
    for rd in ("R1", "R2a", "R2b"):
        print(f" reading {rd}")
        for i, nm in enumerate(INV_NAMES):
            amp, res = harmonics(lambda t: invariants(*fam(rd, D, t, 0.0)[:2])[i])
            kosc = 1 + int(np.argmax(amp[1:]))
            print(f"   {nm:16s} k=0 {amp[0]:.3e} | oscillating part: largest k={kosc} amp {amp[kosc]:.3e} "
                  f"(osc/mean {amp[kosc]/amp[0]:.3f}) | amps k=1..8 / largest-osc: "
                  + " ".join(f"{x/amp[kosc]:.1e}" for x in amp[1:]) + f" | fit-resid {res:.1e}")

print("\n-- how degenerate is H_nu on E in each reading? (delta/c = gap/mean of the 2x2 block)")
for m1 in (0.0, 0.03):
    D = np.diag(nu_masses_NO(m1) ** 2)
    blk = {"R1  (H_nu restricted to flavor mu-tau block)": (U0 @ D @ U0.T)[1:, 1:],
           "R2a (nu1,nu2 block of m^2)": D[:2, :2], "R2b (nu2,nu3 block of m^2)": D[1:, 1:]}
    for k, B in blk.items():
        w = np.linalg.eigvalsh(B)
        print(f"   m1={m1}: {k:46s} eig = {w[0]:.4e}, {w[1]:.4e}  gap/mean = {(w[1]-w[0])/w.mean():.4f}")

print("\n-- stationary minimiser theta*(psi_e) of each invariant and the PMNS theta23 there")
print("   (PMNS = U_e^T U(theta*); psi_e = rotation of H_e's eigenframe in the mu-tau plane)")
m1 = 0.03
D = np.diag(nu_masses_NO(m1) ** 2)
grid = np.linspace(0, np.pi, 18001, endpoint=False)
for rd in ("R1", "R2a", "R2b"):
    print(f" reading {rd}, NO m1={m1}")
    for i, nm in enumerate(INV_NAMES):
        row = []
        for psi in (0.0, 0.3, 0.7, 1.1):
            vals = np.array([invariants(*fam(rd, D, t, psi)[:2])[i] for t in grid])
            tstar = grid[np.argmin(vals)]
            He, Hn, Ue, U = fam(rd, D, tstar, psi)
            a = angles(Ue.T @ U)
            row.append((psi, np.degrees(tstar), a))
        print(f"   min {nm:16s} " + " | ".join(
            f"psi={p:.1f}: th*={ts:6.2f} (t12,t13,t23)=({a[0]:5.2f},{a[1]:5.2f},{a[2]:5.2f})"
            for p, ts, a in row))
        spread = np.ptp([r[2][2] for r in row])
        print(f"      spread of PMNS theta23 over psi_e: {spread:.3f} deg ; "
              f"spread of theta*: {np.ptp([r[1] for r in row]):.3f} deg")

# ============================== PART 3 ======================================
print("\n" + "=" * 78)
print("PART 3: solar-pair test. U0 = PMNS(33.7, 8.5, 48.5 deg)")
print("=" * 78)
hdr = "  phi(deg)   |Ue1|   |Ue2|   |Ue3|  |Umu3|  |Utau3| |  th12    th13    th23"
for nm, Rf in (("U -> U R12(phi)  [solar pair, E = nu3-perp]", R12),
               ("U -> U R23(phi)  [nu2-nu3 plane, contrast]", R23)):
    print(f"\n {nm}\n{hdr}")
    base = U0
    dev3 = 0.0
    for ph in (0, 10, 30, 60, 90):
        U = U0 @ Rf(ph * D2R)
        a = angles(U)
        print(f"  {ph:7d}   {abs(U[0,0]):.4f}  {abs(U[0,1]):.4f}  {abs(U[0,2]):.4f}  "
              f"{abs(U[1,2]):.4f}  {abs(U[2,2]):.4f}  | {a[0]:6.2f}  {a[1]:6.2f}  {a[2]:6.2f}")
        dev3 = max(dev3, np.max(np.abs(np.abs(U[:, 2]) - np.abs(U0[:, 2]))))
    print(f"  max change of (|Ue3|,|Umu3|,|Utau3|) over phi: {dev3:.3e}")

# ============================== PART 4 ======================================
print("\n" + "=" * 78)
print("PART 4: m2 ~ m3, eps = |m3-m2|/mbar, mbar=(m2+m3)/2 ; |m3^2-m2^2| = 2 eps mbar^2")
print("=" * 78)
bounds = {"Planck18+BAO": 0.12, "DESI DR1+CMB": 0.072, "DESI DR2+CMB": 0.064}
for ordr, dm32 in (("NO", DM31 - DM21), ("IO", abs(DM32_IO))):
    print(f"\n {ordr}: |dm32| = {dm32:.4e} eV^2"
          + ("  (= dm31 - dm21 with dm21=7.49e-5, dm31=+2.534e-3)" if ordr == "NO" else ""))
    print("   eps      mbar[eV]  m1[eV]    m2[eV]    m3[eV]   m_lightest  Sum[eV]   <0.12 <0.072 <0.064")
    for eps in (0.1, 0.03, 0.01, 0.001):
        mbar = np.sqrt(dm32 / (2 * eps))
        if ordr == "NO":
            m2, m3 = mbar * (1 - eps / 2), mbar * (1 + eps / 2)
            m1sq = m2 ** 2 - DM21
        else:
            m2, m3 = mbar * (1 + eps / 2), mbar * (1 - eps / 2)
            m1sq = m2 ** 2 - DM21
        m1v = np.sqrt(m1sq) if m1sq >= 0 else float("nan")
        S = m1v + m2 + m3
        lt = min(m1v, m2, m3)
        flags = "  ".join("yes" if S < b else "NO " for b in bounds.values())
        print(f"   {eps:<6g}  {mbar:8.5f}  {m1v:8.5f}  {m2:8.5f}  {m3:8.5f}  {lt:9.5f}  {S:8.5f}   {flags}")
    # smallest-eps-independent sanity: the minimum Sum over all eps is bounded below by the
    # hierarchical sum
print("\n sanity: NO hierarchical limit (m1=0): Sum = "
      f"{np.sqrt(DM21)+np.sqrt(DM31):.5f} eV ; IO hierarchical (m3=0): Sum = "
      f"{np.sqrt(abs(DM32_IO))+np.sqrt(abs(DM32_IO)+DM21):.5f} eV")
print("\nALL CHECKS " + ("PASSED" if ok_all else "FAILED"))
