"""fq-variance-constant, measurement side. Reads predictions.json (committed first).
Run from the repo root, one set per call:
  python3 calculations/fq-variance-constant/measure.py Z
Results are appended to measure_results.json (Z must run first: the exponent
comparison and the engine gate use it).
"""
import json
import math
import os
import sys
import time

import numpy as np
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "fq-engine"))
import spectrum as sp  # noqa: E402
from predict import SETS, ZS_SHIFT, L_of, BLOCKS0, BLOCKSH  # noqa: E402
from far_centre_completeness import newton_window  # noqa: E402

fq = sp.fq
FAST = dict(iters=30, newton=3)
R0MAX, RHMAX = 2048.0, 1024.0
M, NGROUP = 100, 10
W = 30.0                       # Gaussian completeness width (Amendment A2)
DETECT = 1.72                  # a missing point within DETECT*W moves S by >= 1.0e-7 (tol 1e-9 c0)
HGRID = DETECT * W * math.sqrt(2)   # check-centre grid spacing: every point within DETECT*W of a grid node
TRUNC = 4 * W                  # Gaussian sums truncated at 4W (dropped mass < e^{-16 pi})
MARGIN = DETECT * W + TRUNC + 1     # generate points this far beyond the region to be covered
P2 = json.load(open(os.path.join(HERE, "predictions-p2.json"))) if os.path.exists(os.path.join(HERE, "predictions-p2.json")) else None
GL_X = np.array([-math.sqrt(3 / 5), 0.0, math.sqrt(3 / 5)])
GL_W = np.array([5 / 9, 8 / 9, 5 / 9])


# ------------------------------------------------------------------ points
def points_around(name, x0, R):
    x0 = np.asarray(x0, float)
    if name in ("Z", "Zs"):
        v = np.zeros(2) if name == "Z" else np.asarray(ZS_SHIFT)
        lo = np.floor(x0 - v - R) - 1
        hi = np.ceil(x0 - v + R) + 1
        g1 = np.arange(lo[0], hi[0] + 1)
        g2 = np.arange(lo[1], hi[1] + 1)
        G1, G2 = np.meshgrid(g1, g2, indexing="ij")
        P = np.column_stack([G1.ravel(), G2.ravel()]) + v
        return P[np.hypot(P[:, 0] - x0[0], P[:, 1] - x0[1]) <= R]
    if name == "S2g":                      # S2g = A^{-1} Lambda(L_S2): map S2 points (Amendment A4)
        A = np.array([[1.0, P2["S2g"]["alpha"]], [0.0, P2["S2g"]["beta"]]])
        p, q = SETS["S2"]
        Q = fq.akkv_points(L_of(p, q), np.linalg.norm(A, 2) * R + 1, x0=A @ x0, **FAST) @ np.linalg.inv(A).T
        return Q[np.hypot(Q[:, 0] - x0[0], Q[:, 1] - x0[1]) <= R]
    p, q = SETS[name]
    return fq.akkv_points(L_of(p, q), R, x0=x0, **FAST)


def L_for(name):
    if name == "S2g":
        A = np.array([[1.0, P2["S2g"]["alpha"]], [0.0, P2["S2g"]["beta"]]])
        return L_of(*SETS["S2"]) @ A
    return L_of(*SETS[name])


def grid_nodes(lo, hi):
    """Global check-centre grid (spacing HGRID) inside the box [lo, hi)."""
    i0 = np.ceil(lo / HGRID).astype(int)
    i1 = np.ceil(hi / HGRID).astype(int)
    a = np.arange(i0[0], i1[0]) * HGRID
    b = np.arange(i0[1], i1[1]) * HGRID
    A_, B_ = np.meshgrid(a, b, indexing="ij")
    return np.column_stack([A_.ravel(), B_.ravel()])


def grid_check(tree, P, nodes, c0):
    """S(y) = sum W^-2 exp(-pi |lambda - y|^2 / W^2) at each node; returns max |S - c0|/c0, #fail."""
    dev = np.zeros(len(nodes))
    lists = tree.query_ball_point(nodes, TRUNC, workers=-1) if len(nodes) else []
    for i, (y, idx) in enumerate(zip(nodes, lists)):
        d2 = ((P[idx] - y) ** 2).sum(axis=1)
        dev[i] = abs((np.exp(-math.pi * d2 / W ** 2)).sum() / W ** 2 - c0) / c0
    return dev.max() if len(dev) else 0.0, int((dev > 1e-9).sum())


# ------------------------------------------------------------------ exact block integrals
def gl_integrals(d, w, R, fn, chunk=4_000_000):
    """Sum over the constancy intervals of N inside [R/2, R] of int fn(r, E(r)) dr,
    3-point Gauss-Legendre per interval; E(r) = n - w r^2 is written relative to the
    interval start to avoid cancellation. d: sorted distances (N counts d <= r)."""
    lo, hi = R / 2, R
    i0 = np.searchsorted(d, lo, side="right")
    i1 = np.searchsorted(d, hi, side="right")
    a_all = np.concatenate([[lo], d[i0:i1]])
    b_all = np.concatenate([d[i0:i1], [hi]])
    tot = 0.0
    for s0 in range(0, len(a_all), chunk):
        a, b = a_all[s0:s0 + chunk], b_all[s0:s0 + chunk]
        n = (i0 + s0 + np.arange(len(a))).astype(float)
        ea = n - w * a ** 2
        half, mid = (b - a) / 2, (b + a) / 2
        for xg, wg in zip(GL_X, GL_W):
            r = mid + half * xg
            x = r - a
            E = ea - w * (2 * a * x + x * x)
            tot = tot + (wg * half * fn(r, E)).sum()
    return tot


def block_measures(d, c0, R):
    w = c0 * math.pi
    meas = gl_integrals(d, w, R, lambda r, E: E * E / r) / (R / 2)
    e2 = gl_integrals(d, w, R, lambda r, E: E * E) / (R / 2)
    sup, _ = fq.block_stats(d, c0, 2, R, nsamp=2)
    return meas, e2, sup


def k_stat(d, c0, R, rmin=16.0):
    """max over r in [rmin, R] of |E|/r^(1/2) (diagnostic K(R)), at jumps (rmin = 16, the first block edge)."""
    w = c0 * math.pi
    i0 = np.searchsorted(d, rmin, side="left")
    i1 = np.searchsorted(d, R, side="right")
    dj = d[i0:i1]
    idx = np.arange(i0, i1)
    v = np.maximum(np.abs(idx + 1 - w * dj ** 2), np.abs(idx - w * dj ** 2)) / np.sqrt(dj)
    return v.max()


def lemma61(d, c0, R, gam):
    w = c0 * math.pi
    rho = lambda u: np.where((u > 0) & (u < 1), np.exp(4 - 1 / np.clip(u * (1 - u), 1e-300, None)), 0.0)  # noqa: E731
    rho0 = quad(lambda u: float(rho(np.array(u))), 0, 1, limit=200)[0]
    inner = d[(d > 1e-9) & (d < R)]
    a_all = np.concatenate([[1e-9], inner])
    b_all = np.concatenate([inner, [R]])
    out = np.zeros(len(gam), complex)
    for s0 in range(0, len(a_all), 4_000_000):
        a, b = a_all[s0:s0 + 4_000_000], b_all[s0:s0 + 4_000_000]
        n = np.searchsorted(d, a, side="right").astype(float)
        ea = n - w * a ** 2
        half, mid = (b - a) / 2, (b + a) / 2
        for xg, wg in zip(GL_X, GL_W):
            r = mid + half * xg
            x = r - a
            E = ea - w * (2 * a * x + x * x)
            base = wg * half * rho(r / R) * E / np.sqrt(r)
            for gi, g in enumerate(gam):
                out[gi] += (base * np.exp(-2j * math.pi * g * r)).sum()
    out = list(out / R)
    return rho0, out


def ols(Rs, vals):
    return np.polyfit(np.log(Rs), np.log(vals), 1)[0]


def local(Rs, vals):
    return fq.local_slopes(Rs, vals)


# ------------------------------------------------------------------ main
def run(name):
    t0 = time.time()
    pred = P2["S2g"] if name == "S2g" else json.load(open(os.path.join(HERE, "predictions.json")))[name]
    c0 = pred["c0"]
    res = {"set": name, "c0": c0}
    print(f"==================== {name}: c0 = {c0:.15f} ====================")

    # ---- centre 0
    # checkpointed (Amendment B): centre-0 results and every hull centre are saved under _ckpt/<set>/
    ckdir = os.path.join(HERE, "_ckpt", name)
    os.makedirs(ckdir, exist_ok=True)
    ck0 = os.path.join(ckdir, "centre0.json")
    lines0 = []

    def say(msg):
        lines0.append(msg)
        print(msg)
    from scipy.spatial import cKDTree
    lattice = name in ("Z", "Zs")
    if os.path.exists(ck0):
        st = json.load(open(ck0))
        print(f"  [resumed: centre-0 phase loaded from checkpoint, computed in an earlier process of this run]")
        for ln in st["lines"]:
            print(ln)
        meas0, lem_ok, g_ok0, gn = st["meas0"], st["lemma61_ok"], st["g_ok0"], np.array([st["n0"]])
        res["meas0"] = meas0
        res["lemma61_ok"] = lem_ok
    else:
        from scipy.spatial import cKDTree
        lattice = name in ("Z", "Zs")
        tiles = np.arange(-R0MAX - 256, R0MAX + 256 + 1, 512)
        dists = []
        n_nodes0, n_fail0, dev0 = 0, 0, 0.0
        for tx in tiles:
            for ty in tiles:
                xc = np.array([tx, ty])
                if np.hypot(*(np.abs(xc) - 256).clip(0)) > R0MAX + DETECT * W:
                    continue
                P = points_around(name, xc, 256 * math.sqrt(2) + (0 if lattice else MARGIN))
                inside = (P[:, 0] >= tx - 256) & (P[:, 0] < tx + 256) & (P[:, 1] >= ty - 256) & (P[:, 1] < ty + 256)
                r = np.hypot(P[inside, 0], P[inside, 1])
                dists.append(r[r <= R0MAX])
                if not lattice:
                    nodes = grid_nodes(xc - 256, xc + 256)
                    nodes = nodes[np.hypot(nodes[:, 0], nodes[:, 1]) <= R0MAX + DETECT * W]
                    dv, nf = grid_check(cKDTree(P), P, nodes, c0)
                    n_nodes0 += len(nodes)
                    n_fail0 += nf
                    dev0 = max(dev0, dv)
        d0 = np.sort(np.concatenate(dists))
        say(f"  centre 0: {len(d0)} points with |x| <= {R0MAX:g}; count/(pi R^2) = {len(d0) / (math.pi * R0MAX ** 2):.9f} "
              f"[{time.time() - t0:.0f}s]")
        g_ok0 = n_fail0 == 0
        gn = np.array([len(d0)])
        if not lattice:
            say(f"  Gaussian coverage check (W = {W:g}), centre-0 disk: {n_nodes0} grid centres, {n_fail0} failing, "
                  f"max |S - c0|/c0 = {dev0:.2e} ({'ok' if g_ok0 else 'FAIL'}); every point of the disk lies within "
                  f"{DETECT * W:.1f} of a grid centre, so coverage = {'all blocks' if g_ok0 else 'INCOMPLETE'}")
        meas0 = {}
        say("  block R   Meas0(B)        Pred0(B)        ratio")
        for R in BLOCKS0:
            m0, _, _ = block_measures(d0, c0, R)
            p0 = pred["pred0"][str(int(R))]
            meas0[str(int(R))] = m0
            say(f"  {R:>6g}   {m0:.8f}   {p0:.8f}   {m0 / p0:.5f}")
        res["meas0"] = meas0
        say(f"  C0(inf) = {pred['C0_inf']:.8f}; Meas0(1024)/C0(inf) = {meas0['1024'] / pred['C0_inf']:.5f}; "
              f"Meas0(2048)/C0(inf) = {meas0['2048'] / pred['C0_inf']:.5f}")
        # Lemma 6.1
        tg = pred["lemma61"]
        rho0, vals = lemma61(d0, c0, R0MAX, [g for g, _ in tg])
        lem_ok = True
        for (g, l), v in zip(tg, vals):
            pv = rho0 * np.exp(-0.75j * math.pi) * l / (2 * math.pi * g ** 1.5)
            ratio = abs(v) / abs(pv)
            dph = float(np.angle(v / pv))
            ok = abs(ratio - 1) <= 0.10 and abs(dph) <= 0.10
            lem_ok &= ok
            say(f"  Lemma 6.1 gamma={g:.9f} l={l:+.6f}: measured {v.real:+.6e}{v.imag:+.6e}i, predicted "
                  f"{pv.real:+.6e}{pv.imag:+.6e}i, |ratio| {ratio:.4f}, phase diff {dph:+.4f} rad {'ok' if ok else 'FAIL'}")
        res["lemma61_ok"] = bool(lem_ok)
        say(f"  rho^(0) = {rho0:.10f}  [{time.time() - t0:.0f}s]")
        del d0, dists
        json.dump({"lines": lines0, "meas0": meas0, "lemma61_ok": bool(lem_ok), "g_ok0": bool(g_ok0), "n0": int(gn.sum()), "lattice": lattice}, open(ck0, "w"))

    # ---- hull
    rng = np.random.default_rng(12)
    rc = 1e5 * np.sqrt(rng.uniform(0, 1, M))
    pc = rng.uniform(0, 2 * math.pi, M)
    cen = np.column_stack([rc * np.cos(pc), rc * np.sin(pc)])
    if name in ("Z", "Zs"):
        cen = rng.uniform(0, 1, (M, 2))      # periodic: the unit cell samples the hull
    meas = np.zeros((M, len(BLOCKSH)))
    e2 = np.zeros((M, len(BLOCKSH)))
    sups = np.zeros((M, len(BLOCKSH)))
    kst = np.zeros((M, len(BLOCKSH)))
    gdev = np.zeros(M)
    nchk, hull_fail, hull_nodes = 0, 0, 0
    resumed_h = 0
    for i, x0 in enumerate(cen):
        ckh = os.path.join(ckdir, f"hull_{i:03d}.npz")
        if os.path.exists(ckh):
            z = np.load(ckh)
            meas[i], e2[i], sups[i], kst[i], gdev[i] = z["meas"], z["e2"], z["sups"], z["kst"], float(z["gdev"])
            hull_fail += int(z["nf"])
            hull_nodes += int(z["nn"])
            nchk += int(z["nchk"])
            resumed_h += 1
            continue
        nf, nn = 0, 0
        P = points_around(name, x0, RHMAX * 1.0000001 + (0 if lattice else MARGIN))
        d = np.hypot(P[:, 0] - x0[0], P[:, 1] - x0[1])
        if not lattice:
            nodes = x0 + grid_nodes(-np.full(2, RHMAX + HGRID), np.full(2, RHMAX + HGRID))
            nodes = nodes[np.hypot(nodes[:, 0] - x0[0], nodes[:, 1] - x0[1]) <= RHMAX + DETECT * W]
            gdev[i], nf = grid_check(cKDTree(P), P, nodes, c0)
            hull_fail += nf
            hull_nodes += len(nodes)
            nn = len(nodes)
        d = np.sort(d[d <= RHMAX * 1.0000001])
        nchk += len(d)
        for j, R in enumerate(BLOCKSH):
            meas[i, j], e2[i, j], sups[i, j] = block_measures(d, c0, R)
            kst[i, j] = k_stat(d, c0, R)
        np.savez(ckh + ".tmp.npz", meas=meas[i], e2=e2[i], sups=sups[i], kst=kst[i], gdev=gdev[i], nf=nf, nn=nn, nchk=len(d))
        os.replace(ckh + ".tmp.npz", ckh)
        if i % 10 == 9:
            print(f"    hull centres done: {i + 1}/{M} [{time.time() - t0:.0f}s]")
    g_ok = hull_fail == 0
    if resumed_h:
        print(f"  [resumed: {resumed_h} of {M} hull centres loaded from checkpoints written by earlier processes of this run]")
    if not lattice:
        print(f"  Gaussian coverage check (W = {W:g}) over {M} hull balls: {hull_nodes} grid centres, {hull_fail} failing, "
              f"max |S - c0|/c0 = {gdev.max():.2e} ({'ok' if g_ok else 'FAIL'}); points covered {nchk}; "
              f"coverage = {'all blocks' if g_ok else 'INCOMPLETE'}")
    newton_ok, n_newton = True, 0
    if name not in ("Z", "Zs"):
        L = L_for(name)
        for x0 in cen[:5]:
            uN, _, _ = newton_window(L, x0, 5.0, 0.01)
            P = points_around(name, x0, 5 * math.sqrt(2) + 1) - x0
            uE = P[np.abs(P).max(axis=1) <= 5 - 1e-6]
            uN = uN[np.abs(uN).max(axis=1) <= 5 - 1e-6]
            from scipy.spatial import cKDTree
            ok = len(uE) == len(uN) and len(uE) > 0 and cKDTree(uN).query(uE)[0].max() <= 1e-8
            newton_ok &= ok
            n_newton += len(uE)
            print(f"  Newton window at ({x0[0]:+.1f}, {x0[1]:+.1f}): engine {len(uE)}, Newton {len(uN)} {'ok' if ok else 'MISMATCH'}")
    complete = g_ok and g_ok0      # Newton windows reported, not used for the cut (Amendment A2)
    print(f"  Newton windows (reported only): {'all match' if newton_ok else 'MISMATCH'}, {n_newton} points")
    n_tot = nchk + int(gn.sum())
    f = 3.0 / n_tot if complete else float("inf")
    r_f = (1 / (10 * f * c0 * math.pi)) ** (2 / 3) if complete else 0.0
    if name in ("Z", "Zs"):
        r_f, f = float("inf"), 0.0
    print(f"  completeness: {'PASS' if complete else 'KILL'}; f < {f:.2e}; blocks used up to r_f = {r_f:.4g}")
    MH = meas.mean(axis=0)
    grp = meas.reshape(NGROUP, M // NGROUP, -1).mean(axis=1)
    sdg = grp.std(axis=0, ddof=1)
    print("  block R   Meas_H(B)       group sd     Pred_H(B)       ratio")
    for j, R in enumerate(BLOCKSH):
        ph = pred["predH"][str(int(R))]
        print(f"  {R:>6g}   {MH[j]:.8f}   {sdg[j]:.6f}   {ph:.8f}   {MH[j] / ph:.5f}")
    res.update(measH=dict(zip(map(lambda x: str(int(x)), BLOCKSH), MH.tolist())), measH_sd=sdg.tolist(),
               f=f, r_f=r_f, complete=bool(complete))

    # ---- exponents (reproduction), blocks 64..1024
    Rs = np.array(BLOCKSH)
    sel = Rs >= 64
    rms = np.sqrt(e2.mean(axis=0))
    mx = sups.max(axis=0)
    th_rms, th_max = ols(Rs[sel], rms[sel]), ols(Rs[sel], mx[sel])
    lr, lm = local(Rs, rms), local(Rs, mx)
    gslopes = []
    for g in range(NGROUP):
        sl = slice(g * M // NGROUP, (g + 1) * M // NGROUP)
        gslopes.append(ols(Rs[sel], sups[sl].max(axis=0)[sel]))
    gslopes = np.array(gslopes)
    stable = bool(np.all(np.abs(lm[1:] - th_max) <= 0.10))
    drift = lr[-1] - lr[-3]
    print(f"  theta_rms (OLS 64..1024) {th_rms:.4f}; local {np.round(lr, 4).tolist()}; drift over last 3 = {drift:+.4f} "
          f"({'DROP top blocks' if drift > 0.05 else 'ok'})")
    print(f"  theta_max(M=100) OLS {th_max:.4f}; local {np.round(lm, 4).tolist()}; stable (+-0.10 of OLS, 64..1024): {stable}")
    print(f"  theta_max group slopes (M=10 each): mean {gslopes.mean():.4f}, sd {gslopes.std(ddof=1):.4f}")
    print(f"  K(R) = max_centres max_(16<=r<=R) |E|/r^(1/2): {np.round(kst.max(axis=0), 4).tolist()} (diagnostic only)")
    res.update(theta_rms=th_rms, theta_max=th_max, stable=stable, drift=drift,
               gslope_mean=gslopes.mean(), gslope_sd=gslopes.std(ddof=1), K=kst.max(axis=0).tolist())

    # ---- decisions
    rpath = os.path.join(HERE, "measure_results.json")
    allr = json.load(open(rpath)) if os.path.exists(rpath) else {}
    used0 = [R for R in BLOCKS0 if R >= 128 and R <= r_f]
    usedH = [R for R in BLOCKSH if R >= 128 and R <= r_f]
    if drift > 0.05:
        usedH = usedH[:-3] if len(usedH) > 3 else []
    r0 = [meas0[str(int(R))] / pred["pred0"][str(int(R))] for R in used0]
    rH = [MH[BLOCKSH.index(R)] / pred["predH"][str(int(R))] for R in usedH]
    print(f"  used blocks: centre 0 {used0}, hull {usedH}")
    if name == "Z":
        okb = all(0.95 <= x <= 1.05 for x in r0)
        okc = abs(meas0["1024"] / pred["C0_inf"] - 1) <= 0.05
        print(f"  ENGINE GATE Z: Meas0/Pred0 in [0.95,1.05] for R>=128: {okb} {np.round(r0, 4).tolist()}; "
              f"C0 vs Meas0(1024) within 5%: {okc} -> {'PASS' if okb and okc else 'FAIL'}")
        res["gate_Z"] = bool(okb and okc)
        print(f"  exponent pre-check (Z stable): {stable}")
    elif name != "Zs":
        a0 = all(0.90 <= x <= 1.10 for x in r0) and len(r0) > 0
        aH = all(0.85 <= x <= 1.15 for x in rH) and len(rH) > 0
        above = (len(r0) > 0 and all(x > 1.10 for x in r0)) or (len(rH) > 0 and all(x > 1.15 for x in rH))
        below = any(x < 0.90 for x in r0) or any(x < 0.85 for x in rH)
        verdict = "P1 HOLDS" if (a0 and aH) else ("FINDING: Meas > Pred" if above else
                                                  ("FAULT: Meas < Pred" if below else "P1 NOT CONFIRMED (mixed)"))
        print(f"  P1: centre-0 ratios {np.round(r0, 4).tolist()} in [0.90,1.10]: {a0}; hull ratios "
              f"{np.round(rH, 4).tolist()} in [0.85,1.15]: {aH} -> {verdict}")
        res["P1"] = verdict
        if "Z" in allr:
            z = allr["Z"]
            dth = th_max - z["theta_max"]
            sd = math.hypot(res["gslope_sd"], z["gslope_sd"])
            if not z["stable"]:
                print("  Delta theta_max: theta_max not resolvable at this R (Z pre-check failed); no comparison")
            else:
                print(f"  Delta theta_max vs Z = {dth:+.4f} +- {sd:.4f} -> "
                      f"{'no difference from Z^2 at R <= 1024' if abs(dth) < 2 * sd else 'difference (evidence)'}")
    print(f"  ratio C0/C_H (prediction side): {pred['ratio_inf']:.6f}")
    # per-set file: sets run in parallel (Amendment A); measure_results.json keeps Z, Zs and the first R0
    json.dump(res, open(os.path.join(HERE, f"measure_results-{name}.json"), "w"), indent=1, default=float)
    print(f"  wall {time.time() - t0:.0f}s")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        run(n)
