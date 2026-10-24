#!/usr/bin/env python3
"""
validate-ls.py -- VALIDATOR (crew flavor-obstruction-lab, item #57): the D12 gate (ls_gate.py, run-2026-10-23.txt) and the
scored theta23-removed refits (ls_scored.py, run-2026-10-23-scored.txt) reproduced by an independent route.  No calculator
code is imported; the captures are parsed for comparison only.

Own route:
  * Builder: m = m_a u u^T + m_b e^{i eta} w w^T, u = (0, 1, 1), w = (1, n, n-2) (normal) or (1, n-2, n) (flipped).
    Diagonalisation by batched SVD (m = V S W^H; the columns of V, ordered by ascending singular value, are U up to phases),
    not eigh; angles from |U_e2|, |U_e3|, |U_mu3|; delta from cos(delta) via |U_mu1|^2 and sin(delta) via the Jarlskog J.
    The delta convention (PDG-numeric vs the paper's conjugate) is FIXED BY ONE GROUND-TRUTH POINT, the paper's n = 3 value
    delta = 272.2 deg (eta = 2.11), and applied globally.  A global conjugation only swaps the eta+/eta- labels (eta -> -eta
    conjugates U), so the multiset of chi^2 minima per (n, orientation) and every p_min are convention-independent; checked.
  * Fit: the overall scale enters only the masses (m_i^2 = m_a^2 f_i(r, eta)), so chi^2 is PROFILED over s = m_a^2 exactly
    (piecewise-quadratic split-normal pulls, closed-form minimum over the three intervals between the two breakpoints).
    The remaining 2D (log r, eta) problem is solved by a dense global grid (r in [0.005, 2] log-spaced) + Nelder-Mead from
    the best distinct grid minima.  The calculator uses 3D Nelder-Mead from 20 starts.
  * Bands: theta23 range over {(r, eta): profiled chi^2 <= min + 1, + 9} on a local fine grid (the 3D region projects
    exactly onto this, since theta23 does not depend on m_a).  The calculator samples a Hessian-scaled ball.
  * Null: own random vectors (u = (0, cos a, sin a), a uniform; w isotropic), 6000 models (calculator: 3000), same chi^2,
    same profiled global-grid fitter over log r in [-7, 5], eta in [0, 2 pi).
Tolerances (fixed before the run): gate r 5e-4, angles 0.01 deg, delta 0.2 deg (capture precision); fits: chi^2_min agrees
or is LOWER here (a lower value = a calculator miss, flagged) to 0.01 + 1e-3 relative; best-fit theta23 0.05 deg; bands 0.1 deg;
null p_fit within 3 binomial se of the capture; p_min x 16 reported.
Run: files/venv/bin/python calculations/theta23-littlest-seesaw/validate-ls.py
"""
import csv
import math
import re
import sys
import time
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
T0 = time.time()
FAILS = []
FLAGS = []


def check(label, cond, detail=""):
    if not cond:
        FAILS.append(label)
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}" + (f": {detail}" if detail else ""))


print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
rng = np.random.default_rng(57)
GATE = (HERE / "run-2026-10-23.txt").read_text()
SC = (HERE / "run-2026-10-23-scored.txt").read_text()


# ---------------------------------------------------------------- data (own parse of the NuFIT 6.0 csv)
def num(x):
    return float(str(x).strip().split()[0])


VAR = []
rows = [l for l in open(HERE / "data/nufit6/nufit6_ranges.csv") if not l.startswith("#")]
for r in csv.DictReader(rows):
    v = {"label": f"{r['ordering']} {r['variant'].split()[0]}", "order": r["ordering"],
         "win": (num(r["theta23_3s_lo"]), num(r["theta23_3s_hi"]))}
    for k in ("theta12", "theta13", "delta", "dm21", "dm3l"):
        v[k] = (num(r[k + "_bfp"]), num(r[k + "_p1s"]), abs(num(r[k + "_m1s"])))
    VAR.append(v)
NO = [v for v in VAR if v["order"] == "NO"]
print("inputs: " + "; ".join(f"{v['label']}: th12 {v['theta12'][0]}, th13 {v['theta13'][0]}, delta {v['delta'][0]}, dm21 {v['dm21'][0]}e-5, dm3l {v['dm3l'][0]}e-3, window {v['win']}" for v in VAR))


# ---------------------------------------------------------------- model, batched SVD observables
def vecs(n, fl):
    return np.array([0.0, 1.0, 1.0]), (np.array([1.0, n - 2, n]) if fl else np.array([1.0, n, n - 2]))


CONV = 1.0     # delta = CONV * delta_numeric (mod 360); fixed below by the paper's n = 3 point


def obs_batch(u, w, r, eta):
    """m_a = 1; r, eta arrays -> th12, th13, th23, delta (deg), f2 = m2^2, f3 = m3^2 (units m_a^2)."""
    r = np.atleast_1d(r).astype(float); eta = np.atleast_1d(eta).astype(float)
    M = np.outer(u, u)[None] + (r * np.exp(1j * eta))[:, None, None] * np.outer(w, w)[None]
    V, S, _ = np.linalg.svd(M)
    o = np.argsort(S, axis=1)
    V = np.take_along_axis(V, o[:, None, :], axis=2); S2 = np.take_along_axis(S, o, axis=1) ** 2
    A2 = np.abs(V) ** 2
    s13sq = A2[:, 0, 2]; c13sq = 1 - s13sq
    s12sq = A2[:, 0, 1] / c13sq; s23sq = A2[:, 1, 2] / c13sq
    s12, c12, s23, c23, s13 = np.sqrt(s12sq), np.sqrt(1 - s12sq), np.sqrt(s23sq), np.sqrt(1 - s23sq), np.sqrt(s13sq)
    J = np.imag(V[:, 0, 0] * V[:, 1, 1] * np.conj(V[:, 0, 1]) * np.conj(V[:, 1, 0]))
    den = s12 * c12 * s23 * c23 * s13
    cd = (A2[:, 1, 0] - s12sq * c23 ** 2 - c12 ** 2 * s23sq * s13sq) / (2 * den)
    sd = J / (den * c13sq)
    dl = (CONV * np.degrees(np.arctan2(sd, cd))) % 360
    return (np.degrees(np.arcsin(s12)), np.degrees(np.arcsin(s13)), np.degrees(np.arcsin(s23)), dl, S2[:, 1], S2[:, 2])


def pull(x, c, up, dn):
    return ((x - c) / np.where(x >= c, up, dn)) ** 2


def mass_profile(f2, f3, v):
    """min over s = m_a^2 >= 0 of split-normal pulls on s f2 / 1e-5 and s f3 / 1e-3 (closed form)."""
    a, b = f2 / 1e-5, f3 / 1e-3
    (c1, u1, d1), (c2, u2, d2) = v["dm21"], v["dm3l"]
    b1, b2 = c1 / a, c2 / b                              # breakpoints in s
    best = np.full(a.shape, np.inf)
    for sg1 in (u1, d1):
        for sg2 in (u2, d2):
            s = (a * c1 / sg1 ** 2 + b * c2 / sg2 ** 2) / (a * a / sg1 ** 2 + b * b / sg2 ** 2)
            s = np.maximum(s, 0)
            val = pull(a * s, c1, u1, d1) + pull(b * s, c2, u2, d2)
            best = np.minimum(best, val)
    for s in (np.maximum(b1, 0), np.maximum(b2, 0)):
        best = np.minimum(best, pull(a * s, c1, u1, d1) + pull(b * s, c2, u2, d2))
    return best


def chi2_prof(ob, v):
    th12, th13, th23, dl, f2, f3 = ob
    dd = (dl - v["delta"][0] + 180) % 360 - 180
    cdl = (dd / np.where(dd >= 0, v["delta"][1], v["delta"][2])) ** 2
    out = pull(th12, *v["theta12"]) + pull(th13, *v["theta13"]) + cdl + mass_profile(f2, f3, v)
    return np.where(np.isfinite(out), out, 1e9)


# ---------------------------------------------------------------- convention from the paper's n = 3 point
u3, w3 = vecs(3.0, False)
ob = obs_batch(u3, w3, np.array([0.100]), np.array([2.11]))
dn = float(ob[3][0])
CONV = 1.0 if abs(((dn - 272.2 + 180) % 360) - 180) < abs((((360 - dn) - 272.2 + 180) % 360) - 180) else -1.0
print(f"\ndelta convention: numeric delta at the paper's n = 3 point (r 0.100, eta 2.11) = {dn:.2f} deg; paper 272.2 -> CONV = {CONV:+.0f}")

# ============================================================================================ GATE: published fits
print("\nV-GATE  published fits: (r, eta) solved from theta13 and m2^2/m3^2, predictions vs the gate capture")
NS = [("3", 3.0), ("1+sqrt6", 1 + math.sqrt(6)), ("2.5", 2.5)]
cap_g = {}
for m in re.finditer(r"   n = (\S+)\s+(NO IC\d\d): theta13.*\n      r = ([\d.]+), eta = ([\d.]+) rad: theta12 ([\d.]+), theta23 ([\d.]+), delta ([\d.]+).*\n"
                     r"      r = ([\d.]+), eta = ([\d.]+) rad: theta12 ([\d.]+), theta23 ([\d.]+), delta ([\d.]+)", GATE):
    cap_g[(m[1], m[2])] = [tuple(float(x) for x in m.groups()[2:7]), tuple(float(x) for x in m.groups()[7:12])]
dg = dict(r=0.0, ang=0.0, dl=0.0)
for nl, n in NS:
    u, w = vecs(n, False)
    for v in NO:
        s13t = math.sin(v["theta13"][0] * math.pi / 180); rat = v["dm21"][0] * 1e-5 / (v["dm3l"][0] * 1e-3)
        lr = np.linspace(np.log(0.02), np.log(0.5), 400); et = np.linspace(0.01, 2 * np.pi - 0.01, 720)
        LR, ET = np.meshgrid(lr, et, indexing="ij")
        o = obs_batch(u, w, np.exp(LR.ravel()), ET.ravel())
        F = ((np.sin(np.radians(o[1])) - s13t) / 1e-4) ** 2 + ((o[4] / o[5] - rat) / 1e-4) ** 2
        F = F.reshape(LR.shape)
        sols = []
        for half in (et < np.pi, et > np.pi):
            sub = np.where(half[None, :], F, np.inf); i, j = np.unravel_index(np.argmin(sub), F.shape)
            def f(p):
                q = obs_batch(u, w, [math.exp(p[0])], [p[1]])
                return float(((math.sin(math.radians(q[1][0])) - s13t) / 1e-4) ** 2 + ((q[4][0] / q[5][0] - rat) / 1e-4) ** 2)
            res = minimize(f, [lr[i], et[j]], method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-16, maxiter=4000))
            q = obs_batch(u, w, [math.exp(res.x[0])], [res.x[1]])
            sols.append((math.exp(res.x[0]), res.x[1] % (2 * np.pi), q[0][0], q[2][0], q[3][0], res.fun))
        sols.sort(key=lambda s: s[1])
        cg = sorted(cap_g[(nl, v["label"])], key=lambda s: s[1])
        for s, c in zip(sols, cg):
            dg["r"] = max(dg["r"], abs(s[0] - c[0])); dg["ang"] = max(dg["ang"], abs(s[2] - c[2]), abs(s[3] - c[3]))
            dg["dl"] = max(dg["dl"], abs(((s[4] - c[4] + 180) % 360) - 180))
        print(f"  n={nl:7s} {v['label']}: " + " | ".join(f"r {s[0]:.4f} eta {s[1]:.4f}: th12 {s[2]:.3f} th23 {s[3]:.2f} delta {s[4]:.1f} (resid {s[5]:.0e})" for s in sols)
              + "  [capture " + " | ".join(f"{c[0]} {c[1]} {c[2]} {c[3]} {c[4]}" for c in cg) + "]")
check("gate: published-fit solutions = capture (r 5e-4, angles 0.01 deg, delta 0.2 deg), 12 rows", dg["r"] < 5e-4 and dg["ang"] < 0.01 and dg["dl"] < 0.2,
      f"max |dr| {dg['r']:.1e}, |dangle| {dg['ang']:.1e} deg, |ddelta| {dg['dl']:.2f} deg")
# normal <-> flipped
th_n = obs_batch(*vecs(3.0, False), np.array([0.1, 0.2]), np.array([2.1, 4.0])); th_f = obs_batch(*vecs(3.0, True), np.array([0.1, 0.2]), np.array([2.1, 4.0]))
nf = max(np.abs(th_n[2] + th_f[2] - 90).max(), np.abs(np.cos(np.radians(th_n[3])) + np.cos(np.radians(th_f[3]))).max(), np.abs(th_n[0] - th_f[0]).max())
check("normal <-> flipped: theta23 -> 90 - theta23, cos delta flips, theta12 equal", nf < 1e-9, f"{nf:.1e}")
m0 = (np.outer(*[vecs(3.0, False)[0]] * 2) + 0.1 * np.exp(2.1j) * np.outer(*[vecs(3.0, False)[1]] * 2)) @ np.array([2, -1, 1])
check("m1 = 0: the TM1 vector (2, -1, 1) is annihilated", np.abs(m0).max() < 1e-14, f"{np.abs(m0).max():.1e}")

# ============================================================================================ the 16 fits
print("\nV-FITS  16 fits x 4 variants, chi^2 profiled over m_a, global (log r, eta) grid + Nelder-Mead; theta23 removed")
NS4 = [("2.5", 2.5), ("3", 3.0), ("1+sqrt6", 1 + math.sqrt(6)), ("4", 4.0)]
BR = [("eta+", (0.0, math.pi)), ("eta-", (math.pi, 2 * math.pi))]
cap_f = {}
for m in re.finditer(r"   n=(\S+)\s+(norm|flip) (eta[+-]) (\w\w IC\d\d) : chi2\s+([\d.]+) \| r ([\d.]+) eta ([\d.]+) \| th23\s+([\d.]+) \| \[([\d.]+),([\d.]+)\] \| \[([\d.]+),([\d.]+)\]", SC):
    cap_f[(m[1], m[2] == "flip", m[3], m[4])] = tuple(float(x) for x in m.groups()[4:])
LRG = np.linspace(np.log(0.005), np.log(2.0), 320); ETG = np.linspace(0, 2 * np.pi, 721)[:-1] + np.pi / 720
RES = {}
lower, worse, dth, dband = [], [], 0.0, 0.0
for nl, n in NS4:
    for fl in (False, True):
        u, w = vecs(n, fl)
        LR, ET = np.meshgrid(LRG, ETG, indexing="ij")
        OB = obs_batch(u, w, np.exp(LR.ravel()), ET.ravel())
        for v in VAR:
            C = chi2_prof(OB, v).reshape(LR.shape)
            for bl, (e0, e1) in BR:
                msk = (ETG > e0) & (ETG < e1)
                Cb = np.where(msk[None, :], C, np.inf)
                # distinct grid minima (local minima of the grid), best 3
                idx = np.argsort(Cb.ravel())[:400]
                starts = []
                for k in idx:
                    i, j = np.unravel_index(k, Cb.shape)
                    if all(abs(i - a) > 6 or abs(j - b) > 12 for a, b in starts):
                        starts.append((i, j))
                    if len(starts) == 3:
                        break
                f = lambda p: float(chi2_prof(obs_batch(u, w, [math.exp(p[0])], [p[1]]), v)[0]) + (1e4 * (min(p[1] - e0, 0) ** 2 + max(p[1] - e1, 0) ** 2))
                best = None
                for i, j in starts:
                    res = minimize(f, [LRG[i], ETG[j]], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-10, maxiter=3000))
                    if best is None or res.fun < best.fun:
                        best = res
                p = best.x; ob1 = obs_batch(u, w, [math.exp(p[0])], [p[1]])
                t23 = float(ob1[2][0]); c0 = best.fun
                bands = {}
                if v["order"] == "NO":
                    # local fine grid for the bands
                    sel = Cb <= c0 + 12
                    ii, jj = np.where(sel)
                    lo_r, hi_r = LRG[max(ii.min() - 2, 0)], LRG[min(ii.max() + 2, len(LRG) - 1)]
                    lo_e, hi_e = ETG[max(jj.min() - 2, 0)], ETG[min(jj.max() + 2, len(ETG) - 1)]
                    lr2 = np.linspace(lo_r, hi_r, 260); et2 = np.linspace(max(lo_e, e0), min(hi_e, e1), 260)
                    L2, E2 = np.meshgrid(lr2, et2, indexing="ij")
                    O2 = obs_batch(u, w, np.exp(L2.ravel()), E2.ravel()); C2 = chi2_prof(O2, v)
                    for dlt in (1.0, 9.0):
                        ok = C2 <= c0 + dlt
                        th = np.append(O2[2][ok], t23)
                        bands[dlt] = (th.min(), th.max())
                RES[(nl, fl, bl, v["label"])] = (c0, math.exp(p[0]), p[1], t23, bands)
                cp = cap_f.get((nl, fl, bl, v["label"]))
                if cp is not None and v["order"] == "NO":
                    if c0 < cp[0] - 0.01 - 1e-3 * cp[0]:
                        lower.append((nl, fl, bl, v["label"], round(c0, 3), cp[0]))
                    if c0 > cp[0] + 0.01 + 1e-3 * cp[0]:
                        worse.append((nl, fl, bl, v["label"], round(c0, 3), cp[0]))
                    if abs(c0 - cp[0]) <= 0.01 + 1e-3 * cp[0]:
                        dth = max(dth, abs(t23 - cp[3]))
                        dband = max(dband, abs(bands[1.0][0] - cp[4]), abs(bands[1.0][1] - cp[5]), abs(bands[9.0][0] - cp[6]), abs(bands[9.0][1] - cp[7]))
for v in VAR:
    print(f"  {v['label']}:")
    for nl, n in NS4:
        for fl in (False, True):
            line = []
            for bl, _ in BR:
                c0, r_, e_, t23, bands = RES[(nl, fl, bl, v["label"])]
                cp = cap_f.get((nl, fl, bl, v["label"]))
                cps = f"[{cp[0]:.3f}]" if cp else "[no valid fit]"
                b9 = f" band9 [{bands[9.0][0]:.2f},{bands[9.0][1]:.2f}]" if bands else ""
                line.append(f"{bl}: chi2 {c0:9.3f} {cps} r {r_:.4f} eta {e_:.3f} th23 {t23:.2f}{b9}")
            print(f"    n={nl:7s} {'flip' if fl else 'norm'}: " + " | ".join(line))
print(f"  NO rows: lower here than the capture (calculator miss): {lower if lower else 'none'}; higher here: {worse if worse else 'none'}")
print(f"  NO rows matching in chi^2: max |theta23 best - capture| {dth:.3f} deg; max |band edge - capture| {dband:.3f} deg")
check("NO fits: chi^2_min equal to the capture (0.01 + 1e-3 rel) in all 32 NO rows, none higher here", not worse and not lower,
      f"{32 - len(lower) - len(worse)} of 32 equal")
check("best-fit theta23 within 0.05 deg and Dchi2 <= 1 / 9 bands within 0.1 deg of the capture", dth < 0.05 and dband < 0.1)
mult = 0.0
for v in NO:
    for nl, n in NS4:
        for fl in (False, True):
            a = sorted(RES[(nl, fl, b, v["label"])][0] for b, _ in BR)
            c = sorted(cap_f[(nl, fl, b, v["label"])][0] for b, _ in BR)
            mult = max(mult, max(abs(x - y) for x, y in zip(a, c)))
print(f"  convention-independence: per (n, orientation, variant) the pair {{chi2(eta+), chi2(eta-)}} as a multiset vs capture: max |diff| {mult:.3f}")
io = [RES[(nl, fl, b, v["label"])][0] for v in VAR if v["order"] == "IO" for nl, _ in NS4 for fl in (False, True) for b, _ in BR]
print(f"  IO variants: chi2_min over all 16 fits {min(io):.1f} - {max(io):.1f} (capture: 12492.5 / 16980.5 where a fit was found)")
check("IO not fittable (m1 = 0 is NO): chi2_min > 1e3 for every IO fit", min(io) > 1e3)
for v in NO:
    lo, hi = v["win"]
    land = [(k[0], k[1], k[2]) for k, r in RES.items() if k[3] == v["label"] and lo <= r[4][9.0][0] and r[4][9.0][1] <= hi]
    print(f"  {v['label']}: fits whose Dchi2<=9 band is inside the 3-sigma window: {sorted((a, 'flip' if b else 'norm', c) for a, b, c in land)}")

# ============================================================================================ null
print("\nV-NULL  own random-vector null, 6000 models, same chi^2, profiled global grid + Nelder-Mead")
NNULL = 6000
LRN = np.linspace(-7, 5, 61); ETN = np.linspace(0, 2 * np.pi, 73)[:-1]
LN, EN = np.meshgrid(LRN, ETN, indexing="ij")
nullchi = {v["label"]: np.empty(NNULL) for v in NO}; nullth = {v["label"]: np.empty(NNULL) for v in NO}
for k in range(NNULL):
    al = rng.uniform(0, 2 * np.pi); u = np.array([0.0, math.cos(al), math.sin(al)])
    w = rng.normal(size=3); w /= np.linalg.norm(w)
    OB = obs_batch(u, w, np.exp(LN.ravel()), EN.ravel())
    for v in NO:
        C = chi2_prof(OB, v)
        idx = np.argsort(C)[:200]; starts = []
        for q in idx:
            i, j = np.unravel_index(q, LN.shape)
            if all(abs(i - a) > 3 or min(abs(j - b), 72 - abs(j - b)) > 6 for a, b in starts):
                starts.append((i, j))
            if len(starts) == 3:
                break
        f = lambda p: float(chi2_prof(obs_batch(u, w, [math.exp(p[0])], [p[1]]), v)[0]) if -9 < p[0] < 7 else 1e9
        best = None
        for i, j in starts:
            res = minimize(f, [LRN[i], ETN[j]], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-8, maxiter=800))
            if best is None or res.fun < best.fun:
                best = res
        nullchi[v["label"]][k] = best.fun
        nullth[v["label"]][k] = obs_batch(u, w, [math.exp(best.x[0])], [best.x[1]])[2][0]
    if (k + 1) % 1500 == 0:
        print(f"   null {k + 1}/{NNULL} [{time.time() - T0:.0f} s]")
cap_q = {m[1]: [float(x) for x in m[2].split()] for m in re.finditer(r"   (NO IC\d\d): null chi2_min quantiles \(0/5/25/50\) = \[([^\]]+)\]", SC)}
cap_p = {(m[1], m[2], m[3] == "flip", m[4]): float(m[5]) for m in re.finditer(r"      (NO IC\d\d) n=(\S+) (norm|flip) (eta[+-]): chi2 [\d.]+, theta23 [\d.]+ band9 \[[\d.]+,[\d.]+\], p_fit ([\d.]+)", SC)}
pbad = []
for v in NO:
    a = nullchi[v["label"]]; th = nullth[v["label"]]
    print(f"  {v['label']}: null chi2_min quantiles (0/5/25/50) {np.round(np.percentile(a, [0, 5, 25, 50]), 2)} (capture {cap_q[v['label']]})")
    lo, hi = v["win"]
    allp, landp = [], []
    for (nl, fl, bl, lab), r in RES.items():
        if lab != v["label"]:
            continue
        p = float(np.mean(a <= r[0])); sel = a <= r[0]
        fr = float(np.mean((th[sel] >= lo) & (th[sel] <= hi))) if sel.any() else float("nan")
        allp.append((p, nl, fl, bl, r[0], int(sel.sum()), fr))
        if lo <= r[4][9.0][0] and r[4][9.0][1] <= hi:
            landp.append((p, nl, fl, bl, r[0]))
            cp = cap_p.get((lab, nl, fl, bl))
            if cp is not None:
                se = math.sqrt(max(cp, 1 / 3000) * (1 - cp) * (1 / 3000 + 1 / NNULL))
                if abs(p - cp) > 3 * se:
                    pbad.append((lab, nl, fl, bl, round(p, 4), cp))
    allp.sort(); landp.sort()
    for p, nl, fl, bl, c0, cnt, fr in allp[:3]:
        print(f"    best p_fit: n={nl} {'flip' if fl else 'norm'} {bl}: chi2 {c0:.3f}, p_fit {p:.4f} ({cnt} null models at least as good; their theta23 in window {fr:.3f})")
    print(f"    p_min over all 16 x 16 = {16 * allp[0][0]:.4f} (capture: {'0.0480' if 'IC19' in v['label'] else '0.0320'})")
    for p, nl, fl, bl, c0 in landp:
        cp = cap_p.get((v['label'], nl, fl, bl))
        print(f"    window-landing n={nl} {'flip' if fl else 'norm'} {bl}: chi2 {c0:.2f}, p_fit {p:.4f} (capture {cp})")
    print(f"    p_min among window-landing fits x 16 = {16 * landp[0][0]:.4f} (capture: {'0.1440' if 'IC19' in v['label'] else '0.0800'})")
check("window-landing p_fit within 3 binomial se of the capture (both nulls' sampling)", not pbad, f"outside: {pbad if pbad else 'none'}")

print("\n" + ("ALL CHECKS PASSED" if not FAILS else f"SOME CHECKS FAILED: {FAILS}") + f"  [{time.time() - T0:.0f} s]")
sys.exit(0 if not FAILS else 1)
