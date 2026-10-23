#!/usr/bin/env python3
"""
validate-t3-question.py -- VALIDATOR (crew flavor-obstruction-lab, item #20): independent reproduction of
t3_question.py (calculator-4, item #19, R1-T3).

Own code; nothing imported from t3_question.py. Comparison values are parsed from run-2026-10-23-t3.txt.

Different route (the calculator evaluates the frame angle per label tuple and roots per direction on a 9001-pt grid):
  * Projective reduction. For q = (0, x, y) the eigenframe of P_E diag(q) P_E depends only on the direction
    w = atan2(y, x) mod 180 deg (affine invariance + overall sign). Every observable is therefore a function of w.
    I compute, once per (variant, delta), the SETS of w where an observable holds (3sigma, octant, ...), as unions
    of intervals whose endpoints are bisected to 1e-12 deg, and then COUNT label tuples by interval membership
    (np.searchsorted). Linear tuples are integer pairs; C, S tuples use (cos a - 1) and sin a.
  * Reading B by inversion: a root theta23 of x A(theta) + y B(theta) = 0 (A = U_mu2 U_mu3, B = U_tau2 U_tau3) is a
    point where the curve w*(theta) = atan2(-A, B) mod 180 passes through w. I trace w*(theta) on a 180001-point
    grid over (0, 90) and assign roots to tuples by the w-arc each grid segment sweeps.
  * Small denominators by direct search for the least q with ceil(lo q) <= floor(hi q).
  * F1 in exact rationals (fractions.Fraction) with my own Lagrange basis; F3 by integer set identities.
Inputs (shared, relayed): NuFIT 6.0 central values and 3sigma theta23 windows as in t3_question.py; PDG lepton masses.
Run: files/venv/bin/python calculations/theta23-harmonic-label/validate-t3-question.py
"""
import os
import re
from fractions import Fraction
from math import gcd, ceil, floor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D2R = np.pi / 180
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


NUFIT = [("NO IC19", 33.68, 8.52, 48.5, 177, (41.0, 50.5)), ("NO IC24", 33.68, 8.56, 43.3, 212, (41.3, 49.9)),
         ("IO IC19", 33.68, 8.58, 48.6, 285, (41.4, 50.6)), ("IO IC24", 33.68, 8.59, 47.9, 274, (41.5, 49.8))]
NMAX = 60


def U_real(t12, t13, t23, sg):
    """PDG with delta = 0 (sg = +1) or 180 (sg = -1); explicit entries."""
    s12, c12, s13, c13, s23, c23 = (np.sin(t12 * D2R), np.cos(t12 * D2R), sg * np.sin(t13 * D2R), np.cos(t13 * D2R),
                                    np.sin(t23 * D2R), np.cos(t23 * D2R))
    return np.array([[c12 * c13, s12 * c13, s13],
                     [-s12 * c23 - c12 * s23 * s13, c12 * c23 - s12 * s23 * s13, s23 * c13],
                     [s12 * s23 - c12 * c23 * s13, -c12 * s23 - s12 * c23 * s13, c23 * c13]])


def theta_of_w(U, w, i, j):
    """implied PDG angles (deg) for directions w (deg, array) on pair (i, j): eigenframe of the 2x2
    [[a, b], [b, d]], a = q.u_i^2 etc., eigenvector (cos chi, sin chi), tan 2chi = 2b/(a-d), chi folded to (-45,45]."""
    x, y = np.cos(w * D2R), np.sin(w * D2R)
    ui, uj = U[:, i], U[:, j]
    a = x * ui[1]**2 + y * ui[2]**2
    d = x * uj[1]**2 + y * uj[2]**2
    b = x * ui[1] * uj[1] + y * ui[2] * uj[2]
    chi = 0.5 * np.degrees(np.arctan2(2 * b, a - d))
    chi = np.where(chi > 45, chi - 90, chi); chi = np.where(chi <= -45, chi + 90, chi)
    c, s = np.cos(chi * D2R), np.sin(chi * D2R)
    cols = [np.broadcast_to(U[:, k][None, :], (len(w), 3)).copy() for k in range(3)]
    ni = c[:, None] * U[:, i][None] + s[:, None] * U[:, j][None]
    nj = -s[:, None] * U[:, i][None] + c[:, None] * U[:, j][None]
    cols[i], cols[j] = ni, nj
    A1, A2, A3 = (np.abs(cc) for cc in cols)
    return (np.degrees(np.arctan2(A2[:, 0], A1[:, 0])), np.degrees(np.arcsin(np.clip(A3[:, 0], 0, 1))),
            np.degrees(np.arctan2(A3[:, 1], A3[:, 2])))


def interval_set(pred, n=200001):
    """w in [0, 180): union of intervals where pred(w) holds; transitions bisected to 1e-12 deg."""
    g = np.linspace(0, 180, n)
    v = pred(g)
    edges = []
    for k in np.nonzero(v[:-1] != v[1:])[0]:
        lo, hi = g[k], g[k + 1]
        vlo = v[k]
        for _ in range(45):
            mid = 0.5 * (lo + hi)
            if pred(np.array([mid]))[0] == vlo:
                lo = mid
            else:
                hi = mid
        edges.append(0.5 * (lo + hi))
    starts = ([0.0] if v[0] else []) + [e for e, k in zip(edges, np.nonzero(v[:-1] != v[1:])[0]) if not v[k]]
    ends = [e for e, k in zip(edges, np.nonzero(v[:-1] != v[1:])[0]) if v[k]] + ([180.0] if v[-1] else [])
    return np.array(starts), np.array(ends)


def member(wt, iv):
    st, en = iv
    k = np.searchsorted(st, wt, side="right") - 1
    return (k >= 0) & (wt < np.where(k >= 0, en[np.clip(k, 0, None)], -1))


# ------------------------------------------------------------- tuples
def tuples(pooled):
    out = []                       # (N, n_mu, n_tau) in units of the cycle the angle uses: angle = 2 pi n / M
    for N in range(2, NMAX + 1):
        Ms = [N // m for m in range(1, N + 1) if N % m == 0] if pooled else [N]
        for M in Ms:
            n = np.arange(M)
            a, b = np.meshgrid(n, n, indexing="ij")
            mk = a != b
            out.append(np.stack([np.full(mk.sum(), N), np.full(mk.sum(), M), a[mk], b[mk]], 1))
    return np.concatenate(out)


TU = {False: tuples(False), True: tuples(True)}
print(f"tuples: all labels {len(TU[False])}, sectors pooled {len(TU[True])} (capture 71980 / 86272)")
check("tuple counts", len(TU[False]) == 71980 and len(TU[True]) == 86272)


def xy(T, kind):
    M, nm, nt = T[:, 1].astype(float), T[:, 2].astype(float), T[:, 3].astype(float)
    if kind == "linear":
        return nm, nt
    am, at = 2 * np.pi * nm / M, 2 * np.pi * nt / M
    if kind == "C":
        return np.cos(am) - 1, np.cos(at) - 1
    return np.sin(am), np.sin(at)


def wdir(x, y):
    w = np.degrees(np.arctan2(y, x)) % 180
    inert = (np.abs(x) < 1e-12) & (np.abs(y) < 1e-12)
    w = np.where(np.abs(w - 180) < 1e-12, 0.0, w)
    return w, inert


# ------------------------------------------------------------- capture parsing
CAP = open(os.path.join(HERE, "run-2026-10-23-t3.txt")).read()
cap3 = {}
block = None
for ln in CAP.splitlines():
    if "--- all labels ---" in ln: block = False
    if "--- all m|N sectors pooled ---" in ln: block = True
    m_ = re.match(r"\s+(linear|C|S)\s+(NO|IO) (IC19|IC24)\s+(\d+)\s+(\d+)\s+(\d+) \|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) \|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", ln)
    if m_ and block is not None:
        g = m_.groups()
        cap3[(block, g[0], f"{g[1]} {g[2]}", int(g[3]))] = dict(inert=int(g[4]), dr=int(g[5]),
            oct=float(g[6]), s3=float(g[7]), s3t=float(g[8]), B1=float(g[9]), B3=float(g[10]), Boct=float(g[11]))
print(f"parsed capture PART 3 cells: {len(cap3)} (expect 48)")
check("PART 3 parsed", len(cap3) == 48)

# ============================================================= PART 0/1: ground truth and structural facts
print("\n" + "=" * 80 + "\nPART 0-1: ground truth, F1-F3, r* and arg(A/B)\n" + "=" * 80)
# eps-frame
worst = 0.0
for lab, t12, t13, t23, dl, w3 in NUFIT:
    for sg in (1, -1):
        U = U_real(t12, t13, t23, sg)
        for m2s in ((1e-3, 2e-3, 3e-3), (0.0, 7.5e-5, 2.5e-3), (2.5e-3, 2.57e-3, 1e-4)):
            Hn = U @ np.diag(m2s) @ U.T
            P = U[:, 1:] @ U[:, 1:].T
            X = P @ Hn @ P
            Xe = U[:, 1:].T @ X @ U[:, 1:]
            Xe = Xe - np.trace(Xe) / 2 * np.eye(2)
            worst = max(worst, abs(Xe[0, 1]) / max(abs(Xe[0, 0]), 1e-300))
print(f"  eps-term in (nu2, nu3) basis: max |offdiag/diag| = {worst:.1e}")
check("eps-term eigenframe = (nu2, nu3) for any masses (tol 1e-12)", worst < 1e-12)
# F1 exact rationals
mE = [Fraction(s) ** 2 for s in ("0.51099895", "105.6583755", "1776.86")]
okF1 = True
rng = np.random.default_rng(5)
for _ in range(200):
    n = [Fraction(int(v)) for v in rng.integers(0, 60, 3)]
    def p(x):
        return sum(n[k] * np.prod([(x - mE[l]) / (mE[k] - mE[l]) for l in range(3) if l != k]) for k in range(3))
    okF1 &= all(p(mE[k]) == n[k] for k in range(3))
print(f"  F1: Lagrange p(m_alpha^2) = n_alpha exactly in Fractions for 200 random label triples: {okF1}")
check("F1 exact", okF1)
# F2: theta13 = 0 -> r* = 1 for every theta23; exact plane offdiag 0
r_t13 = [(-U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2])) for U in (U_real(33.68, 0.0, t, 1) for t in np.linspace(1, 89, 177))]
print(f"  F2: theta13 = 0: max |r* - 1| over theta23 in [1, 89]: {max(abs(np.array(r_t13) - 1)):.1e}")
check("F2: r* = 1 at theta13 = 0 (tol 1e-12)", max(abs(np.array(r_t13) - 1)) < 1e-12)
# F3 integer identities: r(mk) = r(k); exp(2 pi i m j / N) = exp(2 pi i j / (N/m))
okF3 = True
for N in range(2, NMAX + 1):
    for m in range(1, N + 1):
        if N % m:
            continue
        L = N // m
        setVm = {(Fraction(m * b, m * a) if a else None) for a in range(L) for b in range(L) if a != b}
        setZ = {(Fraction(b, a) if a else None) for a in range(L) for b in range(L) if a != b}
        okF3 &= setVm == setZ
        okF3 &= all(Fraction(m * j, N) == Fraction(j, L) for j in range(L))
print(f"  F3: V_m label ratios == Z_(N/m) ratios and phases m j / N == j / (N/m), all N <= 60: {okF3}")
check("F3 exact", okF3)
# r* per variant and arg(A/B)
cap_r = {(a, int(b)): (float(c), float(d)) for a, b, c, d in re.findall(r"   (\w\w \w{4})\s+(\d+)\s+([+-][\d.]+)\s+([+-][\d.]+)\s+[+-][\d.]+", CAP)}
cap_arg = dict((a, float(b)) for a, b in re.findall(r"   (\w\w \w{4})  delta \d+:  arg\(A/B\) = ([+-][\d.]+) deg", CAP))
dev_r, dev_a = 0.0, 0.0
for lab, t12, t13, t23, dl, w3 in NUFIT:
    for sg, d in ((1, 0), (-1, 180)):
        U = U_real(t12, t13, t23, sg)
        r23 = -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]); r12 = -U[1, 0] * U[1, 1] / (U[2, 0] * U[2, 1])
        dev_r = max(dev_r, abs(r23 - cap_r[(lab, d)][0]), abs(r12 - cap_r[(lab, d)][1]))
    # complex data delta: A = U*_mu2 U_mu3, B = U*_tau2 U_tau3 (own complex PDG)
    s12, c12, s13, c13, s23, c23 = (np.sin(t12 * D2R), np.cos(t12 * D2R), np.sin(t13 * D2R), np.cos(t13 * D2R),
                                    np.sin(t23 * D2R), np.cos(t23 * D2R))
    e = np.exp(1j * dl * D2R)
    Um2, Um3 = c12 * c23 - s12 * s23 * s13 * e, s23 * c13
    Ut2, Ut3 = -c12 * s23 - s12 * c23 * s13 * e, c23 * c13
    ang = np.degrees(np.angle((np.conj(Um2) * Um3) / (np.conj(Ut2) * Ut3)))
    ang = (ang + 90) % 180 - 90
    dev_a = max(dev_a, abs(ang - cap_arg[lab]))
    print(f"  {lab}: r*_23 (d0, d180) = {(-U_real(t12,t13,t23,1)[1,1]*U_real(t12,t13,t23,1)[1,2]/(U_real(t12,t13,t23,1)[2,1]*U_real(t12,t13,t23,1)[2,2])):+.10f},"
          f" {(-U_real(t12,t13,t23,-1)[1,1]*U_real(t12,t13,t23,-1)[1,2]/(U_real(t12,t13,t23,-1)[2,1]*U_real(t12,t13,t23,-1)[2,2])):+.10f};"
          f" arg(A/B) at data delta {dl}: {ang:+.4f} deg (capture {cap_arg[lab]:+.4f})")
print(f"  max |r*_23, r*_12 - capture| = {dev_r:.1e}; max |arg - capture| = {dev_a:.1e} deg")
check("r* and arg(A/B) match capture (tol 1e-9 / 1e-4 deg, printed precision)", dev_r < 1e-9 and dev_a < 1e-4)

# ============================================================= reading B machinery
GB = np.linspace(0.0, 90.0, 180001)[1:-1]


def wstar_curve(t12, t13, sg):
    """w*(theta) unwrapped (deg) on GB, the direction aligned at theta23 = theta."""
    Us = [None]
    s12, c12, s13, c13 = np.sin(t12 * D2R), np.cos(t12 * D2R), sg * np.sin(t13 * D2R), np.cos(t13 * D2R)
    s23, c23 = np.sin(GB * D2R), np.cos(GB * D2R)
    A = (c12 * c23 - s12 * s23 * s13) * (s23 * c13)
    B = (-c12 * s23 - s12 * c23 * s13) * (c23 * c13)
    W = np.degrees(np.arctan2(-A, B))
    return np.degrees(np.unwrap(np.radians(2 * W)) / 2)


def roots_by_w(wv, t12, t13, sg):
    """for each w in wv (deg in [0,180)): list of root thetas (linear interpolation within grid segments)."""
    W = wstar_curve(t12, t13, sg)
    order = np.argsort(wv)
    ws = wv[order]
    roots = [[] for _ in range(len(wv))]
    for k in range(len(GB) - 1):
        w0, w1 = W[k], W[k + 1]
        lo, hi = min(w0, w1), max(w0, w1)
        if hi - lo < 1e-15:
            continue
        for sh in range(int(np.floor(lo / 180)) - 1, int(np.floor(hi / 180)) + 2):
            a, b = lo - 180 * sh, hi - 180 * sh
            i0, i1 = np.searchsorted(ws, a, side="left"), np.searchsorted(ws, b, side="right")
            for idx in range(max(i0, 0), min(i1, len(ws))):
                wt = ws[idx] + 180 * sh
                if (w0 <= wt < w1) or (w1 < wt <= w0):
                    f = (wt - w0) / (w1 - w0)
                    roots[order[idx]].append(GB[k] + f * (GB[k + 1] - GB[k]))
    return roots


# ============================================================= PART 3 null, PART 7
print("\n" + "=" * 80 + "\nPART 3: null by interval membership; reading B by curve inversion\n" + "=" * 80)
S_DR_NOTE = set()
ALLW = np.unique(np.concatenate([wdir(*xy(TU[pl], kd))[0] for pl in (False, True) for kd in ("linear", "C", "S")]))
RCACHE = {}


def roots_for(wv, t12, t13, sg, key):
    if key not in RCACHE:
        RCACHE[key] = roots_by_w(ALLW, t12, t13, sg)
    R = RCACHE[key]
    return [R[i] for i in np.searchsorted(ALLW, wv)]


print(f"  distinct directions over all kinds/pooling: {len(ALLW)}")
dev3 = {"oct": 0, "s3": 0, "s3t": 0, "B1": 0, "B3": 0, "Boct": 0}
meta_ok = True
inA = {}     # (kind, delta, variant) -> bool array over all-label tuples (reading A in 3sigma)
inB = {}
for pooled in (False, True):
    T = TU[pooled]
    for kind in ("linear", "C", "S"):
        x, y = xy(T, kind)
        wt, inert = wdir(x, y)
        act = ~inert
        if kind == "linear":
            dr = len({(Fraction(int(b), int(a)) if a else None) for a, b in zip(T[:, 2], T[:, 3])})
        else:   # distinct directions mod 180 by gap clustering, wrap-aware via wdir (no gaps in (1e-14, 7e-8) rad exist)
            sa = np.sort(np.radians(wt[act])); dr = 1 + int(np.sum(np.diff(sa) > 1e-12))
        uw, inv = np.unique(wt[act], return_inverse=True)
        for lab, t12, t13, t23, dl, (lo, hi) in NUFIT:
            upper = t23 > 45
            for sg, d in ((1, 0), (-1, 180)):
                U = U_real(t12, t13, t23, sg)
                iv3 = interval_set(lambda w: (lambda a: (a[2] >= lo) & (a[2] <= hi))(theta_of_w(U, w, 1, 2)))
                ivo = interval_set(lambda w: (theta_of_w(U, w, 1, 2)[2] > 45) == upper)
                ivt = interval_set(lambda w: (lambda a: (a[2] >= lo) & (a[2] <= hi) & (np.abs(a[1] - t13) < 0.5))(theta_of_w(U, w, 1, 2)))
                n = act.sum()
                fo, f3, ft = member(wt[act], ivo).mean(), member(wt[act], iv3).mean(), member(wt[act], ivt).mean()
                R = roots_for(uw, t12, t13, sg, (lab, sg))
                has = np.array([len(r) > 0 for r in R])
                any3 = np.array([any(lo <= z <= hi for z in r) for r in R])
                near = np.array([(min(r, key=lambda z: abs(z - 45)) > 45) == upper if r else False for r in R])
                fB1 = has[inv].mean(); fB3 = any3[inv].mean(); fBo = near[inv].sum() / max(has[inv].sum(), 1)
                c = cap3[(pooled, kind, lab, d)]
                meta_ok &= (c["inert"] == int(inert.sum())) and (c["dr"] == dr or (kind == "S" and c["dr"] - dr == 3))
                if kind == "S" and c["dr"] != dr:
                    S_DR_NOTE.add((c["dr"], dr))
                for kk, v in (("oct", fo), ("s3", f3), ("s3t", ft), ("B1", fB1), ("B3", fB3), ("Boct", fBo)):
                    dev3[kk] = max(dev3[kk], abs(v - c[kk]))
                if not pooled:
                    full = np.zeros(len(T), bool); full[act] = member(wt[act], iv3)
                    inA[(kind, d, lab)] = full
                    fb = np.zeros(len(T), bool); fb[act] = any3[inv]
                    inB[(kind, d, lab)] = fb
                print(f"  {'pooled' if pooled else 'all   '} {kind:6s} {lab} d{d:3d}: inert {int(inert.sum()):3d} distinct {dr:5d} |"
                      f" A oct {fo:.4f} ({c['oct']:.4f}) 3sig {f3:.4f} ({c['s3']:.4f}) 3sig&th13 {ft:.4f} ({c['s3t']:.4f}) |"
                      f" B root {fB1:.4f} ({c['B1']:.4f}) in3sig {fB3:.4f} ({c['B3']:.4f}) oct {fBo:.4f} ({c['Boct']:.4f})")
print("  max |mine - capture| per column: " + ", ".join(f"{k} {v:.1e}" for k, v in dev3.items()))
print(f"  distinct-r for S: capture vs wrap-aware gap-clustered {sorted(S_DR_NOTE)}. The capture rounds atan2 mod pi to 1e-11 rad:"
      " it keeps pi - 1e-16 apart from 0 (same direction mod 180; +1) and splits 2 values at rounding boundaries (+2)."
      " Linear (exact Fractions) and C agree exactly.")
check("inert counts match in all 48 cells; distinct-r exact for linear and C; S capture = true + 3 (wrap 1, rounding 2)", meta_ok)
check("reading-A fractions (octant, 3sig, 3sig&th13) match capture to <= 1.5e-4 (printed 4 dp)",
      max(dev3["oct"], dev3["s3"], dev3["s3t"]) <= 1.5e-4)
check("reading-B fractions match capture to <= 1.5e-4", max(dev3["B1"], dev3["B3"], dev3["Boct"]) <= 1.5e-4)

print("\n  PART 7: tuples in the 3sigma window in all four variants (fixed delta), all labels")
cap7 = {(k, int(d), r): int(c) for k, d, r, c in re.findall(r"   (linear|C|S)\s+d=\s*(\d+) reading (A|B): (\d+) of 71980", CAP)}
ok7 = True
for kind in ("linear", "C", "S"):
    for d in (0, 180):
        for rd, src in (("A", inA), ("B", inB)):
            allv = np.logical_and.reduce([src[(kind, d, v[0])] for v in NUFIT])
            extra = ""
            if kind == "linear":
                T = TU[False][allv]
                rs = sorted({Fraction(int(b), int(a)) for a, b in zip(T[:, 2], T[:, 3]) if a}, key=lambda f: (f.denominator, f))
                extra = f"; distinct r {len({(Fraction(int(b), int(a)) if a else None) for a, b in zip(T[:, 2], T[:, 3])})}, smallest-denominator r = {rs[0] if rs else None}"
            ok7 &= int(allv.sum()) == cap7[(kind, d, rd)]
            print(f"    {kind:6s} d{d:3d} reading {rd}: {int(allv.sum())} (capture {cap7[(kind, d, rd)]}){extra}")
check("PART 7 counts match capture exactly", ok7)

# ============================================================= PART 4 best, divisor share
print("\n" + "=" * 80 + "\nPART 4: best linear assignment (NO IC19, delta 0) and divisor share\n" + "=" * 80)
T = TU[False]
x, y = xy(T, "linear")
wt, _ = wdir(x, y)
lab, t12, t13, t23, dl, (lo, hi) = NUFIT[0]
U = U_real(t12, t13, t23, 1)
th = theta_of_w(U, wt, 1, 2)[2]
k = np.argmin(np.abs(th - t23))
print(f"  best |theta23' - 48.5|: (n_mu, n_tau) = ({T[k,2]}, {T[k,3]}), r = {Fraction(int(T[k,3]), int(T[k,2]))}, theta23' = {th[k]:.3f} (capture (49, 40), 48.553)")
check("best linear assignment NO IC19 d0 = r 40/49, theta23' 48.553", Fraction(int(T[k, 3]), int(T[k, 2])) == Fraction(40, 49) and abs(th[k] - 48.553) < 6e-4)
div = (T[:, 2] > 0) & (T[:, 3] > 0) & (T[:, 0] % np.maximum(T[:, 2], 1) == 0) & (T[:, 0] % np.maximum(T[:, 3], 1) == 0)
print(f"  share with n_mu | N and n_tau | N over all tuples: {div.mean():.4f} (capture 0.0112)")
hits = [div[inA[(kd, d, v[0])]].mean() for kd in ("linear", "C", "S") for d in (0, 180) for v in NUFIT]
print(f"  share among reading-A 3sigma hits: {min(hits):.3f}-{max(hits):.3f} (README 0.000-0.011)")
check("divisor share 0.0112 and no enrichment among hits", abs(div.mean() - 0.0112) < 6e-5 and max(hits) <= div.mean() + 0.002)

# ============================================================= PART 5 small denominators
print("\n" + "=" * 80 + "\nPART 5: smallest denominator in the 3sigma r-intervals (linear)\n" + "=" * 80)


def qmin(lo, hi):
    q = 1
    while ceil(lo * q - 1e-15) > floor(hi * q + 1e-15):
        q += 1
    return q


capB = {(a, int(b), c): (float(e), float(f), int(g)) for a, b, c, e, f, g in
        re.findall(r"   (\w\w \w{4}) d=\s*(\d+) (\dsig): r in \[([\d.]+), ([\d.]+)\] \(monotone \w+\); q_min = (\d+)", CAP)}
capA = {(a, int(b)): (float(e), float(f), int(g)) for a, b, e, f, g in
        re.findall(r"   (\w\w \w{4}) d=\s*(\d+): r\* = [\d.]+; 3sig r-interval \[([\d.]+), ([\d.]+)\]; q_min = (\d+)", CAP)}
ok5 = True
for lab, t12, t13, t23, dl, (lo, hi) in NUFIT:
    for sg, d in ((1, 0), (-1, 180)):
        # reading B: image of the window under r*(theta)
        th_ = np.linspace(lo, hi, 200001)
        s12, c12, s13, c13 = np.sin(t12 * D2R), np.cos(t12 * D2R), sg * np.sin(t13 * D2R), np.cos(t13 * D2R)
        s23, c23 = np.sin(th_ * D2R), np.cos(th_ * D2R)
        rr = -((c12 * c23 - s12 * s23 * s13) * s23 * c13) / ((-c12 * s23 - s12 * c23 * s13) * c23 * c13)
        rl, rh = rr.min(), rr.max()
        cb = capB[(lab, d, "3sig")]
        qb = qmin(rl, rh)
        # reading A: component of {theta23' in window} containing r* (in r = tan w)
        U = U_real(t12, t13, t23, sg)
        st, en = interval_set(lambda w: (lambda a: (a[2] >= lo) & (a[2] <= hi))(theta_of_w(U, w, 1, 2)))
        rs = -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]); ws = np.degrees(np.arctan(rs)) % 180
        kk = np.nonzero((st <= ws) & (ws < en))[0][0]
        ra, rb = np.tan(st[kk] * D2R), np.tan(en[kk] * D2R)
        ca = capA[(lab, d)]
        qa = qmin(ra, rb)
        # my endpoints are bisected (1e-12 deg in w); the capture's are the last in-window points of an r grid of step 5e-6
        tA = theta_of_w(U, np.array([st[kk], en[kk]]), 1, 2)[2]
        endp = min(abs(tA[0] - lo), abs(tA[0] - hi)) + min(abs(tA[1] - lo), abs(tA[1] - hi))
        ok5 &= (qb == cb[2]) and (qa == ca[2]) and abs(rl - cb[0]) < 1e-6 and abs(rh - cb[1]) < 1e-6 \
            and abs(ra - ca[0]) <= 5e-6 + 6e-7 and abs(rb - ca[1]) <= 5e-6 + 6e-7 and endp < 1e-8
        print(f"  {lab} d{d:3d}: B r in [{rl:.8f}, {rh:.8f}] q_min {qb} (capture [{cb[0]:.8f}, {cb[1]:.8f}] {cb[2]}) |"
              f" A r in [{ra:.6f}, {rb:.6f}] q_min {qa} (capture [{ca[0]:.6f}, {ca[1]:.6f}] {ca[2]})")
check("PART 5: q_min equal; B intervals within 1e-6; A intervals within the capture's r-grid step 5e-6 (+ print rounding);"
      " my A endpoints sit on the window bounds to 1e-8 deg", ok5)

# ============================================================= PART 6 solar pair
print("\n" + "=" * 80 + "\nPART 6: solar pair (nu1, nu2), reading A\n" + "=" * 80)
cap6 = {(k, a, int(d)): (float(e), float(f), float(g)) for k, a, d, e, f, g in
        re.findall(r"   (linear|C|S)\s+(\w\w \w{4}) d=\s*(\d+): r\*_12 = [+-][\d.]+; share \|dth12\|<1 deg ([\d.]+), <3 deg ([\d.]+); median \|dth12\| ([\d.]+)", CAP)}
dev6 = 0.0
moved = 0.0
S6 = []
for kind in ("linear", "C", "S"):
    x, y = xy(TU[False], kind)
    wt, inert = wdir(x, y)
    wa = wt[~inert]
    for lab, t12, t13, t23, dl, w3 in NUFIT:
        for sg, d in ((1, 0), (-1, 180)):
            U = U_real(t12, t13, t23, sg)
            a12, a13, a23 = theta_of_w(U, wa, 0, 1)
            dd = np.abs(a12 - t12)
            moved = max(moved, np.max(np.abs(a13 - t13)), np.max(np.abs(a23 - t23)))
            c = cap6[(kind, lab, d)]
            v = ((dd < 1).mean(), (dd < 3).mean(), np.median(dd))
            # the capture's PART 6 does not mask the 60 S tuples with q = 0 (sin(pi) = 1.2e-16): they enter with round-off
            # directions. Reproduce that exactly, and report the effect of excluding them.
            wr = np.degrees(np.arctan2(y, x)) % 180
            dr_ = np.abs(theta_of_w(U, wr, 0, 1)[0] - t12)
            vr = ((dr_ < 1).mean(), (dr_ < 3).mean(), np.median(dr_))
            dev6 = max(dev6, abs(vr[0] - c[0]), abs(vr[1] - c[1]), abs(vr[2] - c[2]) / 10)
            if kind == "S":
                S6.append((lab, d, v[2] - vr[2], v[0] - vr[0]))
            if lab == "NO IC19":
                print(f"  {kind:6s} {lab} d{d:3d}: <1 deg {v[0]:.4f} ({c[0]:.4f}), <3 deg {v[1]:.4f} ({c[1]:.4f}), median {v[2]:.3f} ({c[2]:.3f})")
print(f"  max deviation from capture (shares; median/10): {dev6:.1e}; th13/th23 moved by rotating nu1-nu2: {moved:.1e}")
print(f"  S, excluding the 60 q = 0 tuples vs the capture's inclusion: median shift {min(z[2] for z in S6):+.4f}..{max(z[2] for z in S6):+.4f} deg,"
      f" <1 deg share shift {min(z[3] for z in S6):+.5f}..{max(z[3] for z in S6):+.5f}")
check("PART 6 reproduces the capture exactly with the capture's inclusion of the q = 0 S tuples (shares 1.5e-4, median 1e-3 deg)", dev6 < 1.5e-4)

print("\n" + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
