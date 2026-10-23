#!/usr/bin/env python3
"""
validate-t3b-question.py -- VALIDATOR (crew flavor-obstruction-lab, item #29): the T3b question (t3b_question.py,
run-2026-10-23-t3b.txt) reproduced by an independent route.  No code is shared with the calculator (frame_lib.py,
t3_question.py and t3b_question.py are not imported); the capture is only parsed for comparison.

Own route:
  * U: PDG closed-form entries, real case, s13 -> -s13 at delta = 180.
  * theta_min(r): every R in SO(3) is (axis k, angle t in [0, pi]).  Along one axis, with Rodrigues
    R^T u = k(k.u) + (u - k(k.u)) cos t - (k x u) sin t, M23(t) = u2^T R diag(n) R^T u3 is a trigonometric polynomial
    of degree 2, so z^2 M23 (z = e^{it}) is a quartic.  Its unit-circle roots give the FIRST t on that ray exactly
    (companion-matrix eigenvalues, Newton polish).  theta_min = min over axes of that first root: a Fibonacci sphere
    of axes (candidate stage: first sign change of the same trig polynomial on a 721-point t grid, bisected), then
    Nelder-Mead on the axis (tangent-plane coordinates, exact quartic roots) from the best distinct-basin candidates.  The calculator
    instead runs SLSQP in axis-angle space from a 7.5-deg ball grid plus structural starts.
  * Closed-form ground truth for this route (not used by the calculator): r = 0 and r = inf.  For n = (0,0,1),
    M23 = (c3.u2)(c3.u3) with c3 = R e3, so the tilt is the angle from e3 to the nearest of the planes u2-perp,
    u3-perp: theta_min(inf) = min(arcsin|U_tau2|, arcsin|U_tau3|); likewise theta_min(0) = min(arcsin|U_mu2|,
    arcsin|U_mu3|).  And theta_min(r*) = 0.
  * theta_joint: the set {M12 = M23 = 0} is the union of cosets {R : R e_a = +-u2}; each coset is scanned in its
    one free angle (3601 points + golden refinement) and its minimum compared with arccos|U_a2|.
  * Full diagonalisation: R = U P S over the 24 signed permutations with det +1.
  * Haar: own sampler = ZYZ Euler angles (alpha, gamma uniform, cos beta uniform), checked by the uniform law of the
    matrix entries R_ij on [-1, 1].  Null P(|chi| < 1 deg) and the rotation-angle law from it.
  * Dense-Haar upper bound on theta_min (|chi| < 0.01 deg), as an independent check of the minimiser.
  * Divisor test: same definition as the record (7 data theta23 values across the window, d = 2..60), with
    look-elsewhere computed EXACTLY as the measure of a union of intervals (the calculator samples 180001 points).
  * Pattern angles: counted on this script's own 3-sigma intervals.
  * Capture-prefix check (#29 addendum): 9b5285f:<run-2026-10-23-t3b.txt> must be an exact byte prefix of e34fc31's.
Tolerances (fixed before the run): theta_min and theta_joint 2e-3 deg against the capture's 4-dp values (the
capture's validation band is [-0.11, +0.5] deg; a lower value here than the capture flags a calculator miss); F 2e-5;
interval endpoints 5e-3 deg (3 dp printed); LE 2e-3; grid quantiles 0.02 deg; shares and percentiles 2e-3
(one grid point = 9e-4).
Run: files/venv/bin/python calculations/theta23-harmonic-frame/validate-t3b-question.py
"""
import os
import re
import subprocess
import sys
import time
from fractions import Fraction

import numpy as np
import scipy
from scipy.optimize import minimize, brentq
from scipy.stats import kstest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
D2R, DEG = np.pi / 180, 180 / np.pi
T0 = time.time()
FAILS = []


def check(label, cond, detail=""):
    if not cond:
        FAILS.append(label)
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}" + (f": {detail}" if detail else ""))


print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

# ---------------------------------------------------------------------------------------------- inputs (relayed)
NUFIT = [("NO IC19", 33.68, 8.52, 48.5, (41.0, 50.5)), ("NO IC24", 33.68, 8.56, 43.3, (41.3, 49.9)),
         ("IO IC19", 33.68, 8.58, 48.6, (41.4, 50.6)), ("IO IC24", 33.68, 8.59, 47.9, (41.5, 49.8))]
ONE = {"NO IC19": (47.6, 49.2)}
SMALL = [Fraction(2), Fraction(-2), Fraction(1, 2), Fraction(-1, 2), Fraction(3), Fraction(-3), Fraction(1, 3),
         Fraction(-1, 3), Fraction(3, 2), Fraction(-3, 2), Fraction(2, 3), Fraction(-2, 3), Fraction(-1)]


def Umat(t12, t13, t23, sg):
    s12, c12 = np.sin(t12 * D2R), np.cos(t12 * D2R)
    s13, c13 = sg * np.sin(t13 * D2R), np.cos(t13 * D2R)
    s23, c23 = np.sin(t23 * D2R), np.cos(t23 * D2R)
    return np.array([[c12 * c13, s12 * c13, s13],
                     [-s12 * c23 - c12 * s23 * s13, c12 * c23 - s12 * s23 * s13, s23 * c13],
                     [s12 * s23 - c12 * c23 * s13, -c12 * s23 - s12 * c23 * s13, c23 * c13]])


def nvec(r):
    return np.array([0.0, 0.0, 1.0]) if r == "inf" else np.array([0.0, 1.0, float(r)])


def F_haar(t):
    return (t - np.sin(t)) / np.pi


# ---------------------------------------------------------------------------------------------- per-ray quartic
def ray_coeffs(U, K, i=1, j=2):
    """K (m,3) unit axes -> (3, m, 5) complex coefficients (z^4..z^0) of z^2 * [v_i,l v_j,l](t), l = e, mu, tau."""
    out = []
    parts = []
    for u in (U[:, i], U[:, j]):
        ku = K @ u
        a = K * ku[:, None]
        b = u[None, :] - a
        c = -np.cross(K, u[None, :])
        parts.append((a, b, c))
    (a1, b1, c1), (a2, b2, c2) = parts
    AC = a1 * b2 + b1 * a2
    AS = a1 * c2 + c1 * a2
    BB, CC, BC = b1 * b2, c1 * c2, b1 * c2 + c1 * b2
    z4 = (BB - CC) / 4 + BC / 4j
    z3 = AC / 2 + AS / 2j
    z2 = a1 * a2 + (BB + CC) / 2
    z1 = AC / 2 - AS / 2j
    z0 = (BB - CC) / 4 - BC / 4j
    return np.stack([z4, z3, z2, z1, z0], -1).transpose(1, 0, 2)   # (3, m, 5)


def first_roots(coef):
    """coef (m,5): smallest t in [0, pi] with z = e^{it} a root; inf if none."""
    m = coef.shape[0]
    lead = coef[:, 0]
    scale = np.max(np.abs(coef), axis=1)
    good = np.abs(lead) > 1e-12 * scale
    t_out = np.full(m, np.inf)
    if good.any():
        cg = coef[good] / lead[good, None]
        C = np.zeros((cg.shape[0], 4, 4), complex)
        C[:, 0, :] = -cg[:, 1:]
        C[:, 1, 0] = C[:, 2, 1] = C[:, 3, 2] = 1
        z = np.linalg.eigvals(C)
        on = np.abs(np.abs(z) - 1) < 1e-6
        t = np.angle(z)
        t = np.where(np.abs(t) < 1e-12, 0.0, t)
        t = np.where(on & (t >= 0), t, np.inf)
        t_out[good] = t.min(axis=1)
    for idx in np.where(~good)[0]:        # degenerate leading term: fall back to np.roots
        z = np.roots(coef[idx][np.argmax(np.abs(coef[idx]) > 1e-14 * scale[idx]):])
        t = [float(np.angle(zz)) for zz in z if abs(abs(zz) - 1) < 1e-6 and np.angle(zz) >= -1e-12]
        t_out[idx] = max(min(t), 0.0) if t else np.inf
    return t_out


TG = np.linspace(0, np.pi, 721)
CS = np.stack([np.ones_like(TG), np.cos(TG), np.sin(TG), np.cos(2 * TG), np.sin(2 * TG)])


def first_scan(coef):
    """candidate stage, (m,5) quartic coefficients -> first sign change of the same trig polynomial on [0, pi]
    (721 points), refined by 40 vectorised bisections.  Exact roots are taken in the refinement (first_roots)."""
    z4, z3, z2 = coef[:, 0], coef[:, 1], coef[:, 2]
    # z^-2 (z4 z^4 + ... + z0) = z2 + 2 Re(z3 e^{it}) + 2 Re(z4 e^{2it}) (conjugate-palindromic)
    T = np.stack([z2.real, 2 * z3.real, -2 * z3.imag, 2 * z4.real, -2 * z4.imag], 1)
    f = T @ CS
    m = f.shape[0]
    sc = np.signbit(f[:, :-1]) != np.signbit(f[:, 1:])
    zero0 = np.abs(f[:, 0]) < 1e-13 * np.abs(T).sum(1)
    has = sc.any(1)
    i0 = np.argmax(sc, 1)
    lo, hi = TG[i0], TG[i0 + 1]
    flo = f[np.arange(m), i0]
    ev = lambda t: (T * np.stack([np.ones_like(t), np.cos(t), np.sin(t), np.cos(2 * t), np.sin(2 * t)], 1)).sum(1)
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        fm = ev(mid)
        same = np.signbit(fm) == np.signbit(flo)
        lo, flo, hi = np.where(same, mid, lo), np.where(same, fm, flo), np.where(same, hi, mid)
    return np.where(zero0, 0.0, np.where(has, 0.5 * (lo + hi), np.inf))


def M23_trig(U, k, n, t):
    """M23 along axis k at angle t (direct matrix product, for Newton polish and residuals)."""
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    R = np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
    return U[:, 1] @ R @ np.diag(n) @ R.T @ U[:, 2], R


def fib(m):
    i = np.arange(m) + 0.5
    ph = np.arccos(1 - 2 * i / m)
    th = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1)


AX_CACHE = {}


def theta_min(U, n, nax=6000, nstart=4):
    key = (U.tobytes(), nax)
    if key not in AX_CACHE:
        K = fib(nax)
        AX_CACHE[key] = (K, ray_coeffs(U, K))
    K, P = AX_CACHE[key]
    tf = first_scan(np.tensordot(n, P, axes=(0, 0)))
    order = []                              # best grid axes, pairwise > 12 deg apart (distinct basins)
    for o in np.argsort(tf):
        if not np.isfinite(tf[o]) or len(order) == nstart:
            break
        if all(abs(K[o] @ K[q]) < np.cos(12 * D2R) for q in order):
            order.append(o)
    best_t, best_k = tf[order[0]], K[order[0]]

    def tf_axis(k):
        k = k / np.linalg.norm(k)
        return first_roots(np.tensordot(n, ray_coeffs(U, k[None, :]), axes=(0, 0)))[0]

    for o in order:
        a0 = K[o]
        e1 = np.cross(a0, [1.0, 0, 0] if abs(a0[0]) < 0.9 else [0, 1.0, 0]); e1 /= np.linalg.norm(e1)
        e2 = np.cross(a0, e1)
        f = lambda xy: tf_axis(a0 + xy[0] * e1 + xy[1] * e2)
        res = minimize(f, [0.0, 0.0], method="Nelder-Mead",
                       options=dict(xatol=1e-7, fatol=1e-11, initial_simplex=[[0, 0], [0.03, 0], [0, 0.03]], maxiter=600))
        if res.fun < best_t:
            k = a0 + res.x[0] * e1 + res.x[1] * e2
            best_t, best_k = res.fun, k / np.linalg.norm(k)
    t = best_t                              # Newton polish on the exact trig function along the best axis
    for _ in range(4):
        if t < 1e-12:
            break
        f0, _ = M23_trig(U, best_k, n, t)
        f1, _ = M23_trig(U, best_k, n, t + 1e-7)
        if f1 != f0:
            t = t - f0 * 1e-7 / (f1 - f0)
    res_, R = M23_trig(U, best_k, n, t)
    return t, abs(res_), R


# ---------------------------------------------------------------------------------------------- parse capture
CAP = open(os.path.join(HERE, "run-2026-10-23-t3b.txt")).read()
cap1, capfd, cell = {}, {}, None
for ln in CAP.split("PART 2")[0].splitlines():
    m = re.match(r"   (\w\w \w{4}) delta=\s*(\d+): full-diagonal closed form ([\d.]+) deg", ln)
    if m:
        cell = (m[1], int(m[2])); capfd[cell] = float(m[3]); continue
    m = re.match(r"     r=\s*(\S+): theta_min\s+([\d.]+)\s+F ([\d.]+) \| theta_joint\s+([\d.]+)\s+F ([\d.]+)", ln)
    if m and cell:
        cap1[cell + (Fraction(m[1]),)] = tuple(float(x) for x in m.groups()[1:])
cap2 = {}
for m in re.finditer(r"   (\w\w \w{4}) d=\s*(\d+) (\dsig) theta_(min|joint): spread ([\d.]+)-([\d.]+) deg; divisor hits (\d+)/13(.*)", CAP):
    ivs = {Fraction(a): (float(b), float(c), float(e)) for a, b, c, e in
           re.findall(r"(\S+): \[([\d.]+),([\d.]+)\] contains \S+, LE ([\d.]+)", m[8])}
    cap2[(m[1], int(m[2]), m[3], m[4])] = (float(m[5]), float(m[6]), int(m[7]), ivs)
cap3 = {}
for m in re.finditer(r"   (\w\w \w{4}) d=\s*(\d+): theta_min quantiles \(0/10/50/90/100%\) = \[([^\]]+)\]; share F<0.05 ([\d.]+); "
                     r"share theta_min < 1 deg ([\d.]+).*\n\s+small-r percentile of theta_min within the grid: (.*)", CAP):
    pc = {Fraction(a): float(b) for a, b in re.findall(r"(\S+):([\d.]+)", m[6])}
    cap3[(m[1], int(m[2]))] = ([float(x) for x in m[3].split()], float(m[4]), float(m[5]), pc)
print(f"parsed capture: PART 1 {len(cap1)} rows, {len(capfd)} full-diagonal values; PART 2 {len(cap2)} lines; PART 3 {len(cap3)} cells")

CELLS = [(row, sg, d) for row in NUFIT for sg, d in ((1, 0), (-1, 180))]

# ============================================================================================== PART V0
print("\nPART V0  capture-prefix check (#29 addendum) and ground truth for this route")
P_ = "calculations/theta23-harmonic-frame/run-2026-10-23-t3b.txt"
a_ = subprocess.run(["git", "show", f"9b5285f:{P_}"], cwd=REPO, capture_output=True).stdout
b_ = subprocess.run(["git", "show", f"e34fc31:{P_}"], cwd=REPO, capture_output=True).stdout
cur = open(os.path.join(HERE, "run-2026-10-23-t3b.txt"), "rb").read()
print(f"  9b5285f version {len(a_)} bytes; e34fc31 version {len(b_)} bytes; working-tree file {len(cur)} bytes")
check("9b5285f capture is an exact byte prefix of the e34fc31 capture", len(a_) > 0 and b_[:len(a_)] == a_)
check("working-tree capture is byte-identical to e34fc31's", cur == b_)

worst0 = 0.0
for (lab, t12, t13, t23, w3), sg, d in CELLS:
    U = Umat(t12, t13, t23, sg)
    rs = -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2])
    t, res, _ = theta_min(U, np.array([0, 1, rs]))
    worst0 = max(worst0, t * DEG)
check("theta_min(r*) = 0 in all 8 cells", worst0 < 1e-6, f"max {worst0:.1e} deg")
dev = 0.0
for (lab, t12, t13, t23, w3), sg, d in CELLS:
    U = Umat(t12, t13, t23, sg)
    for r, row in (("inf", 2), (Fraction(0), 1)):
        exact = min(np.arcsin(abs(U[row, 1])), np.arcsin(abs(U[row, 2])))
        t, res, _ = theta_min(U, nvec(r))
        dev = max(dev, abs(t - exact) * DEG)
check("closed forms theta_min(inf) = min arcsin|U_tau2,3|, theta_min(0) = min arcsin|U_mu2,3|, 8 cells", dev < 1e-6,
      f"max |diff| {dev:.1e} deg")

# Haar sampler
rng = np.random.default_rng(29)


def haar_euler(m):
    al, ga = rng.uniform(0, 2 * np.pi, m), rng.uniform(0, 2 * np.pi, m)
    cb = rng.uniform(-1, 1, m); sb = np.sqrt(1 - cb ** 2)
    ca, sa, cg, sgm = np.cos(al), np.sin(al), np.cos(ga), np.sin(ga)
    Rz1 = np.zeros((m, 3, 3)); Rz1[:, 0, 0] = ca; Rz1[:, 0, 1] = -sa; Rz1[:, 1, 0] = sa; Rz1[:, 1, 1] = ca; Rz1[:, 2, 2] = 1
    Ry = np.zeros((m, 3, 3)); Ry[:, 0, 0] = cb; Ry[:, 0, 2] = sb; Ry[:, 2, 0] = -sb; Ry[:, 2, 2] = cb; Ry[:, 1, 1] = 1
    Rz2 = np.zeros((m, 3, 3)); Rz2[:, 0, 0] = cg; Rz2[:, 0, 1] = -sgm; Rz2[:, 1, 0] = sgm; Rz2[:, 1, 1] = cg; Rz2[:, 2, 2] = 1
    return Rz1 @ Ry @ Rz2


H = haar_euler(200000)
p11 = kstest(H[:, 0, 0], "uniform", args=(-1, 2)).pvalue
p23 = kstest(H[:, 1, 2], "uniform", args=(-1, 2)).pvalue
ang = np.arccos(np.clip((np.trace(H, axis1=1, axis2=2) - 1) / 2, -1, 1))
pang = kstest(ang, lambda t: F_haar(np.clip(t, 0, np.pi))).pvalue
med = brentq(lambda t: F_haar(t) - 0.5, 1.0, 3.0) * DEG
print(f"  Euler-ZYZ Haar sampler, 200000 R: KS R11 uniform p = {p11:.3f}, R23 uniform p = {p23:.3f}; rotation angle vs (t - sin t)/pi"
      f" p = {pang:.3f}; sample mean {ang.mean() * DEG:.4f} deg (closed form pi/2 + 2/pi = {(np.pi / 2 + 2 / np.pi) * DEG:.4f});"
      f" sample median {np.median(ang) * DEG:.4f} deg (root of F = 1/2: {med:.4f})")
check("Euler sampler is Haar (entries uniform, angle law), KS p > 0.01", min(p11, p23, pang) > 0.01)
U0 = Umat(33.68, 8.52, 48.5, 1)
rs0 = -U0[1, 1] * U0[1, 2] / (U0[2, 1] * U0[2, 2])
B = U0[:, 1:]
pn = []
for n in (np.array([0, 1, rs0]), np.array([0, 1, 2.0]), np.array([0, 7, 3.0]), np.array([1, -0.3, 0.5])):
    v2_, v3_ = np.einsum("nij,i->nj", H, B[:, 0]), np.einsum("nij,i->nj", H, B[:, 1])
    chi = 0.5 * np.degrees(np.arctan2(2 * (v2_ * v3_) @ n, (v2_ ** 2) @ n - (v3_ ** 2) @ n))
    chi = np.where(chi > 45, chi - 90, chi); chi = np.where(chi <= -45, chi + 90, chi)
    pn.append(np.mean(np.abs(chi) < 1))
se = np.sqrt((1 / 45) * (44 / 45) / len(H))
print(f"  Haar null P(|chi_23| < 1 deg), NO IC19 delta 0, n = (0,1,r*), (0,1,2), (0,7,3), (1,-0.3,0.5): "
      f"{', '.join(f'{p:.5f}' for p in pn)} vs 1/45 = {1 / 45:.5f} (se {se:.5f}); gate capture 0.02244, 0.02236, 0.02251, 0.02188")
check("P(|chi| < 1 deg) within 4 se of 1/45 for all four label vectors", max(abs(p - 1 / 45) for p in pn) < 4 * se)

# ============================================================================================== PART V1
print("\nPART V1  small-denominator set: theta_min, theta_joint, full diagonalisation vs capture PART 1")
SPD = []
for perm in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
    for s in np.array(np.meshgrid([1, -1], [1, -1], [1, -1])).reshape(3, -1).T:
        P = np.zeros((3, 3)); P[list(perm), [0, 1, 2]] = 1
        SPD.append(P @ np.diag(s))
mine1 = {}
dmin = djoint = dF = dfd = coset_dev = resid = 0.0
lower = []
haar_viol, haar_gap = 0, np.inf
for (lab, t12, t13, t23, w3), sg, d in CELLS:
    U = Umat(t12, t13, t23, sg)
    fd = min(np.arccos(np.clip((np.trace(U @ S) - 1) / 2, -1, 1)) for S in SPD if np.linalg.det(U @ S) > 0) * DEG
    dfd = max(dfd, abs(fd - capfd[(lab, d)]))
    # theta_joint: scan each coset {R : R e_a = s u2}
    best_j = np.inf
    for a in range(3):
        for s in (1, -1):
            v = s * U[:, 1]
            ea = np.eye(3)[a]
            ax = np.cross(ea, v); sn = np.linalg.norm(ax); cs = ea @ v
            Kx = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]) / max(sn, 1e-300)
            R0 = np.eye(3) + sn * Kx + (1 - cs) * Kx @ Kx
            Kv = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
            tr = lambda ph: np.arccos(np.clip((np.trace((np.eye(3) + np.sin(ph) * Kv + (1 - np.cos(ph)) * Kv @ Kv) @ R0) - 1) / 2, -1, 1))
            ph = np.linspace(-np.pi, np.pi, 3601)
            tv = np.array([tr(p) for p in ph]); k0 = int(np.argmin(tv))
            lo_, hi_ = ph[max(k0 - 1, 0)], ph[min(k0 + 1, len(ph) - 1)]
            g = (np.sqrt(5) - 1) / 2
            for _ in range(80):
                c_, d_ = hi_ - g * (hi_ - lo_), lo_ + g * (hi_ - lo_)
                if tr(c_) < tr(d_):
                    hi_ = d_
                else:
                    lo_ = c_
            m_ = tr(0.5 * (lo_ + hi_))
            coset_dev = max(coset_dev, abs(m_ - np.arccos(np.clip(s * U[a, 1], -1, 1))))
            best_j = min(best_j, m_)
    tj = best_j * DEG
    cosets_closed = min(np.arccos(abs(U[a, 1])) for a in range(3)) * DEG
    for r in SMALL:
        n = nvec(r)
        t, res, R = theta_min(U, n, nax=20000, nstart=6)
        tm = t * DEG
        resid = max(resid, res)
        mine1[(lab, d, r)] = (tm, tj)
        c = cap1[(lab, d, r)]
        dmin = max(dmin, abs(tm - c[0])); djoint = max(djoint, abs(tj - c[2]), abs(cosets_closed - c[2]))
        dF = max(dF, abs(F_haar(t) - c[1]), abs(F_haar(tj * D2R) - c[3]))
        if tm < c[0] - 2e-3:
            lower.append((lab, d, str(r), tm, c[0]))
        # dense-Haar upper bound (|chi| < 0.01 deg)
        v2_, v3_ = np.einsum("nij,i->nj", H, U[:, 1]), np.einsum("nij,i->nj", H, U[:, 2])
        M, M22, M33 = (v2_ * v3_) @ n, (v2_ ** 2) @ n, (v3_ ** 2) @ n
        chi = 0.5 * np.degrees(np.arctan2(2 * M, M22 - M33))
        chi = np.where(chi > 45, chi - 90, chi); chi = np.where(chi <= -45, chi + 90, chi)
        sel = np.abs(chi) < 0.01
        hb = ang[sel].min() * DEG if sel.any() else np.inf
        haar_viol += int(hb < tm - 1e-9); haar_gap = min(haar_gap, hb - tm)
    print(f"  {lab} d{d:3d}: theta_min " + " ".join(f"{str(r)}:{mine1[(lab, d, r)][0]:.4f}" for r in SMALL)
          + f" | theta_joint coset-scan {tj:.4f} (closed form {cosets_closed:.4f}) | full-diagonal {fd:.4f} (capture {capfd[(lab, d)]:.4f})")
print(f"  max |theta_min - capture| {dmin:.2e} deg; max |theta_joint - capture| {djoint:.2e} deg; max |F - capture| {dF:.1e};"
      f" max |full-diagonal - capture| {dfd:.1e} deg; max coset-scan minimum - arccos(s U_a2) {coset_dev * DEG:.1e} deg;"
      f" max |M23| at the minimiser {resid:.1e}")
print(f"  dense-Haar bound (200000 Euler R, |chi| < 0.01 deg): violations {haar_viol}; min (Haar - theta_min) {haar_gap:.3f} deg")
check("Haar upper bound: theta_min <= best Haar frame with |chi| < 0.01 deg, 104 rows", haar_viol == 0)
check("coset scan = arccos(s U_a2) (joint closed form)", coset_dev * DEG < 1e-6)
check("theta_min within 2e-3 deg of the capture, 13 r x 8 cells", dmin < 2e-3,
      "lower here than capture: " + (str(lower) if lower else "none"))
check("theta_joint within 2e-3 deg of the capture (coset scan and closed form)", djoint < 2e-3)
check("F within 2e-5 of the capture", dF < 2e-5)
check("full-diagonal closed form within 1e-4 deg of the capture (4 dp)", dfd < 1e-4)
tm_all = [v[0] for v in mine1.values()]
tj_all = [v[1] for v in mine1.values()]
print(f"  ranges: theta_min {min(tm_all):.2f}-{max(tm_all):.2f} deg; F(theta_min) max {F_haar(max(tm_all) * D2R):.4f};"
      f" theta_joint {min(tj_all):.2f}-{max(tj_all):.2f} deg, F {F_haar(min(tj_all) * D2R):.3f}-{F_haar(max(tj_all) * D2R):.3f};"
      f" full diagonal {min(capfd.values()):.2f}-{max(capfd.values()):.2f} deg")
for dd in (0, 180):
    ok_ = [str(r) for r in SMALL if all(F_haar(mine1[(row[0], dd, r)][0] * D2R) < 0.05 for row in NUFIT)]
    print(f"  delta {dd}: r with F(theta_min) < 0.05 in all four variants: {len(ok_)} of 13")

# ============================================================================================== PART V2
print("\nPART V2  divisor-angle test (e) and pattern angles vs capture PART 2")
DIVS = np.array([360.0 / d for d in range(2, 61)])


def le_exact(hw):
    if hw <= 0:
        return 0.0
    iv = sorted((max(0.0, x - hw), min(180.0, x + hw)) for x in DIVS if x - hw <= 180)
    tot, (a, b) = 0.0, iv[0]
    for c, e in iv[1:]:
        if c <= b:
            b = max(b, e)
        else:
            tot += b - a; a, b = c, e
    return (tot + b - a) / 180.0


PAT = [np.degrees(np.arcsin(3 ** -0.5)), 45.0, np.degrees(np.arctan(2 / (1 + 5 ** 0.5))), np.degrees(np.arccos(3 ** -0.5)),
       np.degrees(np.arcsin(1 / 3))]
d_end = d_le = 0.0
hit_mismatch, pat_hits, pat_tot, one_le, mono_dev = [], 0, 0, [], 0.0
for (lab, t12, t13, t23, w3), sg, d in CELLS:
    wins = [("3sig", w3)] + ([("1sig", ONE[lab])] if lab in ONE else [])
    for wn, (lo, hi) in wins:
        joint_vals = [min(np.arccos(abs(Umat(t12, t13, tt, sg)[a, 1])) for a in range(3)) * DEG for tt in np.linspace(lo, hi, 7)]
        for kind in ("min", "joint"):
            nh, sp = 0, []
            for r in SMALL:
                if kind == "joint":
                    vals = joint_vals
                else:
                    vals = [theta_min(Umat(t12, t13, tt, sg), nvec(r))[0] * DEG for tt in np.linspace(lo, hi, 7)]
                a, b = min(vals), max(vals)
                if kind == "min" and wn == "1sig":     # denser window (25 points) as a check on the 7-point spread
                    v25 = [theta_min(Umat(t12, t13, tt, sg), nvec(r))[0] * DEG for tt in np.linspace(lo, hi, 25)]
                    mono_dev = max(mono_dev, abs(min(v25) - a), abs(max(v25) - b))
                sp.append(b - a)
                hit = bool(np.any((DIVS >= a) & (DIVS <= b)))
                le = le_exact((b - a) / 2)
                nh += hit
                civ = cap2[(lab, d, wn, kind)][3]
                if hit != (r in civ):
                    hit_mismatch.append((lab, d, wn, kind, str(r)))
                if hit and r in civ:
                    d_end = max(d_end, abs(a - civ[r][0]), abs(b - civ[r][1])); d_le = max(d_le, abs(le - civ[r][2]))
                    if wn == "1sig" and kind == "min":
                        one_le.append((str(r), d, le, [360 / x for x in DIVS if a <= x <= b]))
                if wn == "3sig":
                    pat_tot += 1; pat_hits += any(a <= p <= b for p in PAT)
            c = cap2[(lab, d, wn, kind)]
            print(f"  {lab} d{d:3d} {wn} theta_{kind}: spread {min(sp):.3f}-{max(sp):.3f} (capture {c[0]:.3f}-{c[1]:.3f}); hits {nh}/13 (capture {c[2]}/13)")
print(f"  max |endpoint - capture| {d_end:.1e} deg; max |LE exact - capture| {d_le:.1e}; hit-set mismatches {hit_mismatch if hit_mismatch else 'none'}")
print(f"  NO IC19 1sig theta_min hits: " + "; ".join(f"r={r} d{dd}: 360/{[int(round(x)) for x in xs]} LE {le:.3f}" for r, dd, le, xs in one_le)
      + f" -> {len(one_le)} hits, LE sum {sum(x[2] for x in one_le):.2f}, below 0.05: {[(r, dd) for r, dd, le, xs in one_le if le < 0.05]}")
print(f"  1sig spread, 7-point vs 25-point window sampling: max endpoint change {mono_dev:.1e} deg")
print(f"  pattern angles (TBM, 45, GR, arccos(1/sqrt3), arcsin(1/3)) in this script's 3sig intervals: {pat_hits} of {pat_tot} = {pat_hits / pat_tot:.3f}")
check("divisor hit sets identical to the capture (every cell, window, kind, r)", not hit_mismatch)
check("interval endpoints within 5e-3 deg of the capture", d_end < 5e-3)
check("look-elsewhere (exact interval union) within 2e-3 of the capture's sampled value", d_le < 2e-3)

# ============================================================================================== PART V3
print("\nPART V3  symmetric-residue r grid vs capture PART 3")
rs = set()
for N in range(2, 61):
    L = [m for m in range(-N, N + 1) if -N / 2 < m <= N / 2]
    for a in L:
        for b in L:
            if a != b:
                rs.add("inf" if a == 0 else Fraction(b, a))
grid = sorted(x for x in rs if x != "inf") + ["inf"]
print(f"  distinct r (incl. inf): {len(grid)}")
check("grid size 1111", len(grid) == 1111)
dq = dsh = dpc = 0.0
for (lab, t12, t13, t23, w3), sg, d in CELLS:
    U = Umat(t12, t13, t23, sg)
    tm = np.array([theta_min(U, nvec(r), nax=6000, nstart=3)[0] for r in grid]) * DEG
    small_here = {r: theta_min(U, nvec(r), nax=6000, nstart=3)[0] * DEG for r in SMALL}
    qs = np.percentile(tm, [0, 10, 50, 90, 100])
    shF, sh1 = np.mean(F_haar(tm * D2R) < 0.05), np.mean(tm < 1)
    pc = {r: np.mean(tm <= small_here[r] + 1e-9) for r in SMALL}
    cq, cF, c1, cpc = cap3[(lab, d)]
    dq = max(dq, np.max(np.abs(qs - np.array(cq)))); dsh = max(dsh, abs(shF - cF), abs(sh1 - c1))
    dpc = max(dpc, max(abs(pc[r] - cpc[r]) for r in SMALL))
    print(f"  {lab} d{d:3d}: quantiles {np.round(qs, 3)} (capture {cq}); share F<0.05 {shF:.4f} ({cF:.4f}); share < 1 deg {sh1:.4f} ({c1:.4f});"
          f" small-r percentiles {min(pc.values()):.3f}-{max(pc.values()):.3f}, lowest {min(pc, key=pc.get)} [{time.time() - T0:.0f} s]")
print(f"  max |quantile - capture| {dq:.3f} deg; max |share - capture| {dsh:.4f}; max |percentile - capture| {dpc:.4f}")
check("grid quantiles within 0.02 deg of the capture", dq < 0.02)
check("shares within 2e-3 of the capture", dsh < 2e-3)
check("small-r percentiles within 2e-3 of the capture", dpc < 2e-3)

print("\n" + ("ALL CHECKS PASSED" if not FAILS else f"SOME CHECKS FAILED: {FAILS}") + f"  [{time.time() - T0:.0f} s]")
sys.exit(0 if not FAILS else 1)
