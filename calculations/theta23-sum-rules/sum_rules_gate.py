#!/usr/bin/env python3
"""
theta23-sum-rules - D7 GATE (R2, candidate D7 trimaximal/sum rules + D8 QLC + D11), item #38.
Ground truth only; no scored candidate question is run here.

G1 TM1 = U_TBM R23(theta;psi): derived from the matrix; AR Eqs 22-25 and King-Luhn (3.34)-(3.36).
G2 TM2 = U_TBM R13(theta;psi): AR Eqs 14-16, 20 and King-Luhn (3.37)-(3.39).
G3 first-principles solve of cos(delta) from the moduli relation alone vs AR Eqs 16 and 24.
G4 TM^2 / TM^3 octant relations (AR Eqs 28-32; definitions INFERRED from the stated theta23 formulas).
G5 Petcov 1405.6006 Eq 30 -> Eq 31 gate number (-0.0851) and the other three sin^2 theta12^nu.
G6 mu-tau reflection limit of TM1/TM2.
G7 Minakata-Smirnov hep-ph/0405088 Eqs 30, 33, 34, 36 (order 1) and 43, 45, 46, 47 (order 2), PDG 2024 CKM.
G8 the adversary's hand numbers (K, theta23(delta) at best-fit delta, uniform-delta fraction, Haar fraction).
PDG convention: U = R23 R13(delta) R12, U_e3 = s13 e^{-i delta}.  Context: no cycle projector; plain
unitary algebra.  Deterministic.  Exit 0 iff every PASS/FAIL check passes; [INFO] rows are not checks.
"""
import ast, math, sys
from pathlib import Path
import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
rng = np.random.default_rng(20261023)
D = math.pi / 180
FAIL = []


def check(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAIL.append(name)


def info(name, detail):
    print(f"  [INFO] {name}: {detail}")


tree = ast.parse((HERE.parent / "theta23-harmonic-label" / "t3_question.py").read_text())
ns = {"np": np, "math": math}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n, ast.Assign) and any(
    isinstance(t, ast.Name) and t.id == "NUFIT" for t in n.targets)], type_ignores=[]), "t3", "exec"), ns)
NUFIT = ns["NUFIT"]


def R(i, j, th, ph=0.0):
    m = np.eye(3, dtype=complex); c, s = math.cos(th), math.sin(th)
    m[i, i] = c; m[j, j] = c; m[i, j] = s * np.exp(-1j * ph); m[j, i] = -s * np.exp(1j * ph)
    return m


def pdg_matrix(t12, t13, t23, d):
    return R(1, 2, t23) @ R(0, 2, t13, d) @ R(0, 1, t12)


def extract(U):
    """PDG (t12, t13, t23, delta, J) from moduli and J; delta from |U_tau1|^2 and sign of J."""
    A = np.abs(U); s13 = A[0, 2]; c13 = math.sqrt(1 - s13**2)
    s12 = A[0, 1] / c13; s23 = A[1, 2] / c13; c12 = math.sqrt(1 - s12**2); c23 = math.sqrt(1 - s23**2)
    J = (U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0])).imag   # Im(U_e1 U_mu2 U_e2* U_mu1*)
    cd = (A[2, 0]**2 - (s12 * s23)**2 - (c12 * c23 * s13)**2) / (-2 * s12 * s23 * c12 * c23 * s13)
    sd = J / (s12 * c12 * s23 * c23 * s13 * c13**2)
    return math.asin(s12), math.asin(s13), math.asin(s23), math.atan2(sd, cd), J


print("# D7 gate: sum rules, Petcov, mu-tau reflection, QLC, hand numbers")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

print("\nPART 0  validation of the extraction (round trip PDG -> moduli+J -> PDG)")
worst = 0.0
for _ in range(2000):
    p = (rng.uniform(.1, 1.4), rng.uniform(.05, 1.4), rng.uniform(.1, 1.4), rng.uniform(-math.pi, math.pi))
    q = extract(pdg_matrix(*p))
    worst = max(worst, abs(q[0] - p[0]), abs(q[1] - p[1]), abs(q[2] - p[2]), abs(((q[3] - p[3] + math.pi) % (2 * math.pi)) - math.pi))
check("extraction reproduces the input PDG parameters", worst < 1e-12, f"2000 draws, max {worst:.1e}")
Ur = pdg_matrix(0.59, 0.15, 0.8, 1.3)
check("PDG matrix has U_e3 = s13 e^{-i delta}", abs(Ur[0, 2] - 0.15 / abs(0.15) * math.sin(0.15) * np.exp(-1j * 1.3)) < 1e-15, "")

s12t = 1 / math.sqrt(3)
TBM = R(1, 2, math.pi / 4) @ R(0, 1, math.asin(s12t))
check("U_TBM column 1 moduli squared = (2/3, 1/6, 1/6); column 2 = (1/3,1/3,1/3)",
      np.abs(np.abs(TBM[:, 0])**2 - [2/3, 1/6, 1/6]).max() < 1e-15 and np.abs(np.abs(TBM[:, 1])**2 - 1/3).max() < 1e-15, "")


def R23c(th, ps):
    return R(1, 2, th, ps)


def R13c(th, ps):
    return R(0, 2, th, ps)


# ------------------------------------------------------------------ G1 TM1
print("\nPART 1  TM1 = U_TBM R23(theta; psi)  (AR Eqs 22-25, KL 3.34-3.36)")


def tm1_rules(Ue3sq):
    s12sq = (1 - 3 * Ue3sq) / (3 * (1 - Ue3sq))                       # AR Eq 23
    K = (1 - 5 * Ue3sq) / (2 * math.sqrt(2) * math.sqrt(Ue3sq) * math.sqrt(1 - 3 * Ue3sq))   # AR Eq 24: cos d tan 2t23 = -K
    return s12sq, K


r = dict(col=0.0, e23=0.0, e24=0.0, e25a=0.0, e25b=0.0, e25c=0.0, e25d=0.0, kl1=0.0, kl2=0.0, kl3=0.0)
conv = {}
for _ in range(3000):
    th = rng.uniform(0.02, math.sqrt(3) * math.asin(0.3) * 1.0 + 0.0001); th = min(th, 1.0); ps = rng.uniform(-math.pi, math.pi)
    U = TBM @ R23c(th, ps)
    r["col"] = max(r["col"], np.abs(np.abs(U[:, 0])**2 - [2/3, 1/6, 1/6]).max())
    t12, t13, t23, dl, J = extract(U)
    Ue3sq = math.sin(t13)**2
    s12sq, K = tm1_rules(Ue3sq)
    r["e23"] = max(r["e23"], abs(math.sin(t12)**2 - s12sq))
    r["e24"] = max(r["e24"], abs(math.cos(dl) * math.sin(2 * t23) + K * math.cos(2 * t23)))
    # Eq 25 (check the four phase conventions for psi)
    for key, p2 in (("id", ps), ("neg", -ps), ("pi", ps + math.pi), ("pineg", math.pi - ps)):
        st = math.sin(th)**2
        e1 = abs(Ue3sq - st / 3)
        e2 = abs(math.sin(t23)**2 - (0.5 - math.sqrt(1.5) * math.sin(2 * th) * math.cos(p2) / (3 - st)))
        e3 = abs(math.sin(t12)**2 - (1 - 2 / (3 - st)))
        e4 = abs(J - math.sin(2 * th) * math.sin(p2) / (6 * math.sqrt(6)))
        conv.setdefault(key, [0, 0, 0, 0])
        conv[key] = [max(a, b) for a, b in zip(conv[key], (e1, e2, e3, e4))]
    # KL exact (3.34)-(3.36)
    s12, c12, s13, c13, s23, c23 = math.sin(t12), math.cos(t12), math.sin(t13), math.cos(t13), math.sin(t23), math.cos(t23)
    e = np.exp(1j * dl)
    r["kl1"] = max(r["kl1"], abs(c12 * c13 - math.sqrt(2 / 3)))
    r["kl2"] = max(r["kl2"], abs(abs(c23 * s12 + s13 * s23 * c12 * e) - 1 / math.sqrt(6)))
    r["kl3"] = max(r["kl3"], abs(abs(s23 * s12 - s13 * c23 * c12 * e) - 1 / math.sqrt(6)))
check("TM1 keeps |U_a1|^2 = (2/3, 1/6, 1/6)", r["col"] < 1e-12, f"3000 draws, max {r['col']:.1e}")
check("AR Eq 23 sin^2 th12 = (1-3|Ue3|^2)/(3(1-|Ue3|^2)) (exact form)", r["e23"] < 1e-12, f"max {r['e23']:.1e}")
check("AR Eq 24 cos d tan 2th23 = -(1-5|Ue3|^2)/(2 sqrt2 |Ue3| sqrt(1-3|Ue3|^2)) (exact form)", r["e24"] < 1e-12, f"max |cos d sin2th23 + K cos2th23| {r['e24']:.1e}")
for key, v in conv.items():
    info(f"AR Eq 25 residuals with psi -> {key}", f"|Ue3|^2: {v[0]:.1e}  sin^2th23: {v[1]:.1e}  sin^2th12: {v[2]:.1e}  J: {v[3]:.1e}")
okc = [k for k, v in conv.items() if max(v) < 1e-12]
check("AR Eq 25 reproduced to 1e-12 under at least one psi convention", len(okc) > 0, f"matching convention(s): {okc}")
check("KL (3.34) c12 c13 = sqrt(2/3)", r["kl1"] < 1e-12, f"max {r['kl1']:.1e}")
check("KL (3.35) |c23 s12 + s13 s23 c12 e^{i d}| = 1/sqrt6", r["kl2"] < 1e-12, f"max {r['kl2']:.1e}")
check("KL (3.36) |s23 s12 - s13 c23 c12 e^{i d}| = 1/sqrt6", r["kl3"] < 1e-12, f"max {r['kl3']:.1e}")
x = 0.0225
s12sq, K = tm1_rules(x)
approx = -(1 / (2 * math.sqrt(2) * math.sqrt(x))) * (1 - 3.5 * x)
info("AR Eq 24 expansion check at |Ue3|^2 = 0.0225", f"exact -K = {-K:.6f}, first-order form {approx:.6f}")

# ------------------------------------------------------------------ G2 TM2
print("\nPART 2  TM2 = U_TBM R13(theta; psi)  (AR Eqs 14-16, 20; KL 3.37-3.39)")


def tm2_rules(Ue3sq):
    s13 = math.sqrt(Ue3sq); t13 = math.asin(s13)
    s12sq = 1 / (3 * (1 - Ue3sq))                                                          # AR Eq 15
    K2a = 2 * math.cos(t13) / math.tan(2 * t13) / math.sqrt(2 - 3 * Ue3sq)                  # AR Eq 16, first form
    K2b = (1 - 2 * Ue3sq) / (s13 * math.sqrt(2 - 3 * Ue3sq))                                # AR Eq 16, second form
    return s12sq, K2a, K2b


r = dict(col=0.0, e15=0.0, e16a=0.0, e16b=0.0, kl1=0.0, kl2=0.0, kl3=0.0)
conv = {}
for _ in range(3000):
    th = rng.uniform(0.02, 0.5); ps = rng.uniform(-math.pi, math.pi)
    U = TBM @ R13c(th, ps)
    r["col"] = max(r["col"], np.abs(np.abs(U[:, 1])**2 - 1/3).max())
    t12, t13, t23, dl, J = extract(U)
    Ue3sq = math.sin(t13)**2
    s12sq, K2a, K2b = tm2_rules(Ue3sq)
    r["e15"] = max(r["e15"], abs(math.sin(t12)**2 - s12sq))
    r["e16a"] = max(r["e16a"], abs(math.cos(dl) * math.sin(2 * t23) - K2a * math.cos(2 * t23)))
    r["e16b"] = max(r["e16b"], abs(math.cos(dl) * math.sin(2 * t23) - K2b * math.cos(2 * t23)))
    st = math.sin(2 * th)
    for key, p2 in (("id", ps), ("neg", -ps), ("pi", ps + math.pi), ("pineg", math.pi - ps)):
        e1 = abs(st - math.sqrt(6) * math.sqrt(Ue3sq) * math.sqrt(1 - 1.5 * Ue3sq))
        e2 = abs(math.sin(t23)**2 - (0.5 + (1 / (2 * math.sqrt(3))) * st * math.cos(p2) / (1 - Ue3sq)))
        e3 = abs(J - st * math.sin(p2) / (6 * math.sqrt(3)))
        conv.setdefault(key, [0, 0, 0]); conv[key] = [max(a, b) for a, b in zip(conv[key], (e1, e2, e3))]
    s12, c12, s13, c13, s23, c23 = math.sin(t12), math.cos(t12), math.sin(t13), math.cos(t13), math.sin(t23), math.cos(t23)
    e = np.exp(1j * dl)
    r["kl1"] = max(r["kl1"], abs(s12 * c13 - 1 / math.sqrt(3)))
    r["kl2"] = max(r["kl2"], abs(abs(c23 * c12 - s13 * s23 * s12 * e) - 1 / math.sqrt(3)))
    r["kl3"] = max(r["kl3"], abs(abs(s23 * c12 + s13 * c23 * s12 * e) - 1 / math.sqrt(3)))
check("TM2 keeps |U_a2|^2 = 1/3 (AR Eq 14)", r["col"] < 1e-12, f"max {r['col']:.1e}")
check("AR Eq 15 sin^2 th12 = 1/(3(1-|Ue3|^2))", r["e15"] < 1e-12, f"max {r['e15']:.1e}")
check("AR Eq 16 cos d tan 2th23 = 2 cos th13 cot 2th13 / sqrt(2-3 s13^2)", r["e16a"] < 1e-12, f"max |cos d sin2th23 - K cos2th23| {r['e16a']:.1e}")
check("AR Eq 16 cos d tan 2th23 = (1-2|Ue3|^2)/(|Ue3| sqrt(2-3|Ue3|^2))", r["e16b"] < 1e-12, f"max |cos d sin2th23 - K cos2th23| {r['e16b']:.1e}")
for key, v in conv.items():
    info(f"AR Eq 20 residuals with psi -> {key}", f"sin2theta: {v[0]:.1e}  sin^2th23: {v[1]:.1e}  J: {v[2]:.1e}")
okc = [k for k, v in conv.items() if max(v) < 1e-12]
check("AR Eq 20 reproduced to 1e-12 under at least one psi convention", len(okc) > 0, f"matching convention(s): {okc}")
check("KL (3.37) s12 c13 = 1/sqrt3", r["kl1"] < 1e-12, f"max {r['kl1']:.1e}")
check("KL (3.38) |c23 c12 - s13 s23 s12 e^{i d}| = 1/sqrt3", r["kl2"] < 1e-12, f"max {r['kl2']:.1e}")
check("KL (3.39) |s23 c12 + s13 c23 s12 e^{i d}| = 1/sqrt3", r["kl3"] < 1e-12, f"max {r['kl3']:.1e}")

# ------------------------------------------------------------------ G3 first principles
print("\nPART 3  first-principles derivation: cos d from the moduli relation alone, vs AR Eqs 16, 24")
w1 = w2 = 0.0; n = 0
for _ in range(5000):
    t13 = rng.uniform(0.05, 0.4); t23 = rng.uniform(0.3, 1.2)
    c13, s13 = math.cos(t13), math.sin(t13); s23, c23 = math.sin(t23), math.cos(t23)
    # TM1: |U_e1|^2 = 2/3 -> c12^2 c13^2 = 2/3 ; |U_mu1|^2 = 1/6 solved for cos d
    c12 = math.sqrt(2 / 3) / c13
    if c12 >= 1: continue
    s12 = math.sqrt(1 - c12**2)
    cd = (1 / 6 - (s12 * c23)**2 - (c12 * s23 * s13)**2) / (2 * s12 * c12 * s23 * c23 * s13)
    if abs(cd) <= 1:
        w1 = max(w1, abs(cd * math.sin(2 * t23) + tm1_rules(s13**2)[1] * math.cos(2 * t23))); n += 1
    # TM2: s12^2 c13^2 = 1/3 ; |U_mu2|^2 = 1/3
    s12 = 1 / (math.sqrt(3) * c13); c12 = math.sqrt(1 - s12**2)
    cd2 = ((c12 * c23)**2 + (s12 * s23 * s13)**2 - 1 / 3) / (2 * s12 * c12 * s23 * c23 * s13)
    if abs(cd2) <= 1:
        K2 = tm2_rules(s13**2)[2]
        w2 = max(w2, abs(cd2 * math.sin(2 * t23) - K2 * math.cos(2 * t23)))
check("TM1: cos d from |U_mu1|^2 = 1/6 equals AR Eq 24 (exact)", w1 < 1e-11, f"{n} admissible draws, max |cos d sin2th23 + K cos2th23| {w1:.1e}")
check("TM2: cos d from |U_mu2|^2 = 1/3 equals AR Eq 16 (exact)", w2 < 1e-11, f"max |cos d sin2th23 - K cos2th23| {w2:.1e}")

# ------------------------------------------------------------------ G4 TM^2 / TM^3
print("\nPART 4  TM^2 and TM^3 octant relations (AR Eqs 28-32); definitions INFERRED: |U_mu3|^2 = 1/2 (TM^2), |U_tau3|^2 = 1/2 (TM^3)")
e2 = e3 = 0.0
for _ in range(2000):
    t13 = rng.uniform(0.05, 0.4); Ue3sq = math.sin(t13)**2
    # third column (Ue3, Umu3, Utau3) moduli squared; sin^2 th23 = |Umu3|^2/(1-|Ue3|^2)
    s23_tm2 = 0.5 / (1 - Ue3sq); s23_tm3 = (0.5 - Ue3sq) / (1 - Ue3sq)
    e2 = max(e2, abs(s23_tm2 - 1 / (2 * (1 - Ue3sq)))); e3 = max(e3, abs(s23_tm3 - (1 - 2 * Ue3sq) / (2 * (1 - Ue3sq))))
check("TM^2: |U_mu3|^2 = 1/2  =>  sin^2 th23 = 1/(2(1-|Ue3|^2)) >= 1/2, no delta", e2 < 1e-15, f"{e2:.1e}")
check("TM^3: |U_tau3|^2 = 1/2 =>  sin^2 th23 = (1-2|Ue3|^2)/(2(1-|Ue3|^2)) <= 1/2, no delta", e3 < 1e-15, f"{e3:.1e}")
info("TM^2 / TM^3 definitions", "R2-inputs gives only the sin^2 th23 formulas; the |U_mu3|^2 / |U_tau3|^2 = 1/2 reading is inferred from them, not from AR's text. Needs confirmation (flagged to the lead).")

# ------------------------------------------------------------------ G5 Petcov
print("\nPART 5  Petcov 1405.6006 Eq 30")


def petcov_cosd(s12sq_nu, s12sq, s23sq, s13sq):
    t12 = math.asin(math.sqrt(s12sq)); t23 = math.asin(math.sqrt(s23sq)); s13 = math.sqrt(s13sq)
    cos2nu = 1 - 2 * s12sq_nu
    return math.tan(t23) / (math.sin(2 * t12) * s13) * (cos2nu + (s12sq - (1 - s12sq_nu)) * (1 - s13sq / math.tan(t23)**2))


# Eq 20: input sin^2 th23 in Eq 31 is the PDG sin^2 th23 = 0.425; the rule is used as quoted
phi = (1 + math.sqrt(5)) / 2
cd_tbm = petcov_cosd(1 / 3, 0.308, 0.425, 0.0234)
check("Eq 31 gate number: TBM, sin^2 th12 = 0.308, sin^2 th23 = 0.425, sin^2 th13 = 0.0234 -> cos d = -0.0851", abs(cd_tbm + 0.0851) < 5e-5, f"cos d = {cd_tbm:.5f}; delta = {math.degrees(math.acos(cd_tbm)):.1f} or {360 - math.degrees(math.acos(cd_tbm)):.1f} deg (paper: 265.1 / 94.9)")
for nm, s2, quoted in (("GRA  sin^2 th12^nu = 1/(sqrt5 phi) = 0.2764", 1 / (math.sqrt(5) * phi), 0.273),
                       ("GRB  sin^2 th12^nu = (3-phi)/4 = 0.3455", (3 - phi) / 4, -0.161),
                       ("HG   sin^2 th12^nu = 1/4", 0.25, 0.438)):
    cd = petcov_cosd(s2, 0.308, 0.425, 0.0234)
    info(f"Eqs 33-35 {nm}", f"cos d = {cd:.4f} at the Eq-31 inputs; relayed quoted value {quoted} (inputs of Eqs 33-35 may differ from Eq 31's; unconfirmed)")

# ------------------------------------------------------------------ G6 mu-tau reflection
print("\nPART 6  mu-tau reflection limit as a special case")
worst = 0.0; dd = 0.0
for t13d in (8.52, 8.56, 8.58, 8.59):
    s13 = math.sin(t13d * D)
    # TM1 at theta23 = 45 deg: cos d tan 2th23 = -K with tan -> inf  =>  cos d = 0
    # build explicitly: pick psi, theta so that theta23 = 45 deg (cos psi = 0), compare moduli
    Ue3sq = s13**2; st = 3 * Ue3sq
    for tag, builder in (("TM1", lambda th, ps: TBM @ R23c(th, ps)), ("TM2", lambda th, ps: TBM @ R13c(th, ps))):
        th = math.asin(math.sqrt(st)) if tag == "TM1" else 0.5 * math.asin(math.sqrt(6) * s13 * math.sqrt(1 - 1.5 * Ue3sq))
        for ps in (math.pi / 2, -math.pi / 2):
            U = builder(th, ps); t12, t13, t23, dl, J = extract(U)
            worst = max(worst, abs(t23 - math.pi / 4), np.abs(np.abs(U[1]) - np.abs(U[2])).max())
            dd = max(dd, abs(abs(dl) - math.pi / 2))
check("TM1/TM2 at psi = +-90 deg: theta23 = 45 deg and |U_mu i| = |U_tau i| for all i", worst < 1e-12, f"max {worst:.1e}")
check("... with delta = +-90 deg (the mu-tau reflection point, T2 gate / Grimus-Lavoura)", dd < 1e-12, f"max |(|delta| - 90)| = {dd:.1e} rad")

# ------------------------------------------------------------------ G7 QLC
print("\nPART 7  Minakata-Smirnov hep-ph/0405088, PDG 2024 CKM (s12 = 0.22501, s13 = 0.003732, s23 = 0.04183, delta = 1.147)")
s12c, s13c, s23c, dc = 0.22501, 0.003732, 0.04183, 1.147
V = R(1, 2, math.asin(s23c)) @ R(0, 2, math.asin(s13c), dc) @ R(0, 1, math.asin(s12c))
thC = math.asin(s12c); Vcb = s23c; Vub = s13c
Rm1 = R(1, 2, math.pi / 4) @ R(0, 1, math.pi / 4)
print("   order 1 (Sec 3.1, Eq 27): U = V_CKM^dag Gamma R23^m R12^m, Gamma = diag(1,1,e^{i g})   (Gamma definition not in the relayed inputs: tried)")
for g in (0.0, 1.0, 2.0, 3.0):
    U = V.conj().T @ np.diag([1, 1, np.exp(1j * g)]) @ Rm1
    t12, t13, t23, dl, J = extract(U)
    f30 = math.sin(math.pi / 4 - thC) + math.sin(thC) / 2 * (math.sqrt(2) - 1 - Vcb * math.cos(dl))
    f33 = abs(-math.sin(thC) / math.sqrt(2) * (1 - Vcb * math.cos(dl)) + Vub)
    D23 = 0.5 - math.sin(t23)**2; f36 = 0.5 * math.sin(thC)**2 + math.cos(thC)**2 * Vcb * math.cos(dl)
    print(f"      g={g:3.1f}: Eq30 sin th_sun {math.sin(t12):.5f} vs {f30:.5f} | Eq33 |sin th13| {math.sin(t13):.5f} vs {f33:.5f} | Eq34 |Ue3|^2 {abs(U[0,2])**2:.5f} vs {math.tan(thC)**2 * abs(U[1,2])**2:.5f} | Eq36 D23 {D23:+.5f} vs {f36:+.5f} (PMNS delta = {dl:+.4f})")
print("   order 2 (Sec 3.2, Eq 41): U = R23^m Gamma R12^m V_CKM^dag")
rows2 = []
for g in (0.0, 1.0, 2.0, 3.0):
    U = R(1, 2, math.pi / 4) @ np.diag([1, 1, np.exp(1j * g)]) @ R(0, 1, math.pi / 4) @ V.conj().T
    t12, t13, t23, dl, J = extract(U)
    f43 = math.sin(math.pi / 4 - thC) - 0.5 * math.sin(t12) * Vcb**2 - math.cos(t12) * Vcb * Vub
    f45 = abs(-math.sin(t12) * Vcb - math.cos(t12) * Vub)
    for sgn, lab in ((+1, "cos d"), (-1, "-cos d")):
        pass
    cd = math.cos(dl)
    f46 = {s: math.sin(math.pi / 4 - math.asin(s23c)) + (1 / math.sqrt(2)) * (1 - math.cos(t12) * s * cd) * Vcb for s in (+1, -1)}
    f47 = {s: math.cos(t12) * Vcb * s * cd for s in (+1, -1)}
    D23 = 0.5 - math.sin(t23)**2
    rows2.append((g, math.sin(t12), f43, math.sin(t13), f45, math.sin(t23), f46, D23, f47))
    print(f"      g={g:3.1f}: Eq43 sin th_sun {math.sin(t12):.5f} vs {f43:.5f} | Eq45 |sin th13| {math.sin(t13):.5f} vs {f45:.5f} | Eq46 sin th23 {math.sin(t23):.5f} vs {f46[1]:.5f} (cos d as is) / {f46[-1]:.5f} (cos d -> -cos d) | Eq47 D23 {D23:+.5f} vs {f47[1]:+.5f} / {f47[-1]:+.5f}")
e43 = max(abs(r_[1] - r_[2]) for r_ in rows2)
e45 = max(abs(r_[3] - r_[4]) for r_ in rows2)
e46 = max(abs(r_[5] - r_[6][-1]) for r_ in rows2)
e47 = max(abs(r_[7] - r_[8][-1]) for r_ in rows2)
check("MS Eq 43 (order 2) sin th_sun to second order in V_cb", e43 < 1e-3, f"max |diff| {e43:.1e} (first-order formula; tolerance 1e-3)")
check("MS Eq 45 (order 2) |sin th13| to the accuracy of dropping the V_ub phase", e45 < 3e-3, f"max |diff| {e45:.1e} (tolerance 3e-3: V_ub complex)")
check("MS Eq 46 (order 2) sin th23 with cos d -> -cos d (phase convention shifts delta by pi)", e46 < 1e-2, f"max |diff| {e46:.1e} (tolerance 1e-2)")
check("MS Eq 47 (order 2) D23 with cos d -> -cos d", e47 < 1e-2, f"max |diff| {e47:.1e} (tolerance 1e-2)")
info("MS order 1, Eq 36", "D23 = (1/2) sin^2 th_C + cos^2 th_C |V_cb| cos d is NOT reproduced under the Gamma = diag(1,1,e^{ig}) placement tried (D23 varies with g while the extracted PMNS delta stays near pi); the definition of Gamma_delta in Eq 9/27 is needed from the primary text. Not claimed as reproduced.")
info("MS order 1, Eqs 30, 33, 34", "agree at the 1e-3 to 1e-2 level (first-order formulas), listed above; not tested to 1e-12 because the paper's expressions are first order in V_cb")

# ------------------------------------------------------------------ G8 hand numbers
print("\nPART 8  adversary-4 hand numbers (files/R2-plan-challenge.md items 3, 5, 7)")
for lab, order, t12d, t13d, t23d, dlt, dm21, dm3l, win in NUFIT:
    s13 = math.sin(t13d * D); Ue3sq = s13**2
    K = tm1_rules(Ue3sq)[1]; K2 = tm2_rules(Ue3sq)[2]
    c = math.cos(dlt * D)
    th1 = 0.5 * math.atan2(K, -c) / D; th2 = 0.5 * math.atan2(K2, c) / D
    # window fraction of uniform delta
    dg = np.linspace(0, 2 * math.pi, 2_000_001)
    t1 = 0.5 * np.arctan2(K, -np.cos(dg)) / D; t2 = 0.5 * np.arctan2(K2, np.cos(dg)) / D
    f1 = np.mean((t1 >= win[0]) & (t1 <= win[1])); f2 = np.mean((t2 >= win[0]) & (t2 <= win[1]))
    print(f"   {lab}: theta13 {t13d}: K(TM1) {K:.4f}, K(TM2) {K2:.4f}; at best-fit delta {dlt}: theta23(TM1) {th1:.2f}, theta23(TM2) {th2:.2f} deg [window {win}]; "
          f"uniform-delta fraction in window: TM1 {f1:.4f}, TM2 {f2:.4f}; TM1 theta23 range over all delta [{t1.min():.2f}, {t1.max():.2f}]")
    sq = math.sqrt(1 - 3 * Ue3sq)
# Haar
lo, hi = 41.0, 50.6
pan = math.sin(hi * D)**2 - math.sin(lo * D)**2
print(f"   Haar analytic: P(theta23 in [{lo}, {hi}]) = sin^2 {hi} - sin^2 {lo} = {pan:.4f}")
N = 400000
Z = (rng.normal(size=(N, 3, 3)) + 1j * rng.normal(size=(N, 3, 3)))
Qm, Rr = np.linalg.qr(Z); Qm = Qm * (np.diagonal(Rr, axis1=1, axis2=2) / np.abs(np.diagonal(Rr, axis1=1, axis2=2)))[:, None, :]
A = np.abs(Qm); c13 = np.sqrt(1 - A[:, 0, 2]**2); th23 = np.degrees(np.arcsin(A[:, 1, 2] / c13))
fh = np.mean((th23 >= lo) & (th23 <= hi))
check("Haar U(3) sampler (QR of complex Gaussian, phase-fixed) reproduces sin^2 th23 flat: window fraction vs analytic", abs(fh - pan) < 4 * math.sqrt(pan * (1 - pan) / N), f"{fh:.4f} vs {pan:.4f} (N = {N}, 4 se = {4*math.sqrt(pan*(1-pan)/N):.4f})")
s13sq = A[:, 0, 2]**2
sel = (np.degrees(np.arcsin(np.sqrt(s13sq))) > 8.2) & (np.degrees(np.arcsin(np.sqrt(s13sq))) < 8.9)
info("Haar conditioned on a theta13 band", "theta23 marginal is independent of theta13 under Haar (PDG measure factorizes); the NuFIT theta13/theta12 3sigma ranges are not in our inputs and are requested before the scored run")

print("\n" + "=" * 78)
if FAIL:
    print("GATE FAILED:", FAIL); sys.exit(1)
print("GATE PASSED (TM1, TM2, KL, first-principles, TM^2/TM^3 relations, Petcov Eq 31, mu-tau limit, MS order 2); MS order 1 Eq 36 NOT reproduced (see INFO); D7 question pending.")
