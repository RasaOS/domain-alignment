#!/usr/bin/env python3
"""
scale-as-dimension (DM-12) - is a scale direction behaving as a spatial dimension?

Two readings, both run (CKR has not ruled which is meant):
  (i)  HOLOGRAPHIC: Poincare AdS_{d+1}, ds^2 = (L^2/z^2)(dz^2 + dx^2).
       z -> lam z, x -> lam x is an isometry; a static bulk source at depth z0
       has a boundary footprint whose width scales as z0.
  (ii) LITERAL: gravity in extra spatial dimensions.
       Flat ADD (N=1 torus image sum, exact), warped RS2 (continuum KK modes,
       computed from the Bessel mode functions), warped RS1 (Yukawa tower,
       range only). Checked against the Eot-Wash 52 um test and the RS
       graviton mass limit (limit text fetched at run time, hashed).

Ground truth, all run BEFORE any novel number:
  GT1 Gauss law, F ~ 1/r^(D-1)                       (slope of log F vs log r)
  GT2 ADD landmarks, M_*=1 TeV: N=1 -> ~197 AU, N=2 -> ~2.4 mm
  GT3 N=1 image sum closed form: sum_n 1/(r^2+(nL)^2) = (pi/(rL)) coth(pi r/L)
  GT4 AdS metric invariance under (z,x)->lam(z,x), by explicit Jacobian
  GT5 bulk-to-boundary kernel K=z^Delta/(z^2+x^2)^Delta: scaling weight and
      the bulk wave equation (massless scalar, Delta=d)
  GT6 RS1 hierarchy: k r_c ~ 11-12 for a TeV brane; KK masses from zeros of J_1
  GT7 RS2 (Garriga-Tanaka) correction V=(GM/r)(1+2 l^2/(3 r^2)) recovered from
      the numerically computed mode spectrum (large-r limit)

Needs: python3, numpy, scipy, curl. Run from anywhere.
"""
import hashlib, math, os, subprocess, sys, platform
import numpy as np
import scipy
from scipy import integrate, optimize, special

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))

def sh(cmd):
    try:
        return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=60).stdout.strip()
    except Exception:
        return "?"

print("# calculations run capture - topic: scale-as-dimension")
print(f"# date: {sh(['date', '+%Y-%m-%d'])} | corpus: v{open(os.path.join(ROOT, 'VERSION')).read().strip()}"
      f" | session branch: {sh(['git', 'branch', '--show-current'])}")
print(f"# python {platform.python_version()} | numpy {np.__version__} | scipy {scipy.__version__}")
print("# cmd: python3 calculations/scale-as-dimension/scale_as_dimension.py")
print()

gates = {}
def gate(name, ok, msg):
    gates[name] = bool(ok)
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {msg}")

def banner(t):
    print("=" * 74); print(" " + t); print("=" * 74)

# ---- constants (ADD formula as in calculations/extra-dimensional-gravity) ----
M_Pl = 1.2209e19            # GeV, non-reduced 4D Planck mass
Mbar_Pl = M_Pl / math.sqrt(8 * math.pi)   # reduced Planck mass, GeV
hbarc_GeV_m = 0.197327e-15  # GeV*m
AU = 1.495978707e11

def R_ADD(N, Mstar):        # metres; R = (1/M*)(M_Pl/M*)^(2/N)
    return (1.0 / Mstar) * (M_Pl / Mstar) ** (2.0 / N) * hbarc_GeV_m

# =============================================================== GROUND TRUTH
banner("GROUND TRUTH")
# GT1 Gauss: build force from flux conservation in D dims, fit log slope
for D in (3, 4, 5):
    r = np.logspace(-1, 1, 41)
    area = r ** (D - 1)                 # sphere "area" ~ r^(D-1)
    F = 1.0 / area                      # flux conservation
    slope = np.polyfit(np.log(r), np.log(F), 1)[0]
    gate(f"GT1 Gauss D={D}", abs(slope + (D - 1)) < 1e-9, f"slope {slope:.6f}, expected {-(D-1)}")
# GT2 landmarks
R1, R2 = R_ADD(1, 1e3), R_ADD(2, 1e3)
gate("GT2 ADD N=1", abs(R1 / AU - 196.6) < 0.5, f"R={R1:.4e} m = {R1/AU:.1f} AU (expect ~197)")
gate("GT2 ADD N=2", abs(R2 * 1e3 - 2.4) < 0.1, f"R={R2*1e3:.3f} mm (expect ~2.4)")
# GT3 image-sum closed form
Lc = 1.0
for r in (0.05, 0.3, 1.0, 3.0):
    n = np.arange(-2000000, 2000001)
    s = np.sum(1.0 / (r * r + (n * Lc) ** 2))
    cf = math.pi / (r * Lc) / math.tanh(math.pi * r / Lc)
    gate(f"GT3 image sum r/L={r}", abs(s / cf - 1) < 1e-6, f"sum={s:.8f} closed={cf:.8f} rel={abs(s/cf-1):.1e}")
# GT4 AdS isometry
def metric(z, d):               # L=1, coordinates (z, x1..xd)
    return np.eye(d + 1) / z ** 2
rng = np.random.default_rng(0)
worst = 0.0
for d in (1, 2, 3):
    for _ in range(50):
        z = rng.uniform(0.2, 5); lam = rng.uniform(0.1, 10)
        J = lam * np.eye(d + 1)                 # d(lam z, lam x)/d(z,x)
        pull = J.T @ metric(lam * z, d) @ J
        worst = max(worst, np.abs(pull - metric(z, d)).max() / np.abs(metric(z, d)).max())
gate("GT4 AdS isometry", worst < 1e-12, f"max rel |J^T g(lam z) J - g(z)| = {worst:.2e} (150 random (d,z,lam))")
# GT5 kernel: scaling weight and wave equation (massless scalar in AdS_{d+1}: Delta=d)
def K(z, x, Delta):             # x = radial boundary distance
    return z ** Delta / (z * z + x * x) ** Delta
d = 3; Delta = d
z0, x0, lam = 0.7, 0.9, 2.3
ratio = K(lam * z0, lam * x0, Delta) / K(z0, x0, Delta)
gate("GT5 scaling weight", abs(ratio - lam ** (-Delta)) < 1e-12, f"K(lam z,lam x)/K(z,x)={ratio:.10f}, lam^-Delta={lam**-Delta:.10f}")
# wave eq: z^(d+1) d_z(z^(1-d) d_z K) + z^2 Lap_x K = m^2 K, m^2=Delta(Delta-d)=0, Lap radial in d dims
def wave_resid(z, x, h=1e-4):
    f = lambda zz, xx: K(zz, xx, Delta)
    dz1 = lambda zz: (f(zz + h, x) - f(zz - h, x)) / (2 * h)
    t1 = z ** (d + 1) * ((z + h) ** (1 - d) * dz1(z + h) - (z - h) ** (1 - d) * dz1(z - h)) / (2 * h)
    fxx = (f(z, x + h) - 2 * f(z, x) + f(z, x - h)) / h ** 2
    fx = (f(z, x + h) - f(z, x - h)) / (2 * h)
    lap = fxx + (d - 1) / x * fx
    return t1 + z * z * lap
res = max(abs(wave_resid(z, x)) / K(z, x, Delta) for z, x in [(0.7, 0.9), (1.3, 0.4), (0.5, 2.0)])
gate("GT5 wave equation", res < 1e-3, f"max |residual|/K = {res:.2e} (finite-difference, h=1e-4)")
# GT6 RS1 hierarchy and KK zeros
for LamPi in (1e3, 3e3):
    krc = math.log(Mbar_Pl / LamPi) / math.pi
    print(f"  RS1: Lambda_pi={LamPi:.0f} GeV -> k r_c = {krc:.3f}")
gate("GT6 RS1 k r_c", 10.5 < math.log(Mbar_Pl / 1e3) / math.pi < 12.5, "k r_c in the known 11-12 range for a TeV brane")
x_n = special.jn_zeros(1, 5)
gate("GT6 J1 zeros", abs(x_n[0] - 3.8317) < 1e-4 and abs(x_n[1] - 7.0156) < 1e-4, f"x_n = {np.round(x_n, 4).tolist()}")
# GT7 is run in section (ii)-RS2 below, as a gate on the mode spectrum.
print()

# ================================================ (i) HOLOGRAPHIC READING
banner("(i) HOLOGRAPHIC: static source at depth z0 -> boundary profile")
print("  Poincare AdS_{d+1}, massless bulk scalar (Delta=d). Source at (z0, x=0);")
print("  boundary profile P(x) = z0^Delta/(z0^2+x^2)^Delta.  Width = FWHM.")
print(f"  {'d':>2s} {'z0':>8s} {'FWHM':>12s} {'FWHM/z0':>10s} {'FWHM/z0 analytic':>17s} {'integral P d^dx':>16s}")
rows = []
for d in (1, 2, 3):
    Dl = d
    for z0 in (0.01, 0.1, 1.0, 10.0, 100.0):
        xh = z0 * math.sqrt(2 ** (1.0 / Dl) - 1)
        # numerical half-max root, independent of the analytic formula
        g = lambda x: z0 ** Dl / (z0 ** 2 + x ** 2) ** Dl - 0.5 * z0 ** (-Dl)
        xr = optimize.brentq(g, 1e-12 * z0, 1e3 * z0)
        fw = 2 * xr
        # integral over R^d with radial measure S_{d-1} x^(d-1)
        Sd = 2 * math.pi ** (d / 2) / special.gamma(d / 2)
        integ = integrate.quad(lambda x: Sd * x ** (d - 1) * z0 ** Dl / (z0 ** 2 + x ** 2) ** Dl, 0, np.inf, limit=400)[0]
        rows.append((d, z0, fw))
        print(f"  {d:>2d} {z0:>8g} {fw:>12.6g} {fw/z0:>10.6f} {2*xh/z0:>17.6f} {integ:>16.8f}")
for d in (1, 2, 3):
    zz = np.array([r[1] for r in rows if r[0] == d]); ff = np.array([r[2] for r in rows if r[0] == d])
    sl = np.polyfit(np.log(zz), np.log(ff), 1)[0]
    gate(f"width ~ z0^p, d={d}", abs(sl - 1) < 1e-9, f"fitted p = {sl:.10f} over 4 decades of z0")
print("  (integral of the footprint is independent of z0: the source's charge is conserved along the scale direction)")
print()

# ================================================ (ii) LITERAL: ADD N=1 exact
banner("(ii-a) LITERAL, FLAT: ADD N=1 (one circle of circumference L), exact image sum")
print("  V/V_Newton = coth(pi r/L) (normalised to 1 for r>>L).  D_eff(r) = 2 - dlnV/dlnr.")
def VoverN(r, L):                       # r, L in same units
    return 1.0 / math.tanh(math.pi * r / L)
def Veff(r, L):                         # V ~ coth(pi r/L)/r
    return VoverN(r, L) / r
def Deff(r, L, h=1e-5):
    a, b = r * (1 - h), r * (1 + h)
    return 2 - (math.log(Veff(b, L)) - math.log(Veff(a, L))) / (math.log(b) - math.log(a))
print(f"  {'r/L':>8s} {'V/V_N':>12s} {'D_eff':>10s}")
for x in (0.01, 0.03, 0.1, 0.3, 1.0, 3.0):
    print(f"  {x:>8g} {VoverN(x,1):>12.6g} {Deff(x,1):>10.6f}")
gate("N=1 short range D_eff -> 4", abs(Deff(1e-3, 1) - 4) < 1e-3, f"D_eff(r/L=1e-3)={Deff(1e-3,1):.6f}")
gate("N=1 long range D_eff -> 3", abs(Deff(3.0, 1) - 3) < 1e-3, f"D_eff(r/L=3)={Deff(3.0,1):.6f}")
print()

# ADD vs Eot-Wash
banner("(ii-b) LITERAL, FLAT: ADD vs the 52 um test (M_*=1 TeV unless stated)")
r_ew = 52e-6
print("  Convention: R = (1/M*)(M_Pl/M*)^(2/N) as in extra-dimensional-gravity; for the")
print("  N=1 comparison the circumference is L = 2 pi R. Pass criterion: R <= 52 um (the repo's)")
print(f"  {'N':>2s} {'R [m]':>13s} {'R/52um':>11s} {'survives 52um?':>16s}")
for N in (1, 2, 3):
    R = R_ADD(N, 1e3)
    print(f"  {N:>2d} {R:>13.4e} {R/r_ew:>11.3e} {('yes' if R <= r_ew else 'NO'):>16s}")
# M* at which R(N=2) = 52 um
Ms = optimize.brentq(lambda m: math.log(R_ADD(2, m) / r_ew), 1e2, 1e6) if True else 0
print(f"  N=2: R = 52 um at M_* = {Ms/1e3:.3f} TeV   (repo record quotes 6.8 TeV)")
gate("52um -> M_* matches repo", abs(Ms / 1e3 - 6.8) < 0.2, f"M_*={Ms/1e3:.3f} TeV")
# deviation at 52 um for the 1 TeV N=1 torus: gravity at r=52um is deep inside L -> 5D
L1 = 2 * math.pi * R_ADD(1, 1e3)
print(f"  N=1, M_*=1 TeV: L=2piR={L1:.3e} m, r/L at 52 um = {r_ew/L1:.2e}, V/V_N = {VoverN(r_ew, L1):.3e}  (huge: strongly 5D)")
print()

# ================================================ (ii-c) RS2 spectrum
banner("(ii-c) LITERAL, WARPED: RS2 (one brane, infinite warped dimension, AdS radius l)")
print("  Conformal z-coordinate; modes psi'' = [15/(4(|z|+l)^2) - 3 delta(z)/l - m^2] psi.")
print("  Zero mode psi0(0)^2 = 1/l. Continuum: psi_m = sqrt(zt)[A J2(m zt) + B Y2(m zt)],")
print("  zt=|z|+l, brane BC => A J1(ml) + B Y1(ml) = 0; normalised to (1/sqrt(pi)) cos(...) at large z.")
print("  V/V_N = 1 + (4/3) int_0^inf dm rho(m) exp(-m r), rho = psi_m(0)^2/psi_0(0)^2")
print("  (4/3 = massive-vs-massless spin-2 static exchange: (1-1/3)/(1-1/2))")
def rho(m, l=1.0):
    a = m * l
    J1, Y1 = special.jv(1, a), special.yv(1, a)
    # A,B up to scale: A=Y1, B=-J1; scale so A^2+B^2 = m/2 (plane-wave amplitude 1/sqrt(pi))
    A, B = Y1, -J1
    s = math.sqrt((m / 2) / (A * A + B * B))
    A, B = A * s, B * s
    psi0 = math.sqrt(l) * (A * special.jv(2, a) + B * special.yv(2, a))
    return psi0 ** 2 * l            # psi0^2 / (1/l)
print(f"  {'m*l':>8s} {'rho(m)*? (m l/2 target)':>26s} {'rho/(m l/2)':>12s}")
for ml in (1e-3, 1e-2, 1e-1, 1.0):
    print(f"  {ml:>8g} {rho(ml):>26.8e} {rho(ml)/(ml/2):>12.6f}")
gate("GT7 small-m spectrum rho ~ m l / 2", abs(rho(1e-3) / 5e-4 - 1) < 2e-2, f"rho/(ml/2) at ml=1e-3: {rho(1e-3)/5e-4:.5f}")
def RS2_ratio(r, l=1.0):            # r in units of l
    f = lambda m: rho(m, l) * math.exp(-m * r)
    I = integrate.quad(f, 0, 50.0 / r, limit=400)[0] + integrate.quad(f, 50.0 / r, np.inf, limit=400)[0] if r < 1e-9 else \
        integrate.quad(f, 0, 60.0 / r, limit=800)[0]
    return 1 + (4.0 / 3.0) * I
print(f"  {'r/l':>8s} {'V/V_N':>14s} {'(V/V_N-1)':>14s} {'2 l^2/(3 r^2)':>14s} {'ratio':>10s} {'D_eff':>8s}")
def Veff2(r): return RS2_ratio(r) / r
def Deff2(r, h=1e-3):
    a, b = r * (1 - h), r * (1 + h)
    return 2 - (math.log(Veff2(b)) - math.log(Veff2(a))) / (math.log(b) - math.log(a))
ratios = {}
for r in (0.05, 0.2, 1.0, 3.0, 10.0, 30.0, 100.0):
    v = RS2_ratio(r); gt = 2.0 / (3 * r * r)
    ratios[r] = (v - 1) / gt
    print(f"  {r:>8g} {v:>14.8g} {v-1:>14.6e} {gt:>14.6e} {(v-1)/gt:>10.5f} {Deff2(r):>8.4f}")
gate("GT7 Garriga-Tanaka 2/3 coefficient", abs(ratios[100.0] - 1) < 2e-2 and abs(ratios[30.0] - 1) < 5e-2,
     f"(V/V_N-1)/(2l^2/3r^2) = {ratios[30.0]:.4f} at r=30l, {ratios[100.0]:.4f} at r=100l")
gate("RS2 short range D_eff -> 4", abs(Deff2(0.02) - 4) < 0.15, f"D_eff(r=0.02 l) = {Deff2(0.02):.4f} (5D flat limit is 4)")
print()
print("  Eot-Wash 52 um applied to RS2: deviation delta(r)=V/V_N-1 at r=52 um.")
print("  The bound's exact form is NOT used; instead the l at which delta(52um) hits a stated")
print("  threshold (ASSUMPTION: threshold, not the published fit).  l [um]:")
print(f"  {'threshold delta':>16s} {'l_max [um]':>12s}")
for th in (1.0, 0.1, 0.01):
    # delta(r=52um; l) = F(r/l) where F(x)=RS2_ratio(x)-1, solve for x=r/l
    xs = optimize.brentq(lambda x: RS2_ratio(x) - 1 - th, 0.02, 1e4)
    print(f"  {th:>16g} {r_ew/xs*1e6:>12.3f}")
print()

# ================================================ (ii-d) RS1 tower
banner("(ii-d) LITERAL, WARPED: RS1 two-brane KK tower and the graviton mass limit")
print("  m_n = x_n * (m_1/x_1), x_n = zeros of J1.  Yukawa range 1/m_n.  Eot-Wash tests r>=52 um.")
GEV_TO_INV_M = 1.0 / hbarc_GeV_m
m1_limit_GeV = 2660.0               # ATLAS 8 TeV diphoton, k/Mbar_Pl=0.1 (limit text verified below)
print(f"  {'m_1':>10s} {'n':>2s} {'m_n [GeV]':>12s} {'range 1/m_n [m]':>16s} {'log10 exp(-m_n*52um)':>22s}")
for m1 in (m1_limit_GeV, 1000.0):
    for n in (1, 2, 3):
        mn = m1 * x_n[n - 1] / x_n[0]
        rng_m = 1.0 / (mn * GEV_TO_INV_M)
        lg = -mn * GEV_TO_INV_M * r_ew / math.log(10)
        print(f"  {m1:>10.0f} {n:>2d} {mn:>12.1f} {rng_m:>16.3e} {lg:>22.4e}")
cap = 2 * math.log10(Mbar_Pl / 1e3)
print(f"  Generous coupling cap (Mbar_Pl/Lambda_pi)^2 for Lambda_pi=1 TeV: log10 = {cap:.1f}")
lg1 = -m1_limit_GeV * GEV_TO_INV_M * r_ew / math.log(10)
gate("RS1 Yukawa at 52um negligible", lg1 + cap < -100, f"log10[exp(-m_1 r)] = {lg1:.3e} dwarfs the cap {cap:.1f}: any finite coefficient is killed")
print()

# ================================================ (ii-e) ADD M_*-N scan (response to challenge #3)
banner("(ii-e) ADD exclusion boundary in (M_*, N): R(N, M_*) vs 52 um, not one point")
print("  Criterion (repo's, an assumption): R = (1/M*)(M_Pl/M*)^(2/N) <= 52 um survives. No collider M_* bound is applied here.")
print(f"  {'M_* [TeV]':>10s}" + "".join(f"  R(N={N}) [m]" .rjust(15) for N in (1, 2, 3, 4, 6)))
for Mt in (1, 3, 10, 30, 100):
    print(f"  {Mt:>10g}" + "".join(f"{R_ADD(N, Mt*1e3):>15.3e}" for N in (1, 2, 3, 4, 6)))
print("  M_* at which R = 52 um (survive for M_* above this), per N:")
for N in (1, 2, 3, 4, 6):
    f = lambda m: math.log(R_ADD(N, m) / r_ew)
    if f(1e-1) * f(1e12) > 0:
        print(f"    N={N}: R < 52 um already at M_* = 0.1 GeV (no boundary above it)")
        continue
    Mn = optimize.brentq(f, 1e-1, 1e12)
    print(f"    N={N}: M_* = {Mn:.4g} GeV = {Mn/1e3:.4g} TeV")
print("  (Passing the 52 um criterion alone does not make an (N, M_*) allowed: collider/astro limits are not applied here.)")
print()

# ================================================ external limits (run-time fetch)
banner("External limits: text fetched at run time (URL + SHA-256; nothing committed)")
def fetch(url):
    out = subprocess.run(["curl", "-sL", "--max-time", "45", url], capture_output=True, timeout=60).stdout
    return out, hashlib.sha256(out).hexdigest()
checks = [
    ("ATLAS 8 TeV RS graviton", "https://arxiv.org/abs/1504.05511", ["2.66"], "RS lightest graviton limit"),
    ("Eot-Wash 52 um (Lee 2020)", "https://arxiv.org/abs/2002.11761", ["52"], "1/r^2 tested to 52 um"),
    ("Garriga-Tanaka RS2", "https://arxiv.org/abs/hep-th/9911055", ["Kaluza-Klein corrections"], "RS2 KK corrections to linearised gravity (coefficient 2/3 itself NOT on the abstract page)"),
]
for name, url, toks, what in checks:
    try:
        b, h = fetch(url)
        t = b.decode("utf8", "ignore")
        print(f"  {name}\n    url   {url}\n    bytes {len(b)}  sha256 {h}")
        for tok in toks:
            i = t.find(tok)
            ctx = " ".join(t[max(0, i - 90): i + 90].split()) if i >= 0 else "(token not found)"
            print(f"    token '{tok}' {'FOUND' if i >= 0 else 'MISSING'}: ...{ctx}...")
    except Exception as e:
        print(f"  {name}: fetch failed ({e}) - limit NOT verified this run")
# Garriga-Tanaka full text: check eq. (23), the RS2 coefficient (response to challenge #2)
print("  Garriga-Tanaka full text (PDF) -> pdftotext; look for eq. (23) h00 = (2GM/r)(1 + 2 l^2/(3 r^2))")
try:
    pdf, h = fetch("https://arxiv.org/pdf/hep-th/9911055")
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        fp = os.path.join(td, "gt.pdf"); open(fp, "wb").write(pdf)
        txt = subprocess.run(["pdftotext", "-raw", fp, "-"], capture_output=True, text=True, timeout=60).stdout
    print(f"    bytes {len(pdf)}  sha256 {h}")
    j = txt.find("2GM")
    k = txt.find("2\u2113", j)
    seg = " ".join(txt[j - 20: j + 120].split())
    print(f"    eq.(23) text: ...{seg}...")
    ok = ("2GM" in seg) and ("2\u21132" in seg) and ("3r2" in seg)
    print(f"    contains 2GM, 2l^2 and 3r^2 in the h00 line: {ok}")
except Exception as e:
    print(f"    full-text fetch failed ({e}) - coefficient NOT verified this run")
print()

banner("SUMMARY OF GATES")
for k, v in gates.items():
    print(f"  {'PASS' if v else 'FAIL'}  {k}")
print(f"  ALL GATES PASS: {all(gates.values())}")
sys.exit(0 if all(gates.values()) else 1)
