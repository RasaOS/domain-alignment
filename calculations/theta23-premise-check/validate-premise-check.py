#!/usr/bin/env python3
"""
validate-premise-check.py -- VALIDATOR's independent reproduction of
premise_check.py (calculator, item #2) for items (2) harmonic spectra,
(3) solar-pair invariance, (4) eps -> m_lightest / Sum m_nu.

Different route from premise_check.py:
  * PMNS from the explicit closed-form 3x3 matrix (no product of rotations).
  * H_nu(theta) built in the MASS BASIS as a sum of projectors  sum_i m_i^2 |u_i><u_i|
    with the rotated column vectors u_i(theta); never the matrix product U D U^T.
  * Harmonics by FFT (64 samples; exact for trig polynomials of degree <= 8 < 32),
    not least squares.
  * Minimisers by coarse grid + bounded Brent refinement (scipy), not an 18001-point grid.
  * Part 4 masses by root-finding (brentq) on m2, not the closed form mbar = sqrt(dm/2eps).
  * Angles from |U| via arctan2 / arcsin identities different from the calculator's.
Sign convention: the calculator's R_ij(t) has R[i,j] = -sin t; its PMNS is therefore the
explicit PDG matrix with every sine negated.  `SGN = -1` reproduces that; the PDG-sign
variant (SGN = +1) is also run once for the Part 2 minimisers to show convention sensitivity.

Full-precision comparison values are taken by running the calculator's premise_check.py
in-process (runpy, stdout suppressed) and reading its module globals; the printed capture
is parsed for the Part 4 table (printed to 5 decimals).
"""
import io, re, sys, runpy, contextlib, os
import numpy as np
from scipy.optimize import minimize_scalar, brentq

HERE = os.path.dirname(os.path.abspath(__file__))
D2R = np.pi / 180
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


def pmns_explicit(t12, t13, t23, sgn=-1):
    s12, s13, s23 = sgn * np.sin(t12), sgn * np.sin(t13), sgn * np.sin(t23)
    c12, c13, c23 = np.cos(t12), np.cos(t13), np.cos(t23)
    return np.array([
        [c12 * c13, s12 * c13, s13],
        [-s12 * c23 - c12 * s23 * s13, c12 * c23 - s12 * s23 * s13, s23 * c13],
        [s12 * s23 - c12 * c23 * s13, -c12 * s23 - s12 * c23 * s13, c23 * c13]])


def rot(i, j, t, sgn=-1):
    R = np.eye(3)
    c, s = np.cos(t), np.sin(t)
    R[i, i] = R[j, j] = c
    R[i, j], R[j, i] = sgn * s, -sgn * s
    return R


def ang(U):
    """(th12, th13, th23) deg from |U| using tan/sin identities."""
    a = np.abs(U)
    return (np.degrees(np.arctan2(a[0, 1], a[0, 0])), np.degrees(np.arcsin(a[0, 2])),
            np.degrees(np.arctan2(a[1, 2], a[2, 2])))


def hnu_from_columns(U, m2):
    return sum(m2[i] * np.outer(U[:, i], U[:, i]) for i in range(3))


def invariants(He, Hn):
    C = He @ Hn - Hn @ He
    return np.array([np.einsum('ij,ji->', He, Hn), np.einsum('ij,jk,ki->', He, He, Hn),
                     np.einsum('ij,jk,ki->', He, Hn, Hn), np.einsum('ij,ij->', C, C)])


# -------- run the calculator (full precision values), silently ---------------
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    G = runpy.run_path(os.path.join(HERE, "premise_check.py"), run_name="calc")
print("calculator premise_check.py re-run in-process: exit OK, 'ALL CHECKS PASSED' present:",
      "ALL CHECKS PASSED" in buf.getvalue())
check("calculator re-run self-check", "ALL CHECKS PASSED" in buf.getvalue())

# ---------------- inputs (stated independently from the record) -------------
T12, T13, T23 = 33.7 * D2R, 8.5 * D2R, 48.5 * D2R
DM21, DM31, DM32_IO = 7.49e-5, 2.534e-3, 2.510e-3
SGN = -1
U0 = pmns_explicit(T12, T13, T23, SGN)
check("explicit PMNS == calculator U0 (max abs diff < 1e-15)",
      np.max(np.abs(U0 - G["U0"])) < 1e-15)
print(f"    max|U0 - calc U0| = {np.max(np.abs(U0 - G['U0'])):.3e}")
check("U0 orthogonal (1e-15)", np.max(np.abs(U0 @ U0.T - np.eye(3))) < 1e-15)
me, mm, mt = 0.51099895, 105.6583755, 1776.86
HE = np.diag([me ** 2, mm ** 2, mt ** 2]) / mt ** 2


def m2_NO(m1):
    return np.array([m1 ** 2, m1 ** 2 + DM21, m1 ** 2 + DM31])


def family(reading, m2, t, psi, sgn=SGN, U0_=None):
    U0_ = U0 if U0_ is None else U0_
    Ue = rot(1, 2, psi, sgn)
    He = Ue @ HE @ Ue.T
    if reading == "R1":
        U = rot(1, 2, t, sgn).T @ U0_
    elif reading == "R2a":
        U = U0_ @ rot(0, 1, t, sgn)
    else:
        U = U0_ @ rot(1, 2, t, sgn)
    return He, hnu_from_columns(U, m2), Ue, U


# ======================= (2) harmonic spectra ================================
print("\n" + "=" * 78 + "\n(2) harmonic spectra via FFT (N=64), psi_e = 0\n" + "=" * 78)
N = 64
th = 2 * np.pi * np.arange(N) / N
worst_amp = 0.0           # relative error of k=0 and largest-osc amp vs calculator lstsq
worst_k4 = 0.0
invn = ["Tr(HeHn)", "Tr(He2Hn)", "Tr(HeHn2)", "||[He,Hn]||2"]
for m1 in (0.0, 0.03):
    m2 = m2_NO(m1)
    D = np.diag(m2)
    for rd in ("R1", "R2a", "R2b"):
        Y = np.array([invariants(*family(rd, m2, t, 0.0)[:2]) for t in th])   # N x 4
        F = np.fft.rfft(Y, axis=0) / N
        amp = np.vstack([np.abs(F[0]), 2 * np.abs(F[1:9])])                    # k=0..8
        for i in range(4):
            ref_amp, _ = G["harmonics"](lambda t, i=i: G["invariants"](*G["fam"](rd, D, t, 0.0)[:2])[i])
            a = amp[:, i]
            # compare k=0 and every k with ref_amp above 1e-9 of max (below that, lstsq noise)
            for k in range(9):
                if ref_amp[k] > 1e-6 * ref_amp[1:].max() or k == 0:
                    worst_amp = max(worst_amp, abs(a[k] - ref_amp[k]) / ref_amp[k])
            # odd harmonics and k>=5 must vanish (analytic: trig degree <= 2 for the traces, <= 4 for commutator)
            top = 4 if i == 3 else 2
            leak = a[top + 1:].max() / a[1:].max()
            worst_k4 = max(worst_k4, leak)
            kosc = 1 + int(np.argmax(a[1:]))
            print(f"  m1={m1:<4} {rd:3s} {invn[i]:13s} k0={a[0]:.6e} largest-osc k={kosc} amp={a[kosc]:.6e} "
                  f"osc/mean={a[kosc]/a[0]:.4f}  k1/k3 leak={max(a[1],a[3])/a[kosc]:.1e}  k>{top} leak={leak:.1e}")
print(f"  worst relative |FFT - calculator lstsq| over compared harmonics = {worst_amp:.3e}")
check("harmonic amplitudes agree with calculator < 1e-9 relative", worst_amp < 1e-9)
print(f"  worst leakage above analytic degree (2 traces / 4 commutator), relative = {worst_k4:.3e}")
check("no harmonics above degree 2 (traces) / 4 (commutator) < 1e-10", worst_k4 < 1e-10)
# structural claims of the record
Y = np.array([invariants(*family("R1", m2_NO(0.03), t, 0.0)[:2]) for t in th])
A = 2 * np.abs(np.fft.rfft(Y, axis=0)[1:9]) / N
check("R1 commutator: k=4 dominant, k=2/k=4 ~ 0.093 (record)", abs(A[1, 3] / A[3, 3] - 0.093) < 5e-4)
Y = np.array([invariants(*family("R2b", m2_NO(0.03), t, 0.0)[:2]) for t in th])
A = 2 * np.abs(np.fft.rfft(Y, axis=0)[1:9]) / N
check("R2b commutator: k=4/k=2 ~ 0.71 (record)", abs(A[3, 3] / A[1, 3] - 0.71) < 5e-3)

print("\n  degeneracy gap/mean of E-block (via eigvalsh of flavor-basis H and mass-basis blocks)")
dg = {}
for m1 in (0.0, 0.03):
    m2 = m2_NO(m1)
    H0 = hnu_from_columns(U0, m2)
    for nm, B in (("R1", H0[1:, 1:]), ("R2a", np.diag(m2)[:2, :2]), ("R2b", np.diag(m2)[1:, 1:])):
        w = np.linalg.eigvalsh(B)
        g = (w[1] - w[0]) / w.mean()
        dg[(m1, nm)] = g
        print(f"    m1={m1:<4} {nm:3s} gap/mean = {g:.4f}")
rec = {(0.0, "R1"): 1.9181, (0.0, "R2a"): 2.0, (0.0, "R2b"): 1.8852,
       (0.03, "R1"): 1.1209, (0.03, "R2a"): 0.0799, (0.03, "R2b"): 1.1155}
check("gap/mean table agrees with record at 4 decimals",
      all(abs(dg[k] - v) < 5.1e-5 for k, v in rec.items()))

print("\n  minimisers theta*(psi_e) (m1 = 0.03): coarse 3600-pt grid + bounded Brent; PMNS = Ue^T U")
m2 = m2_NO(0.03)
D = np.diag(m2)
rec_t23 = {  # calculator capture: PMNS theta23 at minimiser, per invariant index, per psi
    "R1": {0: [89.88] * 4, 1: [89.88] * 4, 2: [89.95] * 4, 3: [90.00] * 4},
    "R2a": {0: [48.50, 31.31, 8.39, 14.53], 1: [48.50, 31.31, 8.39, 14.53],
            2: [48.50, 31.31, 8.39, 14.53], 3: [48.50, 31.31, 8.39, 14.53]},
    "R2b": {0: [89.96, 89.97, 89.97, 90.00], 1: [90.00] * 4, 2: [89.96, 89.97, 89.97, 90.00],
            3: [90.00, 89.99, 90.00, 90.00]}}
rec_ts = {   # calculator th* (deg), per reading/invariant/psi
    "R1": {0: [138.62, 121.43, 98.51, 75.60], 1: [138.62, 121.43, 98.51, 75.60],
           2: [138.55, 121.36, 98.44, 75.53], 3: [138.50, 121.31, 98.39, 75.48]},
    "R2a": {0: [48.90, 42.80, 13.57, 85.00], 1: [48.85, 42.64, 11.26, 86.01],
            2: [48.90, 42.80, 13.57, 85.00], 3: [138.79, 132.58, 101.14, 176.10]},
    "R2b": {0: [49.09, 66.83, 87.67, 106.74], 1: [49.05, 66.80, 87.65, 106.74],
            2: [49.09, 66.83, 87.67, 106.74], 3: [49.05, 66.79, 87.65, 106.74]}}
# theta23 of exactly-flat-ish minima is poorly conditioned; compare to printed 2-decimals with 0.02 deg
# (calculator grid is 0.01 deg; ours is a Brent refinement), and PMNS-angle values with 0.02 deg.
mis_t, mis_a = 0.0, 0.0
tg = np.linspace(0, np.pi, 3600, endpoint=False)
for rd in ("R1", "R2a", "R2b"):
    for i in range(4):
        for pj, psi in enumerate((0.0, 0.3, 0.7, 1.1)):
            f = lambda t: invariants(*family(rd, m2, t, psi)[:2])[i]
            vals = np.array([f(t) for t in tg])
            j = int(np.argmin(vals))
            r = minimize_scalar(f, bounds=(tg[j] - np.pi / 3600 * 2, tg[j] + np.pi / 3600 * 2),
                                method="bounded", options={"xatol": 1e-12})
            ts = r.x % np.pi
            a = ang(family(rd, m2, ts, psi)[3] if False else (family(rd, m2, ts, psi)[2].T @ family(rd, m2, ts, psi)[3]))
            mis_t = max(mis_t, abs(np.degrees(ts) - rec_ts[rd][i][pj]))
            mis_a = max(mis_a, abs(a[2] - rec_t23[rd][i][pj]))
print(f"  max |theta* - calculator| = {mis_t:.4f} deg (calc grid 0.01 deg, printed 2 dp)")
print(f"  max |PMNS theta23 at minimiser - calculator| = {mis_a:.4f} deg")
check("theta* agrees with calculator within 0.03 deg (grid + print resolution)", mis_t < 0.03)
check("PMNS theta23 at minimiser agrees within 0.03 deg", mis_a < 0.03)
# one-for-one tracking in R1: theta*(psi) - theta*(0) = -psi
f0 = lambda t: invariants(*family("R1", m2, t, 0.0)[:2])[0]
fs = lambda p: (lambda t: invariants(*family("R1", m2, t, p)[:2])[0])
t0 = minimize_scalar(f0, bounds=(2.2, 2.6), method="bounded", options={"xatol": 1e-12}).x
t1 = minimize_scalar(fs(1.1), bounds=(1.0, 1.6), method="bounded", options={"xatol": 1e-12}).x
print(f"  R1 Tr(HeHn): theta*(0) = {np.degrees(t0):.4f}, theta*(1.1) = {np.degrees(t1):.4f}, "
      f"shift = {np.degrees(t0 - t1):.4f} deg vs psi = {np.degrees(1.1):.4f} deg")
check("R1 theta* shifts one-for-one with psi_e (1e-4 deg)", abs(np.degrees(t0 - t1 - 1.1)) < 1e-4)

print("\n  convention sensitivity: same R1/R2a/R2b Tr(HeHn) minimiser, PDG-sign rotations/PMNS (SGN=+1)")
U0p = pmns_explicit(T12, T13, T23, +1)
for rd in ("R1", "R2a", "R2b"):
    out = []
    for psi in (0.0, 0.3, 0.7, 1.1):
        f = lambda t: invariants(*family(rd, m2, t, psi, +1, U0p)[:2])[0]
        vals = np.array([f(t) for t in tg]); j = int(np.argmin(vals))
        ts = minimize_scalar(f, bounds=(tg[j] - 0.002, tg[j] + 0.002), method="bounded",
                             options={"xatol": 1e-12}).x
        He, Hn, Ue, U = family(rd, m2, ts, psi, +1, U0p)
        out.append(ang(Ue.T @ U)[2])
    print(f"    {rd}: theta23 at minimiser over psi_e = " + ", ".join(f"{x:.2f}" for x in out))

# ======================= (3) solar-pair invariance ==========================
print("\n" + "=" * 78 + "\n(3) solar-pair invariance, U -> U R12(phi) vs U R23(phi)\n" + "=" * 78)
# analytic: (U R12(phi)) column 3 == U column 3 exactly, since R12 acts only on columns 1,2.
phis = np.array([0, 10, 30, 60, 90, 17.3, 123.4]) * D2R
dev12 = max(np.max(np.abs((U0 @ rot(0, 1, p, SGN))[:, 2] - U0[:, 2])) for p in phis)
dev23 = max(np.max(np.abs(np.abs((U0 @ rot(1, 2, p, SGN))[:, 2]) - np.abs(U0[:, 2]))) for p in phis[:5])
print(f"  max column-3 change under R12 (7 angles) = {dev12:.3e}")
check("R12: column 3 unchanged < 1e-15", dev12 < 1e-15)
print(f"  max |column-3| change under R23 over the record's 5 angles = {dev23:.6f}")
check("R23 contrast: change = 0.4905 (record) at 4 decimals", abs(dev23 - 0.4905) < 5.1e-5)
# physical invariance: H_nu mass-basis eigenvector of nu3 is unchanged -> H_nu changes only inside span(nu1,nu2)
# when m1 = m2 (degenerate): then H_nu itself is unchanged. Test that with m1=m2 masses.
for ph in (0.3, 1.0):
    Ud = U0 @ rot(0, 1, ph, SGN)
    Hd0 = hnu_from_columns(U0, np.array([0.5, 0.5, 2.0]))
    Hd1 = hnu_from_columns(Ud, np.array([0.5, 0.5, 2.0]))
    print(f"  H_nu with m1=m2: |H(U R12({ph})) - H(U)|max = {np.max(np.abs(Hd1 - Hd0)):.3e}")
check("exactly degenerate pair: H_nu invariant under R12 (< 1e-15)",
      np.max(np.abs(hnu_from_columns(U0 @ rot(0, 1, 0.7, SGN), np.array([.5, .5, 2.]))
                    - hnu_from_columns(U0, np.array([.5, .5, 2.])))) < 1e-15)
print("  table (|Ue1| |Ue2| |Ue3| |Umu3| |Utau3| | th12 th13 th23):")
for nm, (i, j) in (("R12", (0, 1)), ("R23", (1, 2))):
    for p in (0, 10, 30, 60, 90):
        U = U0 @ rot(i, j, p * D2R, SGN)
        a = np.abs(U); g = ang(U)
        print(f"    {nm} {p:3d}  {a[0,0]:.4f} {a[0,1]:.4f} {a[0,2]:.4f} {a[1,2]:.4f} {a[2,2]:.4f} | "
              f"{g[0]:6.2f} {g[1]:6.2f} {g[2]:6.2f}")
cap = open(os.path.join(HERE, "run-2026-10-23.txt")).read()
rec3 = {"R12": [(0, "33.70 8.50 48.50"), (10, "43.70 8.50 48.50"), (30, "63.70 8.50 48.50"),
                (60, "86.30 8.50 48.50"), (90, "56.30 8.50 48.50")],
        "R23": [(0, "33.70 8.50 48.50"), (10, "34.53 2.88 56.82"), (30, "33.72 8.42 73.37"),
                (60, "26.06 23.66 79.63"), (90, "10.18 33.28 47.13")]}
okang = True
for nm, (i, j) in (("R12", (0, 1)), ("R23", (1, 2))):
    for p, s in rec3[nm]:
        g = ang(U0 @ rot(i, j, p * D2R, SGN))
        want = np.array(s.split(), float)
        okang &= bool(np.max(np.abs(np.array(g) - want)) < 5.1e-3)
check("angles of all 10 rows agree with record to 2 decimals (5.1e-3 deg)", okang)

# ======================= (4) eps -> m_lightest / Sum ========================
print("\n" + "=" * 78 + "\n(4) m2~m3: masses by brentq on m2 (no closed form)\n" + "=" * 78)
cap_rows = {}
sec = None
for line in cap.splitlines():
    if line.startswith(" NO: |dm32|"): sec = "NO"
    if line.startswith(" IO: |dm32|"): sec = "IO"
    mt_ = re.match(r"\s+(0\.1|0\.03|0\.01|0\.001)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", line)
    if mt_ and sec:
        cap_rows[(sec, float(mt_.group(1)))] = [float(x) for x in mt_.groups()[1:]]
worst_pr = 0.0
worst_fp = 0.0
Sums = {}
for order in ("NO", "IO"):
    dm32 = DM31 - DM21 if order == "NO" else DM32_IO
    for eps in (0.1, 0.03, 0.01, 0.001):
        r = (1 + eps / 2) / (1 - eps / 2)                 # ratio of larger / smaller of (m2,m3)
        if order == "NO":      # m3 = r m2
            g = lambda m2_: (r * m2_) ** 2 - m2_ ** 2 - dm32
            m2_ = brentq(g, 1e-6, 100, xtol=1e-15, rtol=1e-15); m3_ = r * m2_
        else:                  # m2 = r m3
            g = lambda m3_: (r * m3_) ** 2 - m3_ ** 2 - dm32
            m3_ = brentq(g, 1e-6, 100, xtol=1e-15, rtol=1e-15); m2_ = r * m3_
        m1_ = np.sqrt(m2_ ** 2 - DM21)
        S = m1_ + m2_ + m3_
        lt = min(m1_, m2_, m3_)
        # re-derive eps from the masses as an independent consistency check
        eps_back = abs(m3_ - m2_) / ((m2_ + m3_) / 2)
        Sums[(order, eps)] = S
        # compare with calculator's closed-form numbers at full precision (recompute its formula)
        mbar = np.sqrt(dm32 / (2 * eps))
        if order == "NO": c2, c3 = mbar * (1 - eps / 2), mbar * (1 + eps / 2)
        else: c2, c3 = mbar * (1 + eps / 2), mbar * (1 - eps / 2)
        cS = np.sqrt(c2 ** 2 - DM21) + c2 + c3
        worst_fp = max(worst_fp, abs(S - cS) / cS, abs(eps_back - eps) / eps)
        pr = cap_rows[(order, eps)]                       # mbar m1 m2 m3 lt S
        mine = [(m2_ + m3_) / 2, m1_, m2_, m3_, lt, S]
        worst_pr = max(worst_pr, max(abs(a - b) for a, b in zip(mine, pr)))
        print(f"  {order} eps={eps:<6g} m1={m1_:.5f} m2={m2_:.5f} m3={m3_:.5f} lightest={lt:.5f} "
              f"Sum={S:.5f}  (eps_back={eps_back:.6f})  >0.12:{S>0.12} >0.072:{S>0.072} >0.064:{S>0.064}")
print(f"  max relative |Sum(brentq) - Sum(closed form, full precision)| / eps_back check = {worst_fp:.3e}")
check("brentq masses == closed-form masses < 1e-9 relative", worst_fp < 1e-9)
print(f"  max absolute difference vs printed capture table (5 dp) = {worst_pr:.2e}")
check("agrees with printed capture to rounding (<= 5.1e-6 eV)", worst_pr <= 5.1e-6)
check("every Sum exceeds 0.12, 0.072 and 0.064 eV", all(v > 0.12 for v in Sums.values()))
hier = (np.sqrt(DM21) + np.sqrt(DM31), np.sqrt(DM32_IO) + np.sqrt(DM32_IO + DM21))
print(f"  hierarchical sums: NO {hier[0]:.5f}  IO {hier[1]:.5f}")
check("hierarchical sums 0.05899 / 0.10094", abs(hier[0] - .05899) < 5.1e-6 and abs(hier[1] - .10094) < 5.1e-6)
# monotonic: Sum increases as eps falls; lower bound at eps=0.1 -> 0.3268 > bounds
check("Sum increases monotonically as eps decreases (both orderings)",
      all(Sums[(o, a)] < Sums[(o, b)] for o in ("NO", "IO")
          for a, b in ((0.1, 0.03), (0.03, 0.01), (0.01, 0.001))))

print("\nVALIDATION " + ("PASSED" if ok_all else "FAILED"))
sys.exit(0 if ok_all else 1)
