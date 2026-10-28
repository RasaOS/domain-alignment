"""flavor-sector-modifications fix-forward check (#21, R1): FIXFORWARD.md Addendum A (post-hoc, exploratory).

EVERY CONFIGURATION HERE IS A MODIFICATION, NOT CANON.

For the 14 two-parameter configurations: angles + R = dm21/|dm3l| inside IC24 3sigma under a
spectrum-consistent labelling only. Re-scores validator-2's minima under ruling C. Imports
fixforward_modifications.py (configs, boxes, labelling helpers, exact tail); no copies.
"""
import math
import os
import sys

import numpy as np
from scipy import optimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fixforward_modifications as ff  # noqa: E402

sm = ff.sm
RP = ff.RP
RNG = np.random.default_rng(20261024 + 2101)
INF4 = {"D": math.inf, "c": math.inf, "il": None, "lab": None, "x": None, "R": math.nan}


def score4(out):
    """Min over spectrum-consistent labellings x {IC24 NO, IO} of D4 and (separately) chi2_4."""
    if not out["ok"] or out["mn"] is None:
        return INF4, INF4
    X = ff.angles_vec(ff.labelled(np.abs(out["U"])))  # index i*6 + j (row perm i, col perm j)
    if out["me"] is not None:
        o = tuple(int(v) for v in np.argsort(out["me"]))
        rows_ok = np.array([tuple(int(v) for v in p) == o for p in RP])
    else:
        rows_ok = np.ones(6, bool)
    M = out["mn"][RP]  # col perm j -> labelled masses
    bD, bc = dict(INF4), dict(INF4)
    for lab in ff.ROWLABS:
        io = lab.endswith("IO")
        cons = (M[:, 0] < M[:, 1]) & ((M[:, 2] < M[:, 0]) if io else (M[:, 2] > M[:, 1]))
        if not cons.any():
            continue
        den = np.abs(M[:, 2] ** 2 - (M[:, 1] ** 2 if io else M[:, 0] ** 2))
        with np.errstate(divide="ignore", invalid="ignore"):
            R = np.where(den > 0, (M[:, 1] ** 2 - M[:, 0] ** 2) / den, np.inf)
        bR, sR = sm.ROWS[lab]["R"]
        Da, ca = ff.dist_chi2(X, lab)
        eR = np.maximum(np.abs(R - bR) - 3 * sR, 0.0) / sR
        mask = (rows_ok[:, None] & cons[None, :]).reshape(36)
        Rl = np.tile(R, 6)
        D4 = np.where(mask, np.maximum(Da, np.tile(eR, 6)), np.inf)
        c4 = np.where(mask, ca + np.tile(((R - bR) / sR) ** 2, 6), np.inf)
        iD, ic = int(np.argmin(D4)), int(np.argmin(c4))
        if D4[iD] < bD["D"]:
            bD = {"D": D4[iD], "c": c4[iD], "il": iD, "lab": lab, "x": X[iD], "R": Rl[iD]}
        if c4[ic] < bc["c"]:
            bc = {"D": D4[ic], "c": c4[ic], "il": ic, "lab": lab, "x": X[ic], "R": Rl[ic]}
    return bD, bc


def survivor_outputs(cfg, p, s):
    out = cfg.fn(*p)
    il = s["il"]
    ri, ci = RP[il // 6], RP[il % 6]
    U = out["U"][ri, :][:, ci]
    J = float(np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0])))
    m = out["mn"][ci]
    txt = f"labelled nu masses (arb. units) {np.round(m, 8)}; m_lightest/m_heaviest {m.min() / m.max():.5g}; " \
          f"Jarlskog J {J:.3e} (real matrices -> delta 0 or pi)"
    if out["me"] is not None:
        me = out["me"][ri]
        txt += (f"; log10(me/mtau) {math.log10(me[0] / me[2]):.4f} (target {sm.ER['lme'][0]:.4f}), "
                f"log10(mmu/mtau) {math.log10(me[1] / me[2]):.4f} (target {sm.ER['lmu'][0]:.4f})")
    return txt


def lab_name(il):
    return ff.lab_name(il)


def scan2_4(cfg, g1, g2, nstart=64):
    nin, ntot = 0, 0
    bestD, bestc = (None, dict(INF4)), (None, dict(INF4))
    for a in g1:
        for b in g2:
            sD, sc = score4(cfg.fn(a, b))
            ntot += 1
            nin += sD["D"] <= 0
            if sD["D"] < bestD[1]["D"]:
                bestD = ((a, b), sD)
            if sc["c"] < bestc[1]["c"]:
                bestc = ((a, b), sc)
    lo, hi = np.array([g1[0], g2[0]]), np.array([g1[-1], g2[-1]])

    def obj(which, key):
        def f(p):
            if np.any(p < lo) or np.any(p > hi):
                return 1e30
            v = score4(cfg.fn(*p))[which][key]
            return v if np.isfinite(v) else 1e30
        return f
    starts = [lo + (hi - lo) * RNG.random(2) for _ in range(nstart)]
    for which, key in ((0, "D"), (1, "c")):
        cur = bestD if which == 0 else bestc
        for x0 in ([np.array(cur[0])] if cur[0] is not None else []) + starts:
            rr = optimize.minimize(obj(which, key), x0, method="Nelder-Mead",
                                   options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
            if rr.fun < 1e29:
                s = score4(cfg.fn(*rr.x))[which]
                if s[key] < cur[1][key]:
                    cur = (tuple(rr.x), s)
        if which == 0:
            bestD = cur
        else:
            bestc = cur
    print(f"{cfg.tag} {cfg.label}")
    print(f"    grid {len(g1)}x{len(g2)} = {ntot}; spectrum-consistent D4-in-box grid points {nin}")
    res = {}
    for name, (p, s) in (("min D4", bestD), ("min chi2_4", bestc)):
        if s["il"] is None:
            print(f"    {name}: no spectrum-consistent physical point")
            res[name] = s
            continue
        lp = ff.log10_sf_exact(s["c"], 2)
        print(f"    {name}: D4 {s['D']:.6g} chi2_4 {s['c']:.6g} at ({p[0]:.8g}, {p[1]:.8g}); {lab_name(s['il'])} vs "
              f"{s['lab']}; angles {np.round(s['x'], 4)} R {s['R']:.5g} (target {sm.ROWS[s['lab']]['R'][0]:.5g}); "
              f"dof 2 exact log10 p_loc {lp:.6g}")
        if s["D"] <= 0 or name == "min chi2_4":
            print(f"      outputs not fit: {survivor_outputs(cfg, p, s)}")
        res[name] = dict(s, p=p, lp=lp)
    return res, nin


def main():
    print("# EVERY CONFIGURATION BELOW IS A MODIFICATION, NOT CANON. Fix-forward #21, Addendum A (post-hoc).")
    Hst, _ = sm.c7_direction(ff.KAPPA)
    Hr = np.real(Hst)
    kap_e = math.sqrt(sm.MLEP["mmu"] / sm.MLEP["mtau"])
    rno, rio = sm.ROWS["IC24 NO"], sm.ROWS["IC24 IO"]
    m2 = math.sqrt(rio["dm3"])
    kap_n = {"NO": (rno["dm21"] / rno["dm3"]) ** 0.25, "IO": math.sqrt(math.sqrt(m2**2 - rio["dm21"]) / m2)}
    He_e = sm.c7_direction(kap_e)[0]
    He_n = {o: sm.c7_direction(kap_n[o])[0] for o in ("NO", "IO")}
    C = ff.mk_configs(Hr, kap_e, kap_n, He_e, He_n)

    print("=== GATE ===")
    # spectrum-consistent scorer on a hand-built NuFIT-bfp point: U = PDG(bfp), nu masses with the bfp splittings
    ok = True
    for lab in ff.ROWLABS:
        r = sm.ROWS[lab]
        b = ff.BOX[lab][0]
        U0 = sm.tc.pdg_U(*b)
        if lab.endswith("NO"):
            m = np.array([0.0, math.sqrt(r["dm21"]), math.sqrt(r["dm3"])])
        else:
            mm2 = math.sqrt(r["dm3"])
            m = np.array([math.sqrt(mm2**2 - r["dm21"]), mm2, 0.0])
        for _ in range(10):
            j = RNG.integers(6)
            perm = RP[j]
            sD, sc = score4(dict(U=U0[:, perm], me=None, mn=m[perm], ok=True))
            ok &= sD["D"] == 0 and sc["c"] < 1e-12 and sc["lab"] == lab
    gate_ok = ok
    print(f"  GATE A1 scrambled NuFIT-bfp U + bfp spectrum (NO, IO): D4 = 0, chi2_4 = 0, right ordering: "
          f"{'PASS' if gate_ok else 'FAIL'}")
    if not gate_ok:
        return 1

    print("\n=== (a) validator-2 minima re-scored under ruling C (angles only, IC24) ===")
    pts = [("F-P7", (-0.2746, 2.7843), 117.26), ("F-P4a-eD-T1", (-5.775, math.asinh(10 ** 0.273)), 234.20),
           ("F-P4c-eD-T1", (2.593, math.asinh(10 ** 0.517)), 269.65)]
    for tag, p, vref in pts:
        c, a, o = ff.ruling_c_ang(C[tag].fn(*p))
        print(f"  {tag} at {p}: ruling-C chi2_ang {c:.6g} ({o}), angles {np.round(a, 4)}; validator {vref} "
              f"(validator point printed to 4 digits; ruling-C ordering uses |eig| = monotone in sqrt|eig|)")

    print("\n=== (A) spectrum-consistent labellings, 3 angles + R, 14 two-parameter configurations ===")
    rg2 = np.linspace(-5, 5, 501)
    tg2 = np.linspace(-math.asinh(1000), math.asinh(1000), 301)
    phg = np.radians(np.arange(0, 360, 1.0))
    tags = [t for t in C if t.startswith("F-P4")] + ["F-P6", "F-P7"]
    allres = {}
    for tag in tags:
        g2 = phg if tag in ("F-P6", "F-P7") else tg2
        allres[tag] = scan2_4(C[tag], rg2, g2)

    print("\n=== SUMMARY (A) ===")
    T = len(tags)
    for tag, (res, nin) in sorted(allres.items(), key=lambda kv: kv[1][0]["min D4"]["D"]):
        d, c = res["min D4"], res["min chi2_4"]
        print(f"  {tag:14s} min D4 {d['D']:.5g}  min chi2_4 {c['c']:.6g} (dof 2, exact log10 p_loc "
              f"{c.get('lp', -math.inf):.6g})  D4-in-box grid points {nin}")
    surv = [t for t, (res, _) in allres.items() if res["min D4"]["D"] <= 0]
    print(f"survivors (D4 = 0, spectrum-consistent, physical): {surv}")
    bp = max(allres.items(), key=lambda kv: kv[1][0]["min chi2_4"].get("lp", -math.inf))
    lpb = bp[1][0]["min chi2_4"]["lp"]
    print(f"best exact log10 p_loc {lpb:.6g} ({bp[0]}); family-wise bound <= {lpb + math.log10(72 * T):.6g} "
          f"(72 x {T})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
