#!/usr/bin/env python3
"""
theta23-littlest-seesaw - D12 GATE (R2, CSD(n) / Littlest Seesaw), item #40 (B).  Gate only; no scored question.

Source: arXiv:2307.13895 (Neutrino mixing sum rules and the Littlest Seesaw), Sec. "Littlest Seesaw":
m^nu = m_a (0,0,0; 0,1,1; 0,1,1) + m_b e^{i eta} v v^T, v = (1, n, n-2) normal, (1, n-2, n) flipped (eq:neutrino-mass).
G1  Exact analytic results (x, y, z, A, B, t, theta13, theta12, theta23, m2^2, m3^2, cos delta, J) vs numerical diagonalisation.
G2  Reproduce the published fits: solve (r = m_b/m_a, eta) from theta13 and m2^2/m3^2 (NuFIT 6.0 NO, two variants),
    compare r, eta and the predicted theta12, theta23, delta with the paper's Tables (n = 3, 1+sqrt6, 2.5).
G3  Normal <-> flipped relation theta23 -> 180 - theta23, delta -> delta + 180.
Convention: charged leptons diagonal; PMNS columns = eigenvectors of H = m m^dag (angles from |U| and J).
Context: no cycle projector.  Deterministic.  Exit 0 iff every PASS/FAIL check passes.
"""
import ast, math, sys
from pathlib import Path
import numpy as np
import scipy
from scipy import optimize

HERE = Path(__file__).resolve().parent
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


def mnu(n, ma, mb, eta, flipped=False):
    v = np.array([1.0, n - 2, n]) if flipped else np.array([1.0, n, n - 2])
    a = np.array([[0, 0, 0], [0, 1, 1], [0, 1, 1]], float)
    return ma * a + mb * np.exp(1j * eta) * np.outer(v, v)


def observables(m):
    """masses^2 (ascending), PDG angles/J from eigenvectors of H = m m^dag."""
    H = m @ m.conj().T
    w, U = np.linalg.eigh(H)
    A = np.abs(U); s13 = A[0, 2]; c13 = math.sqrt(1 - s13**2)
    s12 = A[0, 1] / c13; s23 = A[1, 2] / c13; c12 = math.sqrt(1 - s12**2); c23 = math.sqrt(1 - s23**2)
    J = (U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0])).imag
    cd = (A[2, 0]**2 - (s12 * s23)**2 - (c12 * c23 * s13)**2) / (-2 * s12 * s23 * c12 * c23 * s13)
    sd = J / (s12 * c12 * s23 * c23 * s13 * c13**2)
    return dict(m2=w, th12=math.asin(s12), th13=math.asin(s13), th23=math.asin(s23), cd=cd, J=J, delta=math.atan2(sd, cd) % (2 * math.pi))


def analytic(n, ma, mb, eta, flipped=False):
    x = 3 * mb * np.exp(1j * eta)
    y = math.sqrt(6) * mb * np.exp(1j * eta) * (n - 1)
    z = 2 * (ma + mb * np.exp(1j * eta) * (n - 1)**2)
    X, Y, Z = abs(x), abs(y), abs(z)
    A_ = np.angle(z) - eta
    B = math.atan2(Z * math.sin(A_), X + Z * math.cos(A_))
    t = 2 * Y / (Z * math.cos(A_ - B) - X * math.cos(B))
    if flipped:
        t = -t
    s13 = (1 / math.sqrt(6)) * math.sqrt(1 - 1 / math.sqrt(1 + t * t))
    th13 = math.asin(s13)
    th12 = math.atan(math.sqrt(1 - 3 * s13**2) / math.sqrt(2))
    eps = math.sqrt(2 / 3) * (math.sqrt(1 + t * t) - 1) / t * np.exp(-1j * B)
    th23 = math.atan(abs(1 + eps) / abs(1 - eps))
    T = X**2 + 2 * Y**2 + Z**2
    Dd = X**2 * Z**2 + Y**4 - 2 * X * Y**2 * Z * math.cos(A_)
    m3 = 0.5 * T + 0.5 * math.sqrt(T * T - 4 * Dd); m2 = Dd / m3
    cd = -(1 / math.tan(2 * th23)) * (1 - 5 * s13**2) / (2 * math.sqrt(2) * s13 * math.sqrt(1 - 3 * s13**2))
    return dict(th13=th13, th12=th12, th23=th23, m2=m2, m3=m3, cd=cd, t=t, den=Z * math.cos(A_ - B) - X * math.cos(B))


print("# D12 gate: Littlest Seesaw / CSD(n) from the two input vectors")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

print("\nPART 1  analytic results of 2307.13895 vs numerical diagonalisation (random n, m_a, m_b, eta)")
rng = np.random.default_rng(20261023)
w = dict(th13=0, th12=0, th23=0, m2=0, m3=0, cd=0, J=0, t0=0)
rows = 0
for _ in range(3000):
    n = rng.uniform(1.5, 4.5); ma = 1.0; mb = rng.uniform(0.03, 0.25); eta = rng.uniform(0, 2 * math.pi)
    for fl in (False, True):
        o = observables(mnu(n, ma, mb, eta, fl)); a = analytic(n, ma, mb, eta, fl)
        if abs(o["m2"][0]) > 1e-9 or o["m2"][1] < 1e-6 or a["den"] <= 0:
            continue   # the paper's cos 2theta = 1/sqrt(1+t^2) form holds on the branch |z|cos(A-B) - |x|cos B > 0
        rows += 1
        w["th13"] = max(w["th13"], abs(o["th13"] - a["th13"])); w["th12"] = max(w["th12"], abs(o["th12"] - a["th12"]))
        w["th23"] = max(w["th23"], abs(o["th23"] - a["th23"]))
        w["m2"] = max(w["m2"], abs(o["m2"][1] - a["m2"]) / a["m2"]); w["m3"] = max(w["m3"], abs(o["m2"][2] - a["m3"]) / a["m3"])
        w["cd"] = max(w["cd"], abs(o["cd"] - a["cd"]))
        w["t0"] = max(w["t0"], abs(o["m2"][0]))
        # J formula (normal minus, flipped plus)
        Jf = (-1 if not fl else 1) * 24 * ma**3 * mb**3 * (n - 1) * math.sin(eta) / (a["m3"] * a["m2"] * (a["m3"] - a["m2"]))
        w["J"] = max(w["J"], abs(abs(o["J"]) - abs(Jf)))
check("m1 = 0 (TM1 eigenvector (sqrt(2/3), -1/sqrt6, 1/sqrt6) annihilated)", w["t0"] < 1e-9, f"{rows} configurations, max |m1^2| {w['t0']:.1e}")
for k, lab in (("th13", "sin theta13 = (1/sqrt6)(1 - 1/sqrt(1+t^2))^(1/2)"), ("th12", "tan theta12 = (1/sqrt2)(1 - 3 s13^2)^(1/2)"), ("th23", "tan theta23 = |1+eps|/|1-eps|")):
    check(lab, w[k] < 1e-10, f"max |diff| {w[k]:.1e} rad")
check("m2^2 and m3^2 from T, D", max(w["m2"], w["m3"]) < 1e-9, f"max relative {max(w['m2'], w['m3']):.1e}")
check("cos delta TM1 sum rule applied to the model's theta13, theta23", w["cd"] < 1e-8, f"max |diff| {w['cd']:.1e}")
check("|J| = 24 m_a^3 m_b^3 (n-1) |sin eta| / (m3^2 m2^2 Delta m32^2)", w["J"] < 1e-8, f"max |diff| {w['J']:.1e}")
info("branch", "the closed forms for theta13, theta12, theta23 are exercised on the branch |z|cos(A-B) - |x|cos B > 0 (t > 0 for the normal case); the masses, m1 = 0 and J are tested on all draws")
info("tolerance", "1e-8 to 1e-10 rather than 1e-12 where small eigenvalues (m1^2 ~ 0 by eigh) and the Delta m32^2 denominator limit double precision")

print("\nPART 2  published fits: solve (r, eta) from theta13 and m2^2/m3^2, predict theta12, theta23, delta")
PUB = {  # 2307.13895 Tables littlestn3 / littlestn1s6 / littlest2p5 (normal rows; 3 sigma errors); r with its 1sigma-ish error as printed
    "3": dict(n=3.0, r=(0.100, 0.008), rows=[(2.11, 0.15, 34.32, (0.20, 0.24), 45.5, (2.3, 2.4), 272.2, (9.6, 11.0)),
                                           (4.17, 0.15, 34.32, (0.20, 0.25), 45.5, (2.3, 2.4), 87.9, (11.0, 9.6))]),
    "1+sqrt6": dict(n=1 + math.sqrt(6), r=(0.072, 0.004), rows=[(2.42, 0.16, 34.36, (0.18, 0.21), 41.4, (2.6, 2.6), 253.8, (11.7, 13.8)),
                                                            (3.87, 0.16, 34.36, (0.18, 0.21), 41.5, (2.6, 2.6), 105.7, (13.7, 11.6))]),
    "2.5": dict(n=2.5, r=(0.15, 0.01), rows=[(1.5, 0.2, 34.31, (0.16, 0.20), 51.5, (1.9, 2.2), 299.9, (9.2, 9.9)),
                                           (4.7, 0.2, 34.28, (0.17, 0.21), 51.0, (2.0, 2.3), 63.6, (10.1, 9.3))]),
}
rep = {}
ok_all = True
for key, P in PUB.items():
    n = P["n"]
    for (lab, order, t12d, t13d, t23d, dlt, dm21, dm3l, win) in [r for r in NUFIT if r[1] == "NO"]:
        s13 = math.sin(t13d * D); ratio = (dm21 * 1e-5) / (dm3l * 1e-3 + 0 * 1.0)   # m2^2/m3^2 with m1 = 0: Delta m21 / Delta m31 (Delta m3l = Delta m31 NO)
        ratio = (dm21 * 1e-5) / (dm3l * 1e-3)
        sols = []
        for r0 in np.linspace(0.04, 0.3, 14):
            for e0 in np.linspace(0.3, 6.0, 20):
                def f(p):
                    ob = analytic(n, 1.0, p[0], p[1])
                    return [math.sin(ob["th13"]) - s13, math.log(ob["m2"] / ob["m3"]) - math.log(ratio)]
                try:
                    sol = optimize.root(f, [r0, e0], tol=1e-14)
                except Exception:
                    continue
                if sol.success and sol.x[0] > 0 and np.max(np.abs(f(sol.x))) < 1e-10:
                    e = sol.x[1] % (2 * math.pi)
                    if not any(abs(e - s[1]) < 1e-6 and abs(sol.x[0] - s[0]) < 1e-8 for s in sols):
                        sols.append((sol.x[0], e))
        sols.sort(key=lambda s: s[1])
        print(f"   n = {key:8s} {lab}: theta13 = {t13d} deg, m2^2/m3^2 = {ratio:.5f}: {len(sols)} solution(s) (r, eta)")
        for (r_, e_) in sols:
            a = analytic(n, 1.0, r_, e_); o = observables(mnu(n, 1.0, r_, e_))
            dl_deg = math.degrees(o["delta"])
            if math.degrees(o["th23"]) < 0: pass
            # sign convention of delta: choose the one consistent with the paper's J sign (normal: J < 0 for sin eta > 0)
            if math.sin(e_) * o["J"] > 0:
                dl_deg = (360 - dl_deg) % 360
            print(f"      r = {r_:.4f}, eta = {e_:.4f} rad: theta12 {math.degrees(a['th12']):.3f}, theta23 {math.degrees(a['th23']):.2f}, delta {dl_deg:.1f} deg "
                  f"(numerical diagonalisation: theta23 {math.degrees(o['th23']):.2f}, |delta| consistent: cos d {o['cd']:.4f} vs {a['cd']:.4f})")
            rep[(key, lab, round(e_, 2))] = (r_, e_, math.degrees(a["th12"]), math.degrees(a["th23"]), dl_deg)
        for (e_pub, de, t12p, (e12u, e12d), t23p, (e23u, e23d), dlp, (edu, edd)) in P["rows"]:
            m = [s for s in sols if abs(s[1] - e_pub) < 3 * de]
            if not m:
                print(f"      published eta = {e_pub}: no solution within 3x the printed error"); ok_all = False; continue
            r_, e_ = min(m, key=lambda s: abs(s[1] - e_pub)); a = analytic(n, 1.0, r_, e_); o = observables(mnu(n, 1.0, r_, e_))
            dl_deg = math.degrees(o["delta"])
            if math.sin(e_) * o["J"] > 0: dl_deg = (360 - dl_deg) % 360
            th12 = math.degrees(a["th12"]); th23 = math.degrees(a["th23"])
            in12 = t12p - e12d <= th12 <= t12p + e12u; in23 = t23p - e23d <= th23 <= t23p + e23u; ind = dlp - edd <= dl_deg <= dlp + edu
            rin = abs(r_ - P["r"][0]) <= 2 * P["r"][1]
            flag = "ok" if (in12 and in23 and ind and rin) else "OUTSIDE"
            print(f"      vs published (eta {e_pub}±{de}): r {r_:.4f} (pub {P['r'][0]}±{P['r'][1]}), theta12 {th12:.2f} (pub {t12p} +{e12u} -{e12d}), theta23 {th23:.2f} (pub {t23p} +{e23u} -{e23d}), delta {dl_deg:.1f} (pub {dlp} +{edu} -{edd}) -> {flag}")
            ok_all &= (flag == "ok")
check("published LS fits (n = 3, 1+sqrt6, 2.5; both eta branches; two NuFIT 6.0 NO variants): our centre lies inside the published 3sigma bands for r, theta12, theta23, delta", ok_all, "see rows above; centre of our inputs vs the paper's 3sigma bands")

print("\nPART 3  normal <-> flipped (paper eq:relation): theta23 -> 180 - theta23, delta -> delta + 180")
w1 = w2 = 0.0
for _ in range(300):
    n = rng.uniform(2, 4); mb = rng.uniform(0.05, 0.2); eta = rng.uniform(0, 2 * math.pi)
    a = observables(mnu(n, 1.0, mb, eta)); b = observables(mnu(n, 1.0, mb, eta, True))
    w1 = max(w1, abs((a["th23"] + b["th23"]) - math.pi / 2))
    w2 = max(w2, abs(a["cd"] + b["cd"]))
check("theta23(flipped) = 90 - theta23(normal) (tan theta23 -> cot theta23; the printed '180 - theta23' is the same map on tan)", w1 < 1e-10, f"max {w1:.1e}")
check("cos delta flips sign", w2 < 1e-10, f"max {w2:.1e}")

print("\nPART 4  parameters vs observables (counted before the scored run)")
print("   CSD(n) free parameters at fixed n: m_a, m_b, eta = 3 real (n is discrete, chosen by the flavour model; counted as a trial, not a fit parameter).")
print("   Observables: 3 angles, Delta m21^2, Delta m31^2, delta = 6 (+2 Majorana phases and m1 = 0 as unfitted predictions).")
print("   Counting with the scale: 6 observables (theta12, theta13, theta23, delta, Delta m21^2, Delta m31^2) vs 3 parameters (m_a, m_b, eta): 3 degrees of freedom.")
print("   With theta23 removed from the chi^2: 5 observables vs 3 parameters = 2 degrees of freedom; theta23 is then a prediction.")
print("   The published fits use only theta13 and m2^2/m3^2 (2 observables for r, eta); theta12, theta23, delta are then predictions.")

print("\n" + "=" * 78)
if FAIL:
    print("GATE FAILED:", FAIL); sys.exit(1)
print("GATE PASSED; D12 scored question pending.")
