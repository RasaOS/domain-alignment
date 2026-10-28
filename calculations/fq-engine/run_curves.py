"""fq-engine: first ball-counting error curves E(r) for three AKKV d = 2 sets.
Exploratory: curves and local slopes only, no theta claim.
Run after run_gates.py passes:  python3 calculations/fq-engine/run_curves.py
"""
import math
import os
import sys
import time

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fq_engine as fq  # noqa: E402
from run_gates import L_EX13, L_EL1, L_GEN  # noqa: E402

M_CENTRES = 100
NBOOT = 1000
HULL = 1e5   # centres uniform in the disk of this radius; points are generated per centre

# (name, L, dyadic radii). EL-ex1 has density ~0.17, so its radii are 4x larger
# to keep comparable point counts per ball.
CASES = [
    ("ex1.3", L_EX13, [8.0 * 2 ** j for j in range(7)]),
    ("generic", L_GEN, [8.0 * 2 ** j for j in range(7)]),
    ("EL-ex1", L_EL1, [32.0 * 2 ** j for j in range(7)]),
]
FAST = dict(iters=30, newton=3)   # checked against the gated default (64 bisections) below


def boot_slopes(Rs, per_centre, stat, rng):
    out = []
    n = per_centre.shape[0]
    for _ in range(NBOOT):
        idx = rng.integers(0, n, n)
        out.append(fq.local_slopes(Rs, stat(per_centre[idx])))
    return np.std(np.array(out), axis=0)


if __name__ == "__main__":
    for name, L, Rs in CASES:
        t0 = time.time()
        c0 = sum(fq.minors(L))
        Rmax = max(Rs)
        rng = np.random.default_rng(5)
        rc = HULL * np.sqrt(rng.uniform(0, 1, M_CENTRES))
        pc = rng.uniform(0, 2 * math.pi, M_CENTRES)
        cen = np.column_stack([rc * np.cos(pc), rc * np.sin(pc)])
        # fast path vs gated default at the first centre
        pf = fq.akkv_points(L, 0.25 * Rmax, x0=cen[0], **FAST)
        pd = fq.akkv_points(L, 0.25 * Rmax, x0=cen[0])
        dfd = cKDTree(pd).query(pf)[0].max() if len(pf) == len(pd) else float("inf")
        print(f"\n   fast-path check at centre 0: {len(pf)} vs {len(pd)} points, max displacement {dfd:.2e}")
        assert dfd < 1e-9
        sups = np.zeros((M_CENTRES, len(Rs)))
        mss = np.zeros((M_CENTRES, len(Rs)))
        npts = 0
        for i, x0 in enumerate(cen):
            P = fq.akkv_points(L, Rmax * 1.0000001, x0=x0, **FAST)
            npts += len(P)
            dd = np.sort(np.hypot(P[:, 0] - x0[0], P[:, 1] - x0[1]))
            for j, R in enumerate(Rs):
                sups[i, j], mss[i, j] = fq.block_stats(dd, c0, 2, R)
        Mx = sups.max(axis=0)
        Mean = sups.mean(axis=0)
        rms = np.sqrt(mss.mean(axis=0))
        brng = np.random.default_rng(6)
        e_rms = boot_slopes(Rs, mss, lambda a: np.sqrt(a.mean(axis=0)), brng)
        e_max = boot_slopes(Rs, sups, lambda a: a.max(axis=0), brng)
        print(f"\n== {name}: L rows {np.round(L, 6).tolist()}, density c0 = {c0:.10f}, "
              f"mean {npts // M_CENTRES} points per ball of radius {Rmax:g}, {M_CENTRES} centres uniform in disk {HULL:g} [{time.time() - t0:.0f}s]")
        print("   R(block [R/2,R])   max_c sup|E|   mean_c sup|E|   rms E      E-scale c0*pi*R^2")
        for R, a, b, c in zip(Rs, Mx, Mean, rms):
            print(f"   {R:>8g}          {a:10.4f}     {b:10.4f}    {c:9.4f}   {c0 * math.pi * R ** 2:.4g}")
        sl_max = fq.local_slopes(Rs, Mx)
        sl_mean = fq.local_slopes(Rs, Mean)
        sl_rms = fq.local_slopes(Rs, rms)
        print("   local slopes between adjacent blocks (bootstrap sd over centres, 1000 resamples):")
        for i in range(len(Rs) - 1):
            print(f"   {Rs[i]:>6g}->{Rs[i + 1]:<6g}  max {sl_max[i]:+.4f} (+-{e_max[i]:.4f})   "
                  f"mean-sup {sl_mean[i]:+.4f}   rms {sl_rms[i]:+.4f} (+-{e_rms[i]:.4f})")
