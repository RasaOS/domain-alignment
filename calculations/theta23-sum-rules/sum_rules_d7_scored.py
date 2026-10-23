#!/usr/bin/env python3
"""
theta23-sum-rules - D7 SCORED QUESTION (R2, item #42), on the Valencia 2020 chi^2 profiles.

EVERY NUMBER HERE IS 'Valencia 2020 2D chi^2, not NuFIT 6.0' (de Salas et al. JHEP 02 (2021) 071, Zenodo 4726908).
NuFIT's own grids were not obtained.  Pre-registration: README.md section 'T-D7 question: pre-registration'
(commit d8eed63).  The gate formulas (R, pdg_matrix, extract, tm1_rules, tm2_rules, petcov_cosd) are taken from
sum_rules_gate.py by AST, not copied.

GATE (before any scored number):
  G1  data files match SHA256SUMS-files.txt; grid shapes; the interpolator reproduces the grid nodes.
  G2  stated NO minimum (sin^2 th23 = 0.574, delta/pi = 1.08) reproduced by the 1D and the 2D grid; 2D profile over
      delta equals the 1D sin^2 th23 profile.
  G3  bilinear interpolation reproduces a synthetic paraboloid to its analytic error bound.
  G4  rule curves satisfy their defining modulus conditions on the actual PDG matrix; TM1 theta23 at best-fit delta
      reproduces the gate capture (32.78 deg at theta13 = 8.52, delta = 177); Petcov Eq 31 gate number.
  G5  analytic Haar sampler (s12^2, s23^2 flat; c13^4 flat; delta flat) agrees with the QR sampler (KS tests).
  G6  1D minima and 3-sigma ranges vs the relayed NuFIT table (IC19/IC24 rows): differences recorded (INFO).
SCORE (per ordering, per rule, two verdict lines): (a) theta12(theta13), (b) theta23(delta).
  S = min Delta chi^2 along the rule curve over the delta (or theta13) 3-sigma range (1D Delta chi^2 < 9).
  p = area fraction of the Haar null plane with Delta chi^2 <= S.  Family-wise: p * N_trials, N_trials = 10.
Context: no cycle projector; plain unitary algebra.  Deterministic (seed 20261023).
Exit 0 iff every PASS/FAIL gate check passes; [INFO] rows are not checks.
"""
import ast, hashlib, math, sys
from pathlib import Path
import numpy as np
import scipy
from scipy import stats
from scipy.interpolate import RegularGridInterpolator, RectBivariateSpline

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "valencia-2020"
D = math.pi / 180
NTRIALS = 10
THR1, THR3 = 1.0, 9.0          # 1-dim Delta chi^2 thresholds for 1 and 3 sigma
CHI2_2DOF_3S = 11.83
rng = np.random.default_rng(20261023)
FAIL = []
LABEL = "Valencia 2020 2D chi^2, not NuFIT 6.0"


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAIL.append(name)


def info(name, detail):
    print(f"  [INFO] {name}: {detail}")


# ---- gate functions by AST (no copy)
gtree = ast.parse((HERE / "sum_rules_gate.py").read_text())
ns = {"np": np, "math": math, "scipy": scipy}
want = {"R", "pdg_matrix", "extract", "tm1_rules", "tm2_rules", "petcov_cosd"}
exec(compile(ast.Module(body=[n for n in gtree.body if isinstance(n, ast.FunctionDef) and n.name in want],
                          type_ignores=[]), "gate", "exec"), ns)
R, pdg_matrix, extract, tm1_rules, tm2_rules, petcov_cosd = (ns[k] for k in sorted(want, key=lambda k: ["R", "pdg_matrix", "extract", "tm1_rules", "tm2_rules", "petcov_cosd"].index(k)))
ttree = ast.parse((HERE.parent / "theta23-harmonic-label" / "t3_question.py").read_text())
tns = {"np": np, "math": math}
exec(compile(ast.Module(body=[n for n in ttree.body if isinstance(n, ast.Assign) and any(
    isinstance(t, ast.Name) and t.id == "NUFIT" for t in n.targets)], type_ignores=[]), "t3", "exec"), tns)
NUFIT = tns["NUFIT"]

print(f"# D7 scored question on {LABEL}")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

# =============================================================== G1 data integrity
print("\nGATE 1  data integrity")
bad = 0
for line in (DATA / "SHA256SUMS-files.txt").read_text().splitlines():
    h, fn = line.split()
    bad += hashlib.sha256((DATA / fn).read_bytes()).hexdigest() != h
check("12 data files match SHA256SUMS-files.txt", bad == 0, f"{bad} mismatches")


def load1(p, o):
    a = np.loadtxt(DATA / "1-dim" / f"{p}-{o}.dat")
    return a[:, 0], a[:, 1]


def load2(p, o):
    a = np.loadtxt(DATA / "2-dim" / f"{p}-{o}.dat")
    xs, ys = np.unique(a[:, 0]), np.unique(a[:, 1])
    Z = np.full((len(xs), len(ys)), np.nan)
    ix = np.searchsorted(xs, a[:, 0]); iy = np.searchsorted(ys, a[:, 1])
    Z[ix, iy] = a[:, 2]
    return xs, ys, Z, len(a)


ORD = ("NO", "IO")
D1 = {(p, o): load1(p, o) for p in ("sq12", "sq13", "sq23", "del") for o in ORD}
D2 = {(p, o): load2(p, o) for p in ("sq23-del", "sq12-sq13") for o in ORD}
for k, (xs, ys, Z, n) in D2.items():
    check(f"2D grid {k[0]}-{k[1]} complete and sorted", not np.isnan(Z).any() and Z.shape == (len(xs), len(ys)) and n == Z.size,
          f"{len(xs)} x {len(ys)} = {n} points; {xs[0]:.4g}..{xs[-1]:.4g} / {ys[0]:.4g}..{ys[-1]:.4g}")


class Grid:
    """Delta chi^2 interpolator on a rectangular grid; coordinates clamped to the box (clamping can only
    UNDERSTATE chi^2 outside the box, i.e. favour the rule)."""
    def __init__(self, xs, ys, Z, method="linear"):
        self.xs, self.ys, self.Z, self.method = xs, ys, Z, method
        if method == "cubic":
            self.f = RectBivariateSpline(xs, ys, Z, kx=3, ky=3)
        else:
            self.f = RegularGridInterpolator((xs, ys), Z, method=method)

    def __call__(self, x, y):
        x = np.clip(x, self.xs[0], self.xs[-1]); y = np.clip(y, self.ys[0], self.ys[-1])
        if self.method == "cubic":
            return self.f.ev(x, y)
        return self.f(np.stack([x, y], axis=-1))


def decimate(g, k=2):
    return Grid(g.xs[::k], g.ys[::k], g.Z[::k, ::k], g.method)


G23 = {o: Grid(*D2[("sq23-del", o)][:3]) for o in ORD}
G12 = {o: Grid(*D2[("sq12-sq13", o)][:3]) for o in ORD}
err = 0.0
for o in ORD:
    g = G23[o]; X, Y = np.meshgrid(g.xs, g.ys, indexing="ij")
    err = max(err, np.abs(g(X, Y) - g.Z).max())
    g = G12[o]; X, Y = np.meshgrid(g.xs, g.ys, indexing="ij")
    err = max(err, np.abs(g(X, Y) - g.Z).max())
check("interpolator reproduces every grid node", err < 1e-9, f"max {err:.1e}")


def segs(x, y, thr):
    """interval(s) of x where the 1D profile y < thr (linear interpolation on a fine grid)"""
    xf = np.linspace(x[0], x[-1], 200001); yf = np.interp(xf, x, y); m = yf < thr
    out = []; i = 0
    while i < len(m):
        if m[i]:
            j = i
            while j + 1 < len(m) and m[j + 1]:
                j += 1
            out.append((float(xf[i]), float(xf[j]))); i = j + 1
        else:
            i += 1
    return out


def inseg(v, sg):
    return np.zeros_like(v, dtype=bool) if not sg else np.any([(v >= a) & (v <= b) for a, b in sg], axis=0)


BF = {}
for o in ORD:
    for p in ("sq12", "sq13", "sq23", "del"):
        x, y = D1[(p, o)]; BF[(p, o)] = x[np.argmin(y)]
R3 = {(p, o): segs(*D1[(p, o)], THR3) for p in ("sq12", "sq13", "sq23", "del") for o in ORD}
R1 = {(p, o): segs(*D1[(p, o)], THR1) for p in ("sq12", "sq13", "sq23", "del") for o in ORD}

# =============================================================== G2 minima
print("\nGATE 2  stated minimum and profile consistency")
x, y = D1[("sq23", "NO")]
check("NO 1D sin^2 th23 minimum = 0.574", abs(BF[("sq23", "NO")] - 0.574) < 1e-9 and y.min() == 0, f"{BF[('sq23','NO')]}")
check("NO 1D delta/pi minimum = 1.08", abs(BF[("del", "NO")] - 1.08) < 1e-9, f"{BF[('del','NO')]}")
xs, ys, Z, _ = D2[("sq23-del", "NO")]; i, j = np.unravel_index(np.argmin(Z), Z.shape)
check("NO 2D (sin^2 th23, delta/pi) minimum = (0.574, 1.08), Delta chi^2 = 0", (abs(xs[i] - 0.574) < 1e-9) and abs(ys[j] - 1.08) < 1e-9 and Z.min() == 0, f"({xs[i]}, {ys[j]})")
for o in ORD:
    xs, ys, Z, _ = D2[("sq23-del", o)]
    x1, y1 = D1[("sq23", o)]
    prof = Z.min(axis=1); y1i = np.interp(xs, x1, y1)
    check(f"{o}: min over delta of the 2D grid equals the 1D sin^2 th23 profile", np.abs(prof - y1i).max() < 0.05, f"max |diff| {np.abs(prof - y1i).max():.3g}")
    x1, y1 = D1[("del", o)]
    prof = Z.min(axis=0); y1i = np.interp(ys, x1, y1)
    check(f"{o}: min over sin^2 th23 of the 2D grid equals the 1D delta profile", np.abs(prof - y1i).max() < 0.05, f"max |diff| {np.abs(prof - y1i).max():.3g}")

# =============================================================== G3 synthetic
print("\nGATE 3  interpolation on a synthetic paraboloid")
xs = np.linspace(0.35, 0.70, 101); ys = np.linspace(0, 2, 51)
a, b = 3000.0, 40.0
Zs = a * (xs[:, None] - 0.5)**2 + b * (ys[None, :] - 1.0)**2
gs = Grid(xs, ys, Zs)
px = rng.uniform(0.35, 0.70, 20000); py = rng.uniform(0, 2, 20000)
true = a * (px - 0.5)**2 + b * (py - 1.0)**2
bound = a * (xs[1] - xs[0])**2 / 4 + b * (ys[1] - ys[0])**2 / 4   # bilinear error bound: (h^2/8)*f'' per axis, f''=2a, 2b
check("bilinear error <= analytic bound  sum_i (c_i h_i^2/4)", np.abs(gs(px, py) - true).max() <= bound, f"max err {np.abs(gs(px, py) - true).max():.3g} <= bound {bound:.3g}")
gc = Grid(xs, ys, Zs, "cubic")
check("cubic spline reproduces the paraboloid (exact for quadratics, 1e-6)", np.abs(gc(px, py) - true).max() < 1e-6, f"max {np.abs(gc(px, py) - true).max():.1e}")

# =============================================================== rule curves
phi = (1 + math.sqrt(5)) / 2
S12NU = {"TBM": 1 / 3, "GRA": 1 / (math.sqrt(5) * phi), "GRB": (3 - phi) / 4, "HG": 0.25}


def curve(rule, x13, s12, dpi):
    """returns (sin^2 th23, delta/pi) arrays for the rule at s13^2 = x13 (s12 = sin^2 th12 used only by Petcov)."""
    dl = dpi * math.pi
    if rule == "TM1":
        K = tm1_rules(x13)[1]; t = 0.5 * np.arctan2(K, -np.cos(dl))
        return np.sin(t)**2, dpi
    if rule == "TM2":
        K = tm2_rules(x13)[2]; t = 0.5 * np.arctan2(K, np.cos(dl))
        return np.sin(t)**2, dpi
    if rule == "TM2sq":
        return np.full_like(dpi, 1 / (2 * (1 - x13))), dpi
    if rule == "TM3":
        return np.full_like(dpi, (1 - 2 * x13) / (2 * (1 - x13))), dpi
    if rule.startswith("P-"):
        s23 = np.linspace(0.35, 0.70, len(dpi) // 2)
        cd = np.array([petcov_cosd(S12NU[rule[2:]], s12, v, x13) for v in s23])
        ok = np.abs(cd) <= 1
        dd = np.arccos(cd[ok]) / math.pi
        s = s23[ok]
        return np.concatenate([s, s]), np.concatenate([dd, 2 - dd])
    raise KeyError(rule)


RULES_B = ["TM1", "TM2", "TM2sq", "TM3", "P-TBM", "P-GRA", "P-GRB", "P-HG"]
NAME = {"TM1": "TM1", "TM2": "TM2", "TM2sq": "TM^2", "TM3": "TM^3", "P-TBM": "Petcov TBM", "P-GRA": "Petcov GRA", "P-GRB": "Petcov GRB", "P-HG": "Petcov HG"}

# =============================================================== G4 rule algebra
print("\nGATE 4  rule curves satisfy their defining modulus conditions on the PDG matrix; gate numbers")
w = {k: 0.0 for k in ("TM1", "TM2", "TM2sq", "TM3")}
for x13 in (0.0220, 0.0235, 0.0250):
    for dd in np.linspace(0.05, 1.95, 25):
        s12tm1 = tm1_rules(x13)[0]; s12tm2 = tm2_rules(x13)[0]
        for r, s12 in (("TM1", s12tm1), ("TM2", s12tm2), ("TM2sq", 0.3), ("TM3", 0.3)):
            s23, _ = curve(r, x13, 0.3, np.array([dd]))
            U = pdg_matrix(math.asin(math.sqrt(s12)), math.asin(math.sqrt(x13)), math.asin(math.sqrt(float(s23[0]))), dd * math.pi)
            A2 = np.abs(U)**2
            if r == "TM1":
                v = max(abs(A2[0, 0] - 2 / 3), abs(A2[1, 0] - 1 / 6))
            elif r == "TM2":
                v = max(abs(A2[0, 1] - 1 / 3), abs(A2[1, 1] - 1 / 3))
            elif r == "TM2sq":
                v = abs(A2[1, 2] - 0.5)
            else:
                v = abs(A2[2, 2] - 0.5)
            w[r] = max(w[r], v)
for r in w:
    check(f"{NAME[r]} curve: defining moduli on the PDG matrix (3 theta13 x 25 delta)", w[r] < 1e-12, f"max {w[r]:.1e}")
th = 0.5 * math.atan2(tm1_rules(math.sin(8.52 * D)**2)[1], -math.cos(177 * D)) / D
check("TM1 theta23 at theta13 = 8.52, delta = 177 reproduces the gate capture (32.78 deg)", abs(th - 32.78) < 5e-3, f"{th:.3f}")
th2 = 0.5 * math.atan2(tm2_rules(math.sin(8.52 * D)**2)[2], math.cos(177 * D)) / D
check("TM2 theta23 at the same point reproduces the gate capture (51.07 deg)", abs(th2 - 51.07) < 5e-3, f"{th2:.3f}")
check("Petcov Eq 31 gate number (cos d = -0.0851)", abs(petcov_cosd(1 / 3, 0.308, 0.425, 0.0234) + 0.0851) < 5e-5, f"{petcov_cosd(1/3, 0.308, 0.425, 0.0234):.5f}")
rt = 0.0
for nm in S12NU:
    s23c, dc = curve("P-" + nm, 0.0222, 0.318, np.zeros(2000))
    cd = np.array([petcov_cosd(S12NU[nm], 0.318, v, 0.0222) for v in s23c])
    rt = max(rt, np.abs(np.cos(dc * math.pi) - cd).max())
check("Petcov curve round trip: cos(delta) on the curve equals Eq 30 at its theta23", rt < 1e-12, f"max {rt:.1e}")

# =============================================================== G5 Haar
print("\nGATE 5  Haar null: analytic sampler vs QR sampler")
N = 200000
Zc = rng.normal(size=(N, 3, 3)) + 1j * rng.normal(size=(N, 3, 3))
Qm, Rr = np.linalg.qr(Zc); dg = np.diagonal(Rr, axis1=1, axis2=2); Qm = Qm * (dg / np.abs(dg))[:, None, :]
A2 = np.abs(Qm)**2
q13 = A2[:, 0, 2]; q12 = A2[:, 0, 1] / (1 - q13); q23 = A2[:, 1, 2] / (1 - q13)
for nm, v, cdf in (("sin^2 th12", q12, lambda t: t), ("sin^2 th23", q23, lambda t: t), ("sin^2 th13 (cdf 1-(1-x)^2)", q13, lambda t: 1 - (1 - t)**2)):
    ks = stats.kstest(v, cdf)
    check(f"QR Haar {nm} matches analytic marginal", ks.pvalue > 1e-3, f"KS p = {ks.pvalue:.3f}")
ex = np.array([extract(Qm[i])[3] for i in range(20000)]) % (2 * math.pi)
ks = stats.kstest(ex / (2 * math.pi), lambda t: t)
check("QR Haar delta (extracted) uniform on [0, 2pi)", ks.pvalue > 1e-3, f"KS p = {ks.pvalue:.3f}")
cm = np.corrcoef(np.stack([q12, q13, q23]))
check("QR Haar sin^2 th12, th13, th23 mutually uncorrelated (|r| < 4/sqrt(N))", np.abs(cm - np.eye(3)).max() < 4 / math.sqrt(N), f"max |r| {np.abs(cm - np.eye(3)).max():.1e}")

# =============================================================== G6 comparison with relayed NuFIT
print("\nGATE 6  Valencia 2020 1D vs the relayed NuFIT table (IC19/IC24 rows of theta23-harmonic-label; NOT NuFIT 6.0 Table 1 itself)")
for o in ORD:
    s23b, db, s13b, s12b = BF[("sq23", o)], BF[("del", o)], BF[("sq13", o)], BF[("sq12", o)]
    print(f"   Valencia {o}: sin^2 th23 {s23b} (th23 = {math.degrees(math.asin(math.sqrt(s23b))):.2f} deg), delta = {db*180:.0f} deg, "
          f"sin^2 th13 {s13b} (th13 = {math.degrees(math.asin(math.sqrt(s13b))):.2f}), sin^2 th12 {s12b} (th12 = {math.degrees(math.asin(math.sqrt(s12b))):.2f})")
    print(f"      3-sigma (Delta chi^2<9): sin^2 th23 {[(round(a,4), round(b,4)) for a, b in R3[('sq23', o)]]} -> th23 deg "
          f"{[(round(math.degrees(math.asin(math.sqrt(a))), 1), round(math.degrees(math.asin(math.sqrt(b))), 1)) for a, b in R3[('sq23', o)]]}; "
          f"delta/pi {[(round(a,3), round(b,3)) for a, b in R3[('del', o)]]}")
    print(f"      3-sigma sin^2 th13 {[(round(a,5), round(b,5)) for a, b in R3[('sq13', o)]]}; sin^2 th12 {[(round(a,4), round(b,4)) for a, b in R3[('sq12', o)]]}")
    print(f"      1-sigma (Delta chi^2<1): sin^2 th23 {[(round(a,4), round(b,4)) for a, b in R1[('sq23', o)]]}; sin^2 th12 {[(round(a,4), round(b,4)) for a, b in R1[('sq12', o)]]}; sin^2 th13 {[(round(a,5), round(b,5)) for a, b in R1[('sq13', o)]]}")
    for lab, od, t12d, t13d, t23d, dlt, dm21, dm3l, win in NUFIT:
        if od != o:
            continue
        print(f"      relayed {lab}: th23 {t23d} (3s {win[0]}-{win[1]}), delta {dlt} deg, th13 {t13d}, th12 {t12d}  |  "
              f"Valencia - relayed: th23 {math.degrees(math.asin(math.sqrt(s23b))) - t23d:+.2f} deg, delta {db*180 - dlt:+.0f} deg, th13 {math.degrees(math.asin(math.sqrt(s13b))) - t13d:+.2f} deg, th12 {math.degrees(math.asin(math.sqrt(s12b))) - t12d:+.2f} deg")
info("NuFIT 6.0 Table 1 itself", "not in hand; the comparison above is against the relayed IC19/IC24 table. delta 3-sigma ranges of NuFIT: not obtained.")

# =============================================================== score (b)
print("\n" + "=" * 100)
print(f"SCORE  line (b) theta23(delta) on {LABEL}")
print("=" * 100)
NPT = 20000
dgrid = np.linspace(0, 2, NPT + 1)


def edge_min(o):
    g = G23[o]
    return min(g.Z[0].min(), g.Z[-1].min())


def Sval(grid, s23, dpi, dmask):
    ch = grid(s23, dpi)
    ch = np.where(dmask, ch, np.inf)
    i = np.argmin(ch)
    return ch[i], s23[i], dpi[i]


def p_area_23(o, S, nx=1401, ny=1001):
    g = G23[o]; X, Y = np.meshgrid(np.linspace(0.35, 0.70, nx), np.linspace(0, 2, ny), indexing="ij")
    return np.mean(g(X, Y) <= S) * 0.35


def p_mc_23(o, S, n=2_000_000):
    s23 = rng.uniform(0, 1, n); dl = rng.uniform(0, 2, n)
    inb = (s23 >= 0.35) & (s23 <= 0.70)
    return np.mean(inb & (G23[o](s23, dl) <= S))


results_b = {}
for o in ORD:
    dmask_of = lambda dpi: inseg(dpi, R3[("del", o)])
    x13 = BF[("sq13", o)]; s12 = BF[("sq12", o)]
    em = edge_min(o)
    print(f"\n--- {o}: best fit sin^2 th13 = {x13}, sin^2 th12 = {s12}; delta 3-sigma (1D Delta chi^2<9) = {[(round(a,3), round(b,3)) for a,b in R3[('del', o)]]}; "
          f"min Delta chi^2 on the box edges sin^2 th23 = 0.35/0.70: {em:.1f}")
    x13lo = min(a for a, b in R3[("sq13", o)]); x13hi = max(b for a, b in R3[("sq13", o)])
    for r in RULES_B:
        s23c, dc = curve(r, x13, s12, dgrid)
        m = dmask_of(dc)
        S, s_at, d_at = Sval(G23[o], s23c, dc, m)
        # resolution / interpolation sensitivity
        Sn = Sval(Grid(*D2[("sq23-del", o)][:3], "nearest"), s23c, dc, m)[0]
        Sc = Sval(Grid(*D2[("sq23-del", o)][:3], "cubic"), s23c, dc, m)[0]
        Sd = Sval(decimate(G23[o]), s23c, dc, m)[0]
        s23f, dcf = curve(r, x13, s12, np.linspace(0, 2, 2 * NPT + 1)); Sf = Sval(G23[o], s23f, dcf, dmask_of(dcf))[0]
        s23g, dcg = curve(r, x13, s12, np.linspace(0, 2, 2001)); Sg = Sval(G23[o], s23g, dcg, dmask_of(dcg))[0]
        # theta13 3-sigma sensitivity
        Sx = []
        for xx in np.linspace(x13lo, x13hi, 21):
            c1, c2 = curve(r, xx, s12, dgrid); Sx.append(Sval(G23[o], c1, c2, dmask_of(c2))[0])
        pA = p_area_23(o, S); pM = p_mc_23(o, S)
        Smax = max([S, Sn, Sc, Sd, Sf, Sg] + Sx); pmax = p_area_23(o, Smax)
        edge_flag = "" if S < em else "  [S >= box-edge min: p is a LOWER bound]"
        results_b[(o, r)] = (S, pA, pmax)
        print(f"   {NAME[r]:11s}: S = {S:9.3f} at sin^2 th23 = {s_at:.4f}, delta/pi = {d_at:.3f} | p23 area {pA:.4f} (MC {pM:.4f}) | p23 x {NTRIALS} = {min(1.0, pA*NTRIALS):.3f}{edge_flag}")
        print(f"      sensitivity of S: nearest {Sn:.3f}, cubic {Sc:.3f}, grid decimated x2 {Sd:.3f}, curve 40k pts {Sf:.3f}, 2k pts {Sg:.3f}; theta13 over 3-sigma range [{min(Sx):.3f}, {max(Sx):.3f}]; p23 x {NTRIALS} at the worst S of all variants ({Smax:.3f}) = {min(1.0, pmax*NTRIALS):.3f}")

# =============================================================== score (a)
print("\n" + "=" * 100)
print(f"SCORE  line (a) theta12(theta13) on {LABEL}")
print("=" * 100)


def p_area_12(o, S, nx=701, ny=501):
    g = G12[o]; X, Y = np.meshgrid(np.linspace(g.xs[0], g.xs[-1], nx), np.linspace(g.ys[0], g.ys[-1], ny), indexing="ij")
    wgt = 2 * (1 - Y)                     # Haar density of s13^2 = 1 - sqrt(u): 2(1-x); s12^2 flat
    return float(np.mean(wgt * (g(X, Y) <= S)) * (g.xs[-1] - g.xs[0]) * (g.ys[-1] - g.ys[0]))


def edge_min12(o):
    g = G12[o]
    return min(g.Z[0].min(), g.Z[-1].min(), g.Z[:, 0].min(), g.Z[:, -1].min())


def p1d_12(o, rule_s12):
    d = BF[("sq12", o)]; dist = abs(rule_s12 - d)
    return max(0.0, min(1.0, d + dist) - max(0.0, d - dist))


RULES_A = ["TM1", "TM2"]
for o in ORD:
    sg = R3[("sq13", o)]
    xs_ = np.linspace(min(a for a, b in sg), max(b for a, b in sg), 4001)
    em = edge_min12(o)
    s12b = BF[("sq12", o)]
    sig = {"lo": s12b - min(a for a, b in R1[("sq12", o)]), "hi": max(b for a, b in R1[("sq12", o)]) - s12b}
    print(f"\n--- {o}: best fit sin^2 th12 = {s12b} (-{sig['lo']:.4f}/+{sig['hi']:.4f} at 1 sigma, 1D), sin^2 th13 = {BF[('sq13', o)]}; box-edge min Delta chi^2 {em:.1f}")
    for r in RULES_A:
        f = (lambda x: tm1_rules(x)[0]) if r == "TM1" else (lambda x: tm2_rules(x)[0])
        ys_ = np.array([f(x) for x in xs_])
        ch = G12[o](ys_, xs_)           # grid axes: (sin^2 th12, sin^2 th13)
        i = np.argmin(ch); S = ch[i]
        Sd = np.min(decimate(G12[o])(ys_, xs_)); Sc = np.min(Grid(*D2[("sq12-sq13", o)][:3], "cubic")(ys_, xs_)); Sn = np.min(Grid(*D2[("sq12-sq13", o)][:3], "nearest")(ys_, xs_))
        pA = p_area_12(o, S)
        rb = f(BF[("sq13", o)]); side = sig["hi"] if rb > s12b else sig["lo"]
        flag = "" if S < em else "  [S >= box-edge min: p is a LOWER bound]"
        print(f"   {r}: S = {S:9.3f} at sin^2 th13 = {xs_[i]:.5f}, sin^2 th12 = {ys_[i]:.4f} | p12 (2D area, Haar weights) {pA:.4f} | x{NTRIALS} = {min(1.0, pA*NTRIALS):.3f}{flag}")
        print(f"      at best-fit th13: rule sin^2 th12 = {rb:.4f}, data {s12b}, pull {(rb - s12b) / side:+.2f} sigma (1D, side toward the rule); literal pre-reg p12 (1D, s12^2 flat) = {p1d_12(o, rb):.4f}; "
              f"sensitivity of S: nearest {Sn:.3f}, cubic {Sc:.3f}, decimated {Sd:.3f}")
        results_b[(o, "a-" + r)] = (S, p1d_12(o, rb), pA)

# QLC (D8 PART)
print("\nD8 PART  QLC (PDG 2024 CKM, theta_C = arcsin 0.22501), exact matrices, Gamma = diag(1,1,e^{ig}), g scanned over [0, 2pi)")
s12c, s13c, s23c, dc_ = 0.22501, 0.003732, 0.04183, 1.147
V = R(1, 2, math.asin(s23c)) @ R(0, 2, math.asin(s13c), dc_) @ R(0, 1, math.asin(s12c))
gg = np.linspace(0, 2 * math.pi, 721)
for order in (1, 2):
    pts = []
    for g in gg:
        Gm = np.diag([1, 1, np.exp(1j * g)])
        U = V.conj().T @ Gm @ R(1, 2, math.pi / 4) @ R(0, 1, math.pi / 4) if order == 1 else R(1, 2, math.pi / 4) @ Gm @ R(0, 1, math.pi / 4) @ V.conj().T
        a2 = np.abs(U)**2; x13 = a2[0, 2]
        pts.append((x13, a2[0, 1] / (1 - x13), a2[1, 2] / (1 - x13)))
    pts = np.array(pts)
    print(f"   order {order}: over g, sin^2 th13 in [{pts[:,0].min():.5f}, {pts[:,0].max():.5f}], sin^2 th12 in [{pts[:,1].min():.4f}, {pts[:,1].max():.4f}], sin^2 th23 in [{pts[:,2].min():.4f}, {pts[:,2].max():.4f}] (input by ansatz, not scored)")
    for o in ORD:
        ch = G12[o](pts[:, 1], pts[:, 0]); i = np.argmin(ch)
        pA = p_area_12(o, ch[i])
        print(f"      {o}: min over g of Delta chi^2 (sin^2 th12, sin^2 th13 plane) = {ch[i]:.2f} at g = {gg[i]:.3f} (sin^2 th13 {pts[i,0]:.5f}, sin^2 th12 {pts[i,1]:.4f}); range over g [{ch.min():.2f}, {ch.max():.2f}] | p12 {pA:.4f} x{NTRIALS} = {min(1.0, pA*NTRIALS):.3f}")
        results_b[(o, f"a-QLC{order}")] = (ch[i], pA, pA)
# validate QLC against the gate's first-order Eq 43/45 (order 2)
mx43 = mx45 = 0.0
for g in (0.0, 1.0, 2.0, 3.0):
    U = R(1, 2, math.pi / 4) @ np.diag([1, 1, np.exp(1j * g)]) @ R(0, 1, math.pi / 4) @ V.conj().T
    t12, t13, t23, dl, J = extract(U); thC = math.asin(s12c)
    mx43 = max(mx43, abs(math.sin(t12) - (math.sin(math.pi / 4 - thC) - 0.5 * math.sin(t12) * s23c**2 - math.cos(t12) * s23c * s13c)))
    mx45 = max(mx45, abs(math.sin(t13) - abs(-math.sin(t12) * s23c - math.cos(t12) * s13c)))
check("QLC order 2 exact matrices reproduce the gate's first-order MS Eqs 43 / 45 (tolerances 1e-3 / 3e-3)", mx43 < 1e-3 and mx45 < 3e-3, f"{mx43:.1e} / {mx45:.1e}")

# =============================================================== exploratory control
print("\n" + "=" * 100)
print(f"EXPLORATORY CONTROL (NOT pre-registered; added after seeing the first run) on {LABEL}")
print("  Does a small S single out the rule, or does any curve of the same shape with a different constant K do as well?")
print("=" * 100)
Ks = np.exp(np.linspace(math.log(0.2), math.log(20), 2000))
for o in ORD:
    mk = inseg(dgrid, R3[("del", o)]); x13 = BF[("sq13", o)]
    for r in ("TM1", "TM2"):
        K0 = tm1_rules(x13)[1] if r == "TM1" else tm2_rules(x13)[2]
        sgn = -1 if r == "TM1" else 1
        Sk = np.array([Sval(G23[o], np.sin(0.5 * np.arctan2(K, sgn * np.cos(dgrid * math.pi)))**2, dgrid, mk)[0] for K in Ks])
        S0 = Sval(G23[o], *curve(r, x13, 0.3, dgrid), mk)[0]
        print(f"   {o} {r}: rule K = {K0:.4f}, S = {S0:.3f}; over K log-uniform in [0.2, 20] ({len(Ks)} values): fraction with S <= S_rule = {np.mean(Sk <= S0):.3f}; fraction with S <= 1: {np.mean(Sk <= 1):.3f}; K range with S <= 1: [{Ks[Sk <= 1].min():.3f}, {Ks[Sk <= 1].max():.3f}]" if (Sk <= 1).any() else f"   {o} {r}: rule K = {K0:.4f}, S = {S0:.3f}; fraction of K with S <= S_rule = {np.mean(Sk <= S0):.3f}; no K reaches S <= 1")

# =============================================================== (c) band, (d) octant, D11
print("\n" + "=" * 100)
print(f"(c) band overlap (2-cell analog on {LABEL}), (d) octant, D11 extremal point")
print("=" * 100)
for o in ORD:
    x13 = BF[("sq13", o)]; s12 = BF[("sq12", o)]
    win = R3[("sq23", o)]; dbf = BF[("del", o)]
    x13lo = min(a for a, b in R3[("sq13", o)]); x13hi = max(b for a, b in R3[("sq13", o)])
    wd = [(round(a, 4), round(b, 4)) for a, b in win]
    print(f"\n--- {o}: Valencia 3-sigma sin^2 th23 window {wd}; best fit {BF[('sq23', o)]}, best-fit delta/pi {dbf}")
    nwrong = D1[("sq23", o)]; xw, yw = nwrong
    wrong = (xw < 0.5) if BF[("sq23", o)] > 0.5 else (xw > 0.5)
    print(f"    (d) wrong-octant min Delta chi^2 (1D sin^2 th23 profile, other octant of the best fit) = {yw[wrong].min():.2f} at sin^2 th23 = {xw[wrong][np.argmin(yw[wrong])]}; Delta chi^2 at sin^2 th23 = 0.5: {np.interp(0.5, xw, yw):.2f}")
    for r in RULES_B:
        lo, hi = 1.0, 0.0
        for xx in np.linspace(x13lo, x13hi, 11):
            c1, c2 = curve(r, xx, s12, dgrid); m = inseg(c2, R3[("del", o)])
            if m.any():
                lo = min(lo, c1[m].min()); hi = max(hi, c1[m].max())
        inwin = np.mean(inseg(np.linspace(lo, hi, 4001), win)) if hi > lo else float(inseg(np.array([lo]), win)[0])
        c1, c2 = curve(r, x13, s12, np.array([dbf])) if not r.startswith("P-") else (None, None)
        if r.startswith("P-"):
            ssc = np.linspace(0.01, 0.99, 98001); cdv = np.array([petcov_cosd(S12NU[r[2:]], s12, v, x13) for v in ssc[::40]])
            f_ = cdv - math.cos(dbf * math.pi); sc = np.where(np.sign(f_[:-1]) != np.sign(f_[1:]))[0]
            roots = [float(ssc[::40][i]) for i in sc]
            oct_txt = f"theta23 at best-fit delta: sin^2 th23 = {[round(v, 3) for v in roots]}" if roots else "no theta23 reproduces cos(best-fit delta)"
        else:
            oct_txt = f"theta23 at best-fit delta: sin^2 th23 = {float(c1[0]):.4f} ({'upper' if c1[0] > 0.5 else 'lower'} octant; data best fit {'upper' if BF[('sq23', o)] > 0.5 else 'lower'})"
        ctxt = "(c) n/a (Petcov predicts delta from theta23; the curve is scanned only inside the grid box)" if r.startswith("P-") else f"(c) band of sin^2 th23 over (delta in 3-sigma, th13 in 3-sigma) [{lo:.4f}, {hi:.4f}], fraction inside the Valencia window {inwin:.3f}"
        print(f"    {NAME[r]:11s}: {ctxt} | (d) {oct_txt}")
    for dd in (0.5, 1.5):
        print(f"    D11: delta/pi = {dd}: 1D Delta chi^2(delta) = {np.interp(dd, *D1[('del', o)]):.2f} (3-sigma allowed: {bool(inseg(np.array([dd]), R3[('del', o)])[0])}); 2D Delta chi^2 at (sin^2 th23 = 0.5, delta/pi = {dd}) = {float(G23[o](np.array([0.5]), np.array([dd]))[0]):.2f}")

# =============================================================== verdicts
print("\n" + "=" * 100)
print(f"VERDICT TABLE  ({LABEL}); family-wise: p x N_trials, N_trials = {NTRIALS}; 'special' iff p x N < 0.05")
print("=" * 100)
fam = {}
for (o, r), v in results_b.items():
    line = "(a) theta12(theta13)" if r.startswith("a-") else "(b) theta23(delta)"
    nm = NAME.get(r, r[2:])
    fam.setdefault((line, nm), {})[o] = v
for (line, nm), dd in fam.items():
    cells = []
    for o, v in dd.items():
        S, p = v[0], v[1]
        cells.append(f"{o}: S={S:8.2f} p={p:.4f} pxN={min(1.0, p*NTRIALS):.3f} {'SPECIAL' if p*NTRIALS < 0.05 else 'not special'}{' (S>2dof3s)' if S > CHI2_2DOF_3S else ''}")
    print(f"  {line:22s} {nm:11s} " + "  ".join(cells))
print("  p for (b): area fraction of the (sin^2 th23, delta) Haar plane with Delta chi^2 <= S.  p for (a) TM1/TM2: the pre-registered 1D form (rule vs data sin^2 th12, s12^2 flat);")
print("  p for (a) QLC: 2D area fraction of the (sin^2 th12, sin^2 th13) Haar plane (QLC has no theta13 input).")
info("ordering as an extra trial", "the table reports each ordering separately with N_trials = 10 as registered; taking the better ordering would add a factor 2.")

print("\n" + "=" * 78)
if FAIL:
    print("FAILED:", FAIL); sys.exit(1)
print("ALL GATE CHECKS PASS")
