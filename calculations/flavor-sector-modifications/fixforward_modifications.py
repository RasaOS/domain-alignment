"""flavor-sector-modifications fix-forward (#21, R1): rerun the one/two-parameter verdicts under
files/R1-adversary.md Part 3 obj 13-19. Pre-registration: FIXFORWARD.md (committed first).

EVERY CONFIGURATION HERE IS A MODIFICATION, NOT CANON (R1-derivation Part 3).

Context: flavor points {1, 2, 5} and D_F(kappa), the Z_360 founding instance of the flavor triple
(spectral-triple.md sec 1). P_n is the rank-one projector on one flavor point (a basis vector of A_F = C^3),
not a divisor/sector projector. No selection projector is applied.

Reuses the parent script sector_modifications.py (imported, not copied): D_F, C7 direction, NuFIT rows, e ratios,
ruling-C ordering, eigen helpers, P(n), angles.
"""
import itertools
import math
import os
import sys

import numpy as np
from scipy import optimize, special, stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sector_modifications as sm  # noqa: E402  (guarded main; import has no side effects beyond data reads)

tc = sm.tc
KAPPA = sm.KAPPA
DF = tc.D_F(KAPPA)
RNG = np.random.default_rng(20261024 + 21)
FAILS = []
RP = np.array(list(itertools.permutations(range(3))))  # 6 x 3
ROWLABS = ("IC24 NO", "IC24 IO")
STATS = {"evals": 0, "above_bound": 0, "violations": 0}


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


def log10_sf_exact(x, k):
    """Exact chi^2 survival, integer dof k, by the closed recurrence (FIXFORWARD.md Definitions), log space."""
    y = x / 2.0
    if k % 2:
        lq = math.log(2.0) + special.log_ndtr(-math.sqrt(x))  # erfc(sqrt(y)) = 2 Phi(-sqrt(x))
        j = 1
    else:
        lq = -y
        j = 2
    while j < k:
        term = (j / 2.0) * math.log(y) - y - math.lgamma(j / 2.0 + 1) if y > 0 else -math.inf
        lq = np.logaddexp(lq, term)
        j += 2
    return float(lq) / math.log(10)


def box_arrays(lab):
    r = sm.ROWS[lab]
    a = np.array([r[k] for k in ("t12", "t13", "t23")])  # cols: bfp, +1s, -1s, lo, hi
    return a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4]


BOX = {lab: box_arrays(lab) for lab in ROWLABS + ("IC19 NO", "IC19 IO")}
BROW = {lab: math.cos(math.radians(BOX[lab][3][0])) * math.cos(math.radians(BOX[lab][3][1])) for lab in BOX}
BMAX = max(BROW[lab] for lab in ROWLABS)


def labelled(A):
    """All 36 row x column permutations of |U|: out[i*6+j][a,b] = A[RP[i,a], RP[j,b]]."""
    return A[RP[:, None, :, None], RP[None, :, None, :]].reshape(36, 3, 3)


def angles_vec(B):
    t13 = np.degrees(np.arcsin(np.clip(B[:, 0, 2], 0, 1)))
    t12 = np.degrees(np.arctan2(B[:, 0, 1], B[:, 0, 0]))
    t23 = np.degrees(np.arctan2(B[:, 1, 2], B[:, 2, 2]))
    return np.stack([t12, t13, t23], axis=1)


def dist_chi2(x, lab):
    b, sp, sm_, lo, hi = BOX[lab]
    ehi, elo = x - hi, lo - x
    D = np.where(ehi > 0, ehi / sp, np.where(elo > 0, elo / sm_, 0.0)).max(axis=-1)
    c = (((x - b) / np.where(x > b, sp, sm_)) ** 2).sum(axis=-1)
    return D, c


def score_U(U, count=True):
    """Labelling-free score: min over 36 labellings x 2 IC24 rows of D and (separately) chi2_ang."""
    A = np.abs(U)
    X = angles_vec(labelled(A))
    best = None
    for lab in ROWLABS:
        D, c = dist_chi2(X, lab)
        iD, ic = int(np.argmin(D)), int(np.argmin(c))
        if best is None:
            best = {"D": D[iD], "Dlab": (iD, lab), "c": c[ic], "clab": (ic, lab), "x": X[ic], "xD": X[iD]}
        else:
            if D[iD] < best["D"]:
                best.update(D=D[iD], Dlab=(iD, lab), xD=X[iD])
            if c[ic] < best["c"]:
                best.update(c=c[ic], clab=(ic, lab), x=X[ic])
    mu = float(A.max())
    best["maxU"] = mu
    if count:
        STATS["evals"] += 1
        if mu > BMAX + 1e-12:
            STATS["above_bound"] += 1
            if best["D"] <= 0.0:
                STATS["violations"] += 1
    return best


INF = {"D": math.inf, "c": math.inf, "maxU": math.nan, "x": np.full(3, np.nan), "xD": np.full(3, np.nan),
       "Dlab": None, "clab": None}


# ---------------------------------------------------------------- configurations (raw eigenbases)
def Hphi(Hr, phi):
    """Parent's S2 phase on h12 (sector_modifications.main local helper, re-stated: 3 lines)."""
    H = Hr.astype(complex).copy()
    H[0, 1] *= np.exp(1j * phi)
    H[1, 0] = np.conj(H[0, 1])
    return H


def eigh(M):
    w, V = np.linalg.eigh(M)
    return w, V


def N_mat(mD, n, y):
    h = mD @ (np.eye(3) - y * sm.P(n)) @ mD.T
    return 0.5 * (h + h.conj().T)


class Cfg:
    """A configuration: params -> dict(U, me (raw |eig| e or None), mn (raw nu masses or None), ok (physical))."""

    def __init__(self, tag, label, fn, npar, masses="none"):
        self.tag, self.label, self.fn, self.npar, self.masses = tag, label, fn, npar, masses


def mk_configs(Hr, kap_e, kap_n, He_e, He_n):
    C = {}
    # zero-parameter
    def z1():
        w, V = eigh(DF)
        return dict(U=V, me=None, mn=np.abs(w), ok=True)
    C["F-Z1"] = Cfg("F-Z1", "M2(C6): U_e = 1, M_nu = D_F(0.24)", z1, 0, "nu")

    def z2(kn):
        def f():
            we, Ve = eigh(tc.D_F(kap_e))
            wn, Vn = eigh(tc.D_F(kn))
            return dict(U=Ve.T @ Vn, me=np.abs(we), mn=np.abs(wn), ok=True)
        return f
    C["F-Z2"] = Cfg("F-Z2", f"M3xC6 NO: kappa_e {kap_e:.6f}, kappa_nu {kap_n['NO']:.6f}", z2(kap_n["NO"]), 0)
    C["F-Z2-IO"] = Cfg("F-Z2-IO", f"M3xC6 IO: kappa_e {kap_e:.6f}, kappa_nu = sqrt(m1/m2) {kap_n['IO']:.6f}",
                       z2(kap_n["IO"]), 0)
    He = np.diag([sm.MLEP["me"] ** 2, sm.MLEP["mmu"] ** 2, sm.MLEP["mtau"] ** 2])
    S3 = {}
    for n in range(3):
        Hn = DF @ sm.P(n) @ DF.T
        w, V = eigh(Hn)
        null = np.abs(w) < 1e-12 * np.max(np.abs(w))
        E, v3 = V[:, null], V[:, ~null]
        S3[n] = (E, v3)
        _, a = np.linalg.eigh(E.T @ He @ E)
        Un = np.column_stack([E @ a, v3])
        C[f"F-Z{3 + n}"] = Cfg(f"F-Z{3 + n}", f"S3 on {sm.POINT_NAME[n]}", (lambda Un=Un: dict(U=Un, me=None, mn=None,
                                                                                               ok=True)), 0)
    # one-parameter
    for s, t in ((+1, "a"), (-1, "b")):
        def p1(r, s=s):
            we, Ve = eigh(DF + s * r * Hr)
            wn, Vn = eigh(DF - s * r * Hr)
            return dict(U=Ve.T @ Vn, me=np.abs(we), mn=np.abs(wn), ok=True)
        C[f"F-P1{t}"] = Cfg(f"F-P1{t}", f"M1(C7) e = D_F {'+-'[s < 0]} rH, nu = D_F {'-+'[s < 0]} rH", p1, 1, "both")
    for o in ("NO", "IO"):
        def p2(r, o=o):
            we, Ve = eigh(tc.D_F(kap_e) + r * np.real(He_e))
            wn, Vn = eigh(tc.D_F(kap_n[o]) + r * np.real(He_n[o]))
            return dict(U=Ve.T @ Vn, me=np.abs(we), mn=np.abs(wn), ok=True)  # masses for ruling C only
        C[f"F-P2-{o}"] = Cfg(f"F-P2-{o}", f"M3xC7 common r, kappa_nu {o} {kap_n[o]:.6f}", p2, 1)
    for n in range(3):
        for e in ("eD", "e1"):
            for rd in ("E2", "T1"):
                def p3(t, n=n, e=e, rd=rd):
                    y = math.sinh(t)
                    w, Vn = eigh(N_mat(DF, n, y))
                    if rd == "E2":
                        ok = w.min() >= -1e-12 * np.abs(w).max()
                        mn = np.sqrt(np.clip(w, 0, None))
                    else:
                        ok, mn = True, np.abs(w)
                    if e == "eD":
                        we, Ve = eigh(DF)
                        return dict(U=Ve.T @ Vn, me=np.abs(we), mn=mn, ok=ok)
                    return dict(U=Vn, me=None, mn=mn, ok=ok)
                C[f"F-P3{'abc'[n]}-{e}-{rd}"] = Cfg(
                    f"F-P3{'abc'[n]}-{e}-{rd}",
                    f"M5xC6 n={sm.POINT_NAME[n]}, e = {'D_F' if e == 'eD' else 'point-diag (U_e = 1)'}, "
                    f"{'E2 mass^2, PSD only' if rd == 'E2' else 'type-I m_nu = N(y)'}, t = asinh(1/M)", p3, 1,
                    "nu")
    for n in range(3):
        E, v3 = S3[n]
        def p5(th, E=E, v3=v3):
            R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
            return dict(U=np.column_stack([E @ R, v3]), me=None, mn=None, ok=True)
        C[f"F-P5{'abc'[n]}"] = Cfg(f"F-P5{'abc'[n]}", f"S5 n={sm.POINT_NAME[n]}, U_e = 1, theta", p5, 1)
    # two-parameter
    for n in range(3):
        for e in ("eD", "e1"):
            for rd in ("E2", "T1"):
                def p4(r, t, n=n, e=e, rd=rd):
                    y = math.sinh(t)
                    mD = DF + r * Hr
                    w, Vn = eigh(N_mat(mD, n, y))
                    if rd == "E2":
                        ok = w.min() >= -1e-12 * np.abs(w).max()
                        mn = np.sqrt(np.clip(w, 0, None))
                    else:
                        ok, mn = True, np.abs(w)
                    if e == "eD":
                        we, Ve = eigh(mD)
                        return dict(U=Ve.T @ Vn, me=np.abs(we), mn=mn, ok=ok)
                    return dict(U=Vn, me=None, mn=mn, ok=ok)
                C[f"F-P4{'abc'[n]}-{e}-{rd}"] = Cfg(
                    f"F-P4{'abc'[n]}-{e}-{rd}",
                    f"M5xC7 n={sm.POINT_NAME[n]}, m_D = D_F + rH, e = {'m_D' if e == 'eD' else 'point-diag (U_e = 1)'}, "
                    f"{'E2 mass^2, PSD only' if rd == 'E2' else 'type-I m_nu = N(y)'}, (r, t = asinh(1/M))", p4, 2,
                    "both" if e == "eD" else "nu")

    def p6(r, phi):
        M = DF + r * Hphi(Hr, phi)
        we, Ve = eigh(M)
        wn, Vn = eigh(np.conj(M))
        return dict(U=Ve.conj().T @ Vn, me=np.abs(we), mn=np.abs(wn), ok=True)

    def p7(r, phi):
        we, Ve = eigh(DF + r * Hphi(Hr, phi))
        wn, Vn = eigh(DF - r * Hphi(Hr, phi))
        return dict(U=Ve.conj().T @ Vn, me=np.abs(we), mn=np.abs(wn), ok=True)
    C["F-P6"] = Cfg("F-P6", "S2xS1 e = D_F + rH_phi, nu = conj, (r, phi)", p6, 2, "both")
    C["F-P7"] = Cfg("F-P7", "S2xM1 e = D_F + rH_phi, nu = D_F - rH_phi, (r, phi)", p7, 2, "both")
    return C


# ---------------------------------------------------------------- scoring helpers
def evaluate(cfg, *p):
    out = cfg.fn(*p)
    if not out["ok"]:
        return INF, out
    return score_U(out["U"]), out


def ruling_c_ang(out):
    """Parent's ruling-C labelling, angles only, IC24 (comparison)."""
    U = out["U"]
    if out["me"] is not None:
        o = np.argsort(out["me"])
        U = U[o, :]
    if out["mn"] is not None:
        _, Uo, ordering = sm.order_nu(out["mn"], U)
    else:
        Uo, ordering = U, "NO"
    t12, t13, t23 = tc.angles(Uo)
    c, ib = sm.chi2_obs({"t12": t12, "t13": t13, "t23": t23}, f"IC24 {ordering}")
    return c, (t12, t13, t23), ordering


def mass_pulls(out, s):
    """Mass observables at the chi2-best labelling, reported separately (never summed into chi2_ang)."""
    if s["clab"] is None:
        return ""
    il, lab = s["clab"]
    ri, ci = RP[il // 6], RP[il % 6]
    txt = []
    if out["mn"] is not None:
        m = out["mn"][ci]
        io = lab.endswith("IO")
        den = abs(m[2] ** 2 - (m[1] ** 2 if io else m[0] ** 2))
        R = (m[1] ** 2 - m[0] ** 2) / den if den > 0 else math.inf
        b, sR = sm.ROWS[lab]["R"]
        txt.append(f"R = dm21/|dm3l| = {R:.5g} (target {b:.5g} +- {sR:.2g}, pull {(R - b) / sR:.4g})")
    if out["me"] is not None:
        m = out["me"][ri]
        for k, (a, bb) in (("lme", (0, 2)), ("lmu", (1, 2))):
            v = math.log10(m[a] / m[bb]) if m[a] > 0 else -99.0
            t, sg = sm.ER[k]
            txt.append(f"log10({'me' if k == 'lme' else 'mmu'}/mtau) = {v:.4f} (target {t:.4f} +- {sg:.1g}, "
                       f"pull {(v - t) / sg:.4g})")
    return "; ".join(txt)


def ic19_D(x, lab):
    D, c = dist_chi2(np.asarray(x)[None, :], lab.replace("IC24", "IC19"))
    return float(D[0]), float(c[0])


def lab_name(il):
    return f"rows {tuple(int(v) for v in RP[il // 6])} cols {tuple(int(v) for v in RP[il % 6])}"


RESULTS = {}


def summarise(cfg, pD, sD, pc, sc, extra):
    dof = 3 - cfg.npar
    out = cfg.fn(*np.atleast_1d(pc)) if pc is not None else None
    lp = log10_sf_exact(sc["c"], dof) if np.isfinite(sc["c"]) else -math.inf
    print(f"{cfg.tag} {cfg.label}  [{cfg.npar} params]")
    print(f"    {extra}")
    if sD["Dlab"] is None:
        print("    no physical point")
        RESULTS[cfg.tag] = dict(D=math.inf, c=math.inf, lp=-math.inf, dof=dof, npar=cfg.npar)
        return
    pD_s = "" if pD is None or np.size(pD) == 0 else "at " + ", ".join(f"{v:.8g}" for v in np.atleast_1d(pD))
    print(f"    min box distance D = {sD['D']:.6g} {pD_s}; labelling {lab_name(sD['Dlab'][0])} vs {sD['Dlab'][1]}; "
          f"angles {np.round(sD['xD'], 4)}")
    pc_s = "" if pc is None or np.size(pc) == 0 else "at " + ", ".join(f"{v:.8g}" for v in np.atleast_1d(pc))
    d19, c19 = ic19_D(sc["x"], sc["clab"][1])
    print(f"    min chi2_ang = {sc['c']:.6g} {pc_s}; labelling {lab_name(sc['clab'][0])} vs {sc['clab'][1]}; "
          f"angles t12/t13/t23 = {np.round(sc['x'], 4)}; max|U| {sc['maxU']:.5f} (bound {BROW[sc['clab'][1]]:.5f}); "
          f"dof {dof}, exact log10 p_loc {lp:.6g}; IC19 same labelling: D {d19:.4g}, chi2 {c19:.6g}")
    if out is not None and cfg.masses != "none":
        print(f"    mass pulls at the chi2_ang-best point (separate, not summed): {mass_pulls(out, sc)}")
    RESULTS[cfg.tag] = dict(D=sD["D"], c=sc["c"], lp=lp, dof=dof, npar=cfg.npar)


# ---------------------------------------------------------------- scans
def scan0(cfg):
    s, out = evaluate(cfg)
    cR, aR, oR = ruling_c_ang(out)
    summarise(cfg, (), s, (), s, f"ruling-C labelling (parent): angles {np.round(aR, 4)} chi2_ang {cR:.6g} "
                                    f"({oR}); max|U| {s['maxU']:.5f} vs bound {BMAX:.5f}")


def scan1(cfg, grid, refine_k=20):
    vals = [evaluate(cfg, x) for x in grid]
    D = np.array([v[0]["D"] for v in vals])
    c = np.array([v[0]["c"] for v in vals])
    phys = np.array([v[1]["ok"] for v in vals])
    cR = np.array([ruling_c_ang(v[1])[0] if v[1]["ok"] else math.inf for v in vals])
    nin = int(np.sum(D <= 0))
    best = {}
    for key, arr in (("D", D), ("c", c)):
        loc = [i for i in range(len(grid)) if np.isfinite(arr[i]) and
               (i == 0 or arr[i] <= arr[i - 1]) and (i == len(grid) - 1 or arr[i] <= arr[i + 1])]
        loc = sorted(loc, key=lambda i: arr[i])[:refine_k]
        bx, bs = None, None
        for i in loc:
            lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
            rr = optimize.minimize_scalar(lambda x: evaluate(cfg, x)[0][key], bounds=(lo, hi), method="bounded",
                                          options={"xatol": 1e-11})
            for x in (rr.x, grid[i]):
                s = evaluate(cfg, x)[0]
                if bs is None or s[key] < bs[key]:
                    bx, bs = x, s
        best[key] = (bx, bs)
    extra = (f"grid {len(grid)} points [{grid[0]:.4g}, {grid[-1]:.4g}]; physical {int(phys.sum())}; "
             f"labelling-free in-box points {nin}; ruling-C min chi2_ang on grid {np.min(cR):.6g}")
    if cfg.tag.endswith("-E2"):
        allD = [score_U(cfg.fn(x)["U"], count=False)["D"] for x in grid[~phys]] if (~phys).any() else []
        extra += f"; disqualified (indefinite H_nu) points {int((~phys).sum())}, their min D {min(allD, default=math.nan):.4g}"
    summarise(cfg, best["D"][0], best["D"][1], best["c"][0], best["c"][1], extra)


def scan2(cfg, g1, g2, nstart=64):
    nin, ntot, nphys = 0, 0, 0
    bestD, bestc = (None, INF), (None, INF)
    minR = math.inf
    disq_minD = math.inf
    for a in g1:
        for b in g2:
            s, out = evaluate(cfg, a, b)
            ntot += 1
            if out["ok"]:
                nphys += 1
                nin += s["D"] <= 0
                minR = min(minR, ruling_c_ang(out)[0])
            elif cfg.tag.endswith("-E2"):
                disq_minD = min(disq_minD, score_U(out["U"], count=False)["D"])
            if s["D"] < bestD[1]["D"]:
                bestD = ((a, b), s)
            if s["c"] < bestc[1]["c"]:
                bestc = ((a, b), s)
    lo = np.array([g1[0], g2[0]])
    hi = np.array([g1[-1], g2[-1]])

    def obj(key):
        def f(p):
            if np.any(p < lo) or np.any(p > hi):
                return 1e30
            v = evaluate(cfg, *p)[0][key]
            return v if np.isfinite(v) else 1e30
        return f
    starts = [lo + (hi - lo) * RNG.random(2) for _ in range(nstart)]
    for key in ("D", "c"):
        cur = bestD if key == "D" else bestc
        for x0 in [np.array(cur[0])] + starts:
            rr = optimize.minimize(obj(key), x0, method="Nelder-Mead",
                                   options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
            s = evaluate(cfg, *rr.x)[0] if rr.fun < 1e29 else INF
            if s[key] < cur[1][key]:
                cur = (tuple(rr.x), s)
        if key == "D":
            bestD = cur
        else:
            bestc = cur
    extra = (f"grid {len(g1)}x{len(g2)} = {ntot} points; physical {nphys}; labelling-free in-box grid points {nin}; "
             f"{nstart}+1 Nelder-Mead starts per objective; ruling-C min chi2_ang on grid {minR:.6g}")
    if cfg.tag.endswith("-E2"):
        extra += f"; disqualified (indefinite H_nu) points {ntot - nphys}, their min D {disq_minD:.4g}"
    summarise(cfg, bestD[0], bestD[1], bestc[0], bestc[1], extra)


# ---------------------------------------------------------------- gates
def pdg_Ud(t12, t13, t23, d):
    s12, c12 = math.sin(math.radians(t12)), math.cos(math.radians(t12))
    s13, c13 = math.sin(math.radians(t13)), math.cos(math.radians(t13))
    s23, c23 = math.sin(math.radians(t23)), math.cos(math.radians(t23))
    e = np.exp(1j * d)
    return np.array([[c12 * c13, s12 * c13, s13 / e],
                     [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
                     [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]])


def gates(Hr):
    print("=== GATES ===")
    # F1
    dev = 0.0
    for x in (0.5, 3.0, 11.34, 50.0, 200.0, 600.0):
        for k in (1, 2, 3, 4, 5):
            ref = stats.chi2.logsf(x, k) / math.log(10)
            dev = max(dev, abs(log10_sf_exact(x, k) - ref) / abs(ref))
    d2 = abs(log10_sf_exact(1e4, 2) - (-1e4 / 2 / math.log(10)))
    gate("F1 exact log10 chi2 tail vs scipy (chi2<=600, k=1-5) and k=2 closed form at 1e4",
         dev < 1e-9 and d2 < 1e-9, f"max rel dev {dev:.1e}; k=2 dev {d2:.1e}")
    # F2
    ok, det = True, []
    for lab in ROWLABS:
        b, sp, smm, lo, hi = BOX[lab]
        t = RNG.uniform(lo, hi, size=(200000, 3))
        dd = RNG.uniform(0, 2 * math.pi, size=200000)
        mx = 0.0
        for i in range(t.shape[0]):
            mx = max(mx, np.abs(pdg_Ud(*t[i], dd[i])).max())
        det.append(f"{lab}: b = {BROW[lab]:.6f}, sampled max |U| {mx:.6f}")
        ok &= mx <= BROW[lab] + 1e-12 and mx >= BROW[lab] - 5e-3
    gate("F2 labelling-free bound b = cos(lo12)cos(lo13) = max |U| over the box", ok, "; ".join(det) +
         f"; BMAX {BMAX:.6f}")
    # F3
    b = BOX["IC24 NO"][0]
    U0 = tc.pdg_U(*b)
    okk = True
    for _ in range(20):
        i, j = RNG.integers(6), RNG.integers(6)
        Us = U0[RP[i], :][:, RP[j]]
        s = score_U(Us, count=False)
        okk &= s["D"] == 0 and s["c"] < 1e-12
    gate("F3 scrambled NuFIT-bfp U: 36-labelling scan recovers D = 0, chi2 = 0 (20 random scrambles)", okk)
    # F5 parent reproduction
    ref = {"F-Z1": (4.6529, 44.8829, 85.9262), "F-Z2": (2.3339, 0.0805, 6.6056), "F-Z3": (0.7700, 76.5030, 89.2080),
           "F-Z4": (0.1842, 13.4945, 89.2080), "F-Z5": (0.7180, 0.1901, 0.7920)}
    return ref


def main():
    print("# EVERY CONFIGURATION BELOW IS A MODIFICATION, NOT CANON (R1-derivation Part 3). Fix-forward #21.")
    for lab in BOX:
        print(f"  box {lab}: bfp {BOX[lab][0]} lo {BOX[lab][3]} hi {BOX[lab][4]}; bound b {BROW[lab]:.6f}")
    Hst, _ = sm.c7_direction(KAPPA)
    Hr = np.real(Hst)
    print(f"C7 direction |H12|,|H23|,|H13| = {np.abs(Hst[[0, 1, 0], [1, 2, 2]])}")
    ref = gates(Hr)
    # kappas
    kap_e = math.sqrt(sm.MLEP["mmu"] / sm.MLEP["mtau"])
    rno, rio = sm.ROWS["IC24 NO"], sm.ROWS["IC24 IO"]
    kap_n = {"NO": (rno["dm21"] / rno["dm3"]) ** 0.25}
    m2 = math.sqrt(rio["dm3"])
    m1 = math.sqrt(m2**2 - rio["dm21"])
    kap_n["IO"] = math.sqrt(m1 / m2)
    gate("F7 IO kappa_nu = sqrt(m1/m2), m3 = 0, IC24 IO", 0 < kap_n["IO"] < 1,
         f"m1 {m1:.6g} eV, m2 {m2:.6g} eV, kappa_nu IO {kap_n['IO']:.6f}; NO {kap_n['NO']:.6f}")
    He_e = sm.c7_direction(kap_e)[0]
    He_n = {o: sm.c7_direction(kap_n[o])[0] for o in ("NO", "IO")}
    C = mk_configs(Hr, kap_e, kap_n, He_e, He_n)
    # F5
    dmax = 0.0
    for tag, a in ref.items():
        _, aR, _ = ruling_c_ang(C[tag].fn())
        dmax = max(dmax, max(abs(x - y) for x, y in zip(aR, a)))
    # parent S3 ordering: ascending A|_E is the stored column order (no nu masses), matching the parent
    out6 = C["F-P6"].fn(0.98434704, 2.4767236)
    c6, a6, o6 = ruling_c_ang(out6)
    gate("F5 parent reproduction: Z1-Z5 angles (capture :40-66) and P6-ang point", dmax < 1e-3 and
         max(abs(x - y) for x, y in zip(a6, (26.91, 9.04, 36.58))) < 1e-2 and abs(c6 - 183.391) < 1e-2,
         f"Z max dev {dmax:.1e} deg; P6-ang angles {np.round(a6, 4)} chi2 {c6:.6g} ({o6})")
    # F6
    agree, mism = 0.0, 0
    for _ in range(50):
        t = RNG.uniform(-7.6, 7.6)
        for n in range(3):
            a = score_U(C[f"F-P3{'abc'[n]}-eD-E2"].fn(t)["U"], count=False)
            b = score_U(C[f"F-P3{'abc'[n]}-eD-T1"].fn(t)["U"], count=False)
            agree = max(agree, abs(a["c"] - b["c"]), float(np.max(np.abs(a["x"] - b["x"]))))
    tg1 = np.arcsinh(np.linspace(-1000, 1000, 2001))
    for t in np.concatenate([tg1, np.linspace(-7.6, 7.6, 2001)]):
        for n in range(3):
            w = np.linalg.eigvalsh(N_mat(DF, n, math.sinh(t)))
            psd = w.min() >= -1e-12 * np.abs(w).max()
            mism += psd != (math.sinh(t) <= 1 + 1e-12)
    gate("F6 E2 and type-I share angles; E2 PSD <=> y = 1/M <= 1 (Sylvester)", agree < 1e-9 and mism == 0,
         f"max angle/chi2 dev {agree:.1e}; PSD mismatches {mism} of {3 * 4002}")
    if FAILS:
        print(f"\nGATE FAILURES {FAILS}: stopping before any flavor number.")
        return 1

    print("\n=== CONFIGURATIONS (MODIFICATIONS, NOT CANON); labelling-free = min over 36 labellings x {IC24 NO, IO} ===")
    rg1 = np.linspace(-5, 5, 10001)
    tg = np.linspace(-math.asinh(1000), math.asinh(1000), 20001)
    thg = np.linspace(0, math.pi, 3601)
    rg2 = np.linspace(-5, 5, 501)
    tg2 = np.linspace(-math.asinh(1000), math.asinh(1000), 301)
    phg = np.radians(np.arange(0, 360, 1.0))
    for tag in ("F-Z1", "F-Z2", "F-Z2-IO", "F-Z3", "F-Z4", "F-Z5"):
        scan0(C[tag])
    for tag in ("F-P1a", "F-P1b", "F-P2-NO", "F-P2-IO"):
        scan1(C[tag], rg1)
    for tag in [t for t in C if t.startswith("F-P3")]:
        scan1(C[tag], tg)
    for tag in ("F-P5a", "F-P5b", "F-P5c"):
        scan1(C[tag], thg)
    for tag in [t for t in C if t.startswith("F-P4")]:
        scan2(C[tag], rg2, tg2)
    for tag in ("F-P6", "F-P7"):
        scan2(C[tag], rg2, phg)

    print("\n=== SUMMARY ===")
    gate("F4 bound consistency: no point with max|U| > BMAX is inside the box under any labelling",
         STATS["violations"] == 0, f"evals {STATS['evals']}, above bound {STATS['above_bound']}, "
                                   f"violations {STATS['violations']}")
    TF = len(RESULTS)
    print(f"T_F = {TF} configurations; labelling trial factor 72; family-wise log10 p_fw <= log10 p_loc + "
          f"log10(72 T_F) = log10 p_loc + {math.log10(72 * TF):.4f}")
    for tag, r in sorted(RESULTS.items(), key=lambda kv: kv[1]["D"]):
        print(f"  {tag:18s} params {r['npar']}  min D {r['D']:.5g}  min chi2_ang {r['c']:.6g} (dof {r['dof']}) "
              f"exact log10 p_loc {r['lp']:.6g}")
    inbox = [t for t, r in RESULTS.items() if r["D"] <= 0]
    print(f"configurations reaching D = 0 (inside IC24 3sigma on all three angles, some labelling, physical): {inbox}")
    bp = max(RESULTS.items(), key=lambda kv: kv[1]["lp"])
    print(f"best exact log10 p_loc {bp[1]['lp']:.6g} ({bp[0]}); family-wise <= {bp[1]['lp'] + math.log10(72 * TF):.6g}")
    zs = {t: r for t, r in RESULTS.items() if r["npar"] == 0}
    bz = max(zs.items(), key=lambda kv: kv[1]["lp"])
    print(f"zero-parameter: best exact log10 p_loc {bz[1]['lp']:.6g} ({bz[0]}); family-wise (72 x {len(zs)}) <= "
          f"{bz[1]['lp'] + math.log10(72 * len(zs)):.6g}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
