"""flavor-sector-modifications: survivor P4c-e1-T1 island + predictions (#24, R1). Pre-registration: SURVIVOR.md.

MODIFICATION, NOT CANON: M5 x C7, heavy state pinned on |5>, U_e = 1, type-I reading (unruled), e-row labelling
unruled. Imports fixforward_modifications.py / fixforward_check.py (configs, scorer); no copies.

Context: flavor points {1, 2, 5}, D_F(kappa) (Z_360 founding instance of the flavor triple, spectral-triple.md sec 1).
P_n is a rank-one flavor-point projector, not a divisor/sector projector.
"""
import math
import os
import sys

import numpy as np
from scipy import ndimage, optimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fixforward_check as fc  # noqa: E402
import fixforward_modifications as ff  # noqa: E402

sm, tc = ff.sm, ff.tc
RP = ff.RP
RNG = np.random.default_rng(20261024 + 24)
TAG = "F-P4c-e1-T1"
NPT = 2  # pin on |5>
P0 = (2.7217475, 1.9408967)  # captured best (run-2026-10-24-fixforward-check.txt)
FAILS = []
COSMO = os.path.join(HERE, "data", "cosmology_bounds.csv")


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


def build(k):
    """Survivor configuration at kappa = k (C7 direction recomputed at k)."""
    ff.DF = tc.D_F(k)  # module global read by the configuration closures at call time
    Hst = sm.c7_direction(k)[0]
    C = ff.mk_configs(np.real(Hst), 0.25, {"NO": 0.4, "IO": 0.99}, Hst, {"NO": Hst, "IO": Hst})
    return C[TAG], np.real(Hst)


def score(cfg, r, t):
    return fc.score4(cfg.fn(r, t))  # (min-D4 dict, min-chi2_4 dict)


def delta_rows():
    out = {}
    for row in tc.read_csv(tc.NUFIT):
        lab = f"{row['variant'].split()[0]} {row['ordering']}"
        out[lab] = tuple(sm.num(row[f"delta_{k}"]) for k in ("bfp", "p1s", "m1s", "3s_lo", "3s_hi"))
    return out


DROWS = delta_rows()


def delta_score(d, lab):
    b, p, m, lo, hi = DROWS[lab]
    m = abs(m)
    inside3 = lo <= d <= hi or lo <= d + 360 <= hi
    x = ((d - b + 180) % 360) - 180
    pull = x / (p if x > 0 else m)
    inside1 = -m <= x <= p
    return inside1, inside3, pull


def predictions(cfg, Hr, r, t, il, lab):
    """Absolute masses and unfit outputs at (r, t) under labelling il vs row lab."""
    y = math.sinh(t)
    mD = ff.DF + r * Hr
    N = ff.N_mat(mD, NPT, y)
    w, V = np.linalg.eigh(N)
    ri, ci = RP[il // 6], RP[il % 6]
    U = V[ri, :][:, ci]
    lam = w[ci]
    m = np.abs(lam)
    row = sm.ROWS[lab]
    io = lab.endswith("IO")
    den = abs(m[2] ** 2 - (m[1] ** 2 if io else m[0] ** 2))
    s = math.sqrt(row["dm3"] / den)
    mp = s * m
    Ue = U[0, :]
    mbeta = math.sqrt(float(np.sum(np.abs(Ue) ** 2 * mp**2)))
    mbb = s * abs(complex(np.sum(Ue**2 * lam)))
    mee = s * abs(N[ri[0], ri[0]])
    t12, t13, t23, d = sm.pmns_angles(U.astype(complex))
    return dict(m=mp, sum=float(mp.sum()), mbeta=mbeta, mbb=mbb, mee=mee, t23=t23, delta=d, signs=np.sign(lam),
                dm21=float(mp[1] ** 2 - mp[0] ** 2), lab=lab, il=il, s=s, angles=(t12, t13, t23))


def obs_fixed(cfg, r, y, il, lab):
    out = cfg.fn(r, math.asinh(y))
    A = np.abs(out["U"])[RP[il // 6], :][:, RP[il % 6]]
    x = ff.angles_vec(A[None])[0]
    m = out["mn"][RP[il % 6]]
    io = lab.endswith("IO")
    R = (m[1] ** 2 - m[0] ** 2) / abs(m[2] ** 2 - (m[1] ** 2 if io else m[0] ** 2))
    return np.array([x[0], x[1], x[2], R])


def island_map(fun, center, hw0, n=401, maxdbl=8, thr=None):
    """fun(r, t) -> (chi2, D). Regions A = chi2 <= thr, B = D <= 0; double half-widths until neither touches edge."""
    hw = np.array(hw0, float)
    for it in range(maxdbl + 1):
        g1 = np.linspace(center[0] - hw[0], center[0] + hw[0], n)
        g2 = np.linspace(center[1] - hw[1], center[1] + hw[1], n)
        C = np.empty((n, n))
        Dm = np.empty((n, n))
        for i, a in enumerate(g1):
            for j, b in enumerate(g2):
                C[i, j], Dm[i, j] = fun(a, b)
        A = C <= thr
        B = Dm <= 0
        edge = lambda M: M[0, :].any() or M[-1, :].any() or M[:, 0].any() or M[:, -1].any()
        if not (edge(A) or edge(B)) or it == maxdbl:
            return dict(g1=g1, g2=g2, C=C, D=Dm, A=A, B=B, hw=hw, doublings=it, edge=edge(A) or edge(B))
        hw = hw * 2


def region_stats(mp, M):
    dr, dt = mp["g1"][1] - mp["g1"][0], mp["g2"][1] - mp["g2"][0]
    cnt = int(M.sum())
    if cnt == 0:
        return dict(count=0, area_rt=0.0, area_ry=0.0, ncomp=0)
    cosh = np.cosh(mp["g2"])[None, :] * np.ones_like(M, float)
    ii, jj = np.nonzero(M)
    _, ncomp = ndimage.label(M)
    return dict(count=cnt, area_rt=cnt * dr * dt, area_ry=float(np.sum(cosh[M])) * dr * dt, ncomp=int(ncomp),
                r=(mp["g1"][ii.min()], mp["g1"][ii.max()]), t=(mp["g2"][jj.min()], mp["g2"][jj.max()]))


def refine(cfg, p0, key=1, field="c", extra_starts=None):
    def f(p):
        v = score(cfg, *p)[key][field]
        return v if np.isfinite(v) else 1e30
    best = None
    for x0 in [np.array(p0)] + (extra_starts or []):
        rr = optimize.minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-11, "fatol": 1e-13, "maxiter": 6000})
        if best is None or rr.fun < best.fun:
            best = rr
    return best


def kappa_def():
    m = {}
    for row in tc.read_csv(tc.MASSES):
        if row["scale"] == "MZ" and row["name"] in ("mmu", "mtau"):
            m[row["name"]] = (float(row["value"]), float(row["sigma"]))
    (a, sa), (b, sb) = m["mmu"], m["mtau"]
    k = math.sqrt(a / b)
    srel = math.hypot(sa / a, sb / b)
    return k, k * 0.5 * srel, srel


def fmt_pred(p):
    return (f"masses {np.round(p['m'], 6)} eV (signs {p['signs'].astype(int)}); Sigma m {p['sum']:.6f} eV; "
            f"m_beta {p['mbeta']:.6f} eV; m_bb {p['mbb']:.6f} eV (= s|m_ee| {p['mee']:.6f}); "
            f"dm21 {p['dm21']:.5e} eV^2; theta23 {p['t23']:.4f} deg; delta {p['delta']:.2f} deg; ordering {p['lab']}")


def main():
    print("# MODIFICATION, NOT CANON: survivor P4c-e1-T1 (M5xC7, pin |5>, U_e = 1, type-I reading). #24.")
    cosmo = tc.read_csv(COSMO)
    print("cosmology bounds (data, not canon):")
    for c in cosmo:
        print(f"  {c['source']} arXiv:{c['arxiv']} {c['model']} ({c['datasets']}), {c['cl']}%: "
              f"Sigma m_nu < {c['sum_mnu_max_eV']} eV")
    for lab in ("IC24 NO", "IC24 IO"):
        print(f"  NuFIT 6.0 {lab} delta (bfp, +1s, -1s, 3s lo, 3s hi) = {DROWS[lab]}  [Table 1 ranges, NOT the profile]")
    cfg, Hr = build(0.24)
    print("=== GATES ===")
    # S1
    sD, sc = score(cfg, *P0)
    ok = abs(sc["c"] - 2.04288) < 1e-4 and np.allclose(sc["x"], [33.9394, 8.5977, 42.2533], atol=1e-4) \
        and abs(sc["R"] - 0.030039) < 1e-4
    gate("S1 captured survivor reproduced", ok, f"chi2_4 {sc['c']:.6g}, angles {np.round(sc['x'], 4)}, R {sc['R']:.6g}, "
                                             f"{ff.lab_name(sc['il'])} vs {sc['lab']}")
    # S2
    row = sm.ROWS["IC24 NO"]
    b = ff.BOX["IC24 NO"][0]
    U0 = tc.pdg_U(*b)
    m0 = np.array([0.0, math.sqrt(row["dm21"]), math.sqrt(row["dm3"])])
    lam0 = m0 * np.array([1, -1, 1])
    den = m0[2] ** 2 - m0[0] ** 2
    s0 = math.sqrt(row["dm3"] / den)
    s12, c12 = math.sin(math.radians(b[0])), math.cos(math.radians(b[0]))
    s13, c13 = math.sin(math.radians(b[1])), math.cos(math.radians(b[1]))
    mbb_cf = abs(c12**2 * c13**2 * 0 - s12**2 * c13**2 * m0[1] + s13**2 * m0[2])
    mb_cf = math.sqrt(s12**2 * c13**2 * m0[1] ** 2 + s13**2 * m0[2] ** 2)
    mbb = s0 * abs(np.sum(U0[0] ** 2 * lam0))
    mb = s0 * math.sqrt(np.sum(U0[0] ** 2 * m0**2))
    gate("S2 m_bb, m_beta, scale on hand-built NO case", abs(mbb - mbb_cf) < 1e-15 and abs(mb - mb_cf) < 1e-15
         and abs(s0 - 1) < 1e-12, f"m_bb {mbb:.6e} vs {mbb_cf:.6e}; m_beta {mb:.6e} vs {mb_cf:.6e}; s {s0}")
    # S3
    x0 = np.array([0.3, -0.2])
    Aq = np.array([[400.0, 120.0], [120.0, 90.0]])
    mp = island_map(lambda a, bb: ((np.array([a, bb]) - x0) @ Aq @ (np.array([a, bb]) - x0),) * 2,
                    x0, (0.02, 0.02), thr=4.0)
    st = region_stats(mp, mp["A"])
    exact = 4 * math.pi / math.sqrt(np.linalg.det(Aq))
    gate("S3 area estimator on a known ellipse (chi2 <= 4)", abs(st["area_rt"] / exact - 1) < 0.01,
         f"grid area {st['area_rt']:.6g} vs 4pi/sqrt(det A) {exact:.6g} ({mp['doublings']} doublings)")
    # S4
    d0 = sm.pmns_angles(tc.pdg_U(33.0, 8.5, 43.0).astype(complex))[3]
    Upi = ff.pdg_Ud(33.0, 8.5, 43.0, math.pi)
    dpi = sm.pmns_angles(Upi)[3]
    gate("S4 delta reader: real PDG U at delta 0 and pi", (abs(d0) < 1e-6 or abs(d0 - 360) < 1e-6)
         and abs(dpi - 180) < 1e-6, f"delta {d0:.6g}, {dpi:.6g}")
    # S5
    pr = predictions(cfg, Hr, *P0, sc["il"], sc["lab"])
    gate("S5 m_bb = s|sum U_ei^2 lambda_i| = s|(m_nu)_ee| (U_e = 1)", abs(pr["mbb"] - pr["mee"]) < 1e-12 * max(pr["mee"], 1e-30),
         f"{pr['mbb']:.12e} vs {pr['mee']:.12e}")
    if FAILS:
        print(f"GATE FAILURES {FAILS}: stopping.")
        return 1

    print("\n=== BEST POINT (kappa = 0.24) ===")
    rr = refine(cfg, P0)
    pb = tuple(rr.x)
    sD, sc = score(cfg, *pb)
    print(f"refined best (r, t) = ({pb[0]:.10g}, {pb[1]:.10g}); 1/M = y = {math.sinh(pb[1]):.8g}, M = {1 / math.sinh(pb[1]):.8g}; "
          f"chi2_4 {sc['c']:.6g} (dof 2, exact log10 p_loc {ff.log10_sf_exact(sc['c'], 2):.6g}); D4 at this labelling "
          f"{sc['D']:.4g}; {ff.lab_name(sc['il'])} vs {sc['lab']}; angles {np.round(sc['x'], 4)}; R {sc['R']:.6g}")
    pr = predictions(cfg, Hr, *pb, sc["il"], sc["lab"])
    print(f"  predictions: {fmt_pred(pr)}")
    i1, i3, pull = delta_score(pr["delta"], sc["lab"])
    print(f"  delta {pr['delta']:.2f} vs NuFIT 6.0 {sc['lab']} Table 1: inside 1sigma {i1}, inside 3sigma {i3}, "
          f"asymmetric-Gaussian pull {pull:.3f} (NOT the Dchi2 profile)")
    b23 = sm.ROWS[sc["lab"]]["t23"][0]
    print(f"  theta23 octant: {'lower' if pr['t23'] < 45 else 'upper'} ({pr['t23']:.4f} deg); NuFIT {sc['lab']} bfp "
          f"{b23} ({'lower' if b23 < 45 else 'upper'})")
    for c in cosmo:
        print(f"  Sigma m {pr['sum']:.6f} eV vs {c['source']} {c['model']} < {c['sum_mnu_max_eV']} eV: "
              f"{'allowed' if pr['sum'] < float(c['sum_mnu_max_eV']) else 'EXCLUDED'}")
    # BG sensitivity
    y0 = math.sinh(pb[1])
    O0 = obs_fixed(cfg, pb[0], y0, sc["il"], sc["lab"])
    sens = []
    for k, p in enumerate((pb[0], y0)):
        h = 1e-6 * abs(p)
        args_p = [pb[0], y0]
        args_m = [pb[0], y0]
        args_p[k] += h
        args_m[k] -= h
        dO = (obs_fixed(cfg, *args_p, sc["il"], sc["lab"]) - obs_fixed(cfg, *args_m, sc["il"], sc["lab"])) / (2 * h)
        sens.append(np.abs(dO * p / O0))
    sens = np.array(sens)
    print(f"  |dlnO/dlnp| rows p = (r, y), cols O = (t12, t13, t23, R):\n{np.round(sens, 4)}\n  Delta_BG = {sens.max():.6g}")

    print("\n=== ISLAND MAP (kappa = 0.24) ===")
    thr = sc["c"] + 4.0

    def fun(a, bb):
        d, c = score(cfg, a, bb)
        return c["c"], d["D"]
    mp = island_map(fun, pb, (0.05, 0.05), thr=thr)
    print(f"grid 401x401, half-widths {mp['hw']}, doublings {mp['doublings']}, region touches edge {mp['edge']}; "
          f"threshold chi2_4 <= {thr:.6g}")
    dom = 10.0 * 2 * math.asinh(1000)
    for name, M in (("A (chi2_4 <= min + 4)", mp["A"]), ("B (D4 = 0)", mp["B"])):
        st = region_stats(mp, M)
        if st["count"] == 0:
            print(f"  {name}: empty on this grid")
            continue
        print(f"  {name}: cells {st['count']}, components {st['ncomp']}, area (r,t) {st['area_rt']:.6g}, "
              f"area (r,1/M) {st['area_ry']:.6g}, r in [{st['r'][0]:.6g}, {st['r'][1]:.6g}], "
              f"t in [{st['t'][0]:.6g}, {st['t'][1]:.6g}] (1/M in [{math.sinh(st['t'][0]):.6g}, {math.sinh(st['t'][1]):.6g}]); "
              f"area fraction of #21 domain {st['area_rt'] / dom:.4e}")
        ii, jj = np.nonzero(M)
        P = []
        for i, j in zip(ii, jj):
            a, bb = mp["g1"][i], mp["g2"][j]
            d, c = score(cfg, a, bb)
            s_ = d if name.startswith("B") else c
            p_ = predictions(cfg, Hr, a, bb, s_["il"], s_["lab"])
            P.append((p_["sum"], p_["mbeta"], p_["mbb"], p_["t23"], p_["delta"], s_["lab"]))
        arr = np.array([q[:5] for q in P])
        labs = sorted({q[5] for q in P})
        print(f"    over {name}: Sigma m [{arr[:, 0].min():.6f}, {arr[:, 0].max():.6f}] eV; m_beta [{arr[:, 1].min():.6f}, "
              f"{arr[:, 1].max():.6f}]; m_bb [{arr[:, 2].min():.6f}, {arr[:, 2].max():.6f}]; theta23 [{arr[:, 3].min():.4f}, "
              f"{arr[:, 3].max():.4f}]; delta values {sorted(set(np.round(arr[:, 4], 1)))}; orderings {labs}")
        for c in cosmo:
            lim = float(c["sum_mnu_max_eV"])
            print(f"    vs {c['source']} {c['model']} < {lim}: fraction of {name} cells allowed "
                  f"{np.mean(arr[:, 0] < lim):.4g}")

    print("\n=== KAPPA STABILITY ===")
    kd, sk, srel = kappa_def()
    print(f"kappa_def = sqrt(mmu/mtau) at M_Z = {kd:.8f}, sigma_kappa = {sk:.3e} (sigma_rel(mmu/mtau) {srel:.3e}); "
          f"survivor found at kappa = 0.24 ((0.24 - kappa_def)/sigma_kappa = {(0.24 - kd) / sk:.4g})")
    lo, hi = mp["g1"][[0, -1]], mp["g2"][[0, -1]]
    starts = [np.array([RNG.uniform(*lo), RNG.uniform(*hi)]) for _ in range(16)]
    ks = [("0.24", 0.24), ("kappa_def - sigma", kd - sk), ("kappa_def", kd), ("kappa_def + sigma", kd + sk)]
    ks += [(f"0.24{d:+.3f} (sensitivity)", 0.24 + d) for d in (-0.01, -0.005, -0.001, 0.001, 0.005, 0.01)]
    for name, k in ks:
        ck, Hk = build(k)
        d0, c0 = score(ck, *pb)
        rk = refine(ck, pb, extra_starts=starts)
        dk, ckk = score(ck, *rk.x)
        rD = refine(ck, rk.x, key=0, field="D")
        dD, _ = score(ck, *rD.x)
        print(f"  kappa {name} = {k:.8f}: fixed best point chi2_4 {c0['c']:.6g} D4 {d0['D']:.4g}; re-optimised chi2_4 "
              f"{ckk['c']:.6g} at ({rk.x[0]:.8g}, {rk.x[1]:.8g}) [{ckk['lab']}], angles {np.round(ckk['x'], 3)} "
              f"R {ckk['R']:.5g}; min D4 {dD['D']:.4g} at ({rD.x[0]:.8g}, {rD.x[1]:.8g})")
    build(0.24)
    return 0


if __name__ == "__main__":
    sys.exit(main())
