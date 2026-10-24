"""
theta23-anarchy (R2-D9): information runs for adversary-4's challenge (files/R2-D9-challenge.md, item #51).
ALL OUTPUT HERE IS INFORMATION, post hoc, not a registered trial (D9 N_trials stays 1).

 (1) theta23-only Haar tail P_H(|s23^2 - 1/2| <= observed) = 2|s23^2 - 1/2| (sin^2 th23 flat under Haar) at the four
     NuFIT 6.0 best fits; validated against the gate's Haar U(3) sampler. Plus p_H (dGM12 Eqs 4-5) recomputed with
     theta23 set to exactly 45 deg at each variant's (th12, th13): shows p_H does not penalise closeness to 45.
 (4) BF marginalised over a hyperprior on sigma: log-uniform on [0.5, 10] deg (Z_R = int Z_R(sigma) p(sigma) dsigma),
     joint and theta23-only, Valencia 2020 2D chi^2, NOT NuFIT 6.0. Plus the large-sigma baseline.
 (5) the one-peak (delta ~ N(270, sigma)) variant of the joint BF, information.
Functions are loaded by ast from anarchy_gate.py and anarchy_scored.py (no copy).
"""
import ast, math, sys
from pathlib import Path
import numpy as np
import scipy
from scipy.interpolate import RegularGridInterpolator, RectBivariateSpline

HERE = Path(__file__).resolve().parent
SR = HERE.parent / "theta23-sum-rules"
DATA = SR / "data" / "valencia-2020"
LABEL = "Valencia 2020 2D chi^2, not NuFIT 6.0"
D = math.pi / 180
FAIL = []


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def info(name, detail):
    print(f"  [info] {name}: {detail}")


def load_defs(path, names, ns):
    tree = ast.parse(path.read_text())
    body = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names]
    exec(compile(ast.Module(body=body, type_ignores=[]), str(path.name), "exec"), ns)
    return ns


g = load_defs(HERE / "anarchy_gate.py", {"P3", "eps3_dgm12", "haar_u3", "angles"},
              {"np": np, "math": math, "rng": np.random.default_rng(20261023)})
P3, eps3_dgm12, haar_u3, angles = g["P3"], g["eps3_dgm12"], g["haar_u3"], g["angles"]
ns = {"np": np, "math": math, "DATA": DATA, "D": D, "RegularGridInterpolator": RegularGridInterpolator,
      "RectBivariateSpline": RectBivariateSpline}
load_defs(SR / "sum_rules_d7_scored.py", {"load1", "load2", "Grid"}, ns)
load_defs(HERE / "anarchy_scored.py", {"th_grid", "p_haar_th", "p_R_th", "p_R_dl", "tw", "trap", "evidences"}, ns)
ttree = ast.parse((HERE.parent / "theta23-harmonic-label" / "t3_question.py").read_text())
tns = {"np": np, "math": math}
exec(compile(ast.Module(body=[n for n in ttree.body if isinstance(n, ast.Assign) and any(
    isinstance(t, ast.Name) and t.id == "NUFIT" for t in n.targets)], type_ignores=[]), "t3", "exec"), tns)
NUFIT = tns["NUFIT"]

print("# D9 challenge information runs (post hoc, not registered trials)")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

# ------------------------------------------------------------------ (1)
print("\n(1) theta23-only Haar tail and p_H at exactly 45 deg  [NuFIT 6.0 best fits, relayed table]")
U = haar_u3(1_000_000)
s23sq = angles(U)[2]
worst = 0.0
for lab, _, t12, t13, t23, *_ in NUFIT:
    x = math.sin(t23 * D)**2
    tail = 2 * abs(x - 0.5)
    mc = np.mean(np.abs(s23sq - 0.5) <= abs(x - 0.5)); se = math.sqrt(tail * (1 - tail) / len(s23sq))
    worst = max(worst, abs(mc - tail) / se)
    p_obs = P3(eps3_dgm12(math.sin(t12 * D)**2, x, math.sin(t13 * D)**2))
    p_45 = P3(eps3_dgm12(math.sin(t12 * D)**2, 0.5, math.sin(t13 * D)**2))
    print(f"  {lab}: th23 = {t23} deg, sin^2 = {x:.5f}: tail 2|s23^2 - 1/2| = {tail:.4f} (Haar MC {mc:.4f}); "
          f"p_H observed = {p_obs:.4f}, p_H with th23 = 45.000 = {p_45:.4f}")
check("tail closed form = Haar U(3) MC fraction at all four (within 4 se)", worst < 4, f"max |dev|/se = {worst:.2f}")
info("gate dGM12 point (s23^2 = 0.52) for comparison", f"p_H = {P3(eps3_dgm12(0.312, 0.52, 0.023)):.4f}")

# ------------------------------------------------------------------ (4), (5)
print(f"\n(4)(5) hyperprior-marginal BF and one-peak delta variant  [{LABEL}]")
ORD = ("NO", "IO")
G, X1 = {}, {}
for o in ORD:
    xs, ys, Z, _ = ns["load2"]("sq23-del", o)
    G[o] = (ns["Grid"](xs, ys, Z), ns["Grid"](xs, ys, Z, "cubic"))
    X1[o] = ns["load1"]("sq23", o)
ns["G"], ns["X1"] = G, X1
# log-uniform hyperprior on [0.5, 10] deg: uniform in u = ln sigma; trapezoid in u
u = np.linspace(math.log(0.5), math.log(10.0), 401)
ns["SIGMAS"] = np.exp(u)
wu = ns["tw"](u) / (u[-1] - u[0])
check("log-uniform hyperprior weights sum to 1", abs(wu.sum() - 1) < 1e-12, f"{wu.sum():.15f}")
ns["SIGMAS"] = np.array([0.5, 1.0, 3.0, 10.0])
chk = {o: ns["evidences"](o, "linear", 2001, 7201) for o in ORD}
REF = {"NO": (4.3799e-01, 5.9229e-01, 1.2865e+00, 7.2965e-01), "IO": (1.0166e+00, 1.5280e+00, 7.6521e+00, 4.7931e+00)}  # scored capture
dev = max(abs(chk[o][k, 0] / REF[o][k] - 1) for o in ORD for k in range(4))
check("joint BF at sigma 0.5/1/3/10 reproduces run-2026-10-23-scored.txt (5 sig. figs)", dev < 1e-4, f"max rel {dev:.1e}")
ns["SIGMAS"] = np.exp(u)
for o in ORD:
    R = ns["evidences"](o, "linear", 2001, 7201)
    bj, b1 = (wu * R[:, 0]).sum(), (wu * R[:, 1]).sum()
    Rh = ns["evidences"](o, "linear", 1001, 3601)
    dh = abs(math.log((wu * Rh[:, 0]).sum() / bj))
    print(f"  {o}: BF marginal over log-uniform sigma in [0.5, 10] deg: joint = {bj:.4f}, theta23-only = {b1:.4f}  (half-resolution |d ln| {dh:.1e})")
    # large-sigma baseline: H_R theta23 prior -> uniform in theta23 over [0, 90] deg; delta -> uniform
    t = ns["th_grid"](2001)
    x1, y1 = X1[o]
    L1 = np.exp(-0.5 * np.interp(np.sin(t)**2, x1, y1))
    base = ns["trap"](L1 * (2 / math.pi), t) / ns["trap"](L1 * ns["p_haar_th"](t), t)
    print(f"  {o}: theta23-only large-sigma baseline (uniform-in-theta23 vs Haar) = {base:.4f}")
    # (5) one peak at 270 deg
    d = np.linspace(0, 2 * math.pi, 7201)
    T, Dd = np.meshgrid(t, d, indexing="ij")
    L = np.exp(-0.5 * np.maximum(G[o][0](np.sin(T)**2, Dd / math.pi), 0.0))
    wt, wd = ns["tw"](t), ns["tw"](d)
    zA = (wt * ns["p_haar_th"](t)) @ L @ (wd / (2 * math.pi))
    row = []
    for sg in (0.5, 1, 2, 3, 5, 7, 10):
        sr = sg * D
        one = sum(np.exp(-(d - 1.5 * math.pi + 2 * math.pi * k)**2 / (2 * sr**2)) for k in range(-3, 4)) / (sr * math.sqrt(2 * math.pi))
        two = ns["p_R_dl"](d, sg)
        zr1 = (wt * ns["p_R_th"](t, sg)) @ L @ (wd * one)
        zr2 = (wt * ns["p_R_th"](t, sg)) @ L @ (wd * two)
        row.append(f"s={sg}: two-peak {zr2/zA:.4f}, 270-only {zr1/zA:.4f}")
    print(f"  {o}: joint BF, (5) delta prior one peak at 270 vs the registered two peaks: " + "; ".join(row))

print(f"\nSUMMARY: {'ALL CHECKS PASS' if not FAIL else 'FAILED: ' + '; '.join(FAIL)}")
sys.exit(1 if FAIL else 0)
