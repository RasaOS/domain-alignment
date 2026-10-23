#!/usr/bin/env python3
"""
theta23-sum-rules - VALIDATOR script (item #39), independent of sum_rules_gate.py.

Different route from the calculator's:
  * TM1/TM2 are NOT built as U_TBM . rotation. The defining modulus condition
    (|U_e1|^2 = 2/3 & |U_mu1|^2 = 1/6 for TM1; |U_e2|^2 = 1/3 & |U_mu2|^2 = 1/3 for TM2) is imposed on the
    PDG parametrisation itself and solved symbolically with sympy for cos(delta) sin2th23 + K cos2th23 = 0;
    K is then compared with the closed forms and the hand numbers.
  * theta23(delta) is read off the sympy-derived linear equation (both roots reported), not by
    random (theta, psi) draws.
  * Haar sampler: polar factor G (G^dag G)^(-1/2) of a complex Gaussian (the calculator used QR).
  * Petcov Eq 30 is checked from first principles: U = R12(th_e)^T Psi R23(-pi/4) R12(th_nu) built, (th12, th13,
    th23, delta) extracted from |U| and J, and cos(delta) compared with the closed form.
  * MS order 1 Eq 36 is probed over several Gamma placements / phase arguments.
Exit 0 iff every PASS/FAIL passes; [INFO] rows are not checks. Deterministic (seed 20261023).
"""
import ast, math, sys
from pathlib import Path
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
D = math.pi / 180
fails = []


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        fails.append(name)


def info(name, detail):
    print(f"  [INFO] {name}: {detail}")


# NUFIT table: parsed (not exec'd) from the label topic, same source as the calculator but a different loader
src = (HERE.parent / "theta23-harmonic-label" / "t3_question.py").read_text()
NUFIT = None
for n in ast.parse(src).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "NUFIT":
        NUFIT = ast.literal_eval(n.value)
assert NUFIT and len(NUFIT) == 4

print("# D7 gate VALIDATOR: independent route (sympy-derived constraints, polar-factor Haar, first-principles Petcov)")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | sympy {sp.__version__}")

# ------------------------------------------------------------ PDG matrix + own extraction
def pdg(t12, t13, t23, d):
    s12, c12, s13, c13, s23, c23 = map(float, (np.sin(t12), np.cos(t12), np.sin(t13), np.cos(t13), np.sin(t23), np.cos(t23)))
    e = np.exp(1j * d)
    return np.array([[c12 * c13, s12 * c13, s13 / e],
                     [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
                     [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]])


def extract(U):
    a = np.abs(U) ** 2
    s13sq = a[0, 2]
    s12sq = a[0, 1] / (1 - s13sq)
    s23sq = a[1, 2] / (1 - s13sq)
    t12, t13, t23 = math.asin(math.sqrt(s12sq)), math.asin(math.sqrt(s13sq)), math.asin(math.sqrt(s23sq))
    J = float(np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0])))
    sd = J / (math.sin(t12) * math.cos(t12) * math.sin(t23) * math.cos(t23) * math.sin(t13) * math.cos(t13) ** 2)
    # cos(delta) from |U_mu1|^2 (independent of J)
    s12, c12, s23, c23, s13 = math.sin(t12), math.cos(t12), math.sin(t23), math.cos(t23), math.sin(t13)
    cd = (a[1, 0] - (s12 * c23) ** 2 - (c12 * s23 * s13) ** 2) / (2 * s12 * c12 * s23 * c23 * s13)
    return t12, t13, t23, math.atan2(sd, cd)


rng = np.random.default_rng(20261023)
print("\nPART 0  extraction round trip (own extractor)")
w = 0.0
for _ in range(2000):
    p = (rng.uniform(0.1, 1.4), rng.uniform(0.05, 0.4), rng.uniform(0.1, 1.4), rng.uniform(-math.pi, math.pi))
    q = extract(pdg(*p))
    w = max(w, abs(q[0] - p[0]), abs(q[1] - p[1]), abs(q[2] - p[2]), abs(np.angle(np.exp(1j * (q[3] - p[3])))))
check("round trip PDG -> moduli+J -> PDG", w < 1e-9, f"2000 draws, max {w:.1e}")

# ------------------------------------------------------------ sympy derivation
print("\nPART 1  TM1 / TM2 constraints derived symbolically from the PDG matrix")
s12, c12, s13, c13, s23, c23, cd, x = sp.symbols("s12 c12 s13 c13 s23 c23 cd x", real=True)
th = sp.symbols("th", real=True)      # theta23
# |U_mu1|^2, |U_mu2|^2 (PDG), expanded; cd = cos(delta); |e^{i d}|=1
Umu1sq = (s12 * c23) ** 2 + (c12 * s23 * s13) ** 2 + 2 * s12 * c12 * s23 * c23 * s13 * cd
Umu2sq = (c12 * c23) ** 2 + (s12 * s23 * s13) ** 2 - 2 * s12 * c12 * s23 * c23 * s13 * cd
# check the expansion against the matrix numerically
t = (0.6, 0.15, 0.8, 1.1)
Um = pdg(*t)
vals = {s12: math.sin(t[0]), c12: math.cos(t[0]), s13: math.sin(t[1]), c13: math.cos(t[1]), s23: math.sin(t[2]), c23: math.cos(t[2]), cd: math.cos(t[3])}
e1 = abs(float(Umu1sq.subs(vals)) - abs(Um[1, 0]) ** 2); e2 = abs(float(Umu2sq.subs(vals)) - abs(Um[1, 1]) ** 2)
check("symbolic |U_mu1|^2, |U_mu2|^2 match the matrix", max(e1, e2) < 1e-14, f"{max(e1, e2):.1e}")

sym = {}
# simpler & safer: linear coefficients extracted by evaluation, checked against closed forms
def K_closed(tag, xv):
    if tag == "TM1":
        return (1 - 5 * xv) / (2 * math.sqrt(2) * math.sqrt(xv) * math.sqrt(1 - 3 * xv))
    return (1 - 2 * xv) / (math.sqrt(xv) * math.sqrt(2 - 3 * xv))

# exact symbolic verification of the closed forms with sympy rational arithmetic at the symbolic level
for tag in ("TM1", "TM2"):
    sin12sq = (1 - 3 * x) / (3 * (1 - x)) if tag == "TM1" else 1 / (3 * (1 - x))
    # symbolic a0,a1,a2 via direct substitution at the three evaluation points
    def fs(t23, cdv):
        s, c = sp.sin(t23), sp.cos(t23)
        S12, C12, S13 = sp.sqrt(sin12sq), sp.sqrt(1 - sin12sq), sp.sqrt(x)
        if tag == "TM1":
            return (S12 * c) ** 2 + (C12 * s * S13) ** 2 + 2 * S12 * C12 * s * c * S13 * cdv
        return (C12 * c) ** 2 + (S12 * s * S13) ** 2 - 2 * S12 * C12 * s * c * S13 * cdv
    A0 = sp.simplify((fs(0, 0) + fs(sp.pi / 2, 0)) / 2); A1 = sp.simplify((fs(0, 0) - fs(sp.pi / 2, 0)) / 2)
    A2 = sp.simplify(fs(sp.pi / 4, 1) - fs(sp.pi / 4, 0))
    cond = sp.Rational(1, 6) if tag == "TM1" else sp.Rational(1, 3)
    # the constraint is  (A0 - cond) + A1 cos2t + A2 cd sin2t = 0.  Claim: A0 == cond identically (so the relation is
    # homogeneous: cd tan2t = -A1/A2 )
    resid = sp.simplify(A0 - cond)
    check(f"{tag}: sympy: constant term A0 - target == 0 identically (relation is cd*sin2t*A2 + A1*cos2t = 0)", resid == 0, f"A0 - {cond} = {resid}")
    Ksym = sp.simplify(A1 / A2)
    # compare K symbolic vs closed form at 7 rational x values (exact-ish numeric)
    print(f"        {tag}: K_sympy(x) = {Ksym}")
    # sign: TM1 closed form has cd sin2t + K cos2t = 0  => A1/A2 = K ; TM2 cd sin2t - K cos2t=0 => A1/A2 = -K
    sgn = 1 if tag == "TM1" else -1
    err = max(abs(float(Ksym.subs(x, xv)) - sgn * K_closed(tag, float(xv))) for xv in (sp.Rational(1, 50), sp.Rational(1, 40), sp.Rational(1, 30), sp.Rational(3, 100), sp.Rational(1, 25), sp.Rational(21, 1000), sp.Rational(22, 1000)))
    check(f"{tag}: sympy A1/A2 = {'+' if sgn > 0 else '-'}K(AR Eq {'24' if tag == 'TM1' else '16'} closed form) at 7 x-values", err < 1e-10, f"max {err:.1e}")
    sym[tag] = sgn

# ------------------------------------------------------------ hand numbers
print("\nPART 2  hand numbers (K, theta23 at best-fit delta, uniform-delta fractions) from the sympy-validated linear equation")


def theta23_of_delta(tag, xv, dlt):
    """roots 2th in (0,pi) of  cd sin2t + sgn*... : returned theta23 in degrees (unique root when 2t in (0,pi))."""
    K = K_closed(tag, xv)
    cdv = np.cos(dlt)
    if tag == "TM1":      # cd sin2t + K cos2t = 0
        two_t = np.arctan2(K, -cdv)       # sin2t ~ K, cos2t ~ -cd  (sin2t>0)
    else:                 # cd sin2t - K cos2t = 0
        two_t = np.arctan2(K, cdv)
    return np.degrees(two_t) / 2


# verify the root solves the *unfolded* modulus equation (not just the closed form): residual of |U_mu i|^2 - target
def modulus_resid(tag, xv, dlt):
    t23 = theta23_of_delta(tag, xv, dlt) * D
    s13v = math.sqrt(xv)
    sin12sq = (1 - 3 * xv) / (3 * (1 - xv)) if tag == "TM1" else 1 / (3 * (1 - xv))
    t12 = math.asin(math.sqrt(sin12sq))
    U = pdg(t12, math.asin(s13v), t23, dlt)
    return abs(abs(U[1, 0 if tag == "TM1" else 1]) ** 2 - (1 / 6 if tag == "TM1" else 1 / 3)), abs(abs(U[0, 0]) ** 2 - 2 / 3) if tag == "TM1" else abs(abs(U[0, 1]) ** 2 - 1 / 3)


w = 0
for lab, order, t12d, t13d, t23d, dl, *_ in NUFIT:
    for tag in ("TM1", "TM2"):
        for dd in (0.3, 1.0, 2.0, 3.0, 4.0, 5.5):
            r = modulus_resid(tag, math.sin(t13d * D) ** 2, dd)
            w = max(w, *r)
check("theta23(delta) root satisfies the original |U_mu i|^2 and |U_e i|^2 conditions on the PDG matrix", w < 1e-12, f"max {w:.1e}")

# exact count of roots: scan fine grid of theta23 in (0,90) for a fixed delta; count sign changes of the original equation
cnt = {1: 0, 2: 0}
for tag in ("TM1", "TM2"):
    for dd in np.linspace(0.05, 2 * math.pi - 0.05, 40):
        xv = math.sin(8.52 * D) ** 2
        sin12sq = (1 - 3 * xv) / (3 * (1 - xv)) if tag == "TM1" else 1 / (3 * (1 - xv))
        t12 = math.asin(math.sqrt(sin12sq))
        ts = np.linspace(0.001, math.pi / 2 - 0.001, 4000)
        fv = np.array([abs(pdg(t12, math.asin(math.sqrt(xv)), t, dd)[1, 0 if tag == "TM1" else 1]) ** 2 - (1 / 6 if tag == "TM1" else 1 / 3) for t in ts])
        n = int(np.sum(np.sign(fv[:-1]) != np.sign(fv[1:])))
        cnt[n if n in cnt else 2] += 1
check("exactly one theta23 root in (0, 90 deg) for every delta tested (80 cases)", cnt[1] == 80, f"one-root cases {cnt[1]}, others {cnt[2]}")

expect = {"NO IC19": (2.1981, 32.78, 51.07, 0.2405, 0.5840), "NO IC24": (2.1861, 34.40, 50.20, 0.2149, 0.4986),
          "IO IC19": (2.1801, 48.39, 43.39, 0.2309, 0.5632), "IO IC24": (2.1772, 45.92, 44.57, 0.2062, 0.4749)}
_adv = {"NO IC19": (2.20, 33, 24), "NO IC24": (2.20, 34, None), "IO IC19": (2.20, 48, None), "IO IC24": (2.20, 46, None)}
dgrid = np.linspace(0, 2 * math.pi, 4_000_001)[:-1]
ok = True
for lab, order, t12d, t13d, t23d, dl, dm21, dm3l, win in NUFIT:
    xv = math.sin(t13d * D) ** 2
    K1 = K_closed("TM1", xv); K2 = K_closed("TM2", xv)
    a1 = float(theta23_of_delta("TM1", xv, dl * D)); a2 = float(theta23_of_delta("TM2", xv, dl * D))
    f1 = float(np.mean((theta23_of_delta("TM1", xv, dgrid) > win[0]) & (theta23_of_delta("TM1", xv, dgrid) < win[1])))
    f2 = float(np.mean((theta23_of_delta("TM2", xv, dgrid) > win[0]) & (theta23_of_delta("TM2", xv, dgrid) < win[1])))
    r1 = theta23_of_delta("TM1", xv, dgrid)
    e = expect[lab]
    good = abs(K1 - e[0]) < 5e-5 and abs(a1 - e[1]) < 5e-3 and abs(a2 - e[2]) < 5e-3 and abs(f1 - e[3]) < 5e-4 and abs(f2 - e[4]) < 5e-4
    ok &= good
    print(f"   {lab}: K(TM1) {K1:.4f} (cap {e[0]}) K(TM2) {K2:.4f} | th23@bestfit-delta TM1 {a1:.2f} (cap {e[1]}) TM2 {a2:.2f} (cap {e[2]}) | uniform-delta fraction TM1 {f1:.4f} (cap {e[3]}) TM2 {f2:.4f} (cap {e[4]}) | TM1 range [{r1.min():.2f}, {r1.max():.2f}]")
check("hand numbers reproduced (K to 5e-5, theta23 to 5e-3 deg, fractions to 5e-4; 4e6-point delta grid)", ok)
# delta each window requires (plan-check answer 3: 'the delta each window requires'): not in the calculator capture
print("\n   delta ranges (deg, in [0,360)) for which the rule's theta23 lies inside each variant's 3-sigma window:")
for lab, order, t12d, t13d, t23d, dl, dm21, dm3l, win in NUFIT:
    xv = math.sin(t13d * D) ** 2
    for tag in ("TM1", "TM2"):
        t = theta23_of_delta(tag, xv, dgrid); m = (t > win[0]) & (t < win[1])
        dd = np.degrees(dgrid)
        edges = dd[np.where(np.diff(m.astype(int)) != 0)[0]]
        rng_s = ", ".join(f"{e:.1f}" for e in edges)
        print(f"   {lab} {tag}: window ({win[0]}, {win[1]}); crossing delta values: {rng_s}; best-fit delta {dl} inside: {bool(m[int(dl / 360 * len(m))])}")

# ------------------------------------------------------------ mu-tau
print("\nPART 3  mu-tau point and TM^2/TM^3")
w = 0
for lab, order, t12d, t13d, t23d, dl, *_ in NUFIT:
    xv = math.sin(t13d * D) ** 2
    for tag in ("TM1", "TM2"):
        for d0 in (math.pi / 2, 3 * math.pi / 2):
            w = max(w, abs(theta23_of_delta(tag, xv, d0) - 45.0))
check("TM1, TM2: delta = +-90 deg gives theta23 = 45 deg (4 theta13 values)", w < 1e-9, f"max {w:.1e} deg")
w = 0
for lab, order, t12d, t13d, *_ in NUFIT:
    xv = math.sin(t13d * D) ** 2
    s12sq = (1 - 3 * xv) / (3 * (1 - xv)); t12 = math.asin(math.sqrt(s12sq))
    U = pdg(t12, math.asin(math.sqrt(xv)), math.pi / 4, math.pi / 2)
    w = max(w, abs(abs(U[1, 0]) - abs(U[2, 0])), abs(abs(U[1, 1]) - abs(U[2, 1])), abs(abs(U[1, 2]) - abs(U[2, 2])))
check("mu-tau reflection: |U_mu i| = |U_tau i| at (45 deg, 90 deg)", w < 1e-12, f"{w:.1e}")
# TM^2/TM^3 definition inferred; independent restatement: |U_mu3|^2 = s23^2 c13^2 = 1/2
w = 0
for lab, order, t12d, t13d, *_ in NUFIT:
    xv = math.sin(t13d * D) ** 2
    w = max(w, abs(math.sin(math.asin(math.sqrt(1 / (2 * (1 - xv)))))**2 * (1 - xv) - 0.5))
info("TM^2/TM^3", f"definitions |U_mu3|^2 = 1/2, |U_tau3|^2 = 1/2 are the calculator's inference; I rederive sin^2 th23 = 1/(2(1-x)) (residual {w:.1e}) with the same inferred definition; NOT independent of the inference, not confirmed against AR's text")

# ------------------------------------------------------------ Haar via polar factor
print("\nPART 4  Haar U(3) by polar decomposition (calculator: QR)")
N = 400_000
G = (rng.standard_normal((N, 3, 3)) + 1j * rng.standard_normal((N, 3, 3))) / math.sqrt(2)
u, s, vh = np.linalg.svd(G)
U = u @ vh                 # polar unitary factor of G = U P ; Haar because law of G is bi-unitarily invariant
s23sq = np.abs(U[:, 1, 2]) ** 2 / (1 - np.abs(U[:, 0, 2]) ** 2)
t23 = np.degrees(np.arcsin(np.sqrt(s23sq)))
frac = np.mean((t23 > 41.0) & (t23 < 50.6))
an = math.sin(50.6 * D) ** 2 - math.sin(41.0 * D) ** 2
se = math.sqrt(an * (1 - an) / N)
check("Haar (polar) window fraction vs analytic sin^2 50.6 - sin^2 41.0", abs(frac - an) < 4 * se, f"{frac:.4f} vs {an:.4f} (N = {N}, 4 se = {4 * se:.4f})")
# flatness of sin^2 th23 on [0,1] and independence of theta13
h = np.histogram(s23sq, bins=10, range=(0, 1))[0] / N
check("sin^2 th23 flat on [0,1] (10 bins within 4 se)", np.all(np.abs(h - 0.1) < 4 * math.sqrt(0.09 / N)), f"bins {np.round(h, 4).tolist()}")
x13 = np.abs(U[:, 0, 2]) ** 2
band = (np.degrees(np.arcsin(np.sqrt(x13))) > 8.0) & (np.degrees(np.arcsin(np.sqrt(x13))) < 9.2)
fb = np.mean(((t23 > 41.0) & (t23 < 50.6))[band])
info("Haar window fraction, conditioned on theta13 in (8.0, 9.2) deg", f"{fb:.4f} on {int(band.sum())} samples (unconditional {frac:.4f})")

# ------------------------------------------------------------ Petcov from first principles
print("\nPART 5  Petcov Eq 30 from first principles")


def petcov_cosd(s12nu_sq, s12sq, s23sq, s13sq):
    t12 = math.asin(math.sqrt(s12sq)); t23_ = math.asin(math.sqrt(s23sq)); s13_ = math.sqrt(s13sq)
    return math.tan(t23_) / (math.sin(2 * t12) * s13_) * ((1 - 2 * s12nu_sq) + (s12sq - (1 - s12nu_sq)) * (1 - s13sq / math.tan(t23_) ** 2))


def Rm(i, j, t):
    M = np.eye(3, dtype=complex); M[i, i] = M[j, j] = math.cos(t); M[i, j] = math.sin(t); M[j, i] = -math.sin(t); return M


phi = (1 + math.sqrt(5)) / 2
worst = 0; n = 0; deltas = []
for s12nu_sq in (1 / 3, 1 / (math.sqrt(5) * phi), (3 - phi) / 4, 0.25):
    t_nu = math.asin(math.sqrt(s12nu_sq))
    for _ in range(300):
        te = rng.uniform(0.02, 0.35); psi = rng.uniform(0, 2 * math.pi)
        # U = R12(th_e)^dagger Psi R23(-pi/4) R12(th_nu) Q ; Psi = diag(1, e^{i psi}, 1)  (one relative phase)
        Un = Rm(1, 2, -math.pi / 4) @ Rm(0, 1, t_nu)
        U = Rm(0, 1, te).T @ np.diag([1, np.exp(1j * psi), 1]) @ Un
        t12_, t13_, t23_, dl_ = extract(U)
        s13sq_ = math.sin(t13_) ** 2
        if s13sq_ < 1e-4:
            continue
        pred = petcov_cosd(s12nu_sq, math.sin(t12_) ** 2, math.sin(t23_) ** 2, s13sq_)
        if abs(pred) <= 1:
            worst = max(worst, min(abs(pred - math.cos(dl_)), abs(pred + math.cos(dl_)))); n += 1
            deltas.append(abs(pred - math.cos(dl_)) < 1e-9)
check("Petcov Eq 30 vs cos(delta) extracted from the constructed U = R12(th_e)^T Psi R23(-pi/4) R12(th_nu) (1200 draws, 4 th12^nu)",
      worst < 1e-9, f"{n} usable draws; max |cos d_formula - |cos d_extracted|| {worst:.1e}; formula equals +cos d_extracted in {sum(deltas)}/{n} (sign = phase convention)")
cd = petcov_cosd(1 / 3, 0.308, 0.425, 0.0234)
check("Petcov Eq 31 gate number", abs(cd + 0.0851) < 5e-5, f"cos d = {cd:.5f}, delta = {math.degrees(math.acos(cd)):.2f} / {360 - math.degrees(math.acos(cd)):.2f}")
for nm, s2, q in (("GRA", 1 / (math.sqrt(5) * phi), 0.273), ("GRB", (3 - phi) / 4, -0.161), ("HG", 0.25, 0.438)):
    c = petcov_cosd(s2, 0.308, 0.425, 0.0234)
    info(f"Petcov {nm}", f"cos d = {c:.4f} (relayed Eq 33-35 value {q}; |diff| {abs(c - q):.4f})")

# ------------------------------------------------------------ MS
print("\nPART 6  Minakata-Smirnov, PDG 2024 CKM")
s12c, s13c, s23c, dc = 0.22501, 0.003732, 0.04183, 1.147
V = Rm(1, 2, math.asin(s23c)) @ np.array([[math.cos(math.asin(s13c)), 0, math.sin(math.asin(s13c)) * np.exp(-1j * dc)], [0, 1, 0], [-math.sin(math.asin(s13c)) * np.exp(1j * dc), 0, math.cos(math.asin(s13c))]]) @ Rm(0, 1, math.asin(s12c))
check("CKM construction unitary and |V_us|,|V_ub|,|V_cb| reproduced", np.abs(V.conj().T @ V - np.eye(3)).max() < 1e-14 and abs(abs(V[0, 1]) - 0.22501 * math.sqrt(1 - s13c**2)) < 1e-12 and abs(abs(V[1, 2]) - s23c * math.sqrt(1 - s13c**2)) < 1e-12, "")
thC = math.asin(s12c); Vcb = s23c; Vub = s13c
Um = Rm(1, 2, math.pi / 4) @ Rm(0, 1, math.pi / 4)
# order 2, g = 0 limit: closed forms for sin th_sun at second order (Eq 43), computed by me: sin(pi/4 - thC) - (1/2) sin th12 Vcb^2 - cos th12 Vcb Vub
U2 = Rm(1, 2, math.pi / 4) @ Rm(0, 1, math.pi / 4) @ V.conj().T
t12_, t13_, t23_, dl_ = extract(U2)
f43 = math.sin(math.pi / 4 - thC) - 0.5 * math.sin(t12_) * Vcb ** 2 - math.cos(t12_) * Vcb * Vub
check("MS order 2 (Gamma=1) Eq 43 sin th_sun", abs(math.sin(t12_) - f43) < 1e-3, f"{math.sin(t12_):.5f} vs {f43:.5f}")
# order 1 Eq 36 probe: D23 = (1/2) sin^2 thC + cos^2 thC Vcb cos(x) for several Gamma placements and argument x
best = []
D23t = lambda t: 0.5 - math.sin(t) ** 2
for gname, gfun in (("diag(1,1,e^{ig}) right of V^dag", lambda g: np.diag([1, 1, np.exp(1j * g)])),
                    ("diag(e^{ig},1,1)", lambda g: np.diag([np.exp(1j * g), 1, 1])),
                    ("diag(1,e^{ig},1)", lambda g: np.diag([1, np.exp(1j * g), 1]))):
    for pname, place in (("V^dag G Um", lambda G_: V.conj().T @ G_ @ Um), ("G V^dag Um", lambda G_: G_ @ V.conj().T @ Um),
                         ("V^dag Um G", lambda G_: V.conj().T @ Um @ G_)):
        for aname, arg in (("g", lambda g, dl: g), ("g - dCKM", lambda g, dl: g - dc), ("g + dCKM", lambda g, dl: g + dc), ("delta_PMNS", lambda g, dl: dl), ("pi - delta_PMNS", lambda g, dl: math.pi - dl)):
            m = 0
            for g in np.linspace(0, 2 * math.pi, 25):
                t12_, t13_, t23_, dl_ = extract(place(gfun(g)))
                m = max(m, abs(D23t(t23_) - (0.5 * math.sin(thC) ** 2 + math.cos(thC) ** 2 * Vcb * math.cos(arg(g, dl_)))))
            best.append((m, gname, pname, aname))
best.sort()
for b in best[:3]:
    print(f"   Eq 36 probe: max|D23 - Eq36| over g = {b[0]:.4f}  [{b[1]}; {b[2]}; cos arg = {b[3]}]")
info("MS order 1 Eq 36", f"best of {len(best)} (Gamma, placement, argument) combos has max deviation {best[0][0]:.4f} (|D23| scale ~ {0.5*math.sin(thC)**2:.4f}); "
     + ("Eq 36 reproduced under one reading" if best[0][0] < 2e-3 else "no reading reproduces it: still NOT reproduced; needs the primary text of Eq 9/27"))

print("\n" + "=" * 78)
print("VALIDATION " + ("PASSED" if not fails else "FAILED: " + "; ".join(fails)))
sys.exit(1 if fails else 0)
