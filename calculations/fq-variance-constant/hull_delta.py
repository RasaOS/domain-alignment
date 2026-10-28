"""fq-variance-constant, Amendment D (R1-derivation sec 8.9): the centre-conditional hull
prediction Pred_H^(x)(B) = (1/M) sum_j Pred(x_j, B) for the 100 centres measure.py uses,
and delta(B) = Pred_H^(x)(B) / Pred_H(B) - 1. Uses committed spectra and centres only.
Run from the repo root:  python3 calculations/fq-variance-constant/hull_delta.py [SET ...]
"""
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import spectrum as sp  # noqa: E402
import predict as pr  # noqa: E402

GAM, GP, M = 100, 20, 100
BLOCKS = [128.0, 256.0, 512.0, 1024.0]
P1 = json.load(open(os.path.join(HERE, "predictions.json")))
P2 = json.load(open(os.path.join(HERE, "predictions-p2.json")))


def centres(name):
    rng = np.random.default_rng(12)               # identical to measure.py
    rc = 1e5 * np.sqrt(rng.uniform(0, 1, M))
    pc = rng.uniform(0, 2 * math.pi, M)
    cen = np.column_stack([rc * np.cos(pc), rc * np.sin(pc)])
    if name in ("Z", "Zs"):
        cen = rng.uniform(0, 1, (M, 2))
    return cen


def table(name):
    if name == "S2g":
        a, b = P2["S2g"]["alpha"], P2["S2g"]["beta"]
        A = np.array([[1.0, a], [0.0, b]])
        smin = np.linalg.svd(A.T, compute_uv=False).min()
        _, s, c = sp.akkv_spectrum(*pr.SETS["S2"], GAM / smin + 1)
        s, c = s @ A, np.linalg.det(A) * c
        keep = np.hypot(s[:, 0], s[:, 1]) <= GAM
        return s[keep], c[keep], P2["S2g"]
    s, c = pr.table(name, GAM)
    return s, c, P1[name]


def pred_from_l(gam, lx, R, coh_idx, nr_r, r):
    a = lx * gam ** -1.5 / math.pi
    acc = (a[coh_idx, None] * np.cos(2 * math.pi * gam[coh_idx, None] * r[None, :] - 0.75 * math.pi)).sum(axis=0)
    coh = np.mean(acc ** 2)
    rest = ~coh_idx
    return coh + (a[rest] ** 2 * sp.mean_cos2(2 * math.pi * gam[rest], R)).sum()


def run(name):
    t0 = time.time()
    s, c, pred = table(name)
    r_s = np.hypot(s[:, 0], s[:, 1])
    o = np.argsort(r_s)
    s, c, r_s = s[o], c[o], r_s[o]
    brk = np.concatenate([[True], np.diff(r_s) > 1e-10 * r_s[1:]])
    gid = np.cumsum(brk) - 1
    gam = r_s[brk]
    coh = gam <= GP
    CH_G = (np.abs(c) ** 2 / r_s ** 3).sum() / (2 * math.pi ** 2)
    tail = pred["CH_inf"] - CH_G
    cen = centres(name)
    out = {}
    print(f"==== {name}: {len(s)} spectrum points to Gamma {GAM}, {len(gam)} radii ({coh.sum()} coherent, <= {GP}); "
          f"C_H(Gamma) {CH_G:.8f}, tail {tail:.3e}")
    grids = []
    for R in BLOCKS:
        nr = int(4 * GP * R / 2) + 1
        grids.append((R, nr, R / 2 + (np.arange(nr) + 0.5) * (R / 2) / nr))
    vals = np.empty((M, len(BLOCKS)))
    for j, x in enumerate(cen):
        ph = 2 * math.pi * (s @ x)
        lx = np.bincount(gid, weights=c.real * np.cos(ph) - c.imag * np.sin(ph))
        for b_, (R, nr, r) in enumerate(grids):
            vals[j, b_] = pred_from_l(gam, lx, R, coh, nr, r) + tail
    for b_, (R, nr, r) in enumerate(grids):
        # same-method diagonal (hull-average) prediction: sum |c_s|^2 per radius
        diag = (np.abs(c) ** 2 / r_s ** 3 * sp.mean_cos2(2 * math.pi * r_s, R)).sum() / math.pi ** 2 + tail
        v = vals[:, b_]
        cond = v.mean()
        grp = v.reshape(10, 10).mean(axis=1)
        delta = cond / diag - 1
        delta_c = cond / pred["predH"][str(int(R))] - 1
        out[str(int(R))] = {"cond": cond, "diag_same_method": diag, "delta": delta, "delta_vs_committed": delta_c,
                            "per_centre_rel_sd": float(v.std(ddof=1) / diag)}
        print(f"  R={R:>6g}: Pred_H^(x) {cond:.8f}; same-method Pred_H {diag:.8f}; committed Pred_H "
              f"{pred['predH'][str(int(R))]:.8f}; delta {delta:+.5f} (vs committed {delta_c:+.5f}); "
              f"predicted ratio Meas_H/Pred_H = {1 + delta_c:.5f}; per-centre sd/Pred_H {v.std(ddof=1) / diag:.3f}; "
              f"sd of 100-mean {grp.std(ddof=1) / math.sqrt(10) / diag:.4f}  [{time.time() - t0:.0f}s]")
    return out


if __name__ == "__main__":
    names = sys.argv[1:] or ["Z", "Zs", "R0", "R1", "S1", "S2", "S6", "S2g"]
    path = os.path.join(HERE, "hull-delta.json")
    allr = json.load(open(path)) if os.path.exists(path) else {}
    for n in names:
        allr[n] = run(n)
        json.dump(allr, open(path, "w"), indent=1)
