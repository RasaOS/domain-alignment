#!/usr/bin/env python3
"""
validate-anarchy.py -- VALIDATOR (crew flavor-obstruction-lab, item #47): the D9 gate (anarchy_gate.py, run-2026-10-23.txt)
and the scored runnable part (anarchy_scored.py, run-2026-10-23-scored.txt) reproduced by an independent route.
No calculator code is imported; the captures are parsed for comparison only.

Own route:
  * Haar U(3): column-by-column sphere construction (column 1 uniform on the complex unit sphere; column 2 a Gaussian
    projected off column 1 and normalised; column 3 = conj(c1 x c2) times a uniform phase), not QR.  Checked by the
    U(3) moments E|U_ij|^2 = 1/3, E|U_ij|^4 = 2/(n(n+1)) = 1/6 and by the flat marginals of s12^2, c13^4, s23^2, delta.
  * KS: own implementation (D statistic, Kolmogorov series for the p-value), checked on known uniform samples.
  * P3KS: the statistic eps3 (data regime; for Haar draws the general folded form prod 2 min(x, 1 - x) over the flat
    variables s12^2, c13^4, s23^2, checked equal to eps3 at every data point used) = 2 s12^2 * 2 min(s23^2, c23^2) * 2(1 - c13^4) (dGM12 Eq 5, own transcription; at
    dGM03's numbers it equals dGM03 Eq 13, 8 s12^2 s23^2 (2 s13^2 - s13^4)), P3(e) = e(1 - ln e + ln^2 e / 2) checked
    against a Monte Carlo of products of three uniforms, and p_H as the FRACTION of own Haar draws with
    eps3(U) <= eps3(data) (the definition of the statistic), not only the closed form.
  * BF_RA(sigma): Monte Carlo evidences Z = E_prior[L], L = exp(-Delta chi^2 / 2) from the Valencia 2020 2D grids
    through an own bilinear interpolator in (sin^2 th23, delta/pi), L = 0 outside the grid box; priors sampled
    directly: Haar (sin^2 th23 uniform, delta uniform); H_R(sigma) (th23 ~ N(45, sigma) truncated to [0, 90] by
    rejection, delta = 90 or 270 with prob 1/2 plus N(0, sigma), wrapped).  theta23-only line: the 1D sq23 profile.
    The calculator uses trapezoid quadrature on a (2001 x 7201) grid.
  * Large-sigma limit: BF_inf = E_uniform-th23[L] / E_Haar[L] computed directly, to test the corrected record
    statement "BF need not tend to 1" (the truncated normal tends to uniform in th23, not Haar).
  * sigma not from data: the calculator's sigma grid is read from its source (single fixed assignment).
Tolerances (fixed before the run): closed forms to the capture's printed digits (5e-5 on 4-dp values, 5e-7 on
6-dp eps); MC fractions within 4 se; ln BF within 4 MC se + 5e-3 (interpolation/print rounding) of the capture at
every sigma; KS p > 0.01.
Run: files/venv/bin/python calculations/theta23-anarchy/validate-anarchy.py
"""
import hashlib
import math
import re
import sys
import time
from pathlib import Path

import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "theta23-sum-rules" / "data" / "valencia-2020"
D = math.pi / 180
T0 = time.time()
FAILS = []


def check(label, cond, detail=""):
    if not cond:
        FAILS.append(label)
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}" + (f": {detail}" if detail else ""))


print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
rng = np.random.default_rng(47)
GATE = (HERE / "run-2026-10-23.txt").read_text()
SCORED = (HERE / "run-2026-10-23-scored.txt").read_text()


# ============================================================================== own KS
def ks_uniform(x):
    x = np.sort(np.asarray(x)); n = len(x)
    i = np.arange(1, n + 1)
    d = max(np.max(i / n - x), np.max(x - (i - 1) / n))
    lam = (math.sqrt(n) + 0.12 + 0.11 / math.sqrt(n)) * d
    p = 2 * sum((-1) ** (k - 1) * math.exp(-2 * k * k * lam * lam) for k in range(1, 101))
    return d, min(max(p, 0.0), 1.0)


# ============================================================================== own Haar U(3)
def haar_cols(n):
    z1 = rng.normal(size=(n, 3)) + 1j * rng.normal(size=(n, 3))
    c1 = z1 / np.linalg.norm(z1, axis=1, keepdims=True)
    z2 = rng.normal(size=(n, 3)) + 1j * rng.normal(size=(n, 3))
    z2 = z2 - (np.conj(c1) * z2).sum(1, keepdims=True) * c1
    c2 = z2 / np.linalg.norm(z2, axis=1, keepdims=True)
    c3 = np.conj(np.cross(c1, c2)) * np.exp(1j * rng.uniform(0, 2 * np.pi, (n, 1)))
    return np.stack([c1, c2, c3], axis=2)          # columns


def angles(U):
    s13sq = np.abs(U[:, 0, 2]) ** 2
    c13sq = 1 - s13sq
    s12sq = np.abs(U[:, 0, 1]) ** 2 / c13sq
    s23sq = np.abs(U[:, 1, 2]) ** 2 / c13sq
    # Jarlskog-invariant route to delta: J = Im(U_e1 U_mu2 U*_e2 U*_mu1) = c12 s12 c23 s23 c13^2 s13 sin(delta),
    # cos(delta) from |U_mu1|^2 = s12^2 c23^2 + c12^2 s23^2 s13^2 + 2 s12 c23 c12 s23 s13 cos(delta)
    s12, c12, s23, c23 = np.sqrt(s12sq), np.sqrt(1 - s12sq), np.sqrt(s23sq), np.sqrt(1 - s23sq)
    s13 = np.sqrt(s13sq)
    J = np.imag(U[:, 0, 0] * U[:, 1, 1] * np.conj(U[:, 0, 1]) * np.conj(U[:, 1, 0]))
    den = c12 * s12 * c23 * s23 * s13
    cosd = (np.abs(U[:, 1, 0]) ** 2 - s12sq * c23 ** 2 - c12 ** 2 * s23sq * s13sq) / (2 * den)
    sind = J / (den * c13sq)
    return s12sq, s13sq, s23sq, np.arctan2(sind, cosd)


def eps3(s12sq, s23sq, s13sq):
    return (2 * s12sq) * (2 * np.minimum(s23sq, 1 - s23sq)) * (2 * (1 - (1 - s13sq) ** 2))


def P3(e):
    L = np.log(e); return e * (1 - L + 0.5 * L * L)


print("\nV-GATE  Haar sampler, KS, the statistic")
NH = 1_000_000
U = np.concatenate([haar_cols(500_000) for _ in range(NH // 500_000)])
un = np.abs(np.einsum("nij,nkj->nik", U, np.conj(U)) - np.eye(3)).max()
m2 = np.abs((np.abs(U) ** 2).mean(0) - 1 / 3).max(); m4 = np.abs((np.abs(U) ** 4).mean(0) - 1 / 6).max()
se2, se4 = math.sqrt((1 / 6 - 1 / 9) / NH), math.sqrt((np.abs(U[:, 0, 0]) ** 8).mean() / NH)
print(f"  {NH} draws: unitarity {un:.1e}; max |E|U|^2 - 1/3| {m2:.2e} (5 se {5 * se2:.1e}); max |E|U|^4 - 1/6| {m4:.2e} (5 se {5 * se4:.1e})")
check("column-sphere Haar: unitary, U(3) moments 1/3 and 1/6 within 5 se", un < 1e-12 and m2 < 5 * se2 and m4 < 5 * se4)
s12sq, s13sq, s23sq, dl = angles(U)
# round trip of the angle extraction on a PDG matrix
t12, t13, t23, d0 = 0.6, 0.15, 0.8, 1.1
c12_, s12_, c13_, s13_, c23_, s23_ = math.cos(t12), math.sin(t12), math.cos(t13), math.sin(t13), math.cos(t23), math.sin(t23)
e = np.exp(1j * d0)
Upd = np.array([[c12_ * c13_, s12_ * c13_, s13_ / e],
                [-s12_ * c23_ - c12_ * s23_ * s13_ * e, c12_ * c23_ - s12_ * s23_ * s13_ * e, s23_ * c13_],
                [s12_ * s23_ - c12_ * c23_ * s13_ * e, -c12_ * s23_ - s12_ * c23_ * s13_ * e, c23_ * c13_]])
rt = angles(Upd[None])
rterr = max(abs(rt[0][0] - s12_ ** 2), abs(rt[1][0] - s13_ ** 2), abs(rt[2][0] - s23_ ** 2), abs(rt[3][0] - d0))
check("angle extraction round trip on a PDG matrix (U_e3 = s13 e^{-i delta})", rterr < 1e-12, f"{rterr:.1e}")
kss = {}
for name, x in (("s12^2", s12sq), ("c13^4", (1 - s13sq) ** 2), ("s23^2", s23sq), ("delta/2pi + 1/2", dl / (2 * np.pi) + 0.5)):
    kss[name] = ks_uniform(x[:1_000_000])
print("  own KS vs uniform (1e6 draws): " + "; ".join(f"{k}: D {v[0]:.5f}, p {v[1]:.3f}" for k, v in kss.items()))
ctrl = ks_uniform(rng.uniform(size=1_000_000)); bad = ks_uniform(rng.uniform(size=1_000_000) ** 1.01)
print(f"  own KS controls: uniform sample p {ctrl[1]:.3f}; u^1.01 sample p {bad[1]:.1e} (must reject)")
check("Haar marginals flat (own KS p > 0.01); KS control accepts uniform, rejects u^1.01", min(v[1] for v in kss.values()) > 0.01
      and ctrl[1] > 0.01 and bad[1] < 1e-3)
# P3 vs MC of products of three uniforms
u3 = rng.uniform(size=(4_000_000, 3)).prod(1)
worst = 0.0
for ee in (0.5, 0.117, 0.054478, 0.01, 1e-3):
    f = np.mean(u3 <= ee); se = math.sqrt(f * (1 - f) / len(u3)); worst = max(worst, abs(f - P3(ee)) / se)
check("P3(e) closed form = MC fraction of u1 u2 u3 <= e (5 values), within 4 se", worst < 4, f"max {worst:.2f} se")
# dGM03 and dGM12 numbers
e03 = eps3(0.3, 0.5, 0.05); e03b = 8 * 0.3 * 0.5 * (2 * 0.05 - 0.05 ** 2)
e12 = eps3(0.312, 0.52, 0.023)
print(f"  dGM03 (s12^2 0.3, s23^2 0.5, s13^2 0.05): eps3 {e03:.6f} (= Eq 13 form {e03b:.6f}), P3 {P3(e03):.4f} (capture 0.6373)")
print(f"  dGM12 Eq 2 central (0.312, 0.52, 0.023): eps3 {e12:.6f} (capture 0.054478), P3 {P3(e12):.4f} (capture 0.4437)")
check("dGM03 64%: P3 = 0.6373 and eps = 0.117000", abs(P3(e03) - 0.6373) < 5e-5 and abs(e03 - 0.117) < 5e-7 and abs(e03 - e03b) < 1e-15)
check("dGM12 44%: eps3 = 0.054478, P3 = 0.4437", abs(e12 - 0.054478) < 5e-7 and abs(P3(e12) - 0.4437) < 5e-5)
# Haar draws need the general (folded) form u(x) = 2 min(x, 1 - x) of each flat variable x = s12^2, c13^4, s23^2;
# the data formula eps3 is that product in the data regime (s12^2 < 1/2, c13^4 > 1/2), checked here.
fold = lambda x: 2 * np.minimum(x, 1 - x)
eU = fold(s12sq) * fold((1 - s13sq) ** 2) * fold(s23sq)
dreg = max(abs(eps3(a, b, c) - fold(a) * fold((1 - c) ** 2) * fold(b)) for a, b, c in
           ((0.312, 0.52, 0.023), (0.3, 0.5, 0.05)) + tuple((math.sin(x * D) ** 2, math.sin(z * D) ** 2, math.sin(y * D) ** 2)
                                                          for x, y, z in ((33.68, 8.52, 48.5), (33.68, 8.56, 43.3), (33.68, 8.58, 48.6), (33.68, 8.59, 47.9))))
check("data-regime eps3 = general folded product at dGM03, dGM12 and the four NuFIT best fits", dreg < 1e-15, f"{dreg:.1e}")
fr = {k: np.mean(eU <= v) for k, v in (("dGM12 central", e12), ("dGM03", e03))}
se_ = {k: math.sqrt(v * (1 - v) / NH) for k, v in fr.items()}
print(f"  Haar fraction eps3(U) <= eps0 (own sampler): dGM12 central {fr['dGM12 central']:.5f} vs P3 {P3(e12):.5f}; "
      f"dGM03 {fr['dGM03']:.5f} vs P3 {P3(e03):.5f} (se {se_['dGM03']:.5f})")
check("Haar fraction = P3 at dGM12 central and dGM03 (4 se)", all(abs(fr[k] - P3(v)) < 4 * se_[k] for k, v in (("dGM12 central", e12), ("dGM03", e03))))

# ============================================================================== (1) p_H
print("\nV-(1)  p_H at the NuFIT 6.0 best fits (relayed table)")
NUFIT = [("NO IC19", 33.68, 8.52, 48.5), ("NO IC24", 33.68, 8.56, 43.3), ("IO IC19", 33.68, 8.58, 48.6), ("IO IC24", 33.68, 8.59, 47.9)]
capP = {m[0]: (float(m[1]), float(m[2])) for m in re.findall(r"  (\w\w IC\d\d): \(th12.*?eps3 = ([\d.]+), p_H = ([\d.]+)", SCORED)}
dmax, mcbad = 0.0, []
for lab, a12, a13, a23 in NUFIT:
    e0 = eps3(math.sin(a12 * D) ** 2, math.sin(a23 * D) ** 2, math.sin(a13 * D) ** 2)
    p = P3(e0); f = np.mean(eU <= e0); se = math.sqrt(f * (1 - f) / NH)
    dmax = max(dmax, abs(p - capP[lab][1]), abs(e0 - capP[lab][0]) * 0.1)
    if abs(f - p) > 4 * se:
        mcbad.append(lab)
    print(f"  {lab}: eps3 {e0:.5f} (capture {capP[lab][0]:.5f}); p_H closed form {p:.4f} (capture {capP[lab][1]:.4f}); Haar MC fraction {f:.4f} +- {se:.4f}")
check("p_H at the four best fits = capture (4 dp) and = own Haar MC fraction (4 se)", dmax < 5e-5 and not mcbad, f"MC misses: {mcbad if mcbad else 'none'}")

# ============================================================================== (2) BF curves
print("\nV-(2)  BF_RA(sigma) on the Valencia 2020 grids (Valencia 2020 2D chi^2, not NuFIT 6.0)")
sums = dict(reversed(l.split()) for l in (DATA / "SHA256SUMS-files.txt").read_text().splitlines())
used = ["2-dim/sq23-del-NO.dat", "2-dim/sq23-del-IO.dat", "1-dim/sq23-NO.dat", "1-dim/sq23-IO.dat"]
okh = all(hashlib.sha256((DATA / f).read_bytes()).hexdigest() == sums[f] for f in used)
check("the four Valencia files used match SHA256SUMS-files.txt", okh)
src = (HERE / "anarchy_scored.py").read_text()
assigns = re.findall(r"^\s*SIGMAS\s*=.*$", src, re.M)
print(f"  calculator's sigma grid assignments: {assigns}")
check("sigma is a fixed pre-set grid (one assignment, literal 0.5..10 step 0.5; no data-derived width)",
      len(assigns) == 1 and "np.arange(0.5, 10.0001, 0.5)" in assigns[0])


def load_grid(o):
    a = np.loadtxt(DATA / "2-dim" / f"sq23-del-{o}.dat")
    xs, ys = np.unique(a[:, 0]), np.unique(a[:, 1])
    Z = np.empty((len(xs), len(ys)))
    Z[np.searchsorted(xs, a[:, 0]), np.searchsorted(ys, a[:, 1])] = a[:, 2]
    return xs, ys, Z


def bilinear(xs, ys, Z, x, y):
    i = np.clip(np.searchsorted(xs, x) - 1, 0, len(xs) - 2); j = np.clip(np.searchsorted(ys, y) - 1, 0, len(ys) - 2)
    tx = (x - xs[i]) / (xs[i + 1] - xs[i]); ty = (y - ys[j]) / (ys[j + 1] - ys[j])
    return (Z[i, j] * (1 - tx) * (1 - ty) + Z[i + 1, j] * tx * (1 - ty) + Z[i, j + 1] * (1 - tx) * ty + Z[i + 1, j + 1] * tx * ty)


SIG = np.arange(1, 21) * 0.5
capBF = {}
for o in ("NO", "IO"):
    j = re.search(rf"{o}  full grid sigma 0.5..10 step 0.5, BF_joint: ([^\n]+)", SCORED)[1]
    t = re.search(rf"{o}  full grid sigma 0.5..10 step 0.5, BF_th23 : ([^\n]+)", SCORED)[1]
    capBF[o] = (np.array(j.split(), float), np.array(t.split(), float))
NMC = 4_000_000
for o in ("NO", "IO"):
    xs, ys, Z = load_grid(o)
    a1 = np.loadtxt(DATA / "1-dim" / f"sq23-{o}.dat")
    lo, hi = xs[0], xs[-1]

    def Ljoint(th, d):
        s2 = np.sin(th) ** 2
        inb = (s2 >= lo) & (s2 <= hi)
        out = np.zeros_like(th)
        out[inb] = np.exp(-0.5 * np.maximum(bilinear(xs, ys, Z, s2[inb], (d[inb] % (2 * np.pi)) / np.pi), 0))
        return out

    def L1(th):
        s2 = np.sin(th) ** 2
        inb = (s2 >= a1[0, 0]) & (s2 <= a1[-1, 0])
        out = np.zeros_like(th)
        out[inb] = np.exp(-0.5 * np.interp(s2[inb], a1[:, 0], a1[:, 1]))
        return out

    # Haar evidences (sin^2 th23 uniform, delta uniform)
    thA = np.arcsin(np.sqrt(rng.uniform(size=NMC))); dA = rng.uniform(0, 2 * np.pi, NMC)
    LA, L1A = Ljoint(thA, dA), L1(thA)
    ZA, ZA_se = LA.mean(), LA.std() / math.sqrt(NMC)
    Z1A, Z1A_se = L1A.mean(), L1A.std() / math.sqrt(NMC)
    zn = rng.normal(size=3 * NMC); pk = rng.choice([np.pi / 2, 3 * np.pi / 2], NMC); zd = rng.normal(size=NMC)
    rows = []
    for k, sg in enumerate(SIG):
        th = np.pi / 4 + sg * D * zn
        th = th[(th >= 0) & (th <= np.pi / 2)][:NMC]          # truncated normal by rejection
        d = (pk[:len(th)] + sg * D * zd[:len(th)]) % (2 * np.pi)
        LR, L1R = Ljoint(th, d), L1(th)
        bf, bf1 = LR.mean() / ZA, L1R.mean() / Z1A
        se = math.sqrt((LR.std() / math.sqrt(len(th)) / LR.mean()) ** 2 + (ZA_se / ZA) ** 2)
        se1 = math.sqrt((L1R.std() / math.sqrt(len(th)) / L1R.mean()) ** 2 + (Z1A_se / Z1A) ** 2)
        rows.append((sg, bf, se, bf1, se1))
    cj, ct = capBF[o]
    dj = [abs(math.log(r[1] / cj[k])) / (4 * r[2] + 5e-3) for k, r in enumerate(rows)]
    dt = [abs(math.log(r[3] / ct[k])) / (4 * r[4] + 5e-3) for k, r in enumerate(rows)]
    print(f"  {o}: sigma  BF_joint (MC +- rel se) [capture]  |  BF_th23 [capture]")
    for k, (sg, bf, se, bf1, se1) in enumerate(rows):
        if sg in (0.5, 1, 2, 3, 5, 7, 10):
            print(f"  {o}  {sg:4.1f}   {bf:.4e} +- {se:.1e} [{cj[k]:.3e}]  |  {bf1:.4f} +- {se1:.1e} [{ct[k]:.4f}]")
    print(f"  {o}: max |ln BF - capture| / (4 se + 5e-3): joint {max(dj):.2f}, th23-only {max(dt):.2f} (<= 1 passes); "
          f"BF_joint range {min(r[1] for r in rows):.3f}-{max(r[1] for r in rows):.3f} at sigma {rows[int(np.argmax([r[1] for r in rows]))][0]}; "
          f"th23-only {min(r[3] for r in rows):.3f}-{max(r[3] for r in rows):.3f}")
    check(f"{o}: BF_joint and BF_th23 within 4 MC se + 5e-3 in ln of the capture at all 20 sigma", max(dj) <= 1 and max(dt) <= 1)
    # large-sigma limit: uniform theta23 on [0, 90], delta uniform
    thU = rng.uniform(0, np.pi / 2, NMC); dU = rng.uniform(0, 2 * np.pi, NMC)
    bfinf, bfinf1 = Ljoint(thU, dU).mean() / ZA, L1(thU).mean() / Z1A
    big = []
    for sg in (30, 100, 1000):
        th = np.pi / 4 + sg * D * rng.normal(size=40 * NMC // 10)
        th = th[(th >= 0) & (th <= np.pi / 2)]
        big.append((sg, L1(th).mean() / Z1A, len(th)))
    print(f"  {o}: sigma -> inf limit (uniform th23, uniform delta): BF_joint {bfinf:.4f}, BF_th23 {bfinf1:.4f}; "
          f"BF_th23 at sigma 30/100/1000 deg: " + ", ".join(f"{b:.4f}" for _, b, _ in big) + "; density ratio (2/pi)/sin 90 = 0.6366")
    check(f"{o}: large-sigma BF tends to the uniform-th23 limit (not 1): BF_th23(1000 deg) within 2% of the limit, limit < 0.8",
          abs(big[-1][1] / bfinf1 - 1) < 0.02 and bfinf1 < 0.8 and bfinf < 0.8)

print("\n" + ("ALL CHECKS PASSED" if not FAILS else f"SOME CHECKS FAILED: {FAILS}") + f"  [{time.time() - T0:.0f} s]")
sys.exit(0 if not FAILS else 1)
