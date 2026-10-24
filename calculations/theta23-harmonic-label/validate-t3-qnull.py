#!/usr/bin/env python3
"""
validate-t3-qnull.py -- VALIDATOR (crew flavor-obstruction-lab, item #26, fourth check): the PART 5 centred-window
null P(q_min <= data) of t3_question.py, reproduced by an independent route.

Own route:
  * Smallest-denominator rational in [lo, hi] by the Stern-Brocot / continued-fraction "simplest rational" recursion
    (the simplest rational in an interval has the least denominator), not by trying q = 1, 2, ...
  * Reading B: r-interval of a theta23 window = image of the window under r*(theta23) = -U_mu2 U_mu3/(U_tau2 U_tau3),
    by dense sampling (20001 pts) plus golden-section refinement of interior extrema.
  * Reading A: theta23'(r) is checked to be monotone on the relevant span; the window's r-component is then the
    inverse image of the window end points by bisection (the calculator walks a 200001-point r grid).
  * Own centre grid: 2001 centres on [40, 50] (step 0.005 deg; the calculator uses 1001, step 0.01).
  * Two window conventions: (i) the calculator's, [c - (data - lo), c + (hi - data)] (same offsets as the data window);
    (ii) symmetric [c - W/2, c + W/2], W = hi - lo. The record says "windows of the same width centred on a grid".
Comparison values parsed from run-2026-10-23-t3.txt. Inputs as in validate-t3-question.py (shared, relayed).
Run: files/venv/bin/python calculations/theta23-harmonic-label/validate-t3-qnull.py
"""
import os
import re
from math import floor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D2R = np.pi / 180
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


NUFIT = [("NO IC19", 33.68, 8.52, 48.5, (41.0, 50.5)), ("NO IC24", 33.68, 8.56, 43.3, (41.3, 49.9)),
         ("IO IC19", 33.68, 8.58, 48.6, (41.4, 50.6)), ("IO IC24", 33.68, 8.59, 47.9, (41.5, 49.8))]
ONE = {"NO IC19": (47.6, 49.2)}


def simplest(lo, hi, depth=0):
    """(p, q) with least q such that lo <= p/q <= hi (0 < lo <= hi)."""
    fl = floor(lo)
    if fl == lo or fl + 1 <= hi or depth > 40:
        return (fl if fl == lo else fl + 1), 1
    p, q = simplest(1.0 / (hi - fl), 1.0 / (lo - fl), depth + 1)
    return fl * p + q, p


def qmin(lo, hi):
    return simplest(lo, hi)[1]


def Ucols(t12, t13, t23, sg):
    s12, c12, s13, c13 = np.sin(t12 * D2R), np.cos(t12 * D2R), sg * np.sin(t13 * D2R), np.cos(t13 * D2R)
    s23, c23 = np.sin(np.asarray(t23) * D2R), np.cos(np.asarray(t23) * D2R)
    return (c12 * c23 - s12 * s23 * s13, s23 * c13, -c12 * s23 - s12 * c23 * s13, c23 * c13,
            s12 * c13 * np.ones_like(s23), s13 * np.ones_like(s23))   # Um2, Um3, Ut2, Ut3, Ue2, Ue3


def rstar(t12, t13, t23, sg):
    Um2, Um3, Ut2, Ut3, _, _ = Ucols(t12, t13, t23, sg)
    return -Um2 * Um3 / (Ut2 * Ut3)


def golden(f, a, b, it=80):
    g = (np.sqrt(5) - 1) / 2
    c, d = b - g * (b - a), a + g * (b - a)
    for _ in range(it):
        if f(c) < f(d):
            b, d = d, c; c = b - g * (b - a)
        else:
            a, c = c, d; d = a + g * (b - a)
    return 0.5 * (a + b)


def r_image(t12, t13, sg, lo, hi):
    tt = np.linspace(lo, hi, 20001)
    r = rstar(t12, t13, tt, sg)
    out = []
    for fn in (lambda z: rstar(t12, t13, z, sg), lambda z: -rstar(t12, t13, z, sg)):
        k = int(np.argmin(fn(tt)))
        if 0 < k < len(tt) - 1:
            z = golden(fn, tt[k - 1], tt[k + 1]); out.append(rstar(t12, t13, z, sg))
        else:
            out.append(r[k])
    return min(out), max(out)


def th23p(r, t12, t13, t23, sg):
    """reading-A implied theta23' for ratio r (array), data frame."""
    Um2, Um3, Ut2, Ut3, Ue2, Ue3 = Ucols(t12, t13, t23, sg)
    a = Um2**2 + r * Ut2**2; d = Um3**2 + r * Ut3**2; b = Um2 * Um3 + r * Ut2 * Ut3
    chi = 0.5 * np.arctan2(2 * b, a - d)
    chi = np.where(chi > np.pi / 4, chi - np.pi / 2, chi); chi = np.where(chi <= -np.pi / 4, chi + np.pi / 2, chi)
    c, s = np.cos(chi), np.sin(chi)
    m3 = -s * Um2 + c * Um3; t3 = -s * Ut2 + c * Ut3          # column 3 after rotation (mu, tau rows)
    return np.degrees(np.arctan2(np.abs(m3), np.abs(t3)))


def invert(f, target, a, b, it=100):
    fa = f(a) - target
    for _ in range(it):
        m = 0.5 * (a + b)
        fm = f(m) - target
        if np.sign(fm) == np.sign(fa):
            a, fa = m, fm
        else:
            b = m
    return 0.5 * (a + b)


CAP = open(os.path.join(HERE, "run-2026-10-23-t3.txt")).read()
capB = {(a, int(b), c): (int(q), float(p)) for a, b, c, q, p in
        re.findall(r"   (\w\w \w{4}) d=\s*(\d+) (\dsig): r in \[[\d.]+, [\d.]+\] \(monotone \w+\); q_min = (\d+); null P\(q_min <= data\) = ([\d.]+)", CAP)}
capA = {(a, int(b)): (int(q), float(p)) for a, b, q, p in
        re.findall(r"   (\w\w \w{4}) d=\s*(\d+): r\* = [\d.]+; 3sig r-interval \[[\d.]+, [\d.]+\]; q_min = (\d+); null P\(q_min <= data\) = ([\d.]+)", CAP)}
print(f"parsed capture: reading B {len(capB)} rows, reading A {len(capA)} rows")
check("parsed 10 + 8", len(capB) == 10 and len(capA) == 8)

# ground truth for simplest(): brute force on random intervals
rng = np.random.default_rng(9)
okq = True
for _ in range(3000):
    lo = rng.uniform(0.05, 3); hi = lo + 10 ** rng.uniform(-5, -0.5)
    q = 1
    while np.ceil(lo * q - 1e-12) > np.floor(hi * q + 1e-12):
        q += 1
    okq &= (qmin(lo, hi) == q)
print(f"simplest-rational vs brute-force q search on 3000 random intervals: {okq}")
check("Stern-Brocot q_min equals brute force", okq)

CENT = np.linspace(40, 50, 2001)
MINP = [1.0]
print("\n" + "=" * 80 + "\nreading B\n" + "=" * 80)
devB = []
for lab, t12, t13, t23, w3 in NUFIT:
    for sg, d in ((1, 0), (-1, 180)):
        wins = [("3sig", w3)] + ([("1sig", ONE[lab])] if lab in ONE else [])
        for wn, (lo, hi) in wins:
            qd = qmin(*r_image(t12, t13, sg, lo, hi))
            wl, wh, W = t23 - lo, hi - t23, hi - lo
            n1 = np.array([qmin(*r_image(t12, t13, sg, c - wl, c + wh)) for c in CENT])
            n2 = np.array([qmin(*r_image(t12, t13, sg, c - W / 2, c + W / 2)) for c in CENT])
            p1, p2 = np.mean(n1 <= qd), np.mean(n2 <= qd)
            cq, cp = capB[(lab, d, wn)]
            devB.append(abs(p1 - cp)); MINP[0] = min(MINP[0], p1, p2)
            print(f"  {lab} d{d:3d} {wn}: q_min {qd} (capture {cq}); P (calculator's offsets) {p1:.4f} (capture {cp:.4f}, diff {p1-cp:+.4f});"
                  f" P (symmetric windows) {p2:.4f}; median null q_min {int(np.median(n1))} / {int(np.median(n2))}")
            ok_all &= (qd == cq)
print("\n" + "=" * 80 + "\nreading A\n" + "=" * 80)
devA = []
for lab, t12, t13, t23, (lo, hi) in NUFIT:
    for sg, d in ((1, 0), (-1, 180)):
        rs = float(rstar(t12, t13, t23, sg))
        f = lambda r: float(th23p(np.array([r]), t12, t13, t23, sg)[0])
        span = np.linspace(rs - 0.5, rs + 0.5, 200001)
        tp = th23p(span, t12, t13, t23, sg)
        dif = np.diff(tp)
        # monotone piece containing r*
        k0 = int(np.argmin(np.abs(span - rs)))
        sgn = np.sign(dif[min(k0, len(dif) - 1)])
        a_ = k0
        while a_ > 0 and np.sign(dif[a_ - 1]) == sgn:
            a_ -= 1
        b_ = k0
        while b_ < len(dif) - 1 and np.sign(dif[b_ + 1]) == sgn:
            b_ += 1
        ra, rb = span[a_], span[b_ + 1]
        ta, tb = tp[a_], tp[b_ + 1]
        tmin, tmax = min(ta, tb), max(ta, tb)

        def comp(wlo, whi):
            lo_ = max(wlo, tmin); hi_ = min(whi, tmax)
            if lo_ > hi_:
                return None
            x1, x2 = invert(f, lo_, ra, rb), invert(f, hi_, ra, rb)
            return min(x1, x2), max(x1, x2)
        iv = comp(lo, hi)
        qd = qmin(*iv)
        wl, wh, W = t23 - lo, hi - t23, hi - lo
        n1 = [comp(c - wl, c + wh) for c in CENT if tmin <= c <= tmax]
        n2 = [comp(c - W / 2, c + W / 2) for c in CENT if tmin <= c <= tmax]
        n1 = np.array([qmin(*z) for z in n1 if z]); n2 = np.array([qmin(*z) for z in n2 if z])
        p1, p2 = np.mean(n1 <= qd), np.mean(n2 <= qd)
        cq, cp = capA[(lab, d)]
        devA.append(abs(p1 - cp)); MINP[0] = min(MINP[0], p1, p2)
        ok_all &= (qd == cq)
        print(f"  {lab} d{d:3d}: monotone piece r in [{ra:.4f}, {rb:.4f}] (theta23' {tmin:.2f}-{tmax:.2f}); 3sig r [{iv[0]:.6f}, {iv[1]:.6f}] q_min {qd} (capture {cq});"
              f" P (offsets) {p1:.4f} over {len(n1)} centres (capture {cp:.4f}, diff {p1-cp:+.4f}); P (symmetric) {p2:.4f}")
print(f"\n  max |P - capture|: reading B {max(devB):.4f}, reading A {max(devA):.4f}")
print(f"  min P over all rows and both conventions: {MINP[0]:.4f}")
check("q_min equal to the capture in every row", ok_all)
# tolerance fixed before the run: the verdict uses only "P never < 0.05"; agreement means |dP| <= 0.05 per row with the
# calculator's window convention, and no row (either convention) below 0.05.
check("P (calculator's convention) within 0.05 of the capture in every row", max(devB + devA) <= 0.05)
check("no row has P < 0.05 under either window convention (the verdict's claim)", MINP[0] >= 0.05)
print("\n" + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
