#!/usr/bin/env python3
"""
theta23-harmonic-frame — GATE ONLY (R1-T3b, candidate D3b, item #25).

Q = R diag(n) R^T with R in SO(3) an external "harmonic frame" (real case).
Gate, no flavor number:
  G1  Haar SO(3) sampling (two independent samplers: unit quaternions from a 4D
      Gaussian; QR of a 3x3 Gaussian with the sign fix and det = +1) against the
      rotation-angle density (1 - cos t)/pi on [0, pi]: KS test, mean, second
      moment, median (analytic values computed by quadrature / root find here).
      Left-invariance: R0 R has the same angle law (two-sample KS).
  G2  2D compression: eigenframe angle chi on E = span(nu2, nu3) of P_E Q P_E for
      Haar R, against uniform on (-45, 45] (KS), for several label vectors n.
  G3  R = 1 reproduces T3's r* and chi(r) (calculations/theta23-harmonic-label/
      t3_question.py functions, loaded by AST without running that script) to 1e-12.
  G4  T0's fact: a rotation inside E = nu2-nu3 moves theta12, theta13, theta23
      together (frame labels), a rotation inside nu1-nu2 moves theta12 only;
      T0's table (theta23-premise-check/run-2026-10-23.txt:145-162) reproduced.

Context declaration (calculations/README.md D360 rule): no cycle and no selection
projector is used here; 360 appears only as degrees.

Deterministic (seeds stated).  Exit 0 iff every check passes.
"""
import ast
import math
import sys
from pathlib import Path

import numpy as np
import scipy
from scipy import integrate, optimize, stats

D2R = np.pi / 180
FAILS = []
HERE = Path(__file__).resolve().parent


def check(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAILS.append(name)


def haar_quat(n, rng):
    q = rng.standard_normal((n, 4))
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    w, x, y, z = q.T
    R = np.empty((n, 3, 3))
    R[:, 0, 0] = 1 - 2 * (y * y + z * z); R[:, 0, 1] = 2 * (x * y - z * w); R[:, 0, 2] = 2 * (x * z + y * w)
    R[:, 1, 0] = 2 * (x * y + z * w); R[:, 1, 1] = 1 - 2 * (x * x + z * z); R[:, 1, 2] = 2 * (y * z - x * w)
    R[:, 2, 0] = 2 * (x * z - y * w); R[:, 2, 1] = 2 * (y * z + x * w); R[:, 2, 2] = 1 - 2 * (x * x + y * y)
    return R


def haar_qr(n, rng):
    out = np.empty((n, 3, 3))
    for k in range(n):
        Z = rng.standard_normal((3, 3))
        Qm, Rm = np.linalg.qr(Z)
        Qm = Qm @ np.diag(np.sign(np.diag(Rm)))       # Mezzadri sign fix -> Haar on O(3)
        if np.linalg.det(Qm) < 0:
            Qm[:, 0] = -Qm[:, 0]                      # map to SO(3) (still Haar there)
        out[k] = Qm
    return out


def rot_angle(R):
    return np.arccos(np.clip((np.trace(R, axis1=-2, axis2=-1) - 1) / 2, -1, 1))


# ---------------------------------------------------------------- analytic law
pdf = lambda t: (1 - np.cos(t)) / np.pi
cdf = lambda t: (t - np.sin(t)) / np.pi
norm_ = integrate.quad(pdf, 0, np.pi)[0]
mean_ = integrate.quad(lambda t: t * pdf(t), 0, np.pi)[0]
m2_ = integrate.quad(lambda t: t * t * pdf(t), 0, np.pi)[0]
median_ = optimize.brentq(lambda t: cdf(t) - 0.5, 0, np.pi)

print("# T3b gate: Haar SO(3), 2D compression, R = 1 vs T3, T0 frame-label fact")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

print("\nG1  Haar SO(3) vs the rotation-angle density (1 - cos t)/pi")
print(f"   analytic: norm {norm_:.12f}; mean {math.degrees(mean_):.4f} deg (= pi/2 + 2/pi: {math.degrees(np.pi / 2 + 2 / np.pi):.4f});"
      f" E[t^2] {m2_:.6f} rad^2 (= pi^2/3 + 2: {np.pi ** 2 / 3 + 2:.6f}); median {math.degrees(median_):.4f} deg")
print(f"   CDF at 120 deg = {cdf(2 * np.pi / 3):.6f} (spec quoted median 120 deg)")
check("density normalised", abs(norm_ - 1) < 1e-12, f"{norm_ - 1:.1e}")
check("mean = pi/2 + 2/pi (closed form); spec's 126.47 deg is this truncated", abs(mean_ - (np.pi / 2 + 2 / np.pi)) < 1e-12,
      f"{math.degrees(mean_):.4f} deg")
check("E[t^2] = pi^2/3 + 2 (closed form)", abs(m2_ - (np.pi ** 2 / 3 + 2)) < 1e-12, f"{m2_:.12f}")
check("median: CDF(median) = 1/2", abs(cdf(median_) - 0.5) < 1e-14, f"{math.degrees(median_):.4f} deg (spec quoted 120 deg; CDF(120 deg) = {cdf(2 * np.pi / 3):.4f})")
NS = 200000
rng = np.random.default_rng(20261023)
for name, sampler, n in (("quaternion", haar_quat, NS), ("QR", haar_qr, 50000)):
    R = sampler(n, rng)
    orth = np.max(np.abs(np.einsum("nij,nkj->nik", R, R) - np.eye(3)))
    det = np.max(np.abs(np.linalg.det(R) - 1))
    t = rot_angle(R)
    ks = stats.kstest(t, cdf)
    se_mean = math.sqrt(m2_ - mean_ ** 2) / math.sqrt(n)
    check(f"{name}: orthogonal, det +1 (n={n})", orth < 1e-12 and det < 1e-12, f"{orth:.1e}, {det:.1e}")
    check(f"{name}: KS vs (t - sin t)/pi", ks.pvalue > 0.01, f"D = {ks.statistic:.5f}, p = {ks.pvalue:.3f}")
    check(f"{name}: sample mean within 4 se", abs(t.mean() - mean_) < 4 * se_mean,
          f"{math.degrees(t.mean()):.4f} deg vs {math.degrees(mean_):.4f} (se {math.degrees(se_mean):.4f})")
    check(f"{name}: sample E[t^2] within 1%", abs(np.mean(t * t) / m2_ - 1) < 0.01, f"{np.mean(t * t):.5f} vs {m2_:.5f}")
    check(f"{name}: sample median within 0.5 deg of analytic", abs(math.degrees(np.median(t) - median_)) < 0.5,
          f"{math.degrees(np.median(t)):.4f} deg vs {math.degrees(median_):.4f}")
R0 = haar_quat(1, np.random.default_rng(7))[0]
Ra = haar_quat(NS, rng)
Rb = haar_quat(NS, rng)
ks2 = stats.ks_2samp(rot_angle(Ra), rot_angle(np.einsum("ij,njk->nik", R0, Rb)))
check("left invariance: angle(R) vs angle(R0 R), two-sample KS", ks2.pvalue > 0.01, f"D = {ks2.statistic:.5f}, p = {ks2.pvalue:.3f}")

# ---------------------------------------------------------------- T3 functions
src = (HERE.parent / "theta23-harmonic-label" / "t3_question.py").read_text()
tree = ast.parse(src)
keep = [nd for nd in tree.body if isinstance(nd, ast.FunctionDef) and nd.name in
        ("pdg", "angles", "fold", "chi_of", "implied", "rstar")]
keep += [nd for nd in tree.body if isinstance(nd, ast.Assign) and
         any(isinstance(tg, ast.Name) and tg.id in ("D2R", "TOL", "NUFIT") for tg in nd.targets)]
T3 = {"np": np, "math": math}
exec(compile(ast.Module(body=keep, type_ignores=[]), "t3_question.py", "exec"), T3)
NUFIT = T3["NUFIT"]


def chi_general(R, n, U, i=1, j=2):
    """chi of P_E (R diag(n) R^T) P_E vs the (u_i, u_j) frame; independent of T3's code path."""
    Q = R @ np.diag(n) @ R.T
    B = U[:, [i, j]].real
    M = B.T @ Q @ B
    chi = 0.5 * math.degrees(math.atan2(2 * M[0, 1], M[0, 0] - M[1, 1]))
    if chi > 45:
        chi -= 90
    elif chi <= -45:
        chi += 90
    return chi


# ---------------------------------------------------------------- G2
print("\nG2  2D compression: chi on E for Haar R vs uniform on (-45, 45]")
U = T3["pdg"](33.68, 8.52, 48.5, 0.0)
B = U[:, 1:3].real
Rh = haar_quat(NS, rng)
for n in ((0.0, 1.0, T3["rstar"](U, 1, 2)), (0.0, 1.0, 2.0), (0.0, 7.0, 3.0), (1.0, -0.3, 0.5)):
    Q = np.einsum("nij,j,nkj->nik", Rh, np.array(n), Rh)
    M = np.einsum("ia,nij,jb->nab", B, Q, B)
    chi = T3["fold"](0.5 * np.degrees(np.arctan2(2 * M[:, 0, 1], M[:, 0, 0] - M[:, 1, 1])))
    ks = stats.kstest(chi, stats.uniform(loc=-45, scale=90).cdf)
    check(f"n = ({n[0]:.3g}, {n[1]:.3g}, {n[2]:.6g}): KS chi vs U(-45,45]", ks.pvalue > 0.01,
          f"D = {ks.statistic:.5f}, p = {ks.pvalue:.3f}; P(|chi|<1 deg) = {np.mean(np.abs(chi) < 1):.5f} (uniform 0.02222)")

# ---------------------------------------------------------------- G3
print("\nG3  R = 1 reproduces T3 (r* and chi(r)), all four variants, delta 0/180")
worst_r = worst_c = 0.0
# T3's printed r*_23 (run-2026-10-23-t3.txt PART 2), 10 decimals
T3_PRINTED = {("NO IC19", 0): 0.8170349147, ("NO IC19", 180): 1.2179887361, ("NO IC24", 0): 0.8201923095,
              ("NO IC24", 180): 1.2221140769, ("IO IC19", 0): 0.8157270425, ("IO IC19", 180): 1.2196804956,
              ("IO IC24", 0): 0.8164127100, ("IO IC24", 180): 1.2198741390}
worst_p = 0.0
rgrid = np.linspace(-3, 3, 601)
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
    for dd in (0, 180):
        U = T3["pdg"](t12, t13, t23, float(dd))
        rs_t3 = T3["rstar"](U, 1, 2)
        rs_gen = optimize.brentq(lambda r: chi_general(np.eye(3), (0.0, 1.0, r), U), rs_t3 - 0.05, rs_t3 + 0.05, xtol=1e-15)
        worst_r = max(worst_r, abs(rs_gen - rs_t3))
        worst_p = max(worst_p, abs(rs_t3 - T3_PRINTED[(lab, dd)]))
        q = np.column_stack([np.zeros_like(rgrid), np.ones_like(rgrid), rgrid])
        c3, _ = T3["chi_of"](q, U, 1, 2)
        cg = np.array([chi_general(np.eye(3), qq, U) for qq in q])
        d = np.abs(((c3 - cg) + 45) % 90 - 45)
        worst_c = max(worst_c, np.max(d))
check("r* root of chi_general(R=1) = T3 rstar", worst_r < 1e-12, f"max {worst_r:.1e}")
check("T3 rstar = T3 capture's printed r* (10 dp)", worst_p < 6e-11, f"max {worst_p:.1e}")
check("chi(r), R=1 general route = T3 chi_of, r in [-3,3] (601 pts)", worst_c < 1e-12, f"max {worst_c:.1e} deg")

# ---------------------------------------------------------------- G4
print("\nG4  T0's fact: rotations inside E move the PDG angles as frame labels")


def R3(i, j, t):                      # T0's convention (premise_check.py:40-46): R[i,j] = -sin
    R = np.eye(3)
    R[i, i] = R[j, j] = math.cos(t); R[i, j] = -math.sin(t); R[j, i] = math.sin(t)
    return R


U0 = R3(1, 2, 48.5 * D2R) @ R3(0, 2, 8.5 * D2R) @ R3(0, 1, 33.7 * D2R)
T0_R23 = {0: (33.70, 8.50, 48.50), 10: (34.53, 2.88, 56.82), 30: (33.72, 8.42, 73.37),
          60: (26.06, 23.66, 79.63), 90: (10.18, 33.28, 47.13)}
T0_R12 = {0: (33.70, 8.50, 48.50), 10: (43.70, 8.50, 48.50), 30: (63.70, 8.50, 48.50),
          60: (86.30, 8.50, 48.50), 90: (56.30, 8.50, 48.50)}
for pair, tab, (i, j) in (("R23 (nu2-nu3)", T0_R23, (1, 2)), ("R12 (nu1-nu2)", T0_R12, (0, 1))):
    dev = 0.0
    for ph, ref in tab.items():
        a = T3["angles"](U0 @ R3(i, j, ph * D2R))
        dev = max(dev, max(abs(round(a[k], 2) - ref[k]) for k in range(3)))
        print(f"   {pair} phi={ph:3d}: (th12, th13, th23) = ({a[0]:.2f}, {a[1]:.2f}, {a[2]:.2f})   T0: {ref}")
    check(f"{pair} reproduces T0 table to its 2 dp", dev < 1e-9, f"max |diff| {dev:.1e}")
mc = max(np.max(np.abs(np.abs((U0 @ R3(0, 1, p * D2R))[:, 2]) - np.abs(U0[:, 2]))) for p in np.linspace(0, 90, 91))
check("R12: |U_a3| unchanged (T0: 0.000e+00)", mc < 1e-15, f"{mc:.1e}")
h = 1e-6
grad = [(np.array(T3["angles"](U0 @ R3(1, 2, h))) - np.array(T3["angles"](U0 @ R3(1, 2, -h)))) / (2 * h * 180 / np.pi)]
g = grad[0]
check("R23: d(th12, th13, th23)/dphi all nonzero at phi = 0", np.all(np.abs(g) > 1e-3), f"{np.round(g, 4)} deg/deg")

print("\n" + "=" * 70)
if FAILS:
    print(f"GATE FAILED: {len(FAILS)} check(s): {FAILS}")
    sys.exit(1)
print("GATE PASSED: every check. T3b question not run (pending the lead).")
