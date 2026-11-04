"""fq-variance-constant, Amendment C: controls for the W = 30 Gaussian completeness check.
(a) planted-error positive control on Z^2; (b) float floor (np.sum vs math.fsum);
(c) duplicates / minimum separation on every set; (d) tail bound per set.
Run from the repo root:  python3 calculations/fq-variance-constant/completeness_controls.py
"""
import json
import math
import os
import sys

import numpy as np
from scipy.spatial import cKDTree
from scipy.special import logsumexp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import measure as ms  # noqa: E402  (W, TRUNC, points_around, P2)
import spectrum as sp  # noqa: E402
from predict import SETS, ZS_SHIFT  # noqa: E402

W, TRUNC, TOL = ms.W, ms.TRUNC, 1e-9


def S_at(P, y, use_fsum=False):
    d2 = ((P - y) ** 2).sum(axis=1)
    d2 = d2[d2 <= TRUNC ** 2]
    t = np.exp(-math.pi * d2 / W ** 2) / W ** 2
    return math.fsum(t) if use_fsum else t.sum()


def c0_of(name):
    if name in ("Z", "Zs"):
        return 1.0
    if name == "S2g":
        return ms.P2["S2g"]["c0"]
    p, q = SETS[name]
    return 1 + p + q


if __name__ == "__main__":
    # (a) planted errors on Z^2, check centre y off-lattice
    print("== (a) planted-error positive control, Z^2, W = 30, tolerance 1e-9 c0 ==")
    y = np.array([0.37, 0.21])
    P = ms.points_around("Z", y, TRUNC + 2)
    base = S_at(P, y)
    print(f"  intact: |S - 1| = {abs(base - 1):.2e}")
    d = np.hypot(P[:, 0] - y[0], P[:, 1] - y[1])
    for target in (0.0, W, 2 * W):
        i = np.argmin(np.abs(d - target))
        Q = np.delete(P, i, axis=0)
        dev = abs(S_at(Q, y) - 1)
        pred = math.exp(-math.pi * d[i] ** 2 / W ** 2) / W ** 2
        print(f"  remove point at distance {d[i]:.4f} (~{target:g}): |S - 1| = {dev:.3e} (predicted shift {pred:.3e}); "
              f"{'DETECTED' if dev > TOL else 'not detected'} at c0 = 1; at c0 = 4 the tolerance is 4e-9: "
              f"{'detected' if dev > 4 * TOL else 'not detected'}")
    for target in (0.0, W):
        i = np.argmin(np.abs(d - target))
        _, nb = cKDTree(P).query(P[i], k=2)
        j = nb[1]
        Q = np.vstack([np.delete(P, j, axis=0), P[i][None, :]])   # duplicate i, remove neighbour j
        dev = abs(S_at(Q, y) - 1)
        print(f"  duplicate point at {d[i]:.4f} + remove its neighbour at {d[j]:.4f}: |S - 1| = {dev:.3e}; "
              f"{'DETECTED' if dev > TOL else 'not detected'} (count unchanged; check (c) covers duplicates)")

    sets = ["Z", "Zs", "R0", "R1", "S1", "S2", "S6", "S2g"]
    rng = np.random.default_rng(12)                 # the hull centres of measure.py
    rc = 1e5 * np.sqrt(rng.uniform(0, 1, ms.M))
    pc = rng.uniform(0, 2 * math.pi, ms.M)
    hull = np.column_stack([rc * np.cos(pc), rc * np.sin(pc)])

    print("\n== (b) float floor: np.sum vs math.fsum at one check centre per set ==")
    for name in sets:
        c0 = c0_of(name)
        yc = hull[0] if name not in ("Z", "Zs") else np.array([0.37, 0.21])
        P = ms.points_around(name, yc, TRUNC + 2)
        a, b = S_at(P, yc), S_at(P, yc, use_fsum=True)
        print(f"  {name:4s}: |np.sum - fsum| = {abs(a - b):.2e}, |fsum - c0|/c0 = {abs(b - c0) / c0:.2e}; "
              f"tolerance/floor = {TOL / max(abs(b - c0) / c0, abs(a - b) / c0, 1e-17):.1e} (want >= 1e3)")

    print("\n== (c) duplicates and minimum separation (3 windows of radius 200 per set) ==")
    for name in sets:
        out = []
        for yc in (np.zeros(2), hull[0], hull[1]):
            P = ms.points_around(name, yc, 200.0)
            tr = cKDTree(P)
            dup = len(tr.query_pairs(1e-6))
            dmin = tr.query(P, k=2)[0][:, 1].min()
            out.append((len(P), dup, dmin))
        ok = all(o[1] == 0 for o in out) and (name in ("Z", "Zs") or all(o[2] >= 0.1 for o in out))
        print(f"  {name:4s}: " + "; ".join(f"{n} pts, {dp} pairs < 1e-6, min sep {dm:.4f}" for n, dp, dm in out)
              + f"  -> {'ok' if ok else 'FAIL'}")

    print("\n== (d) tail bound T = sum_{s != 0} |c_s| exp(-pi W^2 |s|^2), W = 30 ==")
    for name in sets:
        c0 = c0_of(name)
        if name in ("Z", "Zs"):
            s, c = sp.lattice_spectrum(10, ZS_SHIFT if name == "Zs" else None)
        elif name == "S2g":
            A = np.array([[1.0, ms.P2["S2g"]["alpha"]], [0.0, ms.P2["S2g"]["beta"]]])
            _, s, c = sp.akkv_spectrum(*SETS["S2"], 10)
            s, c = s @ A, np.linalg.det(A) * c
        else:
            _, s, c = sp.akkv_spectrum(*SETS[name], 10)
            s, c = sp.merge_equal_s(s, c)
        a = np.abs(c) > 0
        lt = logsumexp(np.log(np.abs(c[a])) - math.pi * W ** 2 * (s[a] ** 2).sum(axis=1))
        kap = np.hypot(s[:, 0], s[:, 1]).min()
        print(f"  {name:4s}: kappa {kap:.6f}, log10 T = {lt / math.log(10):.1f} (terms |s| <= 10; the rest are smaller by "
              f"> e^-(pi W^2 (100 - kappa^2))) vs log10(tolerance) = {math.log10(TOL * c0):.2f}")
