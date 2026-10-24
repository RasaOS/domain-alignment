#!/usr/bin/env python3
"""
theta23-littlest-seesaw - D12 RERUN (item #59) from adversary-4's challenge (files/R2-D12-challenge.md, all eight adopted).
Differences from ls_scored.py (loaded by AST for the model/fit/band functions; its capture is untouched):
 (1) the delta chi^2 is PIECEWISE through NuFIT's 1sigma AND 3sigma edges: sqrt(Dchi2) is linear in the signed distance d from the best fit,
     through (0,0), (edge_1sigma, 1), (edge_3sigma, 3) on each side (3sigma edges as printed, unwrapped), extended with the last slope;
     on the circle the minimum over d, d-360, d+360.  An approximation to the profile, not the NuFIT profile.  Other observables: split-normal from 1sigma as before.
 (2) 16 fits and the null rerun with it;  (3) trial counts stated for theta23 (8 = n x orientation; eta branches are one prediction) and for fit quality (16), and R2-wide 54;
 (4) conditional theta23 null: among null models at least as good as a CSD fit, the window fraction; null A = random vectors (as before), null B = atmospheric vector
     fixed (0,1,1), solar vector (1, a, b) with a, b ~ U[-1, 6] (CSD(n) is the line b = a - 2): same free parameters, matched-fit counts reported;
 (7) IO variants dropped (normal-ordering prediction by construction).
Context: no cycle projector.  Deterministic.  Exit 0 iff validation passes.
"""
import ast, csv, math, sys, time
from pathlib import Path
import numpy as np, scipy
from scipy import optimize

HERE = Path(__file__).resolve().parent
T0 = time.time()
rng = np.random.default_rng(20261024)
FAIL = []

# ---- load the model/fit functions of ls_scored.py (not its top-level run)
tree = ast.parse((HERE / "ls_scored.py").read_text())
keep = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
keep += [n for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in ("D", "NS", "BR", "BANDEDGE") for t in n.targets)]
NS_ = {"math": math, "np": np, "optimize": optimize, "rng": rng, "csv": csv, "Path": Path, "HERE": HERE, "FAIL": FAIL}
exec(compile(ast.Module(body=keep, type_ignores=[]), "ls_scored.py", "exec"), NS_)
ls_obs, numeric_obs, theta23_of, fit_branch, band, sn, obj_old = NS_["ls_obs"], NS_["numeric_obs"], NS_["theta23_of"], NS_["fit_branch"], NS_["band"], NS_["sn"], NS_["obj"]
NS, BR = NS_["NS"], NS_["BR"]


def check(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAIL.append(name)


def num(x):
    return float(str(x).strip().split()[0])


VAR = []
with open(HERE / "data/nufit6/nufit6_ranges.csv") as f:
    rows = [l for l in f if not l.startswith("#")]
for r in csv.DictReader(rows):
    d = {"label": f"{r['ordering']} {r['variant'].split()[0]}", "order": r["ordering"], "win": (num(r["theta23_3s_lo"]), num(r["theta23_3s_hi"]))}
    for k in ("theta12", "theta13", "delta", "dm21", "dm3l"):
        d[k] = (num(r[k + "_bfp"]), num(r[k + "_p1s"]), abs(num(r[k + "_m1s"])))
    d["delta3"] = (num(r["delta_3s_lo"]), num(r["delta_3s_hi"]))
    VAR.append(d)
NOV = [v for v in VAR if v["order"] == "NO"]       # (7) IO dropped: m1 = 0 predicts normal ordering


# ---- (1) piecewise delta profile
def dchi_delta(delta_model, v):
    b, up, dn = v["delta"]; lo3, hi3 = v["delta3"]
    e1 = {+1: up, -1: dn}; e3 = {+1: hi3 - b, -1: b - lo3}
    best = 1e18
    for k in (0, -360, 360):
        d = delta_model - b + k
        sg = 1 if d >= 0 else -1; a = abs(d)
        if a <= e1[sg]:
            s = a / e1[sg]
        elif a <= e3[sg]:
            s = 1 + 2 * (a - e1[sg]) / (e3[sg] - e1[sg])
        else:
            s = 3 + 2 * (a - e3[sg]) / (e3[sg] - e1[sg])
        best = min(best, s * s)
    return best


def chi2_new(o, v):
    return (sn(o["th12"], *v["theta12"]) + sn(o["th13"], *v["theta13"]) + dchi_delta(o["delta"] % 360, v)
            + sn(o["m2"] / 1e-5, *v["dm21"]) + sn(o["m3"] / 1e-3, *v["dm3l"]))


NS_["chi2"] = chi2_new
print("# D12 rerun: delta chi^2 from NuFIT 1sigma + 3sigma (piecewise), IO dropped, conditional theta23 null")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
for v in NOV:
    print(f"#   {v['label']}: delta bfp {v['delta']} 3sigma {v['delta3']}; theta23 3s window {v['win']}")

print("\nPART 0  validation")
for v in NOV:
    b, up, dn = v["delta"]; lo3, hi3 = v["delta3"]
    e = [dchi_delta(b + up, v), dchi_delta(b - dn, v), dchi_delta(b + (hi3 - b), v), dchi_delta(b - (b - lo3), v), dchi_delta(b, v)]
    check(f"{v['label']}: piecewise profile = 1 at the 1sigma edges, 9 at the 3sigma edges, 0 at the best fit", max(abs(e[0] - 1), abs(e[1] - 1), abs(e[2] - 9), abs(e[3] - 9), abs(e[4])) < 1e-12, f"{[round(x, 12) for x in e]}")
    split = lambda d_: ((d_ - b) / (up if d_ >= b else dn))**2
    print(f"   {v['label']}: delta = 270.7: Dchi2 piecewise {dchi_delta(270.7, v):.2f} vs split-normal 1sigma {split(270.7):.2f}; delta = 88: {dchi_delta(88.0, v):.2f} vs {split(88.0):.2f}")
cnt = 0; worst = 0
for _ in range(2000):
    n = rng.uniform(2.3, 4.2); ma = rng.uniform(0.01, 0.03); mb = ma * rng.uniform(0.04, 0.2); eta = rng.uniform(0, 2 * math.pi)
    a = ls_obs(n, False, ma, mb, eta)
    if a["den"] <= 0:
        continue
    bb = numeric_obs(np.array([[0, 0, 0], [0, 1, 1], [0, 1, 1]], float) * ma + mb * np.exp(1j * eta) * np.outer([1, n, n - 2], [1, n, n - 2]))
    worst = max(worst, abs(a["th23"] - bb["th23"]), abs(a["th13"] - bb["th13"])); cnt += 1
check("analytic observables = numerical diagonalisation (re-check)", worst < 1e-8, f"{cnt} configurations, max {worst:.1e} deg")

# ---- the 16 fits
print("\nPART 1  16 fits x NO IC19, NO IC24 (nominal 2 dof; bands are DESCRIPTIVE: not meaningful for poor or non-Gaussian fits)")
RES = {}
for nl, n in NS:
    for fl in (False, True):
        for bl, eb in BR:
            for v in NOV:
                b = fit_branch(n, fl, v, eb)
                if b is None or b.fun > 5e5:
                    RES[(nl, fl, bl, v["label"])] = None; print(f"   n={nl:8s} {'flip' if fl else 'norm'} {bl} {v['label']}: no valid fit"); continue
                p = b.x; t23 = theta23_of(p, n, fl)
                b1 = band(p, b.fun, 1.0, n, fl, v, eb); b9 = band(p, b.fun, 9.0, n, fl, v, eb)
                lo, hi = v["win"]
                cell = "inside" if lo <= b9[0] and b9[1] <= hi else ("overlap" if b9[1] >= lo and b9[0] <= hi else "outside")
                RES[(nl, fl, bl, v["label"])] = (b.fun, t23, b1, b9, p, cell)
                od = ls_obs(n, fl, math.exp(p[0]), math.exp(p[1]), p[2])
                print(f"   n={nl:8s} {'flip' if fl else 'norm'} {bl} {v['label']:8s}: chi2 {b.fun:7.3f} | r {math.exp(p[1]-p[0]):.4f} eta {p[2]:.3f} delta {od['delta']:6.1f} | th23 {t23:6.2f} | [{b1[0]:5.2f},{b1[1]:5.2f}] | [{b9[0]:5.2f},{b9[1]:5.2f}] | {'upper' if t23 > 45 else 'lower'} | {cell}")
print(f"   [{time.time() - T0:.0f} s]")

# ---- nulls
def null_fit(v, u, wv):
    base = np.outer(u, u); w2 = np.outer(wv, wv)
    def f(p):
        if not (-20 < p[0] < 5 and -20 < p[1] < 5):
            return 1e6
        m = math.exp(p[0]) * base + math.exp(p[1]) * np.exp(1j * p[2]) * w2
        try:
            o = numeric_obs(m)
            c = chi2_new(o, v)
        except (ZeroDivisionError, ValueError, OverflowError, np.linalg.LinAlgError):
            return 1e6
        return c if np.isfinite(c) and o["m2"] > 0 else 1e6
    best = 1e9; bt = None
    for e0 in (0.7, 2.4, 4.0, 5.5):
        for r0 in (0.05, 0.2):
            res = optimize.minimize(f, [math.log(0.0158), math.log(0.0158 * r0), e0], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-8, maxiter=600))
            if res.fun < best:
                best = res.fun; bt = res.x
    m = math.exp(bt[0]) * base + math.exp(bt[1]) * np.exp(1j * bt[2]) * w2
    return best, numeric_obs(m)["th23"]


NA, NB = 3000, 6000
NUL = {"A": {v["label"]: [] for v in NOV}, "B": {v["label"]: [] for v in NOV}}
import warnings; warnings.filterwarnings("ignore")
print("\nPART 2  nulls (same chi^2, same 3 free parameters)")
for kk in range(max(NA, NB)):
    if kk < NA:
        al = rng.uniform(0, 2 * math.pi); u = np.array([0, math.cos(al), math.sin(al)]); wv = rng.normal(size=3); wv /= np.linalg.norm(wv)
        for v in NOV:
            NUL["A"][v["label"]].append(null_fit(v, u, wv))
    if kk < NB:
        u = np.array([0, 1.0, 1.0]); wv = np.array([1.0, rng.uniform(-1, 6), rng.uniform(-1, 6)])
        for v in NOV:
            NUL["B"][v["label"]].append(null_fit(v, u, wv))
    if (kk + 1) % 1000 == 0:
        print(f"   null draws {kk + 1}/{max(NA, NB)} [{time.time() - T0:.0f} s]")
for nm, desc in (("A", "random vectors"), ("B", "atm (0,1,1) fixed, solar (1,a,b), a,b ~ U[-1,6]")):
    for v in NOV:
        a = np.array([c for c, t in NUL[nm][v["label"]]])
        print(f"   null {nm} ({desc}) {v['label']}: chi2_min quantiles (0/5/25/50%) = {np.round(np.percentile(a, [0, 5, 25, 50]), 2)}")

# ---- scoring
print("\nPART 3  scoring")
NT_THETA23, NT_FIT, NT_R2 = 8, 16, 54
for v in NOV:
    lo, hi = v["win"]
    print(f"   {v['label']} (window {v['win']}):")
    rows = [(k, r) for k, r in RES.items() if k[3] == v["label"] and r is not None]
    land = [(k, r) for k, r in rows if r[5] == "inside"]
    for nm in ("A", "B"):
        arr = np.array([c for c, t in NUL[nm][v["label"]]]); th = np.array([t for c, t in NUL[nm][v["label"]]])
        pf = sorted(((np.sum(arr <= r[0]) / len(arr), k, r) for k, r in rows), key=lambda x: x[0])
        print(f"     null {nm}: best 3 p_fit over all {len(rows)} fits: " + "; ".join(f"n={k[0]} {'flip' if k[1] else 'norm'} {k[2]} chi2 {r[0]:.2f} p {p:.4f}" for p, k, r in pf[:3]))
        if land:
            pl = sorted(((np.sum(arr <= r[0]) / len(arr), k, r) for k, r in land), key=lambda x: x[0])
            pmin = pl[0][0]
            print(f"     null {nm}: window-landing fits ({len(land)}): p_fit " + ", ".join(f"{p:.4f}" for p, k, r in pl) + f"; p_min {pmin:.4f} x8 = {pmin*8:.4f}, x16 = {pmin*16:.4f}, x54 = {pmin*54:.4f}")
        # conditional theta23 null for every CSD(n, orientation) once (best branch) and for the window-landing set
        print(f"     null {nm}: conditional window fraction among null models at least as good (matched count in brackets):")
        seen = {}
        for k, r in rows:
            key = (k[0], k[1])
            if key not in seen or r[0] < seen[key][0]:
                seen[key] = (r[0], k)
        for key, (c, k) in sorted(seen.items()):
            sel = arr <= c
            frac = np.mean((th[sel] >= lo) & (th[sel] <= hi)) if sel.sum() else float('nan')
            print(f"        n={key[0]:8s} {'flip' if key[1] else 'norm'} (chi2 {c:.2f}, theta23 {RES[k][1]:.2f}, {RES[k][5]}): [{int(sel.sum())}] -> {frac:.3f}" if sel.sum() else f"        n={key[0]:8s} {'flip' if key[1] else 'norm'} (chi2 {c:.2f}): [0]")
    csd_fraction = sum(1 for key, (c, k) in seen.items() if RES[k][5] == "inside") / len(seen)
    print(f"     CSD set: {sum(1 for key,(c,k) in seen.items() if RES[k][5]=='inside')} of {len(seen)} (n, orientation) predictions have the whole Dchi2<=9 band inside the window ({csd_fraction:.3f})")
print("\n" + "=" * 78)
if FAIL:
    print("RUN FAILED validation:", FAIL); sys.exit(1)
print(f"RUN COMPLETE (validation passed). [{time.time() - T0:.0f} s]")
