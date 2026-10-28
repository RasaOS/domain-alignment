"""flavor-sector-modifications: validator-2's P4c-e1-E2 PSD point (#21 reopened). Pre-registration: FIXFORWARD.md
Addendum B. MODIFICATION, NOT CANON (M5xC7, pin |5>, U_e = 1, E2 mass^2 reading, e-row labelling unruled).

Imports survivor_island.py, fixforward_check.py, fixforward_modifications.py; no copies.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fixforward_check as fc  # noqa: E402
import survivor_island as si  # noqa: E402

ff, sm, tc = si.ff, si.sm, si.tc
RP = ff.RP
PV = (-0.12825337, 0.32967258)  # validator-2, run-2026-10-24-validate-survivor-2.txt
PT1 = (2.721747463, 1.940896701)  # #24 refined T1 survivor
FAILS = []


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


def configs(k=0.24):
    ff.DF = tc.D_F(k)
    Hst = sm.c7_direction(k)[0]
    C = ff.mk_configs(np.real(Hst), 0.25, {"NO": 0.4, "IO": 0.99}, Hst, {"NO": Hst, "IO": Hst})
    return C, np.real(Hst)


def mbb_range(a):
    s = float(np.sum(a))
    return max(0.0, 2 * float(np.max(a)) - s), s


def pred_e2(Hr, r, t, il, lab):
    y = math.sinh(t)
    N = ff.N_mat(ff.DF + r * Hr, si.NPT, y)
    w, V = np.linalg.eigh(N)
    ri, ci = RP[il // 6], RP[il % 6]
    U = V[ri, :][:, ci]
    m = np.sqrt(np.clip(w[ci], 0, None))
    row = sm.ROWS[lab]
    io = lab.endswith("IO")
    s = math.sqrt(row["dm3"] / abs(m[2] ** 2 - (m[1] ** 2 if io else m[0] ** 2)))
    mp = s * m
    a = np.abs(U[0, :]) ** 2 * mp
    t12, t13, t23, d = sm.pmns_angles(U.astype(complex))
    return dict(m=mp, sum=float(mp.sum()), mbeta=math.sqrt(float(np.sum(np.abs(U[0, :]) ** 2 * mp**2))),
                mbb=mbb_range(a), t23=t23, delta=d, dm21=float(mp[1] ** 2 - mp[0] ** 2), lab=lab, eig=w)


def main():
    print("# MODIFICATION, NOT CANON: P4c-e1-E2 point of validator-2 (#26). FIXFORWARD.md Addendum B.")
    cosmo = tc.read_csv(si.COSMO)
    C, Hr = configs()
    cE2, cT1 = C["F-P4c-e1-E2"], C["F-P4c-e1-T1"]
    print("=== GATES ===")
    _, s1 = fc.score4(cT1.fn(*PT1))
    gate("B1 #24 T1 survivor re-scores", abs(s1["c"] - 2.04288) < 1e-4, f"chi2_4 {s1['c']:.6g}")
    row = sm.ROWS["IC24 NO"]
    b = ff.BOX["IC24 NO"][0]
    U0 = tc.pdg_U(*b)
    m0 = np.array([0.0, math.sqrt(row["dm21"]), math.sqrt(row["dm3"])])
    lo, hi = mbb_range(U0[0] ** 2 * m0)
    s12, c12 = math.sin(math.radians(b[0])), math.cos(math.radians(b[0]))
    s13, c13 = math.sin(math.radians(b[1])), math.cos(math.radians(b[1]))
    cf = abs(-s12**2 * c13**2 * m0[1] + s13**2 * m0[2])  # S2 closed form (signs +, -, +; m1 = 0)
    gate("B2 E2 m_bb range contains the S2 closed-form value (computed; 1e-15 tolerance)",
         lo - 1e-15 <= cf <= hi + 1e-15, f"closed form {cf:.9e}; range [{lo:.9e}, {hi:.9e}]")
    if FAILS:
        print(f"GATE FAILURES {FAILS}: stopping.")
        return 1

    print("\n=== (1) validator point as given ===")
    for name, cfg in (("E2", cE2), ("type-I", cT1)):
        out = cfg.fn(*PV)
        d, c = fc.score4(out)
        w = np.linalg.eigvalsh(ff.N_mat(ff.DF + PV[0] * Hr, si.NPT, math.sinh(PV[1])))
        print(f"  {name}: physical {out['ok']}; eig N {np.round(w, 6)}; min D4 {d['D']:.6g} "
              f"[{ff.lab_name(d['il']) if d['il'] is not None else '-'} vs {d['lab']}]; min chi2_4 {c['c']:.6g} "
              f"[{ff.lab_name(c['il']) if c['il'] is not None else '-'} vs {c['lab']}], angles {np.round(c['x'], 4)}, "
              f"R {c['R']:.6g}")
        # validator's labelling: rows e, mu, tau on |5>, |1>, |2> = raw rows (2, 0, 1)
    out = cE2.fn(*PV)
    X = ff.angles_vec(ff.labelled(np.abs(out["U"])))
    iv = [i for i in range(36) if tuple(int(v) for v in RP[i // 6]) == (2, 0, 1)]
    best = None
    for il in iv:
        m = out["mn"][RP[il % 6]]
        if not (m[0] < m[1] < m[2]):
            continue
        R = (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)
        bR, sR = sm.ROWS["IC24 NO"]["R"]
        _, ca = ff.dist_chi2(X[il][None], "IC24 NO")
        c4 = float(ca[0]) + ((R - bR) / sR) ** 2
        if best is None or c4 < best[0]:
            best = (c4, il, X[il], R)
    print(f"  E2 under the validator's labelling (rows (2, 0, 1), NO): chi2_4 {best[0]:.6g}, angles "
          f"{np.round(best[2], 4)}, R {best[3]:.6g}")

    print("\n=== (2) local refinement (E2) ===")
    rc = si.refine(cE2, PV)
    rD = si.refine(cE2, rc.x, key=0, field="D")
    p = tuple(rc.x)
    d, c = fc.score4(cE2.fn(*p))
    print(f"  min chi2_4 {c['c']:.6g} at (r, t) = ({p[0]:.10g}, {p[1]:.10g}), 1/M {math.sinh(p[1]):.8g}; D4 there "
          f"{c['D']:.4g}; {ff.lab_name(c['il'])} vs {c['lab']}; angles {np.round(c['x'], 4)}; R {c['R']:.6g}; dof 2 exact "
          f"log10 p_loc {ff.log10_sf_exact(c['c'], 2):.6g}; min D4 {fc.score4(cE2.fn(*rD.x))[0]['D']:.4g}")
    pr = pred_e2(Hr, *p, c["il"], c["lab"])
    print(f"  predictions: masses {np.round(pr['m'], 6)} eV; Sigma m {pr['sum']:.6f} eV; m_beta {pr['mbeta']:.6f} eV; "
          f"m_bb in [{pr['mbb'][0]:.6f}, {pr['mbb'][1]:.6f}] eV (no Majorana phases in E2); dm21 {pr['dm21']:.5e} eV^2; "
          f"theta23 {pr['t23']:.4f} ({'lower' if pr['t23'] < 45 else 'upper'}); delta {pr['delta']:.2f}; eig N "
          f"{np.round(pr['eig'], 6)}")
    i1, i3, pull = si.delta_score(pr["delta"], c["lab"])
    print(f"  delta vs NuFIT 6.0 {c['lab']} Table 1: inside 1sigma {i1}, 3sigma {i3}, asym-Gaussian pull {pull:.3f} "
          f"(NOT the profile); NuFIT theta23 bfp {sm.ROWS[c['lab']]['t23'][0]}")
    for cb in cosmo:
        print(f"  Sigma m vs {cb['source']} {cb['model']} < {cb['sum_mnu_max_eV']}: "
              f"{'allowed' if pr['sum'] < float(cb['sum_mnu_max_eV']) else 'EXCLUDED'}")

    print("\n=== (3) island (E2) ===")
    thr = c["c"] + 4.0

    def fun(a, bb):
        dd, cc = fc.score4(cE2.fn(a, bb))
        return cc["c"], dd["D"]
    mp = si.island_map(fun, p, (0.01, 0.01), thr=thr)
    print(f"  grid 401x401 half-widths {mp['hw']}, doublings {mp['doublings']}, touches edge {mp['edge']}")
    dom = 10.0 * 2 * math.asinh(1000)
    for name, M in (("A (chi2_4 <= min + 4)", mp["A"]), ("B (D4 = 0)", mp["B"])):
        st = si.region_stats(mp, M)
        if st["count"] == 0:
            print(f"  {name}: empty")
            continue
        print(f"  {name}: cells {st['count']}, components {st['ncomp']}, area (r,t) {st['area_rt']:.6g}, area (r,1/M) "
              f"{st['area_ry']:.6g}, r [{st['r'][0]:.6g}, {st['r'][1]:.6g}], t [{st['t'][0]:.6g}, {st['t'][1]:.6g}]; "
              f"fraction of #21 domain {st['area_rt'] / dom:.4e}")
        ii, jj = np.nonzero(M)
        P = []
        for i, j in zip(ii, jj):
            dd, cc = fc.score4(cE2.fn(mp["g1"][i], mp["g2"][j]))
            s_ = dd if name.startswith("B") else cc
            q = pred_e2(Hr, mp["g1"][i], mp["g2"][j], s_["il"], s_["lab"])
            P.append((q["sum"], q["mbeta"], q["mbb"][0], q["mbb"][1], q["t23"], q["delta"], q["lab"]))
        arr = np.array([x[:6] for x in P])
        print(f"    Sigma m [{arr[:, 0].min():.6f}, {arr[:, 0].max():.6f}] eV; m_beta [{arr[:, 1].min():.6f}, "
              f"{arr[:, 1].max():.6f}]; m_bb lower [{arr[:, 2].min():.6f}, {arr[:, 2].max():.6f}], upper "
              f"[{arr[:, 3].min():.6f}, {arr[:, 3].max():.6f}]; theta23 [{arr[:, 4].min():.4f}, {arr[:, 4].max():.4f}]; "
              f"delta {sorted(set(np.round(arr[:, 5], 1)))}; orderings {sorted({x[6] for x in P})}")
        for cb in cosmo:
            lim = float(cb["sum_mnu_max_eV"])
            print(f"    vs {cb['source']} {cb['model']} < {lim}: fraction allowed {np.mean(arr[:, 0] < lim):.4g}")

    print("\n=== (4) #21 search coverage ===")
    rg2 = np.linspace(-5, 5, 501)
    tg2 = np.linspace(-math.asinh(1000), math.asinh(1000), 301)
    inr = rg2[(rg2 >= mp["g1"][0]) & (rg2 <= mp["g1"][-1])]
    intt = tg2[(tg2 >= mp["g2"][0]) & (tg2 <= mp["g2"][-1])]
    nin = sum(fc.score4(cE2.fn(a, bb))[0]["D"] <= 0 for a in inr for bb in intt)
    print(f"  #21 grid nodes inside the island map box: {len(inr)} x {len(intt)}; of them inside the D4 box: {nin}")
    ia, ib = int(np.argmin(np.abs(rg2 - p[0]))), int(np.argmin(np.abs(tg2 - p[1])))
    dn, _ = fc.score4(cE2.fn(rg2[ia], tg2[ib]))
    print(f"  nearest #21 node to the refined point: ({rg2[ia]:.4g}, {tg2[ib]:.4g}), D4 {dn['D']:.4g}; "
          f"#21 node steps: r {rg2[1] - rg2[0]:.4g}, t {tg2[1] - tg2[0]:.4g}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
