"""fq-engine addendum: far-centre completeness (R1-adversary objection 6).

Independent solver: Gauss-Newton on the defining polynomials p1, p2 of AKKV Ex 1.3's
X at z = exp(2 pi i L x), from a dense seed grid, compared with the engine's points
in windows around the first 5 curve centres (|x| ~ 1e5).
Run from the repo root:  python3 calculations/fq-engine/far_centre_completeness.py
"""
import math
import os
import sys
import time

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fq_engine as fq  # noqa: E402
from run_gates import L_EX13, L_EL1, L_GEN  # noqa: E402
from run_curves import M_CENTRES, HULL, FAST  # noqa: E402

A1, A2 = 1 - 2j, 1 + 2j


def polys(z1, z2, z3):
    p1 = A1 - z1 - z2 + A2 * z1 * z2
    p2 = 1 - (1 + 1j) * z1 - (1 - 1j) * z3 + z1 * z3
    return p1, p2


def newton_window(L, x0, half, h, iters=80):
    s = np.arange(-half - 0.3, half + 0.3 + 1e-12, h)
    U1, U2 = np.meshgrid(s, s)
    u = np.column_stack([U1.ravel(), U2.ravel()])
    y0 = np.mod(L @ x0, 1.0)            # reduce the large phase once
    for _ in range(iters):
        y = y0 + u @ L.T                 # (n, 3)
        z = np.exp(2j * math.pi * y)
        p1, p2 = polys(z[:, 0], z[:, 1], z[:, 2])
        dz = 2j * math.pi * z            # dz_j/dy_j
        d11 = (-1 + A2 * z[:, 1]) * dz[:, 0]
        d12 = (-1 + A2 * z[:, 0]) * dz[:, 1]
        d21 = (-(1 + 1j) + z[:, 2]) * dz[:, 0]
        d23 = (-(1 - 1j) + z[:, 0]) * dz[:, 2]
        # complex Jacobian wrt x: J[i,k] = sum_j dp_i/dy_j L[j,k]
        J1 = d11[:, None] * L[0] + d12[:, None] * L[1]
        J2 = d21[:, None] * L[0] + d23[:, None] * L[2]
        Jr = np.stack([J1.real, J1.imag, J2.real, J2.imag], axis=1)   # (n, 4, 2)
        r = np.stack([p1.real, p1.imag, p2.real, p2.imag], axis=1)    # (n, 4)
        A = np.einsum("nik,nil->nkl", Jr, Jr)
        b = np.einsum("nik,ni->nk", Jr, r)
        det = A[:, 0, 0] * A[:, 1, 1] - A[:, 0, 1] * A[:, 1, 0]
        det = np.where(np.abs(det) < 1e-300, 1e-300, det)
        d0 = (A[:, 1, 1] * b[:, 0] - A[:, 0, 1] * b[:, 1]) / det
        d1 = (-A[:, 1, 0] * b[:, 0] + A[:, 0, 0] * b[:, 1]) / det
        step = np.column_stack([d0, d1])
        nrm = np.hypot(d0, d1)
        step *= np.minimum(1, 0.05 / np.maximum(nrm, 1e-300))[:, None]
        u = u - step
    y = y0 + u @ L.T
    z = np.exp(2j * math.pi * y)
    p1, p2 = polys(z[:, 0], z[:, 1], z[:, 2])
    res = np.maximum(np.abs(p1), np.abs(p2))
    ok = (res < 1e-11) & (np.abs(u).max(axis=1) <= half)
    un = np.unique(np.round(u[ok], 8), axis=0)
    pr = np.array(sorted(cKDTree(un).query_pairs(1e-6))) if len(un) > 1 else np.zeros((0, 2), int)
    if len(pr) == 0:
        pr = np.zeros((0, 2), int)
    adj = coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(un), len(un)))
    nc, lab = connected_components(adj, directed=False)
    roots = np.array([un[lab == i][0] for i in range(nc)])
    return roots, len(u), res[ok].max() if ok.any() else float("nan")


if __name__ == "__main__":
    t_start = time.time()
    # F0: the two descriptions of X agree on the parametrised curve
    t = np.tan(np.linspace(-math.pi / 2 + 1e-6, math.pi / 2 - 1e-6, 200001))
    zc = (t[:, None] + fq.C_EX13) / (t[:, None] + np.conj(fq.C_EX13))
    p1, p2 = polys(zc[:, 0], zc[:, 1], zc[:, 2])
    f0 = max(np.abs(p1).max(), np.abs(p2).max())
    print(f"[{'PASS' if f0 <= 1e-13 else 'FAIL'}] F0: max |p1|, |p2| on the parametrised curve (200001 t) = {f0:.2e}")

    rng = np.random.default_rng(5)          # identical to run_curves.py's centres
    rc = HULL * np.sqrt(rng.uniform(0, 1, M_CENTRES))
    pc = rng.uniform(0, 2 * math.pi, M_CENTRES)
    cen = np.column_stack([rc * np.cos(pc), rc * np.sin(pc)])[:5]

    all_ok, n_checked = True, 0
    for name, L, half, h in (("ex1.3", L_EX13, 5.0, 0.01), ("generic", L_GEN, 5.0, 0.01),
                             ("EL-ex1", L_EL1, 20.0, 0.04)):
        for x0 in cen:
            t0 = time.time()
            P = fq.akkv_points(L, half * math.sqrt(2) + 1, x0=x0, **FAST)
            uE = P - x0
            uE = uE[np.abs(uE).max(axis=1) <= half - 1e-6]
            uN, nseeds, rmax = newton_window(L, x0, half, h)
            uN = uN[np.abs(uN).max(axis=1) <= half - 1e-6]
            dEN = cKDTree(uN).query(uE)[0].max() if len(uN) and len(uE) else float("inf")
            dNE = cKDTree(uE).query(uN)[0].max() if len(uN) and len(uE) else float("inf")
            ok = len(uE) == len(uN) and dEN <= 1e-8 and dNE <= 1e-8
            all_ok &= ok
            n_checked += len(uE)
            print(f"  {name:8s} centre ({x0[0]:+.1f}, {x0[1]:+.1f}) |x0|={np.hypot(*x0):.0f}: "
                  f"engine {len(uE)}, Newton {len(uN)} (from {nseeds} seeds, max residual {rmax:.1e}); "
                  f"max match engine->Newton {dEN:.1e}, Newton->engine {dNE:.1e}  "
                  f"{'ok' if ok else 'MISMATCH'} [{time.time() - t0:.0f}s]")
    print(f"[{'PASS' if all_ok else 'FAIL'}] F1: all 15 windows identical = {all_ok}; "
          f"{n_checked} engine points checked")
    print(f"  rule of three (zero misses): missed fraction f < 3/{n_checked} = {3 / n_checked:.1e} at 95%; "
          f"the R = 2048 requirement f < 8e-7 is NOT reached by this sample")
    print(f"  wall {time.time() - t_start:.0f}s")
