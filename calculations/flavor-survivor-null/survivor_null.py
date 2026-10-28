"""flavor-survivor-null (#25, R1): how often does a random texture with the survivor's freedom reach its fit?

EVERY CONFIGURATION HERE IS A MODIFICATION, NOT CANON (the survivor P4c-e1-T1 is one; the nulls are random).

Survivor family (flavor-sector-modifications, Addendum A):  m_nu(r, y) = m_D (1 - y u u^T) m_D^T,  m_D = A + r B,
with A = D_F(0.24), B = Hr (C7 direction), u = e_3 (pin |5>), U_e = 1, type-I masses |eig|, y = sinh(t).
Null A: A random real symmetric (||A||_F = ||D_F||_F), B random real symmetric zero-diagonal (||B||_F = 1),
u isotropic.  Null B: A = D_F, B and u random as in null A.
Same scorer (spectrum-consistent labellings x IC24 NO/IO, chi2_4 = chi2_ang + R pull), same grid, same search.
Pre-registration: README.md (committed before any null number). Imports the parent modules; no copies.

usage: survivor_null.py [--gates-only] [--n N] [--procs P]
"""
import argparse
import math
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy import optimize, stats

HERE = os.path.dirname(os.path.abspath(__file__))
CALC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(CALC, "flavor-sector-modifications"))
import fixforward_check as fc  # noqa: E402
import fixforward_modifications as ff  # noqa: E402

sm, tc = ff.sm, ff.sm.tc
RP = ff.RP
DF = ff.DF
TAU = 2.04288  # survivor min chi2_4 (run-2026-10-24-fixforward-check.txt :75, :89)
SURV_P = (2.7217475, 1.9408967)  # (r, t) of the survivor's min chi2_4, same capture :75
RG = np.linspace(-5, 5, 501)
TG = np.linspace(-math.asinh(1000), math.asinh(1000), 301)
LO, HI = np.array([RG[0], TG[0]]), np.array([RG[-1], TG[-1]])
NSTART = 64
SEED = {"A": 20261024 + 2501, "B": 20261024 + 2502, "G3": 20261024 + 2503, "G1": 20261024 + 2504}
FAILS = []


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}", flush=True)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- model
def m_nu(A, B, u, r, t):
    """Batch: r, t arrays (n,) -> m_nu (n, 3, 3). M_R^-1 = 1 - y u u^T, y = sinh t."""
    r, t = np.atleast_1d(r), np.atleast_1d(t)
    mD = A[None] + r[:, None, None] * B[None]
    Minv = np.eye(3)[None] - np.sinh(t)[:, None, None] * np.outer(u, u)[None]
    h = mD @ Minv @ np.transpose(mD, (0, 2, 1))
    return 0.5 * (h + np.transpose(h, (0, 2, 1)))


def score_batch(M):
    """Vectorised Addendum-A score4 for U_e = 1, type-I: returns (chi2_4 min, D4 at that labelling, D4 min)."""
    w, V = np.linalg.eigh(M)
    mn = np.abs(w)
    n = M.shape[0]
    Aab = np.abs(V)[:, RP[:, None, :, None], RP[None, :, None, :]].reshape(n * 36, 3, 3)
    X = ff.angles_vec(Aab).reshape(n, 36, 3)
    Mm = mn[:, RP]  # (n, 6, 3) col perm j -> labelled masses
    cbest = np.full(n, np.inf)
    dat = np.full(n, np.inf)
    dbest = np.full(n, np.inf)
    for lab in ff.ROWLABS:
        io = lab.endswith("IO")
        cons = (Mm[..., 0] < Mm[..., 1]) & ((Mm[..., 2] < Mm[..., 0]) if io else (Mm[..., 2] > Mm[..., 1]))
        den = np.abs(Mm[..., 2] ** 2 - (Mm[..., 1] ** 2 if io else Mm[..., 0] ** 2))
        with np.errstate(divide="ignore", invalid="ignore"):
            R = np.where(den > 0, (Mm[..., 1] ** 2 - Mm[..., 0] ** 2) / den, np.inf)
        bR, sR = sm.ROWS[lab]["R"]
        Da, ca = ff.dist_chi2(X, lab)  # (n, 36)
        eR = np.tile(np.maximum(np.abs(R - bR) - 3 * sR, 0.0) / sR, (1, 6))
        mask = np.tile(cons, (1, 6))  # index i*6 + j -> cons[j]; all 6 rows allowed (U_e = 1)
        D4 = np.where(mask, np.maximum(Da, eR), np.inf)
        c4 = np.where(mask, ca + np.tile(((R - bR) / sR) ** 2, (1, 6)), np.inf)
        ic = np.argmin(c4, axis=1)
        cm = c4[np.arange(n), ic]
        better = cm < cbest
        cbest = np.where(better, cm, cbest)
        dat = np.where(better, D4[np.arange(n), ic], dat)
        dbest = np.minimum(dbest, D4.min(axis=1))
    return cbest, dat, dbest


def search(model, rng):
    """Addendum-A chi2_4 search: 501 x 301 grid, then Nelder-Mead from the grid best + 64 uniform starts."""
    A, B, u = model
    RR, TT = np.meshgrid(RG, TG, indexing="ij")
    rr, tt = RR.ravel(), TT.ravel()
    cg = np.empty(rr.size)
    dmin_grid = np.inf
    for s in range(0, rr.size, 20000):
        c, _, dm = score_batch(m_nu(A, B, u, rr[s:s + 20000], tt[s:s + 20000]))
        cg[s:s + 20000] = c
        dmin_grid = min(dmin_grid, dm.min())
    ig = int(np.argmin(cg))
    best_c, best_p = cg[ig], np.array([rr[ig], tt[ig]])

    def f(p):
        if np.any(p < LO) or np.any(p > HI):
            return 1e30
        v = score_batch(m_nu(A, B, u, p[0], p[1]))[0][0]
        return v if np.isfinite(v) else 1e30
    starts = [best_p.copy()] + [LO + (HI - LO) * rng.random(2) for _ in range(NSTART)]
    for x0 in starts:
        res = optimize.minimize(f, x0, method="Nelder-Mead",
                                options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
        if res.fun < best_c:
            best_c, best_p = res.fun, res.x
    c, d_at, _ = score_batch(m_nu(A, B, u, best_p[0], best_p[1]))
    return dict(c=float(c[0]), D4=float(d_at[0]), p=best_p, cgrid=float(cg[ig]), ngrid_tau=int((cg <= TAU).sum()),
                dmin_grid=float(dmin_grid))


# ---------------------------------------------------------------- null draws
def rand_B(rng):
    b = rng.normal(size=3)
    B = np.zeros((3, 3))
    B[0, 1], B[0, 2], B[1, 2] = b
    B = B + B.T
    return B / np.linalg.norm(B)


def rand_u(rng):
    v = rng.normal(size=3)
    return v / np.linalg.norm(v)


def draw(kind, rng):
    if kind == "A":
        G = rng.normal(size=(3, 3))
        A = 0.5 * (G + G.T)
        A *= np.linalg.norm(DF) / np.linalg.norm(A)
    else:
        A = DF.copy()
    return A, rand_B(rng), rand_u(rng)


def worker(args):
    kind, idx, ss = args
    rd, rs = (np.random.default_rng(s) for s in ss.spawn(2))
    model = draw(kind, rd)
    out = search(model, rs)
    out.update(kind=kind, idx=idx)
    return out


def survivor_model():
    Hst, _ = sm.c7_direction(ff.KAPPA)
    return DF.copy(), np.real(Hst), np.array([0.0, 0.0, 1.0])


# ---------------------------------------------------------------- gates
def gates(procs):
    print("=== GATES ===")
    surv = survivor_model()
    A, B, u = surv
    # G0 end-to-end ground truth: m_nu = U diag(m) U^T from the NuFIT bfp (delta = 0), rows/cols scrambled
    ok = True
    rng = np.random.default_rng(SEED["G1"])
    for lab in ff.ROWLABS:
        r = sm.ROWS[lab]
        U0 = np.real(tc.pdg_U(*ff.BOX[lab][0]))
        m = (np.array([0.0, math.sqrt(r["dm21"]), math.sqrt(r["dm3"])]) if lab.endswith("NO") else
             np.array([math.sqrt(r["dm3"] - r["dm21"]), math.sqrt(r["dm3"]), 0.0]))
        for _ in range(10):
            pr, pc = RP[rng.integers(6)], RP[rng.integers(6)]
            Us = U0[pr][:, pc]
            M = Us @ np.diag(m[pc] * (1 + 1e-9 * np.arange(3))) @ Us.T
            c, d, _ = score_batch(M[None])
            ok &= c[0] < 1e-6 and d[0] == 0
    gate("G0 scrambled NuFIT-bfp m_nu through eigh + vectorised scorer: chi2_4 ~ 0, D4 = 0 (NO, IO)", ok)
    # G1 vectorised scorer == fixforward_check.score4 (per-point) on random points of survivor + null models
    dev, nchk = 0.0, 0
    models = [surv] + [draw(k, rng) for k in ("A", "B") for _ in range(5)]
    for (A_, B_, u_) in models:
        for _ in range(40):
            p = LO + (HI - LO) * rng.random(2)
            M = m_nu(A_, B_, u_, p[0], p[1])
            c, d_at, dmin = score_batch(M)
            w, V = np.linalg.eigh(M[0])
            sD, sc = fc.score4(dict(U=V, me=None, mn=np.abs(w), ok=True))
            for a_, b_ in ((c[0], sc["c"]), (dmin[0], sD["D"])):
                if np.isfinite(a_) or np.isfinite(b_):
                    dev = max(dev, abs(a_ - b_) / max(1.0, abs(b_)))
            nchk += 1
    gate("G1 vectorised score == fixforward_check.score4 (chi2_4 min, D4 min)", dev < 1e-9,
         f"max rel dev {dev:.2e} over {nchk} points")
    # G2 survivor point reproduced
    c, d_at, _ = score_batch(m_nu(A, B, u, *SURV_P))
    gate("G2 survivor (2.7217475, 1.9408967): chi2_4 = 2.04288 (6 sig. printed), D4 = 0",
         abs(c[0] - TAU) < 5e-5 and d_at[0] == 0, f"chi2_4 {c[0]:.8g}, D4 {d_at[0]:.3g}")
    # G3 the search, run on the survivor family itself from scratch, rediscovers chi2_4 <= TAU
    seqs = np.random.SeedSequence(SEED["G3"]).spawn(8)
    t0 = time.time()
    with Pool(procs) as pool:
        res = pool.map(_g3, [(s,) for s in seqs])
    found = sum(rr["c"] <= TAU + 5e-5 for rr in res)
    print(f"  G3 runs (8 seeds): min chi2_4 {[round(rr['c'], 6) for rr in res]}; grid best {res[0]['cgrid']:.6g}; "
          f"grid points <= tau {res[0]['ngrid_tau']}; wall {time.time() - t0:.1f} s")
    gate("G3 search rediscovers the survivor (chi2_4 <= 2.04288 + 5e-5) in >= 1 of 8 seeds", found >= 1,
         f"{found}/8")
    return found / 8.0


def _g3(args):
    (ss,) = args
    return search(survivor_model(), np.random.default_rng(ss))


# ---------------------------------------------------------------- main
def wilson(k, n, z=1.959964):
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, c - h), min(1.0, c + h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gates-only", action="store_true")
    ap.add_argument("--n", type=int, default=0)
    ap.add_argument("--procs", type=int, default=8)
    a = ap.parse_args()
    print("# EVERY CONFIGURATION BELOW IS A MODIFICATION, NOT CANON. flavor-survivor-null (#25).")
    print(f"tau = {TAU}; grid {RG.size} x {TG.size}; Nelder-Mead starts {NSTART} + grid best; seeds {SEED}")
    g3 = gates(a.procs)
    if FAILS:
        print(f"GATE FAILURES {FAILS}: stop")
        return 1
    if a.gates_only:
        return 0
    allres = {}
    for kind in ("A", "B"):
        t0 = time.time()
        seqs = np.random.SeedSequence(SEED[kind]).spawn(a.n)
        with Pool(a.procs) as pool:
            res = pool.map(worker, [(kind, i, s) for i, s in enumerate(seqs)], chunksize=1)
        allres[kind] = res
        c = np.array([rr["c"] for rr in res])
        d = np.array([rr["D4"] for rr in res])
        k1 = int((c <= TAU).sum())
        k2 = int(((c <= TAU) & (d <= 0)).sum())
        k3 = int((c <= TAU + 4).sum())
        print(f"\n=== NULL {kind}: N = {a.n}, wall {time.time() - t0:.1f} s ===")
        q = np.quantile(c, [0, 0.01, 0.05, 0.25, 0.5])
        print(f"  min chi2_4 quantiles (0/1/5/25/50%): {np.round(q, 4)}")
        for name, k in (("chi2_4 <= tau (primary)", k1), ("chi2_4 <= tau and D4 = 0", k2),
                        ("chi2_4 <= tau + 4", k3)):
            lo, hi = wilson(k, a.n)
            print(f"  {name}: {k}/{a.n} = {k / a.n:.4g}  Wilson 95% [{lo:.4g}, {hi:.4g}]")
        print(f"  models with any grid point chi2_4 <= tau: {sum(rr['ngrid_tau'] > 0 for rr in res)}")
        hits = sorted((rr for rr in res if rr["c"] <= TAU), key=lambda rr: rr["c"])
        for rr in hits[:20]:
            print(f"    hit idx {rr['idx']}: chi2_4 {rr['c']:.6g} D4 {rr['D4']:.3g} at ({rr['p'][0]:.6g}, "
                  f"{rr['p'][1]:.6g}); grid best {rr['cgrid']:.5g}")
        f = k1 / a.n
        lo, hi = wilson(k1, a.n)
        for T in (11, 14, 39):
            pf = [1 - (1 - x) ** T for x in (f, lo, hi)]
            print(f"  family-wise p = 1 - (1 - f)^{T}: {pf[0]:.4g}  [{pf[1]:.4g}, {pf[2]:.4g}]")
        # search-efficiency correction: the search finds the survivor in a fraction g3 of seeds
        print(f"  (G3 rediscovery rate of this search on the survivor: {g3:.3g})")
    ks = stats.ks_2samp([rr["c"] for rr in allres["A"]], [rr["c"] for rr in allres["B"]])
    print(f"\nKS null A vs null B min chi2_4: stat {ks.statistic:.4g}, p {ks.pvalue:.4g}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
