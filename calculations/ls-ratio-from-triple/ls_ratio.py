#!/usr/bin/env python3
"""
ls-ratio-from-triple (item #30, R2): is the LS CSD(3) ratio r = m_b/m_a, fitted to NuFIT 6.0 NO with theta23 removed,
equal (inside its 1-sigma profile interval) to a member of a pre-registered set C of triple-fixed numbers, beyond
a same-size random-set null?  Plus the two flavor-sector-modifications survivors written in LS form.
Pre-registration: README.md (committed before this run).  kappa is canon; its use as an LS ratio is a MODIFICATION.
Model, chi^2 and data are loaded from theta23-littlest-seesaw (ls_scored.py and ls_scored2.py functions by AST; not copied).
Context: no cycle projector.  Deterministic (seed 20261025).  Exit 0 iff every gate passes.
"""
import ast, csv, math, os, sys, time
from pathlib import Path
import numpy as np, scipy
from scipy import optimize, stats

HERE = Path(__file__).resolve().parent
CALC = HERE.parent
LS = CALC / "theta23-littlest-seesaw"
T0 = time.time()
rng = np.random.default_rng(20261025)
FAIL = []


def gate(name, ok, detail=""):
    print(f"  GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- load LS model + chi^2 (#59) by AST
NS_ = {"math": math, "np": np, "optimize": optimize, "rng": rng, "csv": csv, "Path": Path, "HERE": LS, "FAIL": FAIL}
t1 = ast.parse((LS / "ls_scored.py").read_text())
keep = [n for n in t1.body if isinstance(n, ast.FunctionDef) and n.name in ("ls_obs", "numeric_obs", "sn", "obj", "fit_branch", "mnu")]
keep += [n for n in t1.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in ("D", "BR") for t in n.targets)]
t2 = ast.parse((LS / "ls_scored2.py").read_text())
keep += [n for n in t2.body if isinstance(n, ast.FunctionDef) and n.name in ("dchi_delta", "chi2_new")]
exec(compile(ast.Module(body=keep, type_ignores=[]), "ls_scored+ls_scored2", "exec"), NS_)
NS_["chi2"] = NS_["chi2_new"]            # obj() in ls_scored.py calls chi2(): the #59 piecewise-delta chi^2
ls_obs, numeric_obs, sn, obj, fit_branch, mnu, BR = (NS_[k] for k in ("ls_obs", "numeric_obs", "sn", "obj", "fit_branch", "mnu", "BR"))


def num(x):
    return float(str(x).strip().split()[0])


VAR = []
with open(LS / "data/nufit6/nufit6_ranges.csv") as f:
    rows = [l for l in f if not l.startswith("#")]
for r in csv.DictReader(rows):
    if r["ordering"] != "NO":
        continue
    d = {"label": f"NO {r['variant'].split()[0]}"}
    for k in ("theta12", "theta13", "theta23", "delta", "dm21", "dm3l"):
        d[k] = (num(r[k + "_bfp"]), num(r[k + "_p1s"]), abs(num(r[k + "_m1s"])))
    d["delta3"] = (num(r["delta_3s_lo"]), num(r["delta_3s_hi"]))
    VAR.append(d)
COSMO = []
with open(CALC / "flavor-sector-modifications/data/cosmology_bounds.csv") as f:
    for r in csv.DictReader([l for l in f if not l.startswith("#")]):
        COSMO.append((f"{r['source']} {r['model']}", float(r["sum_mnu_max_eV"])))
MASS = {}
with open(CALC / "flavor-emergence-baseline/data/running_masses_hz2020.csv") as f:
    for r in csv.DictReader([l for l in f if not l.startswith("#")]):
        if r["scale"] == "MZ" and r["name"] in ("mmu", "mtau"):
            MASS[r["name"]] = float(r["value"]) * (1e-3 if r["unit"] == "MeV" else 1.0)
KDEF = math.sqrt(MASS["mmu"] / MASS["mtau"])

print("# ls-ratio-from-triple: LS CSD(3) ratio m_b/m_a vs triple-fixed numbers (MODIFICATION, not canon)")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
print(f"# kappa_def = sqrt(mmu/mtau) at M_Z = sqrt({MASS['mmu']}/{MASS['mtau']}) = {KDEF:.8f}; canon kappa = 0.24 (sensitivity only)")
print(f"# cosmology bounds (95%): {COSMO}")

# ---------------------------------------------------------------- gates
print("\nPART 0  gates")
worst = 0; cnt = 0
for _ in range(1500):
    n = rng.uniform(2.3, 4.2); ma = rng.uniform(0.01, 0.03); mb = ma * rng.uniform(0.04, 0.2); eta = rng.uniform(0, 2 * math.pi)
    for fl in (False, True):
        a = ls_obs(n, fl, ma, mb, eta)
        if a["den"] <= 0:
            continue
        b = numeric_obs(mnu(n, ma, mb, eta, fl)); cnt += 1
        worst = max(worst, abs(a["th12"] - b["th12"]), abs(a["th13"] - b["th13"]), abs(a["th23"] - b["th23"]),
                    abs(a["m2"] - b["m2"]) / b["m2"], abs(a["m3"] - b["m3"]) / b["m3"])
gate("G1 analytic LS observables = numerical diagonalisation", worst < 1e-8, f"{cnt} configurations, max dev {worst:.1e}")
# G2 King 1512.07531 Table 1 benchmark (eV)
o = ls_obs(3.0, False, 26.57e-3, 2.684e-3, 2 * math.pi / 3)
b = numeric_obs(mnu(3.0, 26.57e-3, 2.684e-3, 2 * math.pi / 3, False))
m2, m3 = math.sqrt(o["m2"]) * 1e3, math.sqrt(o["m3"]) * 1e3
dd = min(abs(o["delta"] - 273.3), abs(o["delta"] - 86.7))
print(f"   benchmark: th12 {o['th12']:.3f} th13 {o['th13']:.3f} th23 {o['th23']:.3f} delta {o['delta']:.2f} (numeric {b['delta']:.2f}) m2 {m2:.3f} m3 {m3:.3f} meV")
gate("G2 King Table 1 (34.3, 8.67, 45.8 deg; m2 8.59, m3 49.8 meV; |delta| 86.7 up to sign convention)",
     abs(o["th12"] - 34.3) < 0.05 and abs(o["th13"] - 8.67) < 0.005 and abs(o["th23"] - 45.8) < 0.05 and abs(m2 - 8.59) < 0.005 and abs(m3 - 49.8) < 0.05 and dd < 0.05,
     f"dev th12 {o['th12']-34.3:+.3f} th13 {o['th13']-8.67:+.4f} th23 {o['th23']-45.8:+.3f} m2 {m2-8.59:+.4f} m3 {m3-49.8:+.3f} delta {dd:.3f}")

# ---------------------------------------------------------------- step 1: fits and r profiles
REF59 = {("norm", "eta+", "NO IC19"): 3.630, ("norm", "eta+", "NO IC24"): 3.182, ("norm", "eta-", "NO IC19"): 11.285, ("norm", "eta-", "NO IC24"): 19.594,
         ("flip", "eta+", "NO IC19"): 10.654, ("flip", "eta+", "NO IC24"): 19.753, ("flip", "eta-", "NO IC19"): 3.528, ("flip", "eta-", "NO IC24"): 3.001}


def pen(p, eb):
    return (1e4 * (p[-1] - eb[1])**2 if p[-1] > eb[1] else 0) + (1e4 * (eb[0] - p[-1])**2 if p[-1] < eb[0] else 0)


def prof(lr, fl, v, eb, warm):
    """min over (log m_a, eta in branch) of chi^2 at fixed log r; warm-started + 5 eta starts."""
    f = lambda q: obj([q[0], q[0] + lr, q[1]], 3.0, fl, v) + pen(q, eb)
    starts = [warm] + [[warm[0], e0] for e0 in np.linspace(eb[0] + 0.2, eb[1] - 0.2, 5)]
    best = None
    for s in starts:
        res = optimize.minimize(f, s, method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
        if eb[0] <= res.x[1] <= eb[1] and (best is None or res.fun < best.fun):
            best = res
    return best


print("\nPART 1  n = 3 fits (theta23 removed, 2 nominal dof) and the r = m_b/m_a profile; 1-sigma = {Dchi2(r) <= 1}")
FITS = {}
for fl, fn in ((False, "norm"), (True, "flip")):
    for bl, eb in BR:
        for v in VAR:
            bf = fit_branch(3.0, fl, v, eb)
            p = bf.x; lr0 = p[1] - p[0]; cmin = bf.fun
            pr0 = prof(lr0, fl, v, eb, [p[0], p[2]])
            if pr0.fun < cmin:
                cmin = pr0.fun
            g = lambda lr: prof(lr, fl, v, eb, [p[0], p[2]]).fun - cmin - 1.0
            # bracket each side on a grid, then refine by brentq
            edges = []
            for sgn in (-1, 1):
                step = 0.005; x = lr0
                while g(x + sgn * step) < 0 and step < 2.0:
                    x += sgn * step; step *= 1.3
                edges.append(optimize.brentq(g, x, x + sgn * step, xtol=1e-9))
            lo, hi = math.exp(min(edges)), math.exp(max(edges))
            grid = np.linspace(min(edges), max(edges), 9)
            pv = [prof(x, fl, v, eb, [p[0], p[2]]).fun - cmin for x in grid]
            od = ls_obs(3.0, fl, math.exp(p[0]), math.exp(p[1]), p[2])
            key = (fn, bl, v["label"])
            FITS[key] = dict(r=math.exp(lr0), lo=lo, hi=hi, chi=cmin, p=p, fl=fl, eb=eb, v=v)
            print(f"   {fn} {bl} {v['label']}: chi2_min {cmin:.4f} (#59 {REF59[key]:.3f}) | r_best {math.exp(lr0):.5f} | 1-sigma r in [{lo:.5f}, {hi:.5f}] "
                  f"| eta {p[2]:.4f} delta {od['delta']:.1f} th23 {od['th23']:.2f} | profile min over interval grid {min(pv):+.2e}")
            gate(f"G3 {fn} {bl} {v['label']} chi2_min = #59 capture", abs(cmin - REF59[key]) < 0.01, f"{cmin:.4f} vs {REF59[key]}")
            gate(f"G5 {fn} {bl} {v['label']} profile >= 0 on the interval and ~1 at the edges", min(pv) > -1e-6 and abs(pv[0] - 1) < 1e-4 and abs(pv[-1] - 1) < 1e-4,
                 f"min {min(pv):+.1e}, edges {pv[0]:.6f} {pv[-1]:.6f}")
print(f"   [{time.time() - T0:.0f} s]")

# ---------------------------------------------------------------- step 2: candidate set (pre-registered rule)
def cand_set(k):
    raw = []
    for e in range(1, 9):
        raw.append((f"kappa^{e}", k**e))
    n = np.array([1, 2, 5])
    lam = np.linalg.eigvalsh(k ** np.abs(n[:, None] - n[None, :]).astype(float))
    lam = lam[np.argsort(np.abs(lam))]
    for i in range(3):
        for j in range(i + 1, 3):
            raw.append((f"D_F lam{i+1}/lam{j+1}", abs(lam[i] / lam[j])))
    raw += [("1/sqrt6", 1 / math.sqrt(6)), ("2/sqrt6", 2 / math.sqrt(6)), ("1/2", 0.5), ("1/3", 1 / 3), ("det H* = 2/6^1.5", 2 / 6**1.5)]
    out = []
    for nm, x in raw:
        x = min(x, 1 / x)
        dup = [o for o in out if abs(o[1] - x) <= 1e-9 * x]
        if dup:
            dup[0][0] += " = " + nm
        else:
            out.append([nm, x])
    return out, lam


C, LAM = cand_set(KDEF)
C24, LAM24 = cand_set(0.24)
print(f"\nPART 2  candidate set C at kappa_def (|C| = {len(C)}); eig D_F(kappa_def) = {np.round(LAM, 8)}")
for nm, x in sorted(C, key=lambda t: t[1]):
    print(f"   {x:.8f}  {nm}")
LMIN = math.log10(min(x for _, x in C))
print(f"   null range: log10 x in [{LMIN:.4f}, 0]")

# ---------------------------------------------------------------- step 3: hits + null
print("\nPART 3  hits (member of C inside the 1-sigma r interval) and the null (200000 log-uniform sets of size |C|)")
NNULL = 200000
U = 10 ** rng.uniform(LMIN, 0, size=(NNULL, len(C)))
HITS = {}
for key, F in FITS.items():
    h = [(nm, x) for nm, x in C if F["lo"] <= x <= F["hi"]]
    h24 = [(nm, x) for nm, x in C24 if F["lo"] <= x <= F["hi"]]
    pn = np.mean(np.any((U >= F["lo"]) & (U <= F["hi"]), axis=1))
    pexp = 1 - (1 - (math.log10(F["hi"]) - math.log10(F["lo"])) / (-LMIN))**len(C)
    near = min(C, key=lambda t: abs(math.log(t[1] / F["r"])))
    HITS[key] = h
    tag = "PRIMARY" if key[:2] == ("norm", "eta+") else "secondary"
    print(f"   {tag:9s} {' '.join(key)}: interval [{F['lo']:.5f}, {F['hi']:.5f}] | hits {h if h else 'none'} | at kappa=0.24: {h24 if h24 else 'none'} "
          f"| nearest member {near[0]} = {near[1]:.5f} ({(near[1] / F['r'] - 1) * 100:+.2f}% of r_best) | P_null(>=1 hit) {pn:.5f} (analytic {pexp:.5f})")
    gate(f"G6 null MC = analytic hit probability ({' '.join(key)})", abs(pn - pexp) < 5 * math.sqrt(pexp * (1 - pexp) / NNULL) + 1e-4, f"{pn:.5f} vs {pexp:.5f}")

# ---------------------------------------------------------------- step 4: refit with r fixed at each hit
print("\nPART 4  for each hit: LS with r fixed (free m_a, eta): (a) 5 obs, 3 dof; (b) + theta23, 4 dof; Sigma m = m2 + m3 (m1 = 0)")
anyhit = False
for key, h in HITS.items():
    F = FITS[key]
    for nm, x in h:
        anyhit = True
        ra = prof(math.log(x), F["fl"], F["v"], F["eb"], [F["p"][0], F["p"][2]])
        def f6(q):
            c = obj([q[0], q[0] + math.log(x), q[1]], 3.0, F["fl"], F["v"])
            if c >= 1e5:
                return c
            oo = ls_obs(3.0, F["fl"], math.exp(q[0]), x * math.exp(q[0]), q[1])
            return c + sn(oo["th23"], *F["v"]["theta23"]) + pen(q, F["eb"])
        rb = min((optimize.minimize(f6, s, method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
                  for s in [ra.x] + [[ra.x[0], e] for e in np.linspace(F["eb"][0] + 0.2, F["eb"][1] - 0.2, 5)]), key=lambda z: z.fun)
        for lab, res, dof in (("(a)", ra, 3), ("(b)", rb, 4)):
            ma = math.exp(res.x[0]); oo = ls_obs(3.0, F["fl"], ma, x * ma, res.x[1])
            sm = math.sqrt(oo["m2"]) + math.sqrt(oo["m3"])
            cos = "; ".join(f"{c} < {bnd}: {'allowed' if sm < bnd else 'EXCLUDED'}" for c, bnd in COSMO)
            print(f"   {' '.join(key)} r = {nm} = {x:.6f} {lab}: chi2 {res.fun:.4f} / {dof} dof, p {stats.chi2.sf(res.fun, dof):.4f} | m_a {ma*1e3:.3f} meV eta {res.x[1]:.4f} "
                  f"| th12 {oo['th12']:.2f} th13 {oo['th13']:.3f} th23 {oo['th23']:.2f} delta {oo['delta']:.1f} | m2 {math.sqrt(oo['m2'])*1e3:.3f} m3 {math.sqrt(oo['m3'])*1e3:.3f} meV "
                  f"| Sigma m {sm:.5f} eV ({cos})")
if not anyhit:
    print("   no hits: nothing to refit")

# ---------------------------------------------------------------- step 5: survivors in LS form
print("\nPART 5  flavor-sector-modifications survivors in LS form (kappa = 0.24, as in that record)")
K = 0.24
n = np.array([1, 2, 5])
DF = K ** np.abs(n[:, None] - n[None, :]).astype(float)
HS = (np.ones((3, 3)) - np.eye(3)) / math.sqrt(6)
PT = ("|1>", "|2>", "|5>")
SURV = [("P4c-e1-T1", 2.721747463, math.sinh(1.940896701), (2, 0, 1), np.array([-0.532696, 0.10041, 0.13529])),
        ("P4c-e1-E2", -0.1282618571, 0.33566854, (2, 1, 0), np.array([0.643759, 0.667166, 1.430297]))]   # refs: T1 run-2026-10-24-validate-survivor-2.txt:19 (record point), E2 run-2026-10-24-e2-survivor.txt:18 (refined point used here)
TM1 = np.array([2, 1, 1]) / math.sqrt(6)
np.set_printoptions(precision=6, suppress=True)
for name, r, y, lab, ref in SURV:
    mD = DF + r * HS
    w = np.array([1.0, 1.0, 1 - y])
    N = mD @ np.diag(w) @ mD.T
    ev, V = np.linalg.eigh(N)
    print(f"   {name}: r {r}, y {y:.8f}, rows e, mu, tau on {[PT[i] for i in lab]}")
    print(f"     m_D (points 1, 2, 5) =\n{mD}")
    for c, pt in enumerate(PT):
        print(f"     column c{pt[1]} in (e, mu, tau) order: {mD[list(lab), c]}  weight {w[c]:.6f}")
    Nf = N[np.ix_(lab, lab)]
    print(f"     N in (e, mu, tau) order =\n{Nf}")
    print(f"     eig N = {ev}")
    gate(f"G4 {name} eig N = captured (6 printed digits)", np.max(np.abs(ev - ref)) < 2e-6, f"max dev {np.max(np.abs(ev - ref)):.1e}")
    gate(f"G4b {name} N = sum_k w_k c_k c_k^T", np.max(np.abs(N - sum(w[k] * np.outer(mD[:, k], mD[:, k]) for k in range(3)))) < 1e-12)
    if name.endswith("E2"):
        mnu_ = V @ np.diag(np.sqrt(np.clip(ev, 0, None))) @ V.T
        print(f"     E2 reading: m_nu = N^(1/2) (PSD root) in (e, mu, tau) order =\n{mnu_[np.ix_(lab, lab)]}")
        gate(f"G4c {name} (N^1/2)^2 = N", np.max(np.abs(mnu_ @ mnu_ - N)) < 1e-12)
    Ab = np.abs(V[list(lab), :])
    print(f"     |U| (rows e, mu, tau; columns eigvecs by eigenvalue ascending) =\n{Ab}")
    print(f"     distance of each column from TM1 magnitudes (2,1,1)/sqrt6 (max |entry diff|): {[round(float(np.max(np.abs(Ab[:, j] - TM1))), 6) for j in range(3)]}")
    print(f"     rank / det N = {np.linalg.matrix_rank(N)} / {np.linalg.det(N):.6e} (LS has det m_nu = 0)")

print("\n" + "=" * 78)
if FAIL:
    print("RUN FAILED gates:", FAIL); sys.exit(1)
print(f"RUN COMPLETE (all gates passed). [{time.time() - T0:.0f} s]")
