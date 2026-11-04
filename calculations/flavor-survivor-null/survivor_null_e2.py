"""flavor-survivor-null, E2 extension (#25, R1): the same null test for the E2 survivor P4c-e1-E2 (chi2_4 2.42008).

EVERY CONFIGURATION HERE IS A MODIFICATION, NOT CANON.

E2 reading (flavor-sector-modifications FIXFORWARD.md, obj 18): H_nu = N(y) = m_D (1 - y u u^T) m_D^T is a mass^2
matrix; masses = sqrt(eig H_nu); points where H_nu has an eigenvalue < -1e-12 max|eig| are disqualified (chi2_4 = inf).
Same eigenvectors as type-I, so the angles are the same; only the masses (hence R) and the PSD mask differ.

Reuse, no copies: survivor_null.py's model, draws, seeds, grid and search are imported. Its type-I scorer is reused by
feeding it V diag(sqrt w) V^T (eigenvectors of N, eigenvalues sqrt w), then applying the PSD mask. survivor_null's
module-level score_batch and TAU are rebound to the E2 versions so its search() runs the E2 score (also in workers,
which re-import this module). Pre-registration: README.md "Addendum E2" (committed before any E2 null number).

usage: survivor_null_e2.py [--gates-only] [--n N] [--procs P] [--search base|strong]
"""
import argparse
import math
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import survivor_null as sn  # noqa: E402

fc, ff, sm, tc = sn.fc, sn.ff, sn.sm, sn.tc
RP = sn.RP
TAU_E2 = 2.42008  # E2 survivor min chi2_4 (flavor-sector-modifications/run-2026-10-24-e2-survivor.txt :17)
SURV_E2 = (-0.1282618571, 0.3296647464)  # (r, t) of that minimum, same capture :17
SEED_E2 = {"G3": 20261024 + 2505, "G1": 20261024 + 2506}  # null A/B draws reuse sn.SEED["A"/"B"] (paired models)
FAILS = []
_score_t1 = sn.score_batch


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}", flush=True)
    if not ok:
        FAILS.append(name)


def psd_mask(w):
    return w.min(axis=1) >= -1e-12 * np.abs(w).max(axis=1)


def score_e2(M):
    """E2 score of a batch of mass^2 matrices: (chi2_4 min, D4 at that labelling, D4 min); inf where not PSD."""
    w, V = np.linalg.eigh(M)
    s = np.sqrt(np.clip(w, 0, None))
    Mp = V @ (s[:, :, None] * np.transpose(V, (0, 2, 1)))
    c, d, dm = _score_t1(0.5 * (Mp + np.transpose(Mp, (0, 2, 1))))
    ok = psd_mask(w)
    return np.where(ok, c, np.inf), np.where(ok, d, np.inf), np.where(ok, dm, np.inf)


sn.score_batch = score_e2
sn.TAU = TAU_E2


# Strong E2 search (--search strong): the PSD domain only (t <= asinh 1, Sylvester gate E4), a 501 x 301 grid on it,
# then Nelder-Mead from the KLOC lowest grid local minima (8-neighbour) + NSTART uniform random starts in that domain.
TG_PSD = np.linspace(-math.asinh(1000), math.asinh(1.0), 301)
LO_S, HI_S = np.array([sn.RG[0], TG_PSD[0]]), np.array([sn.RG[-1], TG_PSD[-1]])
KLOC = 64
MODE = {"search": "base"}


def search_strong(model, rng):
    from scipy import optimize
    A, B, u = model
    RR, TT = np.meshgrid(sn.RG, TG_PSD, indexing="ij")
    rr, tt = RR.ravel(), TT.ravel()
    cg = np.empty(rr.size)
    for s in range(0, rr.size, 20000):
        cg[s:s + 20000] = score_e2(sn.m_nu(A, B, u, rr[s:s + 20000], tt[s:s + 20000]))[0]
    G = np.where(np.isfinite(cg), cg, 1e30).reshape(RR.shape)
    P = np.pad(G, 1, constant_values=np.inf)
    nb = np.stack([P[1 + di:P.shape[0] - 1 + di, 1 + dj:P.shape[1] - 1 + dj]
                   for di in (-1, 0, 1) for dj in (-1, 0, 1) if (di, dj) != (0, 0)])
    loc = np.flatnonzero(((G <= nb.min(axis=0)) & (G < 1e29)).ravel())
    loc = loc[np.argsort(cg[loc])][:KLOC]
    ig = int(np.argmin(np.where(np.isfinite(cg), cg, np.inf)))
    best_c, best_p = cg[ig], np.array([rr[ig], tt[ig]])

    def f(p):
        if np.any(p < LO_S) or np.any(p > HI_S):
            return 1e30
        v = score_e2(sn.m_nu(A, B, u, p[0], p[1]))[0][0]
        return v if np.isfinite(v) else 1e30
    starts = [np.array([rr[i], tt[i]]) for i in loc] + [LO_S + (HI_S - LO_S) * rng.random(2) for _ in range(sn.NSTART)]
    for x0 in starts:
        res = optimize.minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
        if res.fun < best_c:
            best_c, best_p = res.fun, res.x
    c, d_at, _ = score_e2(sn.m_nu(A, B, u, best_p[0], best_p[1]))
    return dict(c=float(c[0]), D4=float(d_at[0]), p=best_p, cgrid=float(cg[ig]), ngrid_tau=int((cg <= TAU_E2).sum()),
                nloc=int(loc.size))


def run_search(model, rng, mode):
    return search_strong(model, rng) if mode == "strong" else sn.search(model, rng)


def worker(args):
    kind, idx, ss, mode = args
    rd, rs = (np.random.default_rng(s) for s in ss.spawn(2))
    out = run_search(sn.draw(kind, rd), rs, mode)
    out.update(kind=kind, idx=idx)
    return out


def _g3(args):
    ss, mode = args
    return run_search(sn.survivor_model(), np.random.default_rng(ss), mode)


def gates(procs, mode):
    print("=== GATES (E2) ===")
    surv = sn.survivor_model()
    rng = np.random.default_rng(SEED_E2["G1"])
    # E0 ground truth: H = U diag(m^2) U^T from the NuFIT bfp (delta = 0), rows/cols scrambled -> chi2_4 ~ 0, D4 = 0
    ok = True
    for lab in ff.ROWLABS:
        r = sm.ROWS[lab]
        U0 = np.real(tc.pdg_U(*ff.BOX[lab][0]))
        m = (np.array([0.0, math.sqrt(r["dm21"]), math.sqrt(r["dm3"])]) if lab.endswith("NO") else
             np.array([math.sqrt(r["dm3"] - r["dm21"]), math.sqrt(r["dm3"]), 0.0]))
        for _ in range(10):
            pr, pc = RP[rng.integers(6)], RP[rng.integers(6)]
            Us = U0[pr][:, pc]
            mm = m[pc] * (1 + 1e-9 * np.arange(3))
            c, d, _ = score_e2((Us @ np.diag(mm ** 2) @ Us.T)[None])
            ok &= c[0] < 1e-6 and d[0] == 0
    gate("E0 scrambled NuFIT-bfp mass^2 matrix through the E2 scorer: chi2_4 ~ 0, D4 = 0 (NO, IO)", ok)
    # E1 E2 scorer == fixforward_check.score4 with the E2 output dict (U = eigvecs, mn = sqrt(clip w), ok = PSD)
    dev, nchk, nmis, nphys = 0.0, 0, 0, 0
    models = [surv] + [sn.draw(k, rng) for k in ("A", "B") for _ in range(5)]
    for (A_, B_, u_) in models:
        for _ in range(40):
            p = sn.LO + (sn.HI - sn.LO) * rng.random(2)
            M = sn.m_nu(A_, B_, u_, p[0], p[1])
            c, d_at, dmin = score_e2(M)
            w, V = np.linalg.eigh(M[0])
            okp = bool(w.min() >= -1e-12 * np.abs(w).max())
            sD, sc = fc.score4(dict(U=V, me=None, mn=np.sqrt(np.clip(w, 0, None)), ok=okp))
            nphys += okp
            nmis += np.isfinite(c[0]) != np.isfinite(sc["c"])
            for a_, b_ in ((c[0], sc["c"]), (dmin[0], sD["D"])):
                if np.isfinite(a_) and np.isfinite(b_):
                    dev = max(dev, abs(a_ - b_) / max(1.0, abs(b_)))
            nchk += 1
    gate("E1 E2 scorer == fixforward_check.score4 (E2 output dict): chi2_4 min, D4 min, finiteness", dev < 1e-9 and
         nmis == 0, f"max rel dev {dev:.2e}, finiteness mismatches {nmis}, over {nchk} points ({nphys} PSD)")
    # E2 the E2 survivor point
    c, d_at, _ = score_e2(sn.m_nu(*surv, *SURV_E2))
    gate("E2 E2 survivor (-0.1282618571, 0.3296647464): chi2_4 = 2.42008 (6 sig. printed), D4 = 0",
         abs(c[0] - TAU_E2) < 5e-5 and d_at[0] == 0, f"chi2_4 {c[0]:.8g}, D4 {d_at[0]:.3g}")
    # E4 Sylvester: for invertible m_D, N(y) PSD <=> y = sinh t <= 1 (checked on the random points, |y - 1| > 1e-6)
    mis, n4 = 0, 0
    for (A_, B_, u_) in models:
        p = sn.LO + (sn.HI - sn.LO) * rng.random((200, 2))
        y = np.sinh(p[:, 1])
        w = np.linalg.eigvalsh(sn.m_nu(A_, B_, u_, p[:, 0], p[:, 1]))
        keep = np.abs(y - 1) > 1e-6
        mis += int(((psd_mask(w) != (y <= 1)) & keep).sum())
        n4 += int(keep.sum())
    gate("E4 PSD <=> y <= 1 (Sylvester) on random points of survivor + null models", mis == 0,
         f"mismatches {mis} of {n4}")
    # E3 the search, run on the survivor family from scratch under E2, rediscovers chi2_4 <= TAU_E2
    seqs = np.random.SeedSequence(SEED_E2["G3"]).spawn(8)
    t0 = time.time()
    with Pool(procs) as pool:
        res = pool.map(_g3, [(s, mode) for s in seqs])
    found = sum(rr["c"] <= TAU_E2 + 5e-5 for rr in res)
    print(f"  E3 runs (8 seeds): min chi2_4 {[round(rr['c'], 6) for rr in res]}; at {[tuple(np.round(rr['p'], 5)) for rr in res]}; "
          f"grid best {res[0]['cgrid']:.6g}; grid points <= tau {res[0]['ngrid_tau']}; wall {time.time() - t0:.1f} s")
    gate("E3 search rediscovers the E2 survivor (chi2_4 <= 2.42008 + 5e-5) in >= 1 of 8 seeds", found >= 1,
         f"{found}/8")
    return found / 8.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gates-only", action="store_true")
    ap.add_argument("--n", type=int, default=0)
    ap.add_argument("--procs", type=int, default=8)
    ap.add_argument("--search", choices=("base", "strong"), default="base")
    a = ap.parse_args()
    print("# EVERY CONFIGURATION BELOW IS A MODIFICATION, NOT CANON. flavor-survivor-null E2 extension (#25).")
    print(f"tau_E2 = {TAU_E2}; grid {sn.RG.size} x {sn.TG.size}; Nelder-Mead starts {sn.NSTART} + grid best; "
          f"null seeds {{'A': {sn.SEED['A']}, 'B': {sn.SEED['B']}}} (same models as the type-I run); gate seeds {SEED_E2}")
    print(f"search: {a.search}" + (f" (PSD domain t <= asinh 1, grid {sn.RG.size} x {TG_PSD.size}, NM from {KLOC} lowest "
          f"grid local minima + {sn.NSTART} random starts)" if a.search == "strong" else " (survivor_null.search as is)"))
    g3 = gates(a.procs, a.search)
    if a.search == "strong":
        gate("E3-strong calibration: rediscovery in >= 6 of 8 seeds (Addendum E2)", g3 >= 6 / 8, f"{g3 * 8:.0f}/8")
    if FAILS:
        print(f"GATE FAILURES {FAILS}: stop")
        return 1
    if a.gates_only:
        return 0
    allres = {}
    for kind in ("A", "B"):
        t0 = time.time()
        seqs = np.random.SeedSequence(sn.SEED[kind]).spawn(a.n)
        with Pool(a.procs) as pool:
            res = pool.map(worker, [(kind, i, s, a.search) for i, s in enumerate(seqs)], chunksize=1)
        allres[kind] = res
        c = np.array([rr["c"] for rr in res])
        d = np.array([rr["D4"] for rr in res])
        k1 = int((c <= TAU_E2).sum())
        k2 = int(((c <= TAU_E2) & (d <= 0)).sum())
        k3 = int((c <= TAU_E2 + 4).sum())
        print(f"\n=== NULL {kind} (E2): N = {a.n}, wall {time.time() - t0:.1f} s ===")
        print(f"  models with a finite (PSD) search minimum: {int(np.isfinite(c).sum())}")
        q = np.quantile(c, [0, 0.01, 0.05, 0.25, 0.5])
        print(f"  min chi2_4 quantiles (0/1/5/25/50%): {np.round(q, 4)}")
        for name, k in (("chi2_4 <= tau_E2 (primary)", k1), ("chi2_4 <= tau_E2 and D4 = 0", k2),
                        ("chi2_4 <= tau_E2 + 4", k3)):
            lo, hi = sn.wilson(k, a.n)
            print(f"  {name}: {k}/{a.n} = {k / a.n:.4g}  Wilson 95% [{lo:.4g}, {hi:.4g}]")
        print(f"  models with any grid point chi2_4 <= tau_E2: {sum(rr['ngrid_tau'] > 0 for rr in res)}")
        hits = sorted((rr for rr in res if rr["c"] <= TAU_E2), key=lambda rr: rr["c"])
        for rr in hits[:20]:
            print(f"    hit idx {rr['idx']}: chi2_4 {rr['c']:.6g} D4 {rr['D4']:.3g} at ({rr['p'][0]:.6g}, "
                  f"{rr['p'][1]:.6g}); grid best {rr['cgrid']:.5g}")
        f = k1 / a.n
        lo, hi = sn.wilson(k1, a.n)
        for T in (11, 14, 39):
            pf = [1 - (1 - x) ** T for x in (f, lo, hi)]
            print(f"  family-wise p = 1 - (1 - f)^{T}: {pf[0]:.4g}  [{pf[1]:.4g}, {pf[2]:.4g}]")
        print(f"  (E3 rediscovery rate of this search on the E2 survivor: {g3:.3g})")
    ks = stats.ks_2samp([rr["c"] for rr in allres["A"]], [rr["c"] for rr in allres["B"]])
    print(f"\nKS null A vs null B min chi2_4 (E2): stat {ks.statistic:.4g}, p {ks.pvalue:.4g}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
