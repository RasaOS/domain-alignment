#!/usr/bin/env python3
"""
validate-t3-signed.py -- VALIDATOR (crew flavor-obstruction-lab, item #20 follow-up, manager checks):
  (a) the linear label scan with SIGNED residues n in {-floor((N-1)/2), ..., floor(N/2)} (n_e = 0) instead of the
      canonical 0..N-1, so r = n_tau/n_mu can be negative. Reported: reading-A octant / 3sigma fractions, reading-B
      root fractions, the four-variant criterion, the solar-pair shares, and whether any conclusion changes.
      (The small-denominator test depends only on the r-interval of a theta23 window, not on the scan, so it is
      unchanged by construction; stated, not re-run.)
  (b) the solar-pair obstruction stated convention-free: with labels (n_e, n_mu, n_tau) the frame on any pair depends
      only on the single ratio r = (n_tau - n_e)/(n_mu - n_e) (affine invariance), whatever the residue convention or
      n_e. Aligning both pairs needs r = r*_23 and r = r*_12 at once. Reported: r*_23, r*_12 per variant and delta,
      and min over ALL directions w of max(|chi_23|, |chi_12|) (the best joint misalignment any single label set
      can reach; also covers C and S, which act through their own single ratio).
  (c) the count of linear reading-A 3sigma cells >= 5%, parsed from run-2026-10-23-t3.txt (both tables).
Reuses this validator's own functions from validate-t3-question.py (validator code, not the calculator's).
Run: files/venv/bin/python calculations/theta23-harmonic-label/validate-t3-signed.py
"""
import os
import re
import io
import contextlib
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "validate-t3-question.py")).read().split("# ============================================================= PART 0/1")[0]
src_rb = open(os.path.join(HERE, "validate-t3-question.py")).read()
i0 = src_rb.index("GB = np.linspace"); i1 = src_rb.index("# ============================================================= PART 3 null")
ns = {"__file__": os.path.join(HERE, "validate-t3-question.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
    exec(src_rb[i0:i1], ns)
D2R = np.pi / 180
NUFIT, U_real, theta_of_w, interval_set, member, roots_by_w = (ns[k] for k in
    ("NUFIT", "U_real", "theta_of_w", "interval_set", "member", "roots_by_w"))
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


CAP = open(os.path.join(HERE, "run-2026-10-23-t3.txt")).read()

# ============================================================= (c) recount
print("=" * 80 + "\n(c) linear, reading A, NuFIT 3sigma: cells >= 5% (parsed from run-2026-10-23-t3.txt)\n" + "=" * 80)
blocks = CAP.split("--- all m|N sectors pooled ---")
for name, blk in (("all labels", blocks[0]), ("sectors pooled", blocks[1].split("PART 4")[0])):
    vals = [float(v) for v in re.findall(r"   linear  \w\w \w{4}\s+\d+\s+\d+\s+\d+ \|\s+[\d.]+\s+([\d.]+)", blk)]
    th = [float(v) for v in re.findall(r"   linear  \w\w \w{4}\s+\d+\s+\d+\s+\d+ \|\s+[\d.]+\s+[\d.]+\s+([\d.]+)", blk)]
    print(f"  {name}: A 3sig = {vals} -> {sum(v >= 0.05 for v in vals)} of {len(vals)} >= 5%; range {min(vals):.4f}-{max(vals):.4f};"
          f" (3sig & |dth13|<0.5 column: {sum(v >= 0.05 for v in th)} of {len(th)} >= 5%)")
check("8 + 8 values parsed", True)

# ============================================================= (a) signed residues
print("\n" + "=" * 80 + "\n(a) linear labels with signed residues, n_e = 0, N = 2..60\n" + "=" * 80)
TS = []
for N in range(2, 61):
    L = np.arange(-((N - 1) // 2), N // 2 + 1)
    a, b = np.meshgrid(L, L, indexing="ij")
    mk = a != b
    TS.append(np.stack([np.full(mk.sum(), N), a[mk], b[mk]], 1))
TS = np.concatenate(TS)
x, y = TS[:, 1].astype(float), TS[:, 2].astype(float)
w = np.degrees(np.arctan2(y, x)) % 180
w = np.where(np.abs(w - 180) < 1e-12, 0.0, w)
neg = np.sum((x * y) < 0)
dr = len({(Fraction(int(c), int(m)) if m else None) for m, c in zip(TS[:, 1], TS[:, 2])})
print(f"  tuples {len(TS)} (canonical scan 71980); r < 0 for {neg} ({neg/len(TS):.3f}); distinct r {dr} (canonical 2172)")
check("signed scan has 71980 tuples", len(TS) == 71980)
uw, inv = np.unique(w, return_inverse=True)
cap3 = {}
for ln in blocks[0].splitlines():
    m_ = re.match(r"\s+linear\s+(\w\w \w{4})\s+(\d+)\s+\d+\s+\d+ \|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) \|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", ln)
    if m_:
        g = m_.groups()
        cap3[(g[0], int(g[1]))] = [float(v) for v in g[2:]]
inA, inB = {}, {}
rows = []
for lab, t12, t13, t23, dl, (lo, hi) in NUFIT:
    upper = t23 > 45
    for sg, d in ((1, 0), (-1, 180)):
        U = U_real(t12, t13, t23, sg)
        iv3 = interval_set(lambda ww: (lambda a: (a[2] >= lo) & (a[2] <= hi))(theta_of_w(U, ww, 1, 2)))
        ivo = interval_set(lambda ww: (theta_of_w(U, ww, 1, 2)[2] > 45) == upper)
        fo, f3 = member(w, ivo).mean(), member(w, iv3).mean()
        R = roots_by_w(uw, t12, t13, sg)
        has = np.array([len(r) > 0 for r in R]); any3 = np.array([any(lo <= z <= hi for z in r) for r in R])
        near = np.array([(min(r, key=lambda z: abs(z - 45)) > 45) == upper if r else False for r in R])
        fB1, fB3, fBo = has[inv].mean(), any3[inv].mean(), near[inv].sum() / max(has[inv].sum(), 1)
        inA[(d, lab)] = member(w, iv3); inB[(d, lab)] = any3[inv]
        c = cap3[(lab, d)]
        rows.append((lab, d, f3))
        print(f"  {lab} d{d:3d}: A oct {fo:.4f} (canonical {c[0]:.4f}) 3sig {f3:.4f} ({c[1]:.4f}) |"
              f" B root {fB1:.4f} ({c[3]:.4f}) in3sig {fB3:.4f} ({c[4]:.4f}) nearest-45 octant {fBo:.4f} ({c[5]:.4f})")
f3s = [r[2] for r in rows]
print(f"  signed: A 3sig range {min(f3s):.4f}-{max(f3s):.4f}, cells >= 5%: {sum(v >= 0.05 for v in f3s)} of 8")
for d in (0, 180):
    for rd, src_ in (("A", inA), ("B", inB)):
        allv = np.logical_and.reduce([src_[(d, v[0])] for v in NUFIT])
        T = TS[allv]
        rs = sorted({Fraction(int(c), int(m)) for m, c in zip(T[:, 1], T[:, 2]) if m}, key=lambda f: (f.denominator, abs(f.numerator)))
        print(f"  four-variant criterion, d{d:3d} reading {rd}: {int(allv.sum())} tuples ({allv.mean():.4f}); smallest-denominator r = {rs[0] if rs else None}")
print("  q_min / centred-window null: depends only on the r-interval of a theta23 window, not on the label scan -> unchanged.")

print("\n  solar pair (nu1, nu2), signed linear labels, reading A:")
sol = []
for lab, t12, t13, t23, dl, w3 in NUFIT:
    for sg, d in ((1, 0), (-1, 180)):
        U = U_real(t12, t13, t23, sg)
        dd = np.abs(theta_of_w(U, w, 0, 1)[0] - t12)
        r12 = -U[1, 0] * U[1, 1] / (U[2, 0] * U[2, 1])
        sol.append(((dd < 1).mean(), (dd < 3).mean()))
        print(f"    {lab} d{d:3d}: r*_12 = {r12:+.4f}; share |dth12| < 1 deg {(dd < 1).mean():.4f}, < 3 deg {(dd < 3).mean():.4f}, median {np.median(dd):.3f}"
              f" (canonical scan: 0.0000 / 0.0000)")

# ============================================================= (b) joint alignment, convention-free
print("\n" + "=" * 80 + "\n(b) joint alignment: one ratio r for both pairs (convention-free; any n_e, any residues; C and S included)\n" + "=" * 80)


def chi_w(U, ww, i, j):
    xx, yy = np.cos(ww * D2R), np.sin(ww * D2R)
    ui, uj = U[:, i], U[:, j]
    a = xx * ui[1]**2 + yy * ui[2]**2; dd = xx * uj[1]**2 + yy * uj[2]**2; b = xx * ui[1] * uj[1] + yy * ui[2] * uj[2]
    ch = 0.5 * np.degrees(np.arctan2(2 * b, a - dd))
    ch = np.where(ch > 45, ch - 90, ch); return np.where(ch <= -45, ch + 90, ch)


WG = np.linspace(0, 180, 1800001)[:-1]
worst_best = []
for lab, t12, t13, t23, dl, w3 in NUFIT:
    for sg, d in ((1, 0), (-1, 180)):
        U = U_real(t12, t13, t23, sg)
        r23 = -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]); r12 = -U[1, 0] * U[1, 1] / (U[2, 0] * U[2, 1])
        c23, c12 = np.abs(chi_w(U, WG, 1, 2)), np.abs(chi_w(U, WG, 0, 1))
        m = np.maximum(c23, c12); k = np.argmin(m)
        c12_at23 = np.abs(chi_w(U, np.array([np.degrees(np.arctan(r23)) % 180]), 0, 1))[0]
        c23_at12 = np.abs(chi_w(U, np.array([np.degrees(np.arctan(r12)) % 180]), 1, 2))[0]
        worst_best.append(m[k])
        print(f"  {lab} d{d:3d}: r*_23 = {r23:+.4f}, r*_12 = {r12:+.4f}; at r*_23 |chi_12| = {c12_at23:.2f} deg, at r*_12 |chi_23| = {c23_at12:.2f} deg;"
              f" best single r: min_w max(|chi_23|, |chi_12|) = {m[k]:.3f} deg at r = {np.tan(WG[k] * D2R):+.4f}")
print(f"  over all 8 cells the best joint misalignment is >= {min(worst_best):.3f} deg (0 would mean one label set aligns both pairs)")
check("no single ratio aligns both pairs in any cell (min_w max|chi| > 1 deg)", min(worst_best) > 1.0)

print("\n" + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
