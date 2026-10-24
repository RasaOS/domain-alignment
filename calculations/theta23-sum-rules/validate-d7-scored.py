#!/usr/bin/env python3
"""
theta23-sum-rules - VALIDATOR script for the D7 scored run (item #43), independent of sum_rules_d7_scored.py (#42).
Every number is "Valencia 2020 2D chi^2, not NuFIT 6.0" (Zenodo 4726908).

Different route from the calculator's:
  * own loader (np.loadtxt), own SHA256 check of all 12 copied grids (hashlib), own grid-completeness checks;
  * own interpolation: scipy RectBivariateSpline, bicubic (primary) AND bilinear (kx=ky=1, same clamping rule as #42,
    for a like-for-like comparison); the calculator wrote bilinear by hand / its own cubic;
  * own curve parametrisation: the rule curves are swept in theta23 (cos d = -K cot2th23 for TM1, +K cot2th23 for TM2,
    from the sympy-validated linear relation of validate-sum-rules.py) and in delta only for the constant-theta23 rules
    TM^2/TM^3 -- the calculator sweeps delta;
  * own Haar null: polar factor of a complex Gaussian (SVD) instead of QR, plus a dense-grid area integral;
  * line (a) and QLC rebuilt with own matrices.
Exit 0 iff every PASS/FAIL passes; [INFO] rows are not checks. Deterministic (seed 20261023).
"""
import hashlib, math, sys
from pathlib import Path
import numpy as np
from scipy.interpolate import RectBivariateSpline

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "valencia-2020"
PI = math.pi
fails = []
rng = np.random.default_rng(20261023)


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        fails.append(name)


def info(name, detail):
    print(f"  [INFO] {name}: {detail}")


print("# D7 scored-run VALIDATOR on Valencia 2020 2D chi^2, not NuFIT 6.0")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__}")

# ------------------------------------------------------------------ data integrity
print("\nPART 0  data integrity (own SHA256 loop, own grid checks)")
bad = []
for line in (DATA / "SHA256SUMS-files.txt").read_text().split("\n"):
    if not line.strip():
        continue
    h, f = line.split()
    if hashlib.sha256((DATA / f).read_bytes()).hexdigest() != h:
        bad.append(f)
check("12 files match SHA256SUMS-files.txt", not bad and len(open(DATA / "SHA256SUMS-files.txt").read().split("\n")) >= 12, f"{len(bad)} mismatches")


def grid(fname):
    a = np.loadtxt(DATA / "2-dim" / fname)
    xs, ys = np.unique(a[:, 0]), np.unique(a[:, 1])
    Z = np.full((len(xs), len(ys)), np.nan)
    ix = np.searchsorted(xs, a[:, 0]); iy = np.searchsorted(ys, a[:, 1])
    Z[ix, iy] = a[:, 2]
    assert not np.isnan(Z).any()
    return xs, ys, Z


G = {}
for o in ("NO", "IO"):
    G[o] = {"23d": grid(f"sq23-del-{o}.dat"), "1213": grid(f"sq12-sq13-{o}.dat")}
    for k, (xs, ys, Z) in G[o].items():
        info(f"{o} {k}", f"{len(xs)} x {len(ys)}; x {xs[0]}..{xs[-1]}, y {ys[0]}..{ys[-1]}; min {Z.min():.3g} ")
    check(f"{o} grids have min 0 (relative to own ordering)", G[o]["23d"][2].min() == 0 and G[o]["1213"][2].min() == 0, "")


class Surf:
    """Delta chi^2 on a 2D grid; coordinates clamped to the box (same convention as #42, favours the rule)."""
    def __init__(self, xs, ys, Z, k):
        self.xs, self.ys = xs, ys
        self.s = RectBivariateSpline(xs, ys, Z, kx=k, ky=k, s=0)

    def __call__(self, x, y):
        return self.s.ev(np.clip(x, self.xs[0], self.xs[-1]), np.clip(y, self.ys[0], self.ys[-1]))

    def inside(self, x, y):
        return (x >= self.xs[0]) & (x <= self.xs[-1]) & (y >= self.ys[0]) & (y <= self.ys[-1])


F = {}
for o in ("NO", "IO"):
    for k, kn in ((1, "lin"), (3, "cub")):
        F[(o, "23d", kn)] = Surf(*G[o]["23d"], k)
        F[(o, "1213", kn)] = Surf(*G[o]["1213"], k)
    xs, ys, Z = G[o]["23d"]
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    for kn in ("lin", "cub"):
        e = np.abs(F[(o, "23d", kn)](X, Y) - Z).max()
        check(f"{o} {kn} interpolant reproduces every 2D node (23d)", e < 1e-9, f"max {e:.1e}")

# ------------------------------------------------------------------ 1D profiles
print("\nPART 1  1D profiles: best fits, 3-sigma sets, 2D-profile consistency")


def load1(name):
    a = np.loadtxt(DATA / "1-dim" / name)
    return a[:, 0], a[:, 1]


P1 = {}
for o in ("NO", "IO"):
    for p in ("sq12", "sq13", "sq23", "del"):
        P1[(o, p)] = load1(f"{p}-{o}.dat")


def refined_min(x, y):
    i = int(np.argmin(y))
    if 0 < i < len(x) - 1:
        c = np.polyfit(x[i - 1:i + 2], y[i - 1:i + 2], 2)
        if c[0] > 0:
            return -c[1] / (2 * c[0]), x[i]
    return x[i], x[i]


BF = {}
for o in ("NO", "IO"):
    for p in ("sq12", "sq13", "sq23", "del"):
        xr, xg = refined_min(*P1[(o, p)])
        BF[(o, p)] = (xr, xg)
    print(f"   {o}: best fit (parabola-refined / grid node): sin2th12 {BF[(o,'sq12')][0]:.4f}/{BF[(o,'sq12')][1]:.4f}  sin2th13 {BF[(o,'sq13')][0]:.5f}/{BF[(o,'sq13')][1]:.5f}"
          f"  sin2th23 {BF[(o,'sq23')][0]:.4f}/{BF[(o,'sq23')][1]:.4f}  delta/pi {BF[(o,'del')][0]:.3f}/{BF[(o,'del')][1]:.3f}")
check("NO stated minimum sin^2th23 = 0.574, delta/pi = 1.08 (Valencia README value)", abs(BF[("NO", "sq23")][1] - 0.574) < 1e-9 and abs(BF[("NO", "del")][1] - 1.08) < 1e-9, "")
# 2D profile consistency, own computation
for o in ("NO", "IO"):
    xs, ys, Z = G[o]["23d"]
    px, d1 = P1[(o, "sq23")]
    # 1D file nodes vs min over delta of 2D, interpolated at 1D nodes (nodes may differ)
    prof = np.interp(px, xs, Z.min(axis=1))
    check(f"{o}: min over delta of the 2D grid equals the 1D sin^2 th23 profile", np.abs(prof - d1).max() < 2e-2, f"max |diff| {np.abs(prof - d1).max():.1e} (1D nodes interpolated on the 2D x grid)")
    dx, dd = P1[(o, "del")]
    prof = np.interp(dx, ys, Z.min(axis=0))
    check(f"{o}: min over sin^2 th23 of the 2D grid equals the 1D delta profile", np.abs(prof - dd).max() < 2e-2, f"max |diff| {np.abs(prof - dd).max():.1e}")


def interval(x, y, level):
    xf = np.linspace(x[0], x[-1], 400001)
    yf = np.interp(xf, x, y)
    m = yf < level
    ed = np.where(np.diff(m.astype(int)) != 0)[0]
    return xf, m, [round(float(xf[e]), 4) for e in ed]


D3 = {}
for o in ("NO", "IO"):
    xf, m, ed = interval(*P1[(o, "del")], 9.0)
    D3[o] = (xf, m)
    xq, mq, edq = interval(*P1[(o, "sq23")], 9.0)
    print(f"   {o}: delta/pi 3sigma edges {ed}; sin^2th23 3sigma edges {edq} -> theta23 deg {[round(math.degrees(math.asin(math.sqrt(e))), 1) for e in edq]}")

# ------------------------------------------------------------------ rule curves, own parametrisation
print("\nPART 2  rule curves swept in theta23 (TM1, TM2, Petcov) or delta (TM^2, TM^3)")


def K1(x):
    return (1 - 5 * x) / (2 * math.sqrt(2) * math.sqrt(x) * math.sqrt(1 - 3 * x))


def K2(x):
    return (1 - 2 * x) / (math.sqrt(x) * math.sqrt(2 - 3 * x))


def pdg(t12, t13, t23, d):
    s12, c12, s13, c13, s23, c23 = map(float, (np.sin(t12), np.cos(t12), np.sin(t13), np.cos(t13), np.sin(t23), np.cos(t23)))
    e = np.exp(1j * d)
    return np.array([[c12 * c13, s12 * c13, s13 / e],
                     [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
                     [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]])


NPT = 400_000
s23grid = np.linspace(0.35, 0.70, NPT)   # sin^2 th23 across the box


def curve(rule, x13, s12=None, K=None):
    """returns (s23sq, delta/pi) arrays of curve points (both delta branches)."""
    if rule in ("TM1", "TM2"):
        t = np.arcsin(np.sqrt(s23grid))
        k = (K1(x13) if rule == "TM1" else K2(x13)) if K is None else K
        c = (-k if rule == "TM1" else k) / np.tan(2 * t)
        ok = np.abs(c) <= 1
        d = np.arccos(c[ok])
        return np.concatenate([s23grid[ok], s23grid[ok]]), np.concatenate([d / PI, 2 - d / PI])
    if rule in ("TM2sq", "TM3sq"):
        v = 1 / (2 * (1 - x13)) if rule == "TM2sq" else (1 - 2 * x13) / (2 * (1 - x13))
        dd = np.linspace(0, 2, NPT)
        return np.full(NPT, v), dd
    if rule.startswith("Petcov"):
        nu = {"TBM": 1 / 3, "GRA": 1 / (math.sqrt(5) * (1 + math.sqrt(5)) / 2), "GRB": (3 - (1 + math.sqrt(5)) / 2) / 4, "HG": 0.25}[rule.split()[1]]
        t = np.arcsin(np.sqrt(s23grid)); t12 = math.asin(math.sqrt(s12)); s13 = math.sqrt(x13)
        c = np.tan(t) / (math.sin(2 * t12) * s13) * ((1 - 2 * nu) + (s12 - (1 - nu)) * (1 - x13 / np.tan(t) ** 2))
        ok = np.abs(c) <= 1
        d = np.arccos(c[ok])
        return np.concatenate([s23grid[ok], s23grid[ok]]), np.concatenate([d / PI, 2 - d / PI])


# like-for-like verification: rule curves satisfy the defining moduli on the PDG matrix
w = 0
for rule in ("TM1", "TM2"):
    for x13 in (0.0215, 0.022, 0.0235):
        s, d = curve(rule, x13)
        for i in rng.integers(0, len(s), 25):
            t23 = math.asin(math.sqrt(s[i]))
            s12sq = (1 - 3 * x13) / (3 * (1 - x13)) if rule == "TM1" else 1 / (3 * (1 - x13))
            U = pdg(math.asin(math.sqrt(s12sq)), math.asin(math.sqrt(x13)), t23, d[i] * PI)
            w = max(w, abs(abs(U[1, 0 if rule == "TM1" else 1]) ** 2 - (1 / 6 if rule == "TM1" else 1 / 3)))
check("TM1/TM2 theta23-swept curve: defining |U_mu i|^2 on the PDG matrix (3 theta13 x 25 points each)", w < 1e-9, f"max {w:.1e}")

RULES = ["TM1", "TM2", "TM2sq", "TM3sq", "Petcov TBM", "Petcov GRA", "Petcov GRB", "Petcov HG"]
NAME = {"TM2sq": "TM^2", "TM3sq": "TM^3"}


def score_S(o, rule, x13, s12, kn="cub", K=None):
    s, dpi = curve(rule, x13, s12, K)
    xf, m = D3[o]
    inset = np.interp(dpi, xf, m.astype(float)) > 0.5
    if not inset.any():
        return float("nan"), (None, None)
    v = F[(o, "23d", kn)](s[inset], dpi[inset])
    i = int(np.argmin(v))
    return float(v[i]), (float(s[inset][i]), float(dpi[inset][i]))


# ------------------------------------------------------------------ Haar null
print("\nPART 3  Haar null: polar-factor sampler vs analytic marginals; area p23")
NH = 2_000_000
CH = 200_000
S23, DEL = [], []
for _ in range(NH // CH):
    Gc = (rng.standard_normal((CH, 3, 3)) + 1j * rng.standard_normal((CH, 3, 3))) / math.sqrt(2)
    u, _, vh = np.linalg.svd(Gc)
    U = u @ vh
    a = np.abs(U) ** 2
    s13 = a[:, 0, 2]; s12 = a[:, 0, 1] / (1 - s13); s23 = a[:, 1, 2] / (1 - s13)
    S23.append(s23)
    c12, c13, c23 = np.sqrt(1 - s12), np.sqrt(1 - s13), np.sqrt(1 - s23)
    cd = (a[:, 1, 0] - s12 * c23**2 - (1 - s12) * s23 * s13 - 0) / (2 * np.sqrt(s12 * (1 - s12) * s23 * c23**2 * s13))
    # note: |U_mu1|^2 = s12 c23^2 + c12^2 s23 s13 + 2 s12^.5 c12 s23^.5 c23 s13^.5 cos d   (squares of sines in 's' variables)
    J = np.imag(U[:, 0, 0] * U[:, 1, 1] * np.conj(U[:, 0, 1]) * np.conj(U[:, 1, 0]))
    sgn = np.sign(J)
    DEL.append(np.where(sgn >= 0, np.arccos(np.clip(cd, -1, 1)), 2 * PI - np.arccos(np.clip(cd, -1, 1))))
S23 = np.concatenate(S23); DEL = np.concatenate(DEL)
h = np.histogram(S23, bins=10, range=(0, 1))[0] / NH
check("Haar sin^2 th23 flat on [0,1] (10 bins within 4 se)", np.all(np.abs(h - 0.1) < 4 * math.sqrt(0.09 / NH)), f"max |bin - 0.1| {np.abs(h - 0.1).max():.1e}")
hd = np.histogram(DEL, bins=10, range=(0, 2 * PI))[0] / NH
check("Haar delta (extracted, J sign) uniform on [0, 2pi) (10 bins within 4 se)", np.all(np.abs(hd - 0.1) < 4 * math.sqrt(0.09 / NH)), f"max |bin - 0.1| {np.abs(hd - 0.1).max():.1e}")
check("Haar sin^2 th23 and delta uncorrelated", abs(np.corrcoef(S23, DEL)[0, 1]) < 4 / math.sqrt(NH), f"r = {np.corrcoef(S23, DEL)[0, 1]:.1e}")


def p23(o, S, kn="cub"):
    """Haar p: fraction of (s23^2 flat on [0,1], delta flat) with Delta chi^2 <= S. Two estimates: MC and dense-grid area."""
    f = F[(o, "23d", kn)]
    ins = f.inside(S23, DEL / PI)
    mc = float(np.mean(ins & (f(S23, DEL / PI) <= S)))
    xs = np.linspace(0.35, 0.70, 3001); ys = np.linspace(0, 2, 3001)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    area = float(np.mean(f(X, Y) <= S)) * 0.35 * 2 / 2     # box area (0.35 x 2) over total plane area (1 x 2)
    return area, mc


# ------------------------------------------------------------------ line (b)
print("\n" + "=" * 100)
print("SCORE  line (b) theta23(delta): Valencia 2020 2D chi^2, not NuFIT 6.0 (validator route)")
print("=" * 100)
CAL = {  # calculator capture values (S, p area): NO then IO
    "NO": {"TM1": (5.479, 0.0187), "TM2": (1.441, 0.0038), "TM2sq": (7.570, 0.0425), "TM3sq": (7.387, 0.0398), "Petcov TBM": (4.631, 0.0146),
           "Petcov GRA": (5.589, 0.0194), "Petcov GRB": (4.267, 0.0132), "Petcov HG": (5.879, 0.0216)},
    "IO": {"TM1": (0.034, 0.0001), "TM2": (3.765, 0.0123), "TM2sq": (8.076, 0.0345), "TM3sq": (8.073, 0.0345), "Petcov TBM": (0.506, 0.0016),
           "Petcov GRA": (0.102, 0.0003), "Petcov GRB": (0.808, 0.0025), "Petcov HG": (0.862, 0.0027)}}
CALSPECIAL = {"NO": {"TM2"}, "IO": {"TM1", "Petcov TBM", "Petcov GRA", "Petcov GRB", "Petcov HG"}}
res = {}
okS = okP = okV = True
for o in ("NO", "IO"):
    x13 = BF[(o, "sq13")][1]; s12 = BF[(o, "sq12")][1]    # grid node (as #42 uses 0.022 / 0.02225 / 0.318); refined values reported in PART 1
    print(f"\n--- {o}: best fit sin^2 th13 = {x13}, sin^2 th12 = {s12}  (grid-node values; parabola-refined in PART 1)")
    for rule in RULES:
        Sl, pl = score_S(o, rule, x13, s12, "lin")
        Sc, pc = score_S(o, rule, x13, s12, "cub")
        area, mc = p23(o, Sl, "lin")
        areac, mcc = p23(o, Sc, "cub")
        res[(o, rule)] = (Sl, Sc, area, areac)
        cal = CAL[o][rule]
        special = area * 10 < 0.05
        okS &= abs(Sl - cal[0]) < 0.01
        okP &= abs(area - cal[1]) < 2e-4
        okV &= (special == (rule in CALSPECIAL[o]))
        nm = NAME.get(rule, rule)
        print(f"   {nm:11s}: bilinear S = {Sl:7.3f} at sin^2th23 = {pl[0]:.4f}, d/pi = {pl[1]:.3f} (cal {cal[0]}) | cubic S = {Sc:7.3f} | p area {area:.4f} (cal {cal[1]}) MC {mc:.4f} | p x 10 = {area*10:.3f} {'SPECIAL' if special else 'not special'}"
              f" | cubic p x 10 = {areac*10:.3f}")
check("line (b): bilinear S equals #42's S for all 16 (rule, ordering) cases to 0.01", okS, "tolerance 0.01: curve sampling differs (theta23-swept 4e5 pts vs delta-swept)")
check("line (b): Haar p23 (dense-grid area) equals #42's area p to 2e-4 for all 16 cases", okP, "")
check("line (b): 'special' flags (p x 10 < 0.05) identical to #42's for all 16 cases", okV, "")
# MC agreement with area
mcok = True
for o in ("NO", "IO"):
    for rule in RULES:
        Sl = res[(o, rule)][0]; area, mc = p23(o, Sl, "lin")
        se = math.sqrt(max(area, 1e-9) * (1 - area) / NH)
        mcok &= abs(mc - area) < 4 * se + 1e-4
check("Haar p23: polar-sampler MC (2e6) agrees with the dense-grid area within 4 se", mcok, "")
# TM2 (NO) is the marginal one: report spread over interpolation and over theta13 3-sigma range
print("\n   sensitivity of the marginal case (TM2, NO): S and p x 10 by method and theta13 over the 3sigma range")
x13lo, x13hi = 0.01999, 0.02405
for kn in ("lin", "cub"):
    out = []
    for x in (x13lo, 0.022, x13hi):
        Sx, _ = score_S("NO", "TM2", x, 0.318, kn)
        out.append(f"x13={x}: S={Sx:.3f}, p x10={p23('NO', Sx, kn)[0]*10:.3f}")
    print(f"   {kn}: " + " | ".join(out))
# nearest-neighbour outlier
xs_, ys_, Z_ = G["NO"]["23d"]
s, dpi = curve("TM2", 0.022)
inset = np.interp(dpi, *D3["NO"]) > 0.5
ii = np.clip(np.rint((s[inset] - xs_[0]) / (xs_[1] - xs_[0])).astype(int), 0, len(xs_) - 1)
jj = np.clip(np.rint((dpi[inset] - ys_[0]) / (ys_[1] - ys_[0])).astype(int), 0, len(ys_) - 1)
info("nearest-node S for TM2 NO", f"{Z_[ii, jj].min():.3f} (calculator's nearest-neighbour: 1.104)")

# ------------------------------------------------------------------ exploratory control
print("\nPART 4  exploratory control (calculator added after run 1): same curve shape with other K, log-uniform [0.2, 20], 2000 values")
Ks = np.exp(np.linspace(math.log(0.2), math.log(20), 2000))
CTRL = {("NO", "TM1"): 0.520, ("NO", "TM2"): 0.130, ("IO", "TM1"): 0.142, ("IO", "TM2"): 0.681}
cok = True
for (o, rule), calfrac in CTRL.items():
    x13 = BF[(o, "sq13")][1]
    Srule = res[(o, rule)][0]
    Sk = np.array([score_S(o, rule, x13, None, "lin", K=k)[0] for k in Ks])
    fr = float(np.mean(Sk[~np.isnan(Sk)] <= Srule)); fr1 = float(np.mean(Sk[~np.isnan(Sk)] <= 1))
    cok &= abs(fr - calfrac) < 0.01
    print(f"   {o} {rule}: K_rule = {(K1(x13) if rule=='TM1' else K2(x13)):.4f}, S_rule = {Srule:.3f}: fraction of K with S <= S_rule = {fr:.3f} (cal {calfrac}); fraction with S <= 1: {fr1:.3f}")
check("control fractions equal #42's to 0.01 (different K grid alignment/curve sampling)", cok, "")

# ------------------------------------------------------------------ line (a)
print("\n" + "=" * 100)
print("SCORE  line (a) theta12(theta13) and QLC (D8 PART): Valencia 2020, not NuFIT 6.0")
print("=" * 100)
CALA = {("NO", "TM1"): (0.005, 0.3183, 0.02, 0.0007), ("NO", "TM2"): (1.978, 0.3408, 1.39, 0.0457), ("IO", "TM1"): (0.003, 0.3182, 0.01, 0.0003), ("IO", "TM2"): (1.992, 0.3409, 1.39, 0.0458)}
okA = True
for o in ("NO", "IO"):
    f = F[(o, "1213", "lin")]; fc = F[(o, "1213", "cub")]
    x13 = BF[(o, "sq13")][1]
    xr = np.linspace(0.01, 0.035, 200001)
    for rule in ("TM1", "TM2"):
        s12r = (1 - 3 * xr) / (3 * (1 - xr)) if rule == "TM1" else 1 / (3 * (1 - xr))
        v = f(s12r, xr); i = int(np.argmin(v))
        # 2D Haar area p12: s12 flat on [0,1], s13 density 2(1-x)
        xs12 = np.linspace(0.15, 0.5, 1501); xs13 = np.linspace(0.01, 0.035, 1501)
        X, Y = np.meshgrid(xs12, xs13, indexing="ij")
        wgt = 2 * (1 - xs13)
        p2 = float(np.sum((f(X, Y) <= v[i]) * wgt[None, :]) * (xs12[1] - xs12[0]) * (xs13[1] - xs13[0]))
        # 1D pre-registered form: rule s12^2 at best-fit theta13 vs the 1D best fit, p = P(|s12-data| <= |rule-data|), s12 flat
        rule_s12 = (1 - 3 * x13) / (3 * (1 - x13)) if rule == "TM1" else 1 / (3 * (1 - x13))
        data = BF[(o, "sq12")][1]
        sx, sy = P1[(o, "sq12")]
        # sigma on the side toward the rule: 1-sigma edges from Delta chi^2 = 1
        xq, mq, edq = interval(sx, sy, 1.0)
        side = (edq[1] - data) if rule_s12 > data else (data - edq[0])
        pull = (rule_s12 - data) / side if rule_s12 > data else (data - rule_s12) / side
        p1d = 2 * abs(rule_s12 - data)      # flat s12^2 on [0,1]: P(|x - data| <= |rule - data|) = 2|rule - data| for data in the interior
        c = CALA[(o, rule)]
        okA &= abs(v[i] - c[0]) < 0.02 and abs(rule_s12 - c[1]) < 1e-4 and abs(pull - c[2]) < 0.03 and abs(p1d - c[3]) < 4e-4
        print(f"   {o} {rule}: 2D S(lin) = {v[i]:.3f} (cal {c[0]}) at s13^2 = {xr[i]:.5f}; S(cub) = {float(np.min(fc(s12r, xr))):.3f}; p12 area {p2:.4f}; rule s12^2 at best-fit th13 = {rule_s12:.4f} (cal {c[1]}), data {data}, pull {pull:+.2f} sigma (cal {c[2]}), p(1D) {p1d:.4f} (cal {c[3]}) x10 = {p1d*10:.4f}")
check("line (a) TM1/TM2: 2D S (0.02), rule s12^2 (1e-4), pull (0.03 sigma), pre-registered 1D p (4e-4) equal #42's", okA, "")

# QLC, own matrices
s12c, s13c, s23c, dc = 0.22501, 0.003732, 0.04183, 1.147


def Rm(i, j, t, ph=0.0):
    M = np.eye(3, dtype=complex); c, s = math.cos(t), math.sin(t)
    M[i, i] = M[j, j] = c; M[i, j] = s * np.exp(-1j * ph); M[j, i] = -s * np.exp(1j * ph); return M


V = Rm(1, 2, math.asin(s23c)) @ Rm(0, 2, math.asin(s13c), dc) @ Rm(0, 1, math.asin(s12c))
check("CKM matrix unitary and |V_us|, |V_cb| reproduced", np.abs(V.conj().T @ V - np.eye(3)).max() < 1e-14 and abs(abs(V[0, 1]) - s12c * math.sqrt(1 - s13c**2)) < 1e-12 and abs(abs(V[1, 2]) - s23c * math.sqrt(1 - s13c**2)) < 1e-12, "")
Rm1 = Rm(1, 2, PI / 4) @ Rm(0, 1, PI / 4)
CALQ = {("NO", 1): 5.29, ("IO", 1): 4.31, ("NO", 2): 339.03, ("IO", 2): 353.48}
gs = np.linspace(0, 2 * PI, 3601, endpoint=False)
okQ = True
for order in (1, 2):
    pts = []
    for g in gs:
        Gm = np.diag([1, 1, np.exp(1j * g)])
        U = V.conj().T @ Gm @ Rm1 if order == 1 else Rm(1, 2, PI / 4) @ Gm @ Rm(0, 1, PI / 4) @ V.conj().T
        a = np.abs(U) ** 2
        pts.append((a[0, 1] / (1 - a[0, 2]), a[0, 2], a[1, 2] / (1 - a[0, 2])))
    pts = np.array(pts)
    for o in ("NO", "IO"):
        v = F[(o, "1213", "lin")](pts[:, 0], pts[:, 1])
        i = int(np.argmin(v))
        outside = not bool(F[(o, "1213", "lin")].inside(pts[i, 0], pts[i, 1]))
        c = CALQ[(o, order)]
        okQ &= abs(v[i] - c) < (0.05 if order == 1 else 0.5)
        print(f"   QLC order {order} {o}: min over g of Delta chi^2 = {v[i]:.2f} at g = {gs[i]:.3f} (s13^2 {pts[i,1]:.5f}, s12^2 {pts[i,0]:.4f}) (cal {c}){' [point outside the grid box: clamped value, understates]' if outside else ''}; s23^2 range over g [{pts[:,2].min():.4f}, {pts[:,2].max():.4f}]")
check("QLC order 1 min Delta chi^2 within 0.05, order 2 within 0.5 of #42 (order 2 is clamped outside the box: only 'huge' is meaningful)", okQ, "")

# ------------------------------------------------------------------ D11 / octant
print("\nPART 5  D11 extremal point and octant (own interpolants)")
for o, cal1, cal2 in (("NO", (15.94, 4.87), (30.57, 10.39)), ("IO", (38.98, 0.31), (59.06, 8.80))):
    dx, dd = P1[(o, "del")]
    for dpi_, c1, c2 in ((0.5, cal1[0], cal2[0]), (1.5, cal1[1], cal2[1])):
        v1 = float(np.interp(dpi_, dx, dd)); v2 = float(F[(o, "23d", "lin")](0.5, dpi_)); v2c = float(F[(o, "23d", "cub")](0.5, dpi_))
        print(f"   {o} delta/pi = {dpi_}: 1D {v1:.2f} (cal {c1}) ; 2D at sin^2th23 = 0.5: bilinear {v2:.2f}, bicubic {v2c:.2f} (cal {c2})")
        check(f"{o} D11 delta/pi = {dpi_}: 1D equals #42 to 0.01 and 2D bilinear to 0.02", abs(v1 - c1) < 0.01 and abs(v2 - c2) < 0.02, "")
    px, py = P1[(o, "sq23")]
    best = BF[(o, "sq23")][1]
    mask = px < 0.5
    wo = float(py[mask].min()) if best > 0.5 else float(py[~mask].min())
    print(f"   {o} wrong-octant min 1D Delta chi^2 = {wo:.2f} at sin^2th23 = {px[mask][np.argmin(py[mask])]:.4f}; Delta chi^2 at 0.5: {float(np.interp(0.5, px, py)):.2f}")
info("octant", "#42 reports wrong-octant 5.81 (NO) / 6.43 (IO), at 0.5: 7.76 / 8.48; compare with the rows above")

print("\n" + "=" * 78)
print("VALIDATION " + ("PASSED" if not fails else "FAILED: " + "; ".join(fails)))
sys.exit(1 if fails else 0)
