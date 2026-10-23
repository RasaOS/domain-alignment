"""
theta23-anarchy (R2-D9) SCORED, runnable part (item #45), per the pre-registration in README.md (commit cab26e2).

(1) p_H per NuFIT 6.0 variant at the best fit: the dGM12 statistic (arXiv:1204.1249 Eqs 4-5) reproduced in
    anarchy_gate.py, evaluated on the NUFIT table of theta23-harmonic-label/t3_question.py (theta12, theta13, theta23).
    The 3 sigma box is NOT run (NuFIT theta12/theta13 3 sigma ranges not in our inputs).
(2) BF_RA(sigma): mu-tau-reflection-centred prior H_R(sigma) vs Haar H_A, sigma = 0.5..10 deg, joint (theta23, delta)
    primary and theta23-only secondary. Likelihood L = exp(-Delta chi^2 / 2) from the Valencia 2020 2D chi^2 grids
    (calculations/theta23-sum-rules/data/valencia-2020/, Zenodo 4726908, de Salas et al. arXiv:2006.11237; see its
    PROVENANCE.md). EVERY BF NUMBER IS "Valencia 2020 2D chi^2, not NuFIT 6.0". Two orderings (NO, IO), each relative
    to its own minimum; the NO-IO offset is not in the files and the BF is computed per ordering.
    theta12, theta13 cancel (identical flat priors in H_R and H_A, likelihood factorized: pre-registration).
    Priors (pre-registration): H_A flat in sin^2 th23 (density sin 2th23 on [0, pi/2]) and in delta;
    H_R: th23 ~ N(45 deg, sigma) truncated to [0, 90] deg, delta ~ (1/2)[N(90, sigma) + N(270, sigma)] wrapped.
    theta23-only line: delta flat in both, L(th23) = exp(-Delta chi^2_1D/2) from the 1-dim sq23 profile.
    The grid covers sin^2 th23 in [0.35, 0.70]; L = 0 outside (edge Delta chi^2 printed; >= 55).
Gate before any score: data checksums; BF integrator vs closed forms (Gaussian L x Gaussian prior; Gaussian L x Haar
sin 2theta density); prior normalizations; grid nodes; resolution and linear-vs-cubic sensitivity.
"""
import ast, hashlib, math, sys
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
SIGMAS = np.arange(0.5, 10.0001, 0.5)
TAB = (0.5, 1, 2, 3, 5, 7, 10)


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def info(name, detail):
    print(f"  [info] {name}: {detail}")


# ---- reused by ast (no copy): dGM12 statistic from the gate; grid loaders + interpolator from D7 scored; NUFIT table
def load_defs(path, names, ns):
    tree = ast.parse(path.read_text())
    body = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name in names]
    exec(compile(ast.Module(body=body, type_ignores=[]), str(path.name), "exec"), ns)
    return ns


g = load_defs(HERE / "anarchy_gate.py", {"P3", "P2", "eps3_dgm12"}, {"np": np, "math": math})
P3, P2, eps3_dgm12 = g["P3"], g["P2"], g["eps3_dgm12"]
s = load_defs(SR / "sum_rules_d7_scored.py", {"load1", "load2", "Grid"},
              {"np": np, "math": math, "DATA": DATA, "RegularGridInterpolator": RegularGridInterpolator,
               "RectBivariateSpline": RectBivariateSpline})
load1, load2, Grid = s["load1"], s["load2"], s["Grid"]
ttree = ast.parse((HERE.parent / "theta23-harmonic-label" / "t3_question.py").read_text())
tns = {"np": np, "math": math}
exec(compile(ast.Module(body=[n for n in ttree.body if isinstance(n, ast.Assign) and any(
    isinstance(t, ast.Name) and t.id == "NUFIT" for t in n.targets)], type_ignores=[]), "t3", "exec"), tns)
NUFIT = tns["NUFIT"]

print("# D9 scored (runnable part): Haar p-value (NuFIT 6.0 best fits) + BF curve (" + LABEL + ")")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

# =============================================================== GATE
print("\nGATE 1  data integrity and grids")
bad = 0
for line in (DATA / "SHA256SUMS-files.txt").read_text().splitlines():
    h, fn = line.split()
    bad += hashlib.sha256((DATA / fn).read_bytes()).hexdigest() != h
check("Valencia files match SHA256SUMS-files.txt", bad == 0, f"{bad} mismatches")
ORD = ("NO", "IO")
G = {}
for o in ORD:
    xs, ys, Z, n = load2("sq23-del", o)
    check(f"2D sq23-del-{o} complete", not np.isnan(Z).any() and n == Z.size, f"{len(xs)} x {len(ys)}; sin^2 th23 {xs[0]}..{xs[-1]}, delta/pi {ys[0]}..{ys[-1]}")
    G[o] = (Grid(xs, ys, Z), Grid(xs, ys, Z, "cubic"))
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    check(f"linear interpolator reproduces the {o} nodes", np.abs(G[o][0](X, Y) - Z).max() < 1e-9, "")
    edge = min(Z[0].min(), Z[-1].min())
    info(f"{o} edge Delta chi^2 (sin^2 th23 = {xs[0]}, {xs[-1]})", f"min {edge:.2f} -> L <= {math.exp(-edge/2):.1e}; L = 0 outside the grid")
    i, j = np.unravel_index(np.argmin(Z), Z.shape)
    info(f"{o} 2D minimum", f"sin^2 th23 = {xs[i]}, delta/pi = {ys[j]} (theta23 = {math.degrees(math.asin(math.sqrt(xs[i]))):.2f} deg, delta = {180*ys[j]:.1f} deg)")
X1 = {o: load1("sq23", o) for o in ORD}


def th_grid(n):
    lo, hi = math.asin(math.sqrt(0.35)), math.asin(math.sqrt(0.70))
    return np.linspace(lo, hi, n)


def p_haar_th(t):          # Haar density in theta23 (rad): d(sin^2) = sin 2t dt
    return np.sin(2 * t)


def p_R_th(t, sig):         # N(45, sig) truncated to [0, 90] deg, density per rad
    sr = sig * D
    norm = 0.5 * (math.erf((math.pi / 4) / (sr * math.sqrt(2))) * 2)
    return np.exp(-(t - math.pi / 4)**2 / (2 * sr**2)) / (sr * math.sqrt(2 * math.pi)) / norm


def p_R_dl(d, sig, K=3):    # (1/2)[N(90,sig) + N(270,sig)] wrapped on [0, 2pi), density per rad
    sr = sig * D; out = np.zeros_like(d)
    for c in (math.pi / 2, 3 * math.pi / 2):
        for k in range(-K, K + 1):
            out += 0.5 * np.exp(-(d - c + 2 * math.pi * k)**2 / (2 * sr**2)) / (sr * math.sqrt(2 * math.pi))
    return out


def trap(y, x, axis=-1):
    return np.trapezoid(y, x, axis=axis)


print("\nGATE 2  priors and the evidence integrator against closed forms")
tt = np.linspace(0, math.pi / 2, 200001); dd = np.linspace(0, 2 * math.pi, 200001)
nH = trap(p_haar_th(tt), tt); nR = max(abs(trap(p_R_th(tt, sg), tt) - 1) for sg in (0.5, 3, 10))
nD = max(abs(trap(p_R_dl(dd, sg), dd) - 1) for sg in (0.5, 3, 10))
check("Haar theta23 density integrates to 1", abs(nH - 1) < 1e-9, f"{nH:.12f}")
check("H_R theta23 prior (truncated normal) integrates to 1, sigma 0.5/3/10", nR < 1e-9, f"max dev {nR:.1e}")
check("H_R delta prior (wrapped two-peak normal) integrates to 1, sigma 0.5/3/10", nD < 1e-9, f"max dev {nD:.1e}")
# Gaussian L in theta23 (centre mu, width s); evidences on the same grid the score uses (n = 4001 over the box)
mu, sw = 47.0 * D, 1.2 * D
tg = th_grid(4001)
Lg = np.exp(-(tg - mu)**2 / (2 * sw**2))
wR = 0.0; wA = 0.0
for sg in (0.5, 1, 3, 10):
    sr = sg * D
    zR = trap(Lg * p_R_th(tg, sg), tg)
    norm = math.erf((math.pi / 4) / (sr * math.sqrt(2)))
    cf = sw / math.sqrt(sw**2 + sr**2) * math.exp(-(mu - math.pi / 4)**2 / (2 * (sw**2 + sr**2))) / norm
    wR = max(wR, abs(zR - cf) / cf)
zA = trap(Lg * p_haar_th(tg), tg)
cfA = sw * math.sqrt(2 * math.pi) * math.sin(2 * mu) * math.exp(-2 * sw**2)
wA = abs(zA - cfA) / cfA
check("Z_R (Gaussian L x truncated-normal prior) vs closed form, sigma 0.5/1/3/10", wR < 1e-6, f"max rel {wR:.1e}")
check("Z_A (Gaussian L x Haar sin 2theta) vs closed form s sqrt(2pi) sin 2mu e^{-2 s^2}", wA < 1e-6, f"rel {wA:.1e}")

# =============================================================== (1) p_H
print("\n(1) Haar p-value p_H = P3KS (dGM12 Eqs 4-5) at the NuFIT 6.0 best fits (relayed table, t3_question.py NUFIT)")
pH = {}
for lab, _, t12, t13, t23, dl, *_ in NUFIT:
    e = eps3_dgm12(math.sin(t12 * D)**2, math.sin(t23 * D)**2, math.sin(t13 * D)**2)
    pH[lab] = P3(e)
    e13_23 = 2 * min(math.sin(t23 * D)**2, math.cos(t23 * D)**2) * 2 * (1 - math.cos(t13 * D)**4)
    word = "disfavoured" if pH[lab] < 0.05 else "not disfavoured"
    print(f"  {lab}: (th12, th13, th23) = ({t12}, {t13}, {t23}) deg: eps3 = {e:.5f}, p_H = {pH[lab]:.4f} -> Haar is {word} at p = {pH[lab]:.3f}"
          f"   [info only: P2KS(13,23) = {P2(e13_23):.4f}]")
info("3 sigma box p_H", "PENDING: NuFIT 6.0 theta12/theta13 3 sigma ranges not in our inputs")
info("dGM12 '>24% inside 3 sigma' (2012 data)", "NOT REPRODUCED (gate capture run-2026-10-23.txt: box minimum 0.2275); recorded as is")
info("N_trials (D9)", "1; p_min x N_trials = " + f"{min(pH.values()):.4f}")

# =============================================================== (2) BF curve
print(f"\n(2) BF_RA(sigma) = Z_R / Z_A  [{LABEL}]")


def tw(x):
    """trapezoid weights on a uniform grid"""
    w = np.full(len(x), x[1] - x[0]); w[0] *= 0.5; w[-1] *= 0.5
    return w


def evidences(o, method, nth, nd):
    t = th_grid(nth); d = np.linspace(0, 2 * math.pi, nd)
    T, Dd = np.meshgrid(t, d, indexing="ij")
    grid = G[o][0 if method == "linear" else 1]
    L = np.exp(-0.5 * np.maximum(grid(np.sin(T)**2, Dd / math.pi), 0.0))
    wt, wd = tw(t), tw(d)
    zA = (wt * p_haar_th(t)) @ L @ (wd / (2 * math.pi))          # priors factorize: Z = sum_ij wt_i p(t_i) L_ij wd_j p(d_j)
    x1, y1 = X1[o]
    L1 = np.exp(-0.5 * np.interp(np.sin(t)**2, x1, y1))
    z1A = trap(L1 * p_haar_th(t), t)
    out = []
    for sg in SIGMAS:
        zR = (wt * p_R_th(t, sg)) @ L @ (wd * p_R_dl(d, sg))
        z1R = trap(L1 * p_R_th(t, sg), t)
        out.append((zR / zA, z1R / z1A))
    return np.array(out)


RES = {}
for o in ORD:
    RES[o] = evidences(o, "linear", 2001, 7201)
    alt = [evidences(o, "linear", 1001, 3601), evidences(o, "cubic", 2001, 7201)]
    dres = np.abs(np.log(alt[0][:, 0] / RES[o][:, 0])).max(); dcub = np.abs(np.log(alt[1][:, 0] / RES[o][:, 0])).max()
    info(f"{o} sensitivity of ln BF_joint", f"half resolution {dres:.2e}; cubic vs linear interpolation {dcub:.2e}")
    check(f"{o} joint BF stable to resolution (|d ln BF| < 1e-3)", dres < 1e-3, "")
    print(f"  {o}  sigma(deg)   BF_joint(th23,delta)   ln BF_joint   BF_th23only   ln BF_th23only")
    for k, sg in enumerate(SIGMAS):
        if sg in TAB:
            bj, b1 = RES[o][k]
            print(f"  {o}  {sg:5.1f}        {bj:12.4e}       {math.log(bj):8.3f}      {b1:10.4f}      {math.log(b1):8.3f}")
    print(f"  {o}  full grid sigma 0.5..10 step 0.5, BF_joint: " + " ".join(f"{v:.3e}" for v in RES[o][:, 0]))
    print(f"  {o}  full grid sigma 0.5..10 step 0.5, BF_th23 : " + " ".join(f"{v:.4f}" for v in RES[o][:, 1]))
    info(f"{o} large-width reference", f"as sigma -> inf the H_R theta23 prior -> uniform in theta23 (2/pi per rad), not Haar; "
         f"at 45 deg the density ratio uniform/Haar = {(2/math.pi)/1.0:.4f}, so the curve need not tend to 1")

print(f"\nSUMMARY: {'ALL CHECKS PASS' if not FAIL else 'FAILED: ' + '; '.join(FAIL)}")
sys.exit(1 if FAIL else 0)
