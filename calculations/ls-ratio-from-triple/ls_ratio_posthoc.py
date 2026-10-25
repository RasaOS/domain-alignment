#!/usr/bin/env python3
"""
ls-ratio-from-triple, POST-HOC follow-up (item #32, R2).  kappa_def/sqrt6 was found AFTER the fit was visible.
(1) grammar-matched null for products/quotients of <= 2 members of the pre-registered set C;
(2) LS CSD(3) refits with r fixed = kappa_def/sqrt6 (eta = 2pi/3 fixed: 1 param; eta free: 2 params; baseline r free);
(3) the two flavor-sector-modifications survivors: TM1 test and CSD-projection residual.
Rules: README.md section 'Post-hoc follow-up (item #32)', committed before this run.  Exploratory; the kappa-relation is a
MODIFICATION, not canon; n = 3 and eta = 2pi/3 are King's S4 x Z3 x Z3' inputs.  Setup (model, chi^2, data, kappa_def,
the profile and the candidate rule) is loaded from ls_ratio.py by AST.  Context: no cycle projector.  Seed 20261026.
"""
import ast, math, sys, time
from pathlib import Path
import numpy as np, scipy
from scipy import optimize, stats

HERE = Path(__file__).resolve().parent
src = HERE / "ls_ratio.py"
tree = ast.parse(src.read_text())
body = []
for node in tree.body:
    body.append(node)
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "KDEF" for t in node.targets):
        break
body += [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("pen", "prof", "cand_set")]
L = {"__file__": str(src), "__name__": "ls_ratio_setup"}
exec(compile(ast.Module(body=body, type_ignores=[]), str(src), "exec"), L)
gate, FAIL, obj, fit_branch, ls_obs, mnu, sn, BR, VAR, COSMO, KDEF, prof, pen, cand_set = (L[k] for k in (
    "gate", "FAIL", "obj", "fit_branch", "ls_obs", "mnu", "sn", "BR", "VAR", "COSMO", "KDEF", "prof", "pen", "cand_set"))
rng = np.random.default_rng(20261026)
T0 = time.time()
R_PH = KDEF / math.sqrt(6)

print("# ls-ratio-from-triple POST-HOC (#32): kappa_def/sqrt6 found after the fit was visible; MODIFICATION, not canon")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
print(f"# kappa_def = {KDEF:.8f}; kappa_def/sqrt6 = {R_PH:.8f}")


# ---------------------------------------------------------------- 1-sigma r intervals (same rule as ls_ratio.py Part 1)
def interval(fl, v, eb):
    bf = fit_branch(3.0, fl, v, eb); p = bf.x; lr0 = p[1] - p[0]
    cmin = min(bf.fun, prof(lr0, fl, v, eb, [p[0], p[2]]).fun)
    g = lambda lr: prof(lr, fl, v, eb, [p[0], p[2]]).fun - cmin - 1.0
    edges = []
    for sgn in (-1, 1):
        step = 0.005; x = lr0
        while g(x + sgn * step) < 0 and step < 2.0:
            x += sgn * step; step *= 1.3
        edges.append(optimize.brentq(g, x, x + sgn * step, xtol=1e-9))
    return math.exp(lr0), math.exp(min(edges)), math.exp(max(edges)), cmin


print("\nPART 0  the 8 intervals (recomputed; must equal run-2026-10-25.txt Part 1)")
REF = {("norm", "eta+", "NO IC19"): (0.09884, 0.09705, 0.10068), ("norm", "eta+", "NO IC24"): (0.09927, 0.09748, 0.10111),
       ("norm", "eta-", "NO IC19"): (0.09899, 0.09683, 0.10082), ("norm", "eta-", "NO IC24"): (0.09958, 0.09778, 0.10141),
       ("flip", "eta+", "NO IC19"): (0.09923, 0.09744, 0.10107), ("flip", "eta+", "NO IC24"): (0.09995, 0.09769, 0.10179),
       ("flip", "eta-", "NO IC19"): (0.09894, 0.09714, 0.10078), ("flip", "eta-", "NO IC24"): (0.09943, 0.09763, 0.10126)}
INT = {}
for fl, fn in ((False, "norm"), (True, "flip")):
    for bl, eb in BR:
        for v in VAR:
            key = (fn, bl, v["label"]); rb, lo, hi, c = interval(fl, v, eb); INT[key] = (rb, lo, hi)
            print(f"   {' '.join(key)}: r_best {rb:.5f} 1-sigma [{lo:.5f}, {hi:.5f}] chi2_min {c:.4f}")
            gate(f"P0 interval {' '.join(key)} = run-2026-10-25", max(abs(a - b) for a, b in zip((rb, lo, hi), REF[key])) < 6e-6)
PRIMARY = ("norm", "eta+", "NO IC19")
print(f"   [{time.time() - T0:.0f} s]")


# ---------------------------------------------------------------- (1) grammar
def fold(z):
    z = np.asarray(z, float)
    return np.minimum(z, 1 / z)


def grammar(x):
    """x: (..., m) seeds -> (..., m + m(m+1)/2 + m(m-1)) folded values (seeds, products incl. squares, quotients x/y, x != y)."""
    m = x.shape[-1]
    iu = np.triu_indices(m)                     # products x_i x_j, i <= j
    off = ~np.eye(m, dtype=bool)                # quotients x_i / x_j, i != j
    prod = (x[..., :, None] * x[..., None, :])[..., iu[0], iu[1]]
    quot = (x[..., :, None] / x[..., None, :])[..., off]
    return fold(np.concatenate([x, prod, quot], axis=-1))


def dedupe(vals, names):
    o = np.argsort(vals); out = []
    for i in o:
        if out and abs(vals[i] - out[-1][0]) <= 1e-9 * vals[i]:
            out[-1][1].append(names[i])
        else:
            out.append([vals[i], [names[i]]])
    return out


C, _ = cand_set(KDEF); C24, _ = cand_set(0.24)
cn = [nm for nm, _ in C]; cx = np.array([x for _, x in C])
m = len(cx)
iu = np.triu_indices(m); off = np.argwhere(~np.eye(m, dtype=bool))
names = cn + [f"({cn[i]})*({cn[j]})" for i, j in zip(*iu)] + [f"({cn[i]})/({cn[j]})" for i, j in off]
graw = grammar(cx)
G = dedupe(graw, names)
gv = np.array([g[0] for g in G])
LMIN_C = math.log10(cx.min()); LMIN_G = math.log10(gv.min())
print(f"\nPART 1  grammar G(C): |C| = {m}; raw {len(graw)} = {m} + {m*(m+1)//2} + {m*(m-1)}; distinct after folding |G(C)| = {len(G)}")
print(f"   log10 range: C [{LMIN_C:.4f}, 0]; G(C) [{LMIN_G:.4f}, 0]; members of G(C) in [log10 min C, 0]: {int(np.sum(gv >= cx.min()))}")
gate("P1 kappa_def/sqrt6 is in G(C)", np.any(np.abs(gv - R_PH) <= 1e-9 * R_PH))
x24 = np.array([x for _, x in C24]); G2 = fold(grammar(np.concatenate([cx, x24])))
G2 = np.unique(np.round(G2, 12))

print("   (1a) members of G(C) inside each 1-sigma interval:")
for key, (rb, lo, hi) in INT.items():
    h = [(g[0], " = ".join(g[1])) for g in G if lo <= g[0] <= hi]
    tag = "PRIMARY" if key == PRIMARY else "look-elsewhere"
    print(f"     {tag:14s} {' '.join(key)} [{lo:.5f}, {hi:.5f}]: {len(h)} hit(s)" + "".join(f"\n        {x:.8f}  {nm[:200]}" for x, nm in h))
    print(f"        sensitivity G(C u C@0.24): {int(np.sum((G2 >= lo) & (G2 <= hi)))} member(s) inside")


def exact_cover(logs, dlo, dhi, a, b):
    """measure of {u in [a,b] : some log g in [u + dlo, u + dhi]} / (b - a)."""
    iv = sorted((max(a, lg - dhi), min(b, lg - dlo)) for lg in logs)
    tot = 0.0; cur = None
    for s, e in iv:
        if e <= s:
            continue
        if cur is None or s > cur[1]:
            if cur:
                tot += cur[1] - cur[0]
            cur = [s, e]
        else:
            cur[1] = max(cur[1], e)
    if cur:
        tot += cur[1] - cur[0]
    return tot / (b - a)


rb, lo, hi = INT[PRIMARY]
dlo, dhi = math.log10(lo / rb), math.log10(hi / rb)
lg = np.sort(np.log10(gv))
print(f"   (1b) random r_best with the primary interval's log-shape [{dlo:+.6f}, {dhi:+.6f}] decades, 10^6 positions:")
for lab, a in (("[log10 min C, 0]", LMIN_C), ("[log10 min G(C), 0]", LMIN_G)):
    u = rng.uniform(a, 0, size=1_000_000)
    i0 = np.searchsorted(lg, u + dlo, side="left"); i1 = np.searchsorted(lg, u + dhi, side="right")
    pmc = float(np.mean(i1 > i0)); pex = exact_cover(lg, dlo, dhi, a, 0.0)
    print(f"        range {lab}: P(>= 1 member of G(C) inside) = {pmc:.5f} (exact measure {pex:.5f})")
    gate(f"P1b MC = exact cover on {lab}", abs(pmc - pex) < 5 * math.sqrt(pex * (1 - pex) / 1e6) + 1e-5, f"{pmc:.5f} vs {pex:.5f}")
print("   (1c) random 16-sets log-uniform on [log10 min C, 0], closed under the same grammar, vs the primary interval (20000 sets):")
NS = 20000
X = 10 ** rng.uniform(LMIN_C, 0, size=(NS, m))
GX = grammar(X)
hitp = np.any((GX >= lo) & (GX <= hi), axis=1)
print(f"        P(>= 1 hit, primary) = {hitp.mean():.5f} (binomial se {math.sqrt(hitp.mean() * (1 - hitp.mean()) / NS):.5f}); "
      f"mean hits per set {np.mean(np.sum((GX >= lo) & (GX <= hi), axis=1)):.4f}")
anyint = np.zeros(NS, bool)
for key, (rb_, lo_, hi_) in INT.items():
    anyint |= np.any((GX >= lo_) & (GX <= hi_), axis=1)
print(f"        P(>= 1 hit in any of the 8 intervals) = {anyint.mean():.5f}")
nobs = int(sum(1 for g in G if lo <= g[0] <= hi))
print(f"        observed hits on the primary: {nobs}; P(>= {nobs} hits) under (1c) = {np.mean(np.sum((GX >= lo) & (GX <= hi), axis=1) >= max(nobs, 1)):.5f}")

# ---------------------------------------------------------------- (2) refits with r fixed
print(f"\nPART 2  LS CSD(3) normal, r fixed = kappa_def/sqrt6 = {R_PH:.8f}; all six observables (theta23 split-normal)")
ETA0 = 2 * math.pi / 3
EBP = BR[0][1]


def chi6(lma, lr, eta, v):
    c = obj([lma, lma + lr, eta], 3.0, False, v)
    if c >= 1e5:
        return 1e6
    o = ls_obs(3.0, False, math.exp(lma), math.exp(lma + lr), eta)
    return c + sn(o["th23"], *v["theta23"])


def report(lab, lma, lr, eta, chi, dof, v):
    ma = math.exp(lma); mb = math.exp(lma + lr); o = ls_obs(3.0, False, ma, mb, eta)
    M = mnu(3.0, ma, mb, eta, False); mbb = abs(M[0, 0])
    m2, m3 = math.sqrt(o["m2"]), math.sqrt(o["m3"]); sm = m2 + m3
    cos = "; ".join(f"{c} < {b}: {'allowed' if sm < b else 'EXCLUDED'}" for c, b in COSMO)
    print(f"   {v['label']} {lab}: chi2 {chi:.4f} / {dof} dof, p {stats.chi2.sf(chi, dof):.4f} | m_a {ma*1e3:.4f} meV, r {mb/ma:.6f}, eta {eta:.4f} "
          f"| th12 {o['th12']:.3f} th13 {o['th13']:.3f} th23 {o['th23']:.3f} delta {o['delta']:.2f} | m1 0, m2 {m2*1e3:.4f}, m3 {m3*1e3:.4f} meV "
          f"| Sigma m {sm:.5f} eV ({cos}) | m_bb {mbb*1e3:.4f} meV")
    gate(f"P2 m_bb = m_b ({v['label']} {lab})", abs(mbb - mb) < 1e-15)
    pulls = {k: sn(o[kk], *v[k]) for k, kk in (("theta12", "th12"), ("theta13", "th13"), ("theta23", "th23"))}
    pulls["delta"] = L["dchi_delta"](o["delta"] % 360, v) if "dchi_delta" in L else float("nan")
    pulls["dm21"] = sn(o["m2"] / 1e-5, *v["dm21"]); pulls["dm3l"] = sn(o["m3"] / 1e-3, *v["dm3l"])
    print(f"        chi2 terms: " + ", ".join(f"{k} {x:.3f}" for k, x in pulls.items()))


L["dchi_delta"] = L["NS_"]["dchi_delta"]
LR = math.log(R_PH)
for v in VAR:
    # (2a) eta fixed, 1 parameter
    ra = optimize.minimize_scalar(lambda q: chi6(q, LR, ETA0, v), bounds=(math.log(1e-3), math.log(0.1)), method="bounded", options=dict(xatol=1e-12))
    report("(2a) eta = 2pi/3 fixed, 1 param", ra.x, LR, ETA0, ra.fun, 5, v)
    # (2b) eta free in the eta+ branch, 2 parameters
    rb2 = min((optimize.minimize(lambda q: chi6(q[0], LR, q[1], v) + pen(q, EBP), [ra.x, e0], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
               for e0 in np.linspace(EBP[0] + 0.2, EBP[1] - 0.2, 7)), key=lambda z: z.fun)
    report("(2b) eta free, 2 params", rb2.x[0], LR, rb2.x[1], rb2.fun, 4, v)
    # (2c) baseline: eta = 2pi/3, r and m_a free
    rc = min((optimize.minimize(lambda q: chi6(q[0], q[1], ETA0, v), [ra.x, math.log(r0)], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
              for r0 in (0.08, 0.1, 0.12)), key=lambda z: z.fun)
    report("(2c) baseline eta = 2pi/3, r free, 2 params", rc.x[0], rc.x[1], ETA0, rc.fun, 4, v)
    gate(f"P2 baseline (2c) <= (2a) ({v['label']})", rc.fun <= ra.fun + 1e-9, f"{rc.fun:.4f} vs {ra.fun:.4f}")

# ---------------------------------------------------------------- (3) survivors
print("\nPART 3  survivors: TM1 test and CSD-projection residual (kappa = 0.24, as in that record)")
K = 0.24
n_ = np.array([1, 2, 5]); DF = K ** np.abs(n_[:, None] - n_[None, :]).astype(float)
HS = (np.ones((3, 3)) - np.eye(3)) / math.sqrt(6)
SURV = [("P4c-e1-T1", 2.721747463, math.sinh(1.940896701), (2, 0, 1), "T1", (33.9394, 8.5977, 42.2533)),
        ("P4c-e1-E2", -0.1282618571, 0.33566854, (2, 1, 0), "E2", (33.6656, 8.5609, 44.8544))]
A1 = np.array([0, 1, 1.0])


def csd_resid(Mm, n, fl):
    v = np.array([1, n - 2, n]) if fl else np.array([1, n, n - 2])
    B = np.stack([np.outer(A1, A1).ravel(), np.outer(v, v).ravel()], axis=1).astype(complex)
    coef, *_ = np.linalg.lstsq(B, Mm.ravel().astype(complex), rcond=None)
    return np.linalg.norm(B @ coef - Mm.ravel()) / np.linalg.norm(Mm), coef


def csd_project(Mm):
    best = (1e9, None, None, None)
    for fl in (False, True):
        grid = np.arange(-6, 9, 0.005)
        rs = [csd_resid(Mm, n, fl)[0] for n in grid]
        for i in np.argsort(rs)[:5]:
            res = optimize.minimize_scalar(lambda n: csd_resid(Mm, n, fl)[0], bounds=(grid[i] - 0.01, grid[i] + 0.01), method="bounded", options=dict(xatol=1e-10))
            if res.fun < best[0]:
                best = (res.fun, res.x, fl, csd_resid(Mm, res.x, fl)[1])
    return best


Mt = 0.02 * np.outer(A1, A1) + 0.002 * np.exp(2.1j) * np.outer([1, 3, 1], [1, 3, 1])
g0 = csd_project(Mt)
gate("P3 exact CSD(3) matrix projects to residual < 1e-8 with n = 3", g0[0] < 1e-8 and abs(g0[1] - 3) < 1e-6 and not g0[2], f"resid {g0[0]:.1e}, n {g0[1]:.8f}, flipped {g0[2]}")
s23 = math.sqrt(2 / 3)
for name, r, y, lab, reading, ref in SURV:
    mD = DF + r * HS
    N = mD @ np.diag([1, 1, 1 - y]) @ mD.T
    ev, V = np.linalg.eigh(N)
    o = np.argsort(np.abs(ev)); ev, V = ev[o], V[:, o]
    U = V[list(lab), :]
    s13 = abs(U[0, 2]); c13 = math.sqrt(1 - s13**2)
    th = (math.degrees(math.asin(abs(U[0, 1]) / c13)), math.degrees(math.asin(s13)), math.degrees(math.asin(abs(U[1, 2]) / c13)))
    gate(f"P3 {name} angles = record", max(abs(a - b) for a, b in zip(th, ref)) < 1e-3, f"{np.round(th, 4)} vs {ref}")
    t12tm1 = math.degrees(math.acos(s23 / c13))
    print(f"   {name} ({reading}): angles th12 {th[0]:.4f} th13 {th[1]:.4f} th23 {th[2]:.4f}; TM1 line th12^TM1 = arccos(sqrt(2/3)/cos th13) = {t12tm1:.4f} "
          f"-> th12 - th12^TM1 = {th[0] - t12tm1:+.4f} deg")
    print(f"      |U_e1|, |U_mu1|, |U_tau1| = {abs(U[0,0]):.6f}, {abs(U[1,0]):.6f}, {abs(U[2,0]):.6f} vs TM1 {s23:.6f}, {1/math.sqrt(6):.6f}, {1/math.sqrt(6):.6f}")
    if reading == "E2":
        Mm = V @ np.diag(np.sqrt(np.clip(ev, 0, None))) @ V.T
    else:
        Mm = N
    Mf = Mm[np.ix_(lab, lab)]
    sv = np.linalg.svd(Mf, compute_uv=False); bound = sv[-1] / np.linalg.norm(Mf)
    res, nb, flb, coef = csd_project(Mf)
    print(f"      CSD projection (record labelling): residual {res:.6f} at n = {nb:.5f} ({'flipped' if flb else 'normal'}), m_a {coef[0]:.5f}, m_b {coef[1]:.5f}; rank-2 bound sigma3/||m|| = {bound:.6f}")
    gate(f"P3 {name} residual >= rank-2 bound", res >= bound - 1e-12, f"{res:.6f} >= {bound:.6f}")
    allp = []
    import itertools
    for perm in itertools.permutations(range(3)):
        rr = csd_project(Mm[np.ix_(perm, perm)])
        allp.append((rr[0], perm, rr[1], rr[2]))
    bp = min(allp, key=lambda t: t[0])
    print(f"      min over all 6 row labellings (look-elsewhere): residual {bp[0]:.6f}, rows e, mu, tau on points {[('|1>', '|2>', '|5>')[i] for i in bp[1]]}, n = {bp[2]:.5f} ({'flipped' if bp[3] else 'normal'})")

print("\n" + "=" * 78)
if FAIL:
    print("RUN FAILED gates:", FAIL); sys.exit(1)
print(f"RUN COMPLETE (all gates passed). [{time.time() - T0:.0f} s]")
