"""fq-variance-constant, prediction side (run and committed BEFORE any counting).
Writes predictions.json beside this file.
Run from the repo root:  python3 calculations/fq-variance-constant/predict.py [SET ...]
"""
import json
import math
import os
import sys
import time

import numpy as np
from scipy.special import j1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import spectrum as sp  # noqa: E402
fq = sp.fq

SQ2, SQ3 = math.sqrt(2), math.sqrt(3)
SETS = {
    "Z": None,
    "Zs": None,
    "R0": (1.0, 1.0),
    "R1": (1.0, SQ3),
    "S1": (SQ2, SQ3),
    "S2": (1.680395425858, 1.444338754065),
    "S6": (1 + (SQ2 - 1) / 100, SQ3),
}
ZS_SHIFT = (SQ2 / 10, SQ3 / 10)
GAMS_AKKV = (50, 100, 200)
GAMS_Z = (500, 1000, 2000)
GP = 50
BLOCKS0 = [32.0 * 2 ** j for j in range(7)]      # 32 .. 2048
BLOCKSH = [32.0 * 2 ** j for j in range(6)]      # 32 .. 1024
RESULTS = []


def gate(name, ok, detail):
    RESULTS.append((name, ok))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")


def L_of(p, q):
    return np.array([[1.0, 0.0], [0.0, 1.0], [-p, q]])


def table(name, Gam, N=16384):
    if name in ("Z", "Zs"):
        s, c = sp.lattice_spectrum(Gam, ZS_SHIFT if name == "Zs" else None)
        return s, c
    p, q = SETS[name]
    k, s, c = sp.akkv_spectrum(p, q, Gam, N=N)
    s, c = sp.merge_equal_s(s, c)
    return s, c


def extrapolate(gams, vals):
    x = 1.0 / np.asarray(gams, float)
    b, a = np.polyfit(x, vals, 1)
    return a


def pred0_exactJ1(gam, l, R, Gp):
    lo = gam <= Gp
    nr = int(4 * Gp * R / 2) + 1
    r = R / 2 + (np.arange(nr) + 0.5) * (R / 2) / nr
    acc = np.zeros(nr)
    ga, la = gam[lo], l.real[lo]
    chunk = max(1, int(2e7 // nr))
    for i in range(0, len(ga), chunk):
        acc += (la[i:i + chunk, None] * j1(2 * math.pi * ga[i:i + chunk, None] * r[None, :]) / ga[i:i + chunk, None]).sum(axis=0)
    return np.mean(acc ** 2 * r)            # Nerr = sqrt(r) * sum l J1(2 pi r g)/g


def run_set(name):
    print(f"\n==================== {name} ====================")
    t0 = time.time()
    out = {"set": name}
    if name in ("Z", "Zs"):
        c0, gams = 1.0, GAMS_Z
    else:
        p, q = SETS[name]
        c0, gams = 1 + q + p, GAMS_AKKV
        L = L_of(p, q)
        print(f"  p = {p:.15f}, q = {q:.15f}, minors {[round(m, 12) for m in fq.minors(L)]}, c0 = {c0:.15f}")
        # P-a: FFT coefficients vs fq-engine quadrature
        k, s, c = sp.akkv_spectrum(p, q, 50)
        rng = np.random.default_rng(0)
        idx = rng.choice(len(k), 200, replace=False)
        mh = fq.m_hat(k[idx], nq=32768)
        cq = mh[:, 2] + q * mh[:, 1] + p * mh[:, 0]
        d = np.abs(cq - c[idx]).max()
        gate("P-a", d <= 1e-12, f"FFT vs quadrature, 200 random k: max diff {d:.2e} (max |c| {np.abs(c).max():.4f})")
        # P-b: FFT size
        k2, s2, c2 = sp.akkv_spectrum(p, q, 50, N=32768)
        same = len(k2) == len(k) and np.array_equal(k2, k)
        d = np.abs(c2 - c).max() if same else float("inf")
        gate("P-b", same and d <= 1e-12, f"N = 16384 vs 32768 on {len(k)} entries: max diff {d:.2e}")
        # P-c: summation identity at centre 0
        sm, cm = sp.merge_equal_s(s, c)
        worst = 0.0
        for sw in (1.0, 1.5):
            P = fq.akkv_points(L, 8 * sw)
            lhs = (np.exp(-math.pi * (P ** 2).sum(axis=1) / sw ** 2) / sw ** 2).sum()
            rhs = c0 + (cm * np.exp(-math.pi * sw ** 2 * (sm ** 2).sum(axis=1))).sum()
            worst = max(worst, abs(lhs - rhs.real) / lhs)
            print(f"    s={sw}: LHS {lhs:.13f}, RHS {rhs.real:.13f}{rhs.imag:+.1e}i")
        gate("P-c", worst <= 1e-10, f"summation identity, rel err {worst:.2e}")
        nk_merged = len(s) - len(sm)
        print(f"  Gamma=50: {len(k)} k-vectors -> {len(sm)} distinct s ({nk_merged} merged by rational L)")

    C0s, CHs, kap = [], [], []
    tabs = {}
    for G in gams:
        s, c = table(name, G)
        gam, l, mult = sp.radial_groups(s, c)
        C0, CH = sp.constants(gam, l, s, c)
        C0s.append(C0)
        CHs.append(CH)
        kap.append(gam[0])
        tabs[G] = (s, c, gam, l, mult)
        print(f"  Gamma={G}: {len(s)} spectrum points, {len(gam)} radii, max multiplicity {mult.max()}, "
              f"kappa {gam[0]:.12f}, max|Im c_s| {np.abs(c.imag).max():.2e}, max|Im l| {np.abs(l.imag).max():.2e}, "
              f"C0 {C0:.8f}, C_H {CH:.8f}  [{time.time() - t0:.0f}s]")
    gate("P-d", abs(kap[0] - kap[1]) < 1e-12, f"kappa {kap[0]:.12f} (Gamma {gams[0]}) vs {kap[1]:.12f} (Gamma {gams[1]})")
    C0i, CHi = extrapolate(gams, C0s), extrapolate(gams, CHs)
    g0, gH = abs(C0i - C0s[-1]) / C0i, abs(CHi - CHs[-1]) / CHi
    gate("P-e", g0 <= 0.02 and gH <= 0.02,
         f"C0(inf) {C0i:.8f} (gap {g0:.2%}), C_H(inf) {CHi:.8f} (gap {gH:.2%})")
    s, c, gam, l, mult = tabs[gams[-1]]
    gate("P-f", np.abs(l.imag).max() <= 1e-12, f"max |Im l| = {np.abs(l.imag).max():.2e}")
    # radius-coincidence structure
    nontriv = (mult > 2).sum()
    print(f"  radii with multiplicity > 2 (beyond +-s): {nontriv} of {len(gam)}; "
          f"share of C0 sum from them {((np.abs(l) ** 2 / gam ** 3)[mult > 2]).sum() / (np.abs(l) ** 2 / gam ** 3).sum():.4f}")
    print(f"  ratio C0/C_H: at Gamma={gams[-1]} {C0s[-1] / CHs[-1]:.6f}; extrapolated {C0i / CHi:.6f}")
    out.update(c0=c0, kappa=kap[0], C0=dict(zip(map(str, gams), C0s)), CH=dict(zip(map(str, gams), CHs)),
               C0_inf=C0i, CH_inf=CHi, ratio_inf=C0i / CHi, ratio_top=C0s[-1] / CHs[-1])

    # block predictions
    tail0, tailH = C0i - C0s[-1], CHi - CHs[-1]
    p0, pH = {}, {}
    print(f"  Pred0(B) (G_p = {GP}; coherent + diagonal to Gamma = {gams[-1]} + tail {tail0:.3e}):")
    for R in BLOCKS0:
        pr, coh, dg = sp.pred_0(gam, l, R, GP, nsamp_per_unit=4 * GP)
        p0[str(int(R))] = pr + tail0
        print(f"    R={R:>6g}: Pred0 {pr + tail0:.8f}  (coherent {coh:.8f}, diagonal {dg:.8f})  [{time.time() - t0:.0f}s]")
    print(f"  Pred_H(B) (diagonal over all s to Gamma = {gams[-1]} + tail {tailH:.3e}):")
    for R in BLOCKSH:
        v = sp.pred_H(s, c, R) + tailH
        pH[str(int(R))] = v
        print(f"    R={R:>6g}: Pred_H {v:.8f}")
    # P-g: asymptotic form vs exact J1 for the R = 128 block (coherent part, gamma <= G_p)
    _, coh, _ = sp.pred_0(gam, l, 128.0, GP, nsamp_per_unit=4 * GP)
    ex = pred0_exactJ1(gam, l, 128.0, GP)
    print(f"  P-g R=128 coherent part: cos form {coh:.8f}, exact J1 {ex:.8f}, rel diff {abs(coh - ex) / ex:.2e} (reported)")
    # Lemma 6.1 targets: 3 smallest radii with |l| >= 0.1
    sel = np.nonzero(np.abs(l.real) >= 0.1)[0][:3]
    out["lemma61"] = [[float(gam[i]), float(l.real[i])] for i in sel]
    print("  Lemma 6.1 targets (gamma, l):", [(round(float(gam[i]), 12), round(float(l.real[i]), 12)) for i in sel])
    out.update(pred0=p0, predH=pH, pg_rel=abs(coh - ex) / ex)
    return out


if __name__ == "__main__":
    names = sys.argv[1:] or list(SETS)
    path = os.path.join(HERE, "predictions.json")
    allp = json.load(open(path)) if os.path.exists(path) else {}
    for n in names:
        allp[n] = run_set(n)
        json.dump(allp, open(path, "w"), indent=1)
    print("\n== SUMMARY ==")
    for n, ok in RESULTS:
        print(f"  {'PASS' if ok else 'FAIL'}  {n}")
