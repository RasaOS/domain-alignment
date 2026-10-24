#!/usr/bin/env python3
"""
theta23-littlest-seesaw - D12 SCORED QUESTION (item #53), as pre-registered in README.md (812da29, cbc2d6c).
16 fits: n in {2.5, 3, 1+sqrt6, 4} x {normal, flipped} x eta branch {sin eta > 0, sin eta < 0}; each fitted on four NuFIT 6.0
variants with theta23 REMOVED from the chi^2 (theta12, theta13, delta, dm21, dm31; split-normal from bfp +1s/-1s; delta circular).
Predicted theta23 band = range over {chi^2 <= chi^2_min + 1} (and + 9), by constrained extremisation.  Per-variant 4-cell vs the 3-sigma window.
Octant reported, no pass/fail.  Null: same form with random vectors (u = (0, cos a, sin a), w isotropic), refit with the same chi^2;
p_fit = fraction of null models with chi^2_min <= the CSD(n) chi^2_min.  Family-wise: p_min x N_trials (16).
Params: m_a, m_b, eta (3) vs 5 observables = 2 dof.  IO variants cannot be fitted (m1 = 0 predicts NO): chi^2 reported, flagged.
Gate functions (analytic LS formulas, numeric diagonalisation) are re-validated first.  Context: no cycle projector.  Deterministic.
"""
import csv, math, sys, time
from pathlib import Path
import numpy as np, scipy
from scipy import optimize

HERE = Path(__file__).resolve().parent
D = math.pi / 180
rng = np.random.default_rng(20261023)
FAIL = []
T0 = time.time()


def check(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- data
def num(x):
    return float(str(x).strip().split()[0])


VAR = []
with open(HERE / "data/nufit6/nufit6_ranges.csv") as f:
    rows = [l for l in f if not l.startswith("#")]
for r in csv.DictReader(rows):
    d = {"label": f"{r['ordering']} {r['variant'].split()[0]}", "order": r["ordering"], "win": (num(r["theta23_3s_lo"]), num(r["theta23_3s_hi"]))}
    for k in ("theta12", "theta13", "delta", "dm21", "dm3l"):
        d[k] = (num(r[k + "_bfp"]), num(r[k + "_p1s"]), abs(num(r[k + "_m1s"])))
    VAR.append(d)
print("# D12 scored: Littlest Seesaw / CSD(n) refits with theta23 removed")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
for v in VAR:
    print(f"#   {v['label']}: theta12 {v['theta12']}, theta13 {v['theta13']}, delta {v['delta']}, dm21 {v['dm21']} (1e-5), dm3l {v['dm3l']} (1e-3), theta23 3s {v['win']}")


# ---------------------------------------------------------------- model (analytic, scalar)
def ls_obs(n, fl, ma, mb, eta):
    """-> dict th12, th13, th23, delta (deg), m2sq, m3sq (eV^2, m_a in eV).  Analytic formulas of 2307.13895 (as gated)."""
    x = 3 * mb * np.exp(1j * eta); y = math.sqrt(6) * mb * np.exp(1j * eta) * (n - 1)
    z = 2 * (ma + mb * np.exp(1j * eta) * (n - 1)**2)
    X, Y, Z = abs(x), abs(y), abs(z)
    A = np.angle(z) - eta
    B = math.atan2(Z * math.sin(A), X + Z * math.cos(A))
    den = Z * math.cos(A - B) - X * math.cos(B)
    t = 2 * Y / den
    if fl:
        t = -t
    s13 = math.sqrt((1 - 1 / math.sqrt(1 + t * t)) / 6) if den > 0 else math.sqrt((1 + 1 / math.sqrt(1 + t * t)) / 6)
    th13 = math.asin(min(s13, 1.0))
    th12 = math.atan(math.sqrt(max(1 - 3 * s13**2, 0)) / math.sqrt(2))
    eps = math.sqrt(2 / 3) * (math.sqrt(1 + t * t) - 1) / t * np.exp(-1j * B) if den > 0 else math.sqrt(2 / 3) * (-math.sqrt(1 + t * t) - 1) / t * np.exp(-1j * B)
    th23 = math.atan(abs(1 + eps) / abs(1 - eps))
    T = X**2 + 2 * Y**2 + Z**2; Dd = X**2 * Z**2 + Y**4 - 2 * X * Y**2 * Z * math.cos(A)
    m3 = 0.5 * T + 0.5 * math.sqrt(max(T * T - 4 * Dd, 0)); m2 = Dd / m3
    cd = -(math.cos(2 * th23) / (math.sin(2 * th23) + 1e-300)) * (1 - 5 * s13**2) / (2 * math.sqrt(2) * s13 * math.sqrt(max(1 - 3 * s13**2, 1e-300)))
    s12, c12, c13, s23, c23 = math.sin(th12), math.cos(th12), math.cos(th13), math.sin(th23), math.cos(th23)
    sd = (1 if fl else -1) * 24 * ma**3 * mb**3 * (n - 1) * math.sin(eta) / (m3 * m2 * (m3 - m2) * s12 * c12 * s13 * c13**2 * s23 * c23)
    return dict(th12=th12 / D, th13=th13 / D, th23=th23 / D, delta=math.degrees(math.atan2(sd, cd)) % 360, m2=m2, m3=m3, den=den)


def numeric_obs(m):
    H = m @ m.conj().T
    w, U = np.linalg.eigh(H); A = np.abs(U); s13 = A[0, 2]; c13 = math.sqrt(1 - s13**2)
    s12 = A[0, 1] / c13; s23 = A[1, 2] / c13; c12 = math.sqrt(1 - s12**2); c23 = math.sqrt(1 - s23**2)
    J = (U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0])).imag
    cd = (A[2, 0]**2 - (s12 * s23)**2 - (c12 * c23 * s13)**2) / (-2 * s12 * s23 * c12 * c23 * s13)
    sd = J / (s12 * c12 * s23 * c23 * s13 * c13**2)
    return dict(th12=math.degrees(math.asin(s12)), th13=math.degrees(math.asin(s13)), th23=math.degrees(math.asin(s23)),
                delta=math.degrees(math.atan2(sd, cd)) % 360, m2=w[1], m3=w[2], J=J)


def mnu(n, ma, mb, eta, fl):
    v = np.array([1.0, n - 2, n]) if fl else np.array([1.0, n, n - 2])
    return ma * np.array([[0, 0, 0], [0, 1, 1], [0, 1, 1]], float) + mb * np.exp(1j * eta) * np.outer(v, v)


# ---------------------------------------------------------------- chi^2 (theta23 removed)
def sn(x, c, up, dn):
    return ((x - c) / (up if x >= c else dn))**2


def chi2(o, v):
    d = (o["delta"] - v["delta"][0] + 180) % 360 - 180
    dc = d * 1.0
    up, dn = v["delta"][1], v["delta"][2]
    return (sn(o["th12"], *v["theta12"]) + sn(o["th13"], *v["theta13"]) + (dc / (up if dc >= 0 else dn))**2
            + sn(o["m2"] / 1e-5, *v["dm21"]) + sn(o["m3"] / 1e-3, *v["dm3l"]))


def obj(p, n, fl, v):
    if not (-20 < p[0] < 5 and -20 < p[1] < 5):
        return 1e6
    ma, mb, eta = math.exp(p[0]), math.exp(p[1]), p[2]
    try:
        o = ls_obs(n, fl, ma, mb, eta)
        if o["den"] <= 0 or not np.isfinite(o["delta"]):
            return 1e6
        c = chi2(o, v)
        return c if np.isfinite(c) else 1e6
    except (ZeroDivisionError, ValueError, OverflowError):
        return 1e6


# ---------------------------------------------------------------- validation
print("\nPART 0  validation (before any novel number)")
w = {"th12": 0, "th13": 0, "th23": 0, "m": 0, "dl": 0}; cnt = 0
for _ in range(1500):
    n = rng.uniform(2.3, 4.2); ma = rng.uniform(0.01, 0.03); mb = ma * rng.uniform(0.04, 0.2); eta = rng.uniform(0, 2 * math.pi)
    for fl in (False, True):
        a = ls_obs(n, fl, ma, mb, eta)
        if a["den"] <= 0:
            continue
        b = numeric_obs(mnu(n, ma, mb, eta, fl)); cnt += 1
        if math.sin(eta) * b["J"] > 0:      # paper's sign convention: normal J < 0 for sin eta > 0 (flipped opposite)
            pass
        bd = b["delta"]
        if (not fl and math.sin(eta) * b["J"] > 0) or (fl and math.sin(eta) * b["J"] < 0):
            bd = (360 - bd) % 360
        w["th12"] = max(w["th12"], abs(a["th12"] - b["th12"])); w["th13"] = max(w["th13"], abs(a["th13"] - b["th13"]))
        w["th23"] = max(w["th23"], abs(a["th23"] - b["th23"])); w["m"] = max(w["m"], abs(a["m3"] - b["m3"]) / b["m3"], abs(a["m2"] - b["m2"]) / b["m2"])
        w["dl"] = max(w["dl"], abs(((a["delta"] - bd + 180) % 360) - 180))
check("analytic observables = numerical diagonalisation (angles, masses, delta with the paper's sign convention)", max(w["th12"], w["th13"], w["th23"], w["dl"]) < 1e-8 and w["m"] < 1e-8,
      f"{cnt} configurations: angles {max(w['th12'], w['th13'], w['th23']):.1e} deg, delta {w['dl']:.1e} deg, masses {w['m']:.1e} rel")
# published fit reproduced from the chi^2 machinery (n = 3, NO IC19 centre) : r ~ 0.100, eta ~ 2.11
v0 = [v for v in VAR if v["label"] == "NO IC19"][0]
best = min((optimize.minimize(obj, [math.log(0.0158), math.log(0.0016), e0], args=(3.0, False, v0), method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000)) for e0 in (2.0, 2.2)), key=lambda r: r.fun)
o = ls_obs(3.0, False, math.exp(best.x[0]), math.exp(best.x[1]), best.x[2])
print(f"   n = 3 NO IC19 refit: r = {math.exp(best.x[1] - best.x[0]):.4f}, eta = {best.x[2] % (2*math.pi):.4f}, chi2 = {best.fun:.3f}; theta12 {o['th12']:.2f}, theta23 {o['th23']:.2f}, delta {o['delta']:.1f}")
check("refit (eta in the published 2.11 branch) with theta23 removed reproduces the published n = 3 solution (r 0.100 +- 0.008, eta 2.11 +- 0.15 at 3 sigma; theta23 45.5 +2.3 -2.4)", abs(math.exp(best.x[1] - best.x[0]) - 0.100) < 0.016 and abs(best.x[2] % (2*math.pi) - 2.11) < 0.3 and 43.1 <= o["th23"] <= 47.8,
      f"r {math.exp(best.x[1] - best.x[0]):.4f}, eta {best.x[2] % (2*math.pi):.3f}, theta23 {o['th23']:.2f}")

# ---------------------------------------------------------------- the 16 fits
NS = [("2.5", 2.5), ("3", 3.0), ("1+sqrt6", 1 + math.sqrt(6)), ("4", 4.0)]
BR = [("eta+", (0.05, math.pi - 0.05)), ("eta-", (math.pi + 0.05, 2 * math.pi - 0.05))]


def fit_branch(n, fl, v, eb):
    best = None
    for r0 in (0.05, 0.1, 0.2, 0.35):
        for e0 in np.linspace(eb[0] + 0.2, eb[1] - 0.2, 5):
            ma0 = 0.0158
            res = optimize.minimize(lambda p: obj(p, n, fl, v) + (1e4 * (p[2] - eb[1])**2 if p[2] > eb[1] else 0) + (1e4 * (eb[0] - p[2])**2 if p[2] < eb[0] else 0),
                                    [math.log(ma0), math.log(ma0 * r0), e0], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-11, maxiter=3000))
            if eb[0] <= res.x[2] <= eb[1] and (best is None or res.fun < best.fun):
                best = res
    return best


def theta23_of(p, n, fl):
    try:
        return ls_obs(n, fl, math.exp(min(max(p[0], -20), 5)), math.exp(min(max(p[1], -20), 5)), p[2])["th23"]
    except (ZeroDivisionError, ValueError, OverflowError):
        return 45.0


def hessian(p, n, fl, v, h=2e-4):
    f0 = obj(p, n, fl, v); H = np.zeros((3, 3)); e = np.eye(3) * h
    for i in range(3):
        for j in range(3):
            H[i, j] = (obj(p + e[i] + e[j], n, fl, v) - obj(p + e[i] - e[j], n, fl, v) - obj(p - e[i] + e[j], n, fl, v) + obj(p - e[i] - e[j], n, fl, v)) / (4 * h * h)
    return 0.5 * (H + H.T)


BANDEDGE = []


def band(p0, chi_min, dchi, n, fl, v, eb, nsamp=60000):
    """theta23 range over {chi^2 <= chi_min + dchi}: Hessian-scaled ball sampling (radius 2.5 x the quadratic ellipsoid) + acceptance; includes the best point."""
    H = hessian(p0, n, fl, v)
    w_, Q = np.linalg.eigh(H)
    w_ = np.maximum(w_, 1e-3)
    Lm = Q / np.sqrt(w_)
    u = rng.normal(size=(nsamp, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True); u *= (rng.uniform(size=(nsamp, 1)) ** (1 / 3)) * 2.5
    X = p0 + math.sqrt(2 * dchi) * (u @ Lm.T)
    ths = [theta23_of(p0, n, fl)]; edge = 0
    for x, uu in zip(X, u):
        if eb[0] <= x[2] <= eb[1] and obj(x, n, fl, v) <= chi_min + dchi:
            ths.append(theta23_of(x, n, fl))
            if np.linalg.norm(uu) > 2.25:
                edge += 1
    BANDEDGE.append(edge)
    return min(ths), max(ths)


print("\nPART 1  the 16 fits x 4 variants (chi^2 over theta12, theta13, delta, dm21, dm31; 2 dof; theta23 is a prediction)")
print("   columns: model, branch, variant: chi2_min | r, eta | predicted theta23 (best) | band Dchi2<=1 | band Dchi2<=9 | octant | vs 3-sigma window")
RES = {}
for nl, n in NS:
    for fl in (False, True):
        for bl, eb in BR:
            for v in VAR:
                b = fit_branch(n, fl, v, eb)
                if b is None or b.fun > 5e5:
                    print(f"   n={nl:8s} {'flip' if fl else 'norm'} {bl} {v['label']:8s}: no valid fit"); RES[(nl, fl, bl, v["label"])] = None; continue
                p = b.x; t23 = theta23_of(p, n, fl)
                if v["order"] == "IO":
                    b1 = b9 = (t23, t23)
                else:
                    b1 = band(p, b.fun, 1.0, n, fl, v, eb); b9 = band(p, b.fun, 9.0, n, fl, v, eb)
                lo, hi = v["win"]
                cell = "inside" if lo <= b9[0] and b9[1] <= hi else ("overlap" if b9[1] >= lo and b9[0] <= hi else "outside")
                cell1 = "inside" if lo <= b1[0] and b1[1] <= hi else ("overlap" if b1[1] >= lo and b1[0] <= hi else "outside")
                RES[(nl, fl, bl, v["label"])] = (b.fun, t23, b1, b9, p)
                print(f"   n={nl:8s} {'flip' if fl else 'norm'} {bl} {v['label']:8s}: chi2 {b.fun:9.3f} | r {math.exp(p[1]-p[0]):.4f} eta {p[2]:.3f} | th23 {t23:6.2f} | [{b1[0]:5.2f},{b1[1]:5.2f}] | [{b9[0]:5.2f},{b9[1]:5.2f}] | {'upper' if t23 > 45 else 'lower'} | 1s:{cell1} 9:{cell}")
print(f"   band sampling: accepted points near the sampling radius edge (|u|>2.25) per band: max {max(BANDEDGE)} (0 = region fully inside the sampled ball)")
print(f"   [{time.time() - T0:.0f} s]")

# ---------------------------------------------------------------- null
print("\nPART 2  null: random vectors, same chi^2, same free parameters (m_a, m_b, eta)")
NNULL = 3000
def null_fit(v, u, wv):
    base = np.outer(u, u); w2 = np.outer(wv, wv)
    def f(p):
        m = math.exp(p[0]) * base + math.exp(p[1]) * np.exp(1j * p[2]) * w2
        try:
            o = numeric_obs(m)
        except Exception:
            return 1e6
        if not (np.isfinite(o["delta"]) and o["m2"] > 0):
            return 1e6
        return chi2(o, v)
    best = 1e9; bt = None
    for e0 in (0.7, 2.4, 4.0, 5.5):
        for r0 in (0.05, 0.2):
            res = optimize.minimize(f, [math.log(0.0158), math.log(0.0158 * r0), e0], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-8, maxiter=600))
            if res.fun < best:
                best = res.fun; bt = res.x
    return best, bt
NO_VARS = [v for v in VAR if v["order"] == "NO"]
nullchi = {v["label"]: [] for v in NO_VARS}; nullth = {v["label"]: [] for v in NO_VARS}
for k in range(NNULL):
    al = rng.uniform(0, 2 * math.pi); u = np.array([0, math.cos(al), math.sin(al)]); wv = rng.normal(size=3); wv /= np.linalg.norm(wv)
    for v in NO_VARS:
        c, bt = null_fit(v, u, wv)
        nullchi[v["label"]].append(c)
        m = math.exp(bt[0]) * np.outer(u, u) + math.exp(bt[1]) * np.exp(1j * bt[2]) * np.outer(wv, wv)
        nullth[v["label"]].append(numeric_obs(m)["th23"])
    if (k + 1) % 500 == 0:
        print(f"   null {k + 1}/{NNULL} [{time.time() - T0:.0f} s]")
for v in NO_VARS:
    a = np.array(nullchi[v["label"]]); print(f"   {v['label']}: null chi2_min quantiles (0/5/25/50) = {np.round(np.percentile(a, [0, 5, 25, 50]), 2)}")

print("\nPART 3  scoring (NO variants; IO cannot be fitted by m1 = 0)")
NTR = 16
pmin = {}
for v in NO_VARS:
    a = np.array(nullchi[v["label"]]); th = np.array(nullth[v["label"]])
    for (nl, fl, bl, lab), r in sorted(RES.items(), key=lambda kv: (kv[0][3], kv[0][0], kv[0][1], kv[0][2])):
        if lab != v["label"] or r is None:
            continue
        p = (np.sum(a <= r[0]) + 0) / len(a)
        lo, hi = v["win"]
        sel = a <= r[0]
        fr = np.mean((th[sel] >= lo) & (th[sel] <= hi)) if sel.sum() > 0 else float('nan')
        pmin.setdefault(lab, []).append((p, nl, fl, bl, r[0], sel.sum(), fr))
    pm = sorted(pmin[v["label"]])
    print(f"   {v['label']}: best 5 fits by null p_fit (p = fraction of {len(a)} null models with chi2_min <= the CSD fit):")
    for p, nl, fl, bl, c, ns_, fr in pm[:5]:
        print(f"      n={nl} {'flip' if fl else 'norm'} {bl}: chi2 {c:.3f}, p_fit {p:.4f} (null models at least as good: {ns_}; their theta23 in this variant's window: {fr})")
    p0 = pm[0][0]
    print(f"      p_min {p0:.4f} (floor 1/{len(a)}) x N_trials {NTR} = {p0 * NTR:.4f}  -> {'below' if p0 * NTR < 0.05 else 'not below'} 0.05")
print("\n   fits whose Dchi2<=9 band lies inside the variant's 3-sigma window (the 'lands in the window' cases) and their p_fit:")
INW = {}
for v in NO_VARS:
    a = np.array(nullchi[v["label"]])
    for (nl, fl, bl, lab), r in sorted(RES.items(), key=lambda kv: kv[0][:3]):
        if lab != v["label"] or r is None: continue
        lo, hi = v["win"]
        if lo <= r[3][0] and r[3][1] <= hi:
            INW.setdefault(lab, []).append(np.sum(a <= r[0]) / len(a))
            print(f"      {lab} n={nl} {'flip' if fl else 'norm'} {bl}: chi2 {r[0]:.2f}, theta23 {r[1]:.2f} band9 [{r[3][0]:.2f},{r[3][1]:.2f}], p_fit {np.sum(a <= r[0]) / len(a):.4f}")
    print(f"      {v['label']}: p_min among the window-landing fits {min(INW[v['label']]):.4f} x N_trials {NTR} = {min(INW[v['label']]) * NTR:.4f}  ({len(INW[v['label']])} such fits)")

print("\nPART 5  exploratory control (not pre-registered): n as a continuous parameter, best branch, NO variants")
print("   n     normal: chi2, theta23     flipped: chi2, theta23   (per variant; window in brackets)")
for v in NO_VARS:
    print(f"   {v['label']} window {v['win']}:")
    ok_n = []
    for n in np.arange(1.5, 5.01, 0.25):
        row = []
        for fl in (False, True):
            best = None
            for bl, eb in BR:
                b = fit_branch(n, fl, v, eb)
                if b is not None and (best is None or b.fun < best.fun):
                    best = b
            row.append((best.fun, theta23_of(best.x, n, fl)) if best else (float('nan'), float('nan')))
        print(f"      n = {n:4.2f}: {row[0][0]:8.2f} {row[0][1]:6.2f}    {row[1][0]:8.2f} {row[1][1]:6.2f}")
        for (c, t), fl in zip(row, (False, True)):
            if c == c and c <= 9 and v["win"][0] <= t <= v["win"][1]:
                ok_n.append((round(float(n), 2), 'flip' if fl else 'norm'))
    print(f"      (n, orientation) with chi2 <= 9 and theta23 inside the window: {ok_n}")

print("\nPART 4  IO variants: chi2_min of the best fit (the m1 = 0 normal-hierarchy model against inverted data)")
for v in [x for x in VAR if x["order"] == "IO"]:
    cs = [(r[0], k) for k, r in RES.items() if k[3] == v["label"] and r is not None]
    print(f"   {v['label']}: min chi2 over the 16 fits = {min(cs)[0]:.1f} ({min(cs)[1][:3]}) -> not fittable (dm3l sign)")
print("\n" + "=" * 78)
if FAIL:
    print("RUN FAILED validation:", FAIL); sys.exit(1)
print(f"RUN COMPLETE (validation passed). [{time.time() - T0:.0f} s]")
