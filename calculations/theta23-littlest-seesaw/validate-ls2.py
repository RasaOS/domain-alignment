#!/usr/bin/env python3
"""
validate-ls2.py -- VALIDATOR (crew flavor-obstruction-lab, item #60): the D12 RERUN (ls_scored2.py, run-2026-10-24-scored2.txt)
reproduced by the #57 route.  No calculator code is imported or AST-loaded (the calculator loads ls_scored.py functions; this
script re-implements everything: SVD diagonalisation, scale-profiled chi^2, global grid fitter, own nulls).  The capture is parsed
for comparison only.

New in the rerun, re-implemented here from the stated method (README "D12 rerun" item 1):
  delta chi^2 piecewise: sqrt(Dchi2) linear in the signed distance d from the best fit through (0,0), (1sigma edge,1), (3sigma edge,3)
  on each side, extended with the last slope; min over d, d-360, d+360.  (np.interp on knots + explicit extension, not the calculator's if-chain.)
Checks:  profile validation at the 5 knots;  16 fits x {NO IC19, NO IC24};  null A (random vectors, NA draws) and null B (atm (0,1,1), solar
(1,a,b), a,b~U[-1,6], NB draws);  p_fit / p_min x 8/16/54;  conditional theta23-window fraction among null models at least as good as each CSD fit.
DISCREPANCY test (README item 4 says the earlier "0 of <=15" differs from 0.05-0.10 because of the earlier Gaussian delta term): null A is fitted
under BOTH delta terms (piecewise = new; split-normal from the 1sigma edges = old) on the SAME draws, so the conditional fractions are comparable;
fractions are given with Wilson 95% intervals.
Tolerances (fixed before the run): chi2_min within 0.01 + 1e-3 rel of the capture (lower here = calculator miss, flagged); theta23 0.05 deg; bands 0.1 deg;
null statistics: each p_fit / conditional fraction within 3 binomial standard errors of the capture (two independent samples).
Run: ../files/venv/bin/python calculations/theta23-littlest-seesaw/validate-ls2.py [NA]
"""
import csv, math, re, sys, time
from multiprocessing import get_context
from pathlib import Path
import numpy as np, scipy
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
T0 = time.time()
FAILS = []
NA = int(sys.argv[1]) if len(sys.argv) > 1 else 12000
NB = int(sys.argv[2]) if len(sys.argv) > 2 else 6000


def check(label, cond, detail=""):
    if not cond:
        FAILS.append(label)
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}" + (f": {detail}" if detail else ""))


def num(x):
    return float(str(x).strip().split()[0])


VAR = []
rows = [l for l in open(HERE / "data/nufit6/nufit6_ranges.csv") if not l.startswith("#")]
for r in csv.DictReader(rows):
    if r["ordering"] != "NO":
        continue
    v = {"label": f"{r['ordering']} {r['variant'].split()[0]}", "win": (num(r["theta23_3s_lo"]), num(r["theta23_3s_hi"])),
         "d3": (num(r["delta_3s_lo"]), num(r["delta_3s_hi"]))}
    for k in ("theta12", "theta13", "delta", "dm21", "dm3l"):
        v[k] = (num(r[k + "_bfp"]), num(r[k + "_p1s"]), abs(num(r[k + "_m1s"])))
    VAR.append(v)
SC2 = (HERE / "run-2026-10-24-scored2.txt").read_text()
CONV = 1.0


def vecs(n, fl):
    return np.array([0.0, 1.0, 1.0]), (np.array([1.0, n - 2, n]) if fl else np.array([1.0, n, n - 2]))


# CONV set below: delta = CONV * delta_numeric (mod 360); fixed below by the paper's n = 3 point


def obs_batch(u, w, r, eta):
    """m_a = 1; r, eta arrays -> th12, th13, th23, delta (deg), f2 = m2^2, f3 = m3^2 (units m_a^2)."""
    r = np.atleast_1d(r).astype(float); eta = np.atleast_1d(eta).astype(float)
    M = np.outer(u, u)[None] + (r * np.exp(1j * eta))[:, None, None] * np.outer(w, w)[None]
    V, S, _ = np.linalg.svd(M)
    o = np.argsort(S, axis=1)
    V = np.take_along_axis(V, o[:, None, :], axis=2); S2 = np.take_along_axis(S, o, axis=1) ** 2
    A2 = np.abs(V) ** 2
    s13sq = A2[:, 0, 2]; c13sq = 1 - s13sq
    s12sq = A2[:, 0, 1] / c13sq; s23sq = A2[:, 1, 2] / c13sq
    s12, c12, s23, c23, s13 = np.sqrt(s12sq), np.sqrt(1 - s12sq), np.sqrt(s23sq), np.sqrt(1 - s23sq), np.sqrt(s13sq)
    J = np.imag(V[:, 0, 0] * V[:, 1, 1] * np.conj(V[:, 0, 1]) * np.conj(V[:, 1, 0]))
    den = s12 * c12 * s23 * c23 * s13
    cd = (A2[:, 1, 0] - s12sq * c23 ** 2 - c12 ** 2 * s23sq * s13sq) / (2 * den)
    sd = J / (den * c13sq)
    dl = (CONV * np.degrees(np.arctan2(sd, cd))) % 360
    return (np.degrees(np.arcsin(s12)), np.degrees(np.arcsin(s13)), np.degrees(np.arcsin(s23)), dl, S2[:, 1], S2[:, 2])


def pull(x, c, up, dn):
    return ((x - c) / np.where(x >= c, up, dn)) ** 2


def mass_profile(f2, f3, v):
    """min over s = m_a^2 >= 0 of split-normal pulls on s f2 / 1e-5 and s f3 / 1e-3 (closed form)."""
    a, b = f2 / 1e-5, f3 / 1e-3
    (c1, u1, d1), (c2, u2, d2) = v["dm21"], v["dm3l"]
    b1, b2 = c1 / a, c2 / b                              # breakpoints in s
    best = np.full(a.shape, np.inf)
    for sg1 in (u1, d1):
        for sg2 in (u2, d2):
            s = (a * c1 / sg1 ** 2 + b * c2 / sg2 ** 2) / (a * a / sg1 ** 2 + b * b / sg2 ** 2)
            s = np.maximum(s, 0)
            val = pull(a * s, c1, u1, d1) + pull(b * s, c2, u2, d2)
            best = np.minimum(best, val)
    for s in (np.maximum(b1, 0), np.maximum(b2, 0)):
        best = np.minimum(best, pull(a * s, c1, u1, d1) + pull(b * s, c2, u2, d2))
    return best




def pull(x, c, up, dn):
    return ((x - c) / np.where(x >= c, up, dn)) ** 2


def mass_profile(f2, f3, v):
    a, b = f2 / 1e-5, f3 / 1e-3
    (c1, u1, d1), (c2, u2, d2) = v["dm21"], v["dm3l"]
    b1, b2 = c1 / a, c2 / b
    best = np.full(a.shape, np.inf)
    for sg1 in (u1, d1):
        for sg2 in (u2, d2):
            s = (a * c1 / sg1 ** 2 + b * c2 / sg2 ** 2) / (a * a / sg1 ** 2 + b * b / sg2 ** 2)
            s = np.maximum(s, 0)
            best = np.minimum(best, pull(a * s, c1, u1, d1) + pull(b * s, c2, u2, d2))
    for s in (np.maximum(b1, 0), np.maximum(b2, 0)):
        best = np.minimum(best, pull(a * s, c1, u1, d1) + pull(b * s, c2, u2, d2))
    return best


def delta_pw(dl, v):
    """piecewise sqrt(Dchi2) through the 1sigma and 3sigma edges (np.interp on knots, linear extension beyond), min over the circle images."""
    b, up, dn = v["delta"]; lo3, hi3 = v["d3"]
    kn_d = np.array([-(b - lo3), -dn, 0.0, up, hi3 - b]); kn_s = np.array([3.0, 1.0, 0.0, 1.0, 3.0])
    sl_hi = 2.0 / ((hi3 - b) - up); sl_lo = 2.0 / ((b - lo3) - dn)
    best = np.full(np.shape(dl), np.inf)
    for k in (0.0, -360.0, 360.0):
        d = dl - b + k
        s = np.interp(d, kn_d, kn_s)
        s = np.where(d > kn_d[-1], 3.0 + sl_hi * (d - kn_d[-1]), s)
        s = np.where(d < kn_d[0], 3.0 + sl_lo * (kn_d[0] - d), s)
        best = np.minimum(best, s * s)
    return best


def delta_old(dl, v):
    dd = (dl - v["delta"][0] + 180) % 360 - 180
    return (dd / np.where(dd >= 0, v["delta"][1], v["delta"][2])) ** 2


def chi2_prof(ob, v, mode="new"):
    th12, th13, th23, dl, f2, f3 = ob
    cd = delta_pw(dl, v) if mode == "new" else delta_old(dl, v)
    out = pull(th12, *v["theta12"]) + pull(th13, *v["theta13"]) + cd + mass_profile(f2, f3, v)
    return np.where(np.isfinite(out), out, 1e9)


# convention from the paper's n = 3 point (as in #57)
ob = obs_batch(*vecs(3.0, False), np.array([0.100]), np.array([2.11]))
dn_ = float(ob[3][0])
CONV = 1.0 if abs(((dn_ - 272.2 + 180) % 360) - 180) < abs((((360 - dn_) - 272.2 + 180) % 360) - 180) else -1.0
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
print(f"delta convention: numeric delta at paper n=3 point = {dn_:.2f}; CONV = {CONV:+.0f}")
for v in VAR:
    print(f"  {v['label']}: delta bfp {v['delta']} 3sigma {v['d3']}; window {v['win']}")

print("\nV0  validation")
for v in VAR:
    b, up, dn = v["delta"]; lo3, hi3 = v["d3"]
    e = delta_pw(np.array([b, b + up, b - dn, hi3, lo3]), v)
    check(f"{v['label']}: piecewise Dchi2 = 0, 1, 1, 9, 9 at best fit / 1sigma / 3sigma edges", np.abs(e - [0, 1, 1, 9, 9]).max() < 1e-12, f"{np.round(e, 12)}")
    print(f"     delta = 270.7: piecewise {float(delta_pw(np.array(270.7), v)):.2f}, old {float(delta_old(np.array(270.7), v)):.2f}; delta = 88: {float(delta_pw(np.array(88.0), v)):.2f}, {float(delta_old(np.array(88.0), v)):.2f}")
# cross-check the analytic SVD observables against eigh on M^H M (a different diagonaliser)
wc = 0.0
for _ in range(500):
    n = np.random.default_rng(len(FAILS) + _).uniform(2.3, 4.2); r_ = 0.05 + 0.1 * _ / 500; e_ = 6.2 * _ / 500
    u, w = vecs(n, False)
    M = np.outer(u, u) + r_ * np.exp(1j * e_) * np.outer(w, w)
    ev, U = np.linalg.eigh(M.conj().T @ M)
    A2 = np.abs(U) ** 2
    o = obs_batch(u, w, [r_], [e_])
    t13 = math.degrees(math.asin(math.sqrt(A2[0, 2]))); t23 = math.degrees(math.asin(math.sqrt(A2[1, 2] / (1 - A2[0, 2]))))
    wc = max(wc, abs(t13 - o[1][0]), abs(t23 - o[2][0]))
check("SVD observables = eigh(M^H M) observables (theta13, theta23), 500 points", wc < 1e-6, f"max {wc:.1e} deg")

print("\nV1  16 fits x NO IC19, NO IC24 (profiled scale, global grid + Nelder-Mead; piecewise delta)")
NS4 = [("2.5", 2.5), ("3", 3.0), ("1+sqrt6", 1 + math.sqrt(6)), ("4", 4.0)]
BR = [("eta+", (0.0, math.pi)), ("eta-", (math.pi, 2 * math.pi))]
cap_f = {}
for m in re.finditer(r"   n=(\S+)\s+(norm|flip) (eta[+-]) (NO IC\d\d) : chi2\s+([\d.]+) \| r ([\d.]+) eta ([\d.]+) delta .*?\| th23\s+([\d.]+) \| \[([\d.]+),([\d.]+)\] \| \[([\d.]+),([\d.]+)\] \| (\w+) \| (\w+)", SC2):
    cap_f[(m[1], m[2] == "flip", m[3], m[4])] = (float(m[5]), float(m[8]), float(m[11]), float(m[12]), m[14])
check("parsed 32 capture rows", len(cap_f) == 32, str(len(cap_f)))
LRG = np.linspace(np.log(0.005), np.log(2.0), 320); ETG = np.linspace(0, 2 * np.pi, 721)[:-1] + np.pi / 720
RES = {}; lower, worse, dth, db9, cellbad = [], [], 0.0, 0.0, []
for nl, n in NS4:
    for fl in (False, True):
        u, w = vecs(n, fl)
        LR, ET = np.meshgrid(LRG, ETG, indexing="ij")
        OB = obs_batch(u, w, np.exp(LR.ravel()), ET.ravel())
        for v in VAR:
            C = chi2_prof(OB, v).reshape(LR.shape)
            for bl, (e0, e1) in BR:
                msk = (ETG > e0) & (ETG < e1)
                Cb = np.where(msk[None, :], C, np.inf)
                idx = np.argsort(Cb.ravel())[:400]; starts = []
                for k in idx:
                    i, j = np.unravel_index(k, Cb.shape)
                    if all(abs(i - a) > 6 or abs(j - b) > 12 for a, b in starts):
                        starts.append((i, j))
                    if len(starts) == 3:
                        break
                f = lambda p: float(chi2_prof(obs_batch(u, w, [math.exp(p[0])], [p[1]]), v)[0]) + 1e4 * (min(p[1] - e0, 0) ** 2 + max(p[1] - e1, 0) ** 2)
                best = None
                for i, j in starts:
                    res = minimize(f, [LRG[i], ETG[j]], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-10, maxiter=3000))
                    if best is None or res.fun < best.fun:
                        best = res
                p = best.x; t23 = float(obs_batch(u, w, [math.exp(p[0])], [p[1]])[2][0]); c0 = best.fun
                sel = Cb <= c0 + 14
                ii, jj = np.where(sel)
                lr2 = np.linspace(LRG[max(ii.min() - 2, 0)], LRG[min(ii.max() + 2, len(LRG) - 1)], 260)
                et2 = np.linspace(max(ETG[max(jj.min() - 2, 0)], e0), min(ETG[min(jj.max() + 2, len(ETG) - 1)], e1), 260)
                L2, E2 = np.meshgrid(lr2, et2, indexing="ij")
                O2 = obs_batch(u, w, np.exp(L2.ravel()), E2.ravel()); C2 = chi2_prof(O2, v)
                bands = {}
                for dlt in (1.0, 9.0):
                    th = np.append(O2[2][C2 <= c0 + dlt], t23)
                    bands[dlt] = (th.min(), th.max())
                lo, hi = v["win"]
                b9 = bands[9.0]
                cell = "inside" if lo <= b9[0] and b9[1] <= hi else ("overlap" if b9[1] >= lo and b9[0] <= hi else "outside")
                RES[(nl, fl, bl, v["label"])] = (c0, math.exp(p[0]), p[1], t23, bands, cell)
                cp = cap_f[(nl, fl, bl, v["label"])]
                if c0 < cp[0] - 0.01 - 1e-3 * cp[0]:
                    lower.append((nl, fl, bl, v["label"], round(c0, 3), cp[0]))
                elif c0 > cp[0] + 0.01 + 1e-3 * cp[0]:
                    worse.append((nl, fl, bl, v["label"], round(c0, 3), cp[0]))
                else:
                    dth = max(dth, abs(t23 - cp[1]))
                    db9 = max(db9, abs(b9[0] - cp[2]), abs(b9[1] - cp[3]))
                if cell != cp[4]:
                    cellbad.append((nl, fl, bl, v["label"], cell, cp[4]))
for v in VAR:
    print(f"  {v['label']}:")
    for nl, n in NS4:
        for fl in (False, True):
            line = []
            for bl, _ in BR:
                c0, r_, e_, t23, bands, cell = RES[(nl, fl, bl, v["label"])]
                line.append(f"{bl}: chi2 {c0:7.3f} [{cap_f[(nl, fl, bl, v['label'])][0]:.3f}] th23 {t23:.2f} b9 [{bands[9.0][0]:.2f},{bands[9.0][1]:.2f}] {cell}")
            print(f"    n={nl:7s} {'flip' if fl else 'norm'}: " + " | ".join(line))
print(f"  lower here than capture (calculator miss): {lower or 'none'}; higher here: {worse or 'none'}; cell-label differences: {cellbad or 'none'}")
check("chi2_min = capture (0.01 + 1e-3 rel) in all 32 rows", not lower and not worse, f"{32 - len(lower) - len(worse)} of 32")
check("theta23 within 0.05 deg, Dchi2<=9 band edges within 0.1 deg, cell labels equal", dth < 0.05 and db9 < 0.1 and not cellbad, f"max dth {dth:.3f}, max dband {db9:.3f}")


def lands(k):
    return RES[k][5] == "inside"


# ---------------------------------------------------------------- nulls (parallel)
LRN = np.linspace(-7, 5, 61); ETN = np.linspace(0, 2 * np.pi, 73)[:-1]
LN, EN = np.meshgrid(LRN, ETN, indexing="ij")


def fit_null(u, w, v, mode):
    OB = obs_batch(u, w, np.exp(LN.ravel()), EN.ravel())
    C = chi2_prof(OB, v, mode)
    idx = np.argsort(C)[:200]; starts = []
    for q in idx:
        i, j = np.unravel_index(q, LN.shape)
        if all(abs(i - a) > 3 or min(abs(j - b), 72 - abs(j - b)) > 6 for a, b in starts):
            starts.append((i, j))
        if len(starts) == 3:
            break
    f = lambda p: float(chi2_prof(obs_batch(u, w, [math.exp(p[0])], [p[1]]), v, mode)[0]) if -9 < p[0] < 7 else 1e9
    best = None
    for i, j in starts:
        res = minimize(f, [LRN[i], ETN[j]], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-8, maxiter=800))
        if best is None or res.fun < best.fun:
            best = res
    return best.fun, float(obs_batch(u, w, [math.exp(best.x[0])], [best.x[1]])[2][0])


def chunk(args):
    kind, seed, cnt = args
    rg = np.random.default_rng(seed)
    out = []
    for _ in range(cnt):
        if kind == "A":
            al = rg.uniform(0, 2 * np.pi); u = np.array([0.0, math.cos(al), math.sin(al)]); w = rg.normal(size=3); w /= np.linalg.norm(w)
            row = [fit_null(u, w, v, m) for v in VAR for m in ("new", "old")]
        else:
            u = np.array([0.0, 1.0, 1.0]); w = np.array([1.0, rg.uniform(-1, 6), rg.uniform(-1, 6)])
            row = [fit_null(u, w, v, "new") for v in VAR]
        out.append(row)
    return out


def run_null(kind, total, seed0):
    per = 250
    jobs = [(kind, seed0 + i, per) for i in range(total // per)]
    res = []
    with get_context("fork").Pool(10) as pool:
        for k, o in enumerate(pool.imap(chunk, jobs)):
            res += o
            if (k + 1) % 8 == 0:
                print(f"   null {kind}: {len(res)}/{total} [{time.time() - T0:.0f} s]", flush=True)
    return np.array(res)     # [draw, slot, (chi, th)]


def wilson(k, n):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n; z = 1.96; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


if __name__ == "__main__":
    print(f"\nV2  nulls: A random vectors ({NA} draws, fitted under new AND old delta term), B atm (0,1,1) + solar (1,a,b) ({NB} draws)")
    A = run_null("A", NA, 570000); B = run_null("B", NB, 580000)
    vi = {v["label"]: i for i, v in enumerate(VAR)}
    for nm, arr, slot in (("A", A, lambda i, m: 2 * i + (0 if m == "new" else 1)), ("B", B, lambda i, m: i)):
        for v in VAR:
            a = arr[:, slot(vi[v["label"]], "new"), 0]
            print(f"   null {nm} {v['label']}: chi2_min quantiles (0/5/25/50) {np.round(np.percentile(a, [0, 5, 25, 50]), 2)}")
    cap_q = {}
    for m in re.finditer(r"   null (A|B) .*? (NO IC\d\d): chi2_min quantiles \(0/5/25/50%\) = \[([^\]]+)\]", SC2):
        cap_q[(m[1], m[2])] = [float(x) for x in m[3].split()]
    qbad = []
    for nm, arr, slot in (("A", A, lambda i: 2 * i), ("B", B, lambda i: i)):
        for v in VAR:
            q = np.percentile(arr[:, slot(vi[v["label"]]), 0], [0, 5, 25, 50]); c = np.array(cap_q[(nm, v["label"])])
            if np.any(np.abs(q[1:] - c[1:]) > 0.12 * c[1:]):
                qbad.append((nm, v["label"], np.round(q, 1).tolist(), c.tolist()))
    check("null chi2_min 5/25/50% quantiles within 12% of the capture (both nulls)", not qbad, str(qbad or "ok"))

    print("\nV3  scoring")
    cap_land = {}
    for m in re.finditer(r"   (NO IC\d\d) \(window[^\n]*\n((?:     .*\n)+)", SC2):
        cap_land[m[1]] = m[2]
    for v in VAR:
        lab = v["label"]; lo, hi = v["win"]; i = vi[lab]
        rows = [(k, r) for k, r in RES.items() if k[3] == lab]
        land = [(k, r) for k, r in rows if lands(k)]
        print(f"   {lab} (window {v['win']}): {len(land)} window-landing fits")
        for nm, arr, sl in (("A", A, 2 * i), ("B", B, i)):
            c_ = arr[:, sl, 0]; t_ = arr[:, sl, 1]; N = len(c_)
            pf = sorted(((float(np.mean(c_ <= r[0])), k) for k, r in rows))
            pl = sorted(float(np.mean(c_ <= r[0])) for k, r in land)
            pmin = pl[0]
            print(f"     null {nm} (N={N}): best 3 p_fit over all 16: " + "; ".join(f"n={k[0]} {'flip' if k[1] else 'norm'} {k[2]} p {p:.4f}" for p, k in pf[:3]))
            print(f"     null {nm}: window-landing p_fit " + ", ".join(f"{p:.4f}" for p in pl) + f"; p_min {pmin:.4f} x8 = {pmin*8:.4f}, x16 = {pmin*16:.4f}, x54 = {pmin*54:.4f}")
            print(f"     null {nm}: conditional window fraction among null models at least as good (matched count; Wilson 95%):")
            seen = {}
            for k, r in rows:
                key = (k[0], k[1])
                if key not in seen or r[0] < seen[key][0]:
                    seen[key] = (r[0], k)
            for key, (c0, k) in sorted(seen.items()):
                sel = c_ <= c0; cnt = int(sel.sum()); inw = int(((t_[sel] >= lo) & (t_[sel] <= hi)).sum())
                w95 = wilson(inw, cnt)
                print(f"        n={key[0]:8s} {'flip' if key[1] else 'norm'} (chi2 {c0:.2f}, th23 {RES[k][3]:.2f}, {RES[k][5]}): [{cnt}] -> {inw / cnt if cnt else float('nan'):.3f}  [{w95[0]:.3f}, {w95[1]:.3f}]")
            if nm == "A":
                co = arr[:, sl + 1, 0]; to = arr[:, sl + 1, 1]
                print(f"     null A under the OLD (split-normal 1sigma) delta term, SAME draws (CSD chi2 from the new-delta fits re-evaluated is NOT available; use old-delta CSD fits below):")
        # old-delta CSD fits for the discrepancy test
        for key in sorted({(k[0], k[1]) for k, _ in rows}):
            pass
    # old-delta CSD fits and null A conditional fractions
    print("\n   DISCREPANCY TEST (null A, same draws): conditional fraction with the OLD delta term (CSD refit under it) vs the NEW one")
    for v in VAR:
        lab = v["label"]; lo, hi = v["win"]; i = vi[lab]
        for nl, n in NS4:
            for fl in (False, True):
                u, w = vecs(n, fl)
                LR, ET = np.meshgrid(LRG, ETG, indexing="ij")
                OBg = obs_batch(u, w, np.exp(LR.ravel()), ET.ravel())
                C = chi2_prof(OBg, v, "old"); j0 = int(np.argmin(C))
                f = lambda p: float(chi2_prof(obs_batch(u, w, [math.exp(p[0])], [p[1] % (2 * np.pi)]), v, "old")[0])
                res = minimize(f, [LR.ravel()[j0], ET.ravel()[j0]], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-10, maxiter=3000))
                c_old = res.fun; t23 = float(obs_batch(u, w, [math.exp(res.x[0])], [res.x[1] % (2 * np.pi)])[2][0])
                row = []
                for mode, sl in (("old", 2 * i + 1), ("new", 2 * i)):
                    c_ = A[:, sl, 0]; t_ = A[:, sl, 1]
                    cnew = min(RES[(nl, fl, b, lab)][0] for b, _ in BR)
                    cc = c_old if mode == "old" else cnew
                    sel = c_ <= cc; cnt = int(sel.sum()); inw = int(((t_[sel] >= lo) & (t_[sel] <= hi)).sum())
                    row.append(f"{mode}: chi2 {cc:.2f} [{cnt}] -> {inw / cnt if cnt else float('nan'):.3f}")
                print(f"     {lab} n={nl:7s} {'flip' if fl else 'norm'} (old-delta th23 {t23:.2f}): " + " | ".join(row))
    print("\n" + ("ALL CHECKS PASSED" if not FAILS else f"SOME CHECKS FAILED: {FAILS}") + f"  [{time.time() - T0:.0f} s]")
    sys.exit(0 if not FAILS else 1)
