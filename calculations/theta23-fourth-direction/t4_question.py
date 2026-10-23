#!/usr/bin/env python3
"""
theta23-fourth-direction - T4 QUESTION (R1-T4, candidate D4, item #32).
Pre-registration: README.md (commit a7cc8a3), written before this run.

PART A  exact 4D algebra, numerically verified (A1-A3, checks C1-C5).
PART B  consistency check: Q_act = m4^2 P_E |u4><u4| P_E vs the eps-term; measured elements
        invariant; <n2|u4> = -conj(U_s2) U_s4; frame picked by P_E u4 and the theta23' it reads;
        Monte Carlo null over the PrGlo17 interval box vs the within-E random-frame null.
Real case (delta13 in {0,180}).  Functions R, U4 are loaded by AST from fourth_direction_gate.py
and NuFIT from theta23-harmonic-label/t3_question.py (not copied, neither script is run).
Context declaration: no cycle projector; plain linear algebra.  Deterministic (seed 20261023).
Exit 0 iff every validation check passes.
"""
import ast, math, sys
from pathlib import Path
import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
DEG = 180 / np.pi
rng = np.random.default_rng(20261023)
FAIL = []


def load(path, names_f, names_a):
    tree = ast.parse(Path(path).read_text())
    keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names_f]
    keep += [n for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names_a for t in n.targets)]
    ns = {"np": np, "math": math}
    exec(compile(ast.Module(body=keep, type_ignores=[]), str(path), "exec"), ns)
    return ns


G = load(HERE / "fourth_direction_gate.py", ("R", "U4"), ())
T3 = load(HERE.parent / "theta23-harmonic-label" / "t3_question.py", (), ("D2R", "NUFIT"))
U4, NUFIT = G["U4"], T3["NUFIT"]


def check(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAIL.append(name)


def angles_from_u4(ae, am, at, sgn):
    """|U_e4|^2,|U_mu4|^2,|U_tau4|^2 (arrays) + signs (n,3) -> t14,t24,t34 (radians, signed)."""
    s14 = np.sqrt(ae); c14 = np.sqrt(1 - ae)
    s24 = np.sqrt(am) / c14; c24 = np.sqrt(1 - s24**2)
    s34 = np.sqrt(at) / (c14 * c24)
    return np.arcsin(s14) * sgn[:, 0], np.arcsin(s24) * sgn[:, 1], np.arcsin(s34) * sgn[:, 2]


def Rb(i, j, th):
    """batched real rotations (n,4,4); same convention as the gate's R (phase 0)."""
    th = np.atleast_1d(th); m = np.tile(np.eye(4), (len(th), 1, 1))
    c, s = np.cos(th), np.sin(th)
    m[:, i, i] = c; m[:, j, j] = c; m[:, i, j] = s; m[:, j, i] = -s
    return m


def U4b(t12, t13, t23, t14, t24, t34, d13deg):
    sg = 1.0 if d13deg == 0 else -1.0
    R13 = Rb(0, 2, t13); R13[:, 0, 2] *= sg; R13[:, 2, 0] *= sg
    return Rb(2, 3, t34) @ Rb(1, 3, t24) @ Rb(0, 3, t14) @ Rb(1, 2, t23) @ R13 @ Rb(0, 1, t12)


print("# T4 question: fourth direction, PART A exact algebra / PART B consistency check")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

# ---------------------------------------------------------------- validation of the batched builder
print("\nPART 0  validation (before any novel number)")
a = rng.uniform(0, 1.5, 3); b = rng.uniform(0, .4, 3)
Ug = U4(a[0], a[1], a[2], b[0], b[1], b[2], 0.0, 0.0, 0.0).real
Ub = U4b(np.array([a[0]]), np.array([a[1]]), np.array([a[2]]), np.array([b[0]]), np.array([b[1]]), np.array([b[2]]), 0)[0]
check("batched real builder = gate's U4 (delta13 = 0)", np.abs(Ug - Ub).max() < 1e-14, f"{np.abs(Ug - Ub).max():.1e}")
Ug = U4(a[0], a[1], a[2], b[0], b[1], b[2], np.pi, 0.0, 0.0).real
Ub = U4b(np.array([a[0]]), np.array([a[1]]), np.array([a[2]]), np.array([b[0]]), np.array([b[1]]), np.array([b[2]]), 180)[0]
check("batched real builder = gate's U4 (delta13 = 180)", np.abs(Ug - Ub).max() < 1e-14, f"{np.abs(Ug - Ub).max():.1e}")

ME2 = np.array([0.51099895**2, 105.6583755**2, 1776.86**2]); ME2 = ME2 / ME2[2]   # charged-lepton m^2 in units of m_tau^2 (x is in the same unit)
M1, MB = 0.03, 0.05                                                # eV^2, arbitrary constants (drop out of the cosine)


def Hnu(U, t, d, m4):
    """4D H_nu(t) = m1 P1 + mbar P_E + (d/2)(n3 n3^T - n2 n2^T) + m4 P4, columns of U rotated in E."""
    c, s = np.cos(t), np.sin(t)
    v = lambda k: U[:, k]
    v2, v3 = c * v(1) - s * v(2), s * v(1) + c * v(2)
    return (M1 * np.outer(v(0), v(0)) + MB * (np.outer(v2, v2) + np.outer(v3, v3))
            + d / 2 * (np.outer(v3, v3) - np.outer(v2, v2)) + m4 * np.outer(v(3), v(3)))


def dsplit(order, dm21, dm3l):
    """d = m3^2 - m2^2 in eV^2 from the NUFIT row (dm21 in 1e-5 eV^2, dm3l in 1e-3 eV^2; NO: dm31 - dm21, IO: dm32)."""
    return dm3l * 1e-3 - dm21 * 1e-5 if order == "NO" else dm3l * 1e-3


def sample_U(t12, t13, t23, dl, scale=1.0):
    t14, t24, t34 = (rng.uniform(-.35, .35, 1) * scale for _ in range(3))
    return U4b(np.array([t12]), np.array([t13]), np.array([t23]), t14, t24, t34, dl)[0]


# ---------------------------------------------------------------- PART A
print("\nPART A  exact 4D algebra")
A1 = A2a = A2b = 0.0
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
    for dd in (0, 180):
        for _ in range(200):
            U = sample_U(t12 / DEG, t13 / DEG, t23 / DEG, dd)
            PE = U[:, 1:3] @ U[:, 1:3].T; Q4 = np.outer(U[:, 3], U[:, 3])
            A1 = max(A1, np.abs(PE @ Q4 @ PE).max())
            t = rng.uniform(0, np.pi)
            Ur = U.copy(); c, s = np.cos(t), np.sin(t)
            Ur[:, 1], Ur[:, 2] = c * U[:, 1] - s * U[:, 2], s * U[:, 1] + c * U[:, 2]
            A2a = max(A2a, np.abs(Ur[:, 3] - U[:, 3]).max(), np.abs(Ur[:, 0] - U[:, 0]).max())
            s23 = np.array([U[3, 1], U[3, 2]]); s23r = np.array([Ur[3, 1], Ur[3, 2]])
            Rm = np.array([[c, -s], [s, c]]); A2b = max(A2b, np.abs(s23r - Rm @ s23).max())
check("A1  P_E Q4 P_E = 0 (4 variants x 2 delta x 200 draws)", A1 < 1e-15, f"max {A1:.1e}")
check("A2  fourth column and column 1 unchanged under cols 2-3 rotation", A2a < 1e-15, f"max {A2a:.1e}")
check("A2  (U_s2,U_s3) rotates by R(t)", A2b < 1e-15, f"max {A2b:.1e}")
lab, order, t12, t13, t23, dl, dm21, dm3l, w3 = NUFIT[0]
U = sample_U(t12 / DEG, t13 / DEG, t23 / DEG, 0)
N = U[:3, :4]
print(f"   label-level theta23 = atan(|N_mu3|/|N_tau3|) vs t (one draw, NO IC19 d=0, data theta23 {t23}):")
for t in (0, 15, 30, 45, 90):
    c, s = np.cos(t / DEG), np.sin(t / DEG); n3 = s * N[:, 1] + c * N[:, 2]
    print(f"      t = {t:3d} deg: theta23 label = {np.degrees(np.arctan2(abs(n3[1]), abs(n3[2]))):7.3f}, "
          f"U_s2 = {c*U[3,1]-s*U[3,2]:+.5f}, U_s3 = {s*U[3,1]+c*U[3,2]:+.5f}")

# A3 / C1 / C4 / C5
print("\n   A3 + C1  Tr(H_e(4) H_nu(t)) = const - (d/2) Amp cos 2(t + psi0)  [sign: rotation convention nu2(t) = c nu2 - s nu3]")
tgrid = np.arange(64) * np.pi / 64
dC1 = 0.0; noC4 = 0.0
rows = []
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
    d = 1.0   # the identity is d-independent; d = 1 keeps the cosine well above the rounding floor (the physical d ~ 2.5e-3 eV^2 enters PART B only)
    for dd in (0, 180):
        U = sample_U(t12 / DEG, t13 / DEG, t23 / DEG, dd)
        s = np.array([U[3, 1], U[3, 2]])
        for xr in (0.0, 0.1, 1.0, 10.0):
            x = xr; He = np.diag([*ME2, x])
            h = U[:, 1:3].T @ He @ U[:, 1:3]
            D = h[0, 0] - h[1, 1]; Amp = math.hypot(D, 2 * h[0, 1]); psi0 = 0.5 * math.atan2(2 * h[0, 1], D)
            F = np.array([np.trace(He @ Hnu(U, t, d, 1.0)) for t in tgrid])
            pred = F.mean() - (d / 2) * Amp * np.cos(2 * (tgrid + psi0))
            dC1 = max(dC1, np.abs(F - pred).max() / (abs(d) / 2 * Amp))
            fk = np.fft.rfft(F) / len(F)
            noC4 = max(noC4, np.abs(fk[2:]).max() / np.abs(fk[1]))
            if dd == 0 and lab == "NO IC19":
                rows.append((xr, math.degrees(psi0), Amp))
check("C1  single cosine: closed form (const, Amp, psi0) matches Tr(H_e H_nu(t)), relative residual", dC1 < 1e-12, f"max {dC1:.1e}")
check("C1  no cos 4t (nor higher) harmonic in the compression class", noC4 < 1e-12, f"max |harmonic>=2|/|harmonic 1| = {noC4:.1e}")
print("   psi0(x), Amp(x)/m_tau^2 for NO IC19 d=0 (one draw), x in units of m_tau^2:")
for xr, p, A_ in rows:
    print(f"      x = {xr:5.1f} m_tau^2: psi0 = {p:9.5f} deg, Amp = {A_:.6e} m_tau^2")
sz = []
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
    for dd in (0, 180):
        for _ in range(500):
            U = sample_U(t12 / DEG, t13 / DEG, t23 / DEG, dd); sz.append(U[3, 1]**2 + U[3, 2]**2)
print(f"   sterile content on E, |U_s2|^2+|U_s3|^2 over draws (|angles| < 0.35 rad): median {np.median(sz):.4f}, max {np.max(sz):.4f}")
# x-leverage across PrGlo17 box
lev = []
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT[:1]:
    for _ in range(2000):
        ae, am, at = rng.uniform(.011, .032), rng.uniform(.0016, .0051), rng.uniform(0, .071)
        sg = rng.choice([-1, 1], size=(1, 3))
        t14, t24, t34 = angles_from_u4(np.array([ae]), np.array([am]), np.array([at]), sg)
        U = U4b(np.array([t12 / DEG]), np.array([t13 / DEG]), np.array([t23 / DEG]), t14, t24, t34, 0)[0]
        ps = []
        for xr in (0.0, 10.0):
            He = np.diag([*ME2, xr]); h = U[:, 1:3].T @ He @ U[:, 1:3]
            ps.append(0.5 * math.atan2(2 * h[0, 1], h[0, 0] - h[1, 1]))
        lev.append(abs(ps[1] - ps[0]) * DEG)
print(f"   x-leverage over the PrGlo17 box (NO IC19 d=0, 2000 draws): |psi0(x=10 m_tau^2) - psi0(x=0)| median {np.median(lev):.3e} deg, 90% {np.percentile(lev, 90):.3e}, max {np.max(lev):.3e}")
# s = 0 : psi0 constant
U = U4b(*[np.array([v]) for v in (t12 / DEG, t13 / DEG, t23 / DEG, 0., 0., 0.)], 0)[0]
p = []
for xr in (0.0, 1.0, 10.0):
    He = np.diag([*ME2, xr]); h = U[:, 1:3].T @ He @ U[:, 1:3]; p.append(0.5 * math.atan2(2 * h[0, 1], h[0, 0] - h[1, 1]))
check("C1  s = 0 (no sterile content on E): psi0 independent of x", max(p) - min(p) < 1e-15, f"spread {max(p) - min(p):.1e}")
# generic s: psi0 moves with x unless s eigenvector of h0
U = sample_U(t12 / DEG, t13 / DEG, t23 / DEG, 0)
p = []
for xr in (0.0, 1.0, 10.0):
    He = np.diag([*ME2, xr]); h = U[:, 1:3].T @ He @ U[:, 1:3]; p.append(0.5 * math.atan2(2 * h[0, 1], h[0, 0] - h[1, 1]))
print(f"   generic s (one draw): psi0(x = 0, 1, 10 m_tau^2) = {[round(v * DEG, 6) for v in p]} deg")
h0 = U[:, 1:3].T @ np.diag([*ME2, 0.0]) @ U[:, 1:3]; s = U[3, 1:3]
w_, v_ = np.linalg.eigh(h0)
for k in range(2):
    sk = v_[:, k] * (s @ v_[:, k]); resid = []
    Uc = U.copy()
    # build s that is exactly an eigenvector of h0 (set U_s2,U_s3 by hand on a copy, 4D-unitarity not needed for this algebra test)
    Ue = U.copy(); Ue[3, 1:3] = 0.05 * v_[:, k]
    ps = []
    for xr in (0.0, 1.0, 10.0):
        He = np.diag([*ME2, xr]); h = Ue[:, 1:3].T @ He @ Ue[:, 1:3]
        ps.append(0.5 * math.atan2(2 * h[0, 1], h[0, 0] - h[1, 1]) % (np.pi / 2))
    print(f"   s = 0.05 * eigenvector {k} of h0 (algebra test): psi0 mod 90 deg at x = 0, 1, 10: spread {max(ps) - min(ps):.2e} rad")

print("\n   C2  words in P_1, P_4 are scalar on E (n = 3..6; n = 3 has no P_4)")
worst = 0.0
for n in (3, 4, 5, 6):
    for _ in range(100):
        Qm, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
        Ps = [np.outer(Qm[:, 0], Qm[:, 0].conj())]
        if n > 3:
            Ps.append(np.outer(Qm[:, n - 1], Qm[:, n - 1].conj()))
        PE = Qm[:, 1:3] @ Qm[:, 1:3].conj().T
        c0 = rng.normal(); p = c0 * np.eye(n)
        for _ in range(8):
            word = np.eye(n)
            for _ in range(rng.integers(1, 7)):
                word = word @ Ps[rng.integers(len(Ps))]
            p = p + rng.normal() * word
        worst = max(worst, np.abs(PE @ p @ PE - c0 * PE).max())
check("C2  P_E p(P_1,P_4) P_E = c0 P_E", worst < 1e-14, f"n = 3..6, 400 polynomials, max {worst:.1e}")

print("\n   C3  N -> N diag(1,R,1) keeps columns 1, 4 and P_E")
w1 = w2 = 0.0
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
    for dd in (0, 180):
        U = sample_U(t12 / DEG, t13 / DEG, t23 / DEG, dd); N = U[:3, :]
        t = rng.uniform(0, 2 * np.pi); c, s = np.cos(t), np.sin(t)
        Rm = np.eye(4); Rm[1:3, 1:3] = [[c, -s], [s, c]]
        N2 = N @ Rm
        w1 = max(w1, np.abs(N2[:, [0, 3]] - N[:, [0, 3]]).max())
        pr = lambda M: M[:, 1:3] @ np.linalg.inv(M[:, 1:3].T @ M[:, 1:3]) @ M[:, 1:3].T
        w2 = max(w2, np.abs(pr(N2) - pr(N)).max())
check("C3  columns 1 and 4 unchanged", w1 < 1e-14, f"max {w1:.1e}")
check("C3  active-space projector onto span(n2, n3) unchanged", w2 < 1e-14, f"max {w2:.1e}")

print("\n   C4  full-space functionals carry cos 4t (FFT of ||[H_e,S]||_F^2 and Tr(H_e S H_e S)), phase vs psi0")
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT[:2]:
    d = dsplit(order, dm21, dm3l)
    U = sample_U(t12 / DEG, t13 / DEG, t23 / DEG, 0)
    He = np.diag([*ME2, 1.0]); h = U[:, 1:3].T @ He @ U[:, 1:3]
    psi0 = 0.5 * math.atan2(2 * h[0, 1], h[0, 0] - h[1, 1])
    f1, f2 = [], []
    for t in tgrid:
        S = Hnu(U, t, d, 1.0); C = He @ S - S @ He
        f1.append(np.linalg.norm(C)**2); f2.append(np.trace(He @ S @ He @ S))
    for nm, f in (("||[H_e,S]||^2", f1), ("Tr(H_e S H_e S)", f2)):
        fk = np.fft.rfft(np.array(f)) / len(f)
        a2, a4 = 2 * abs(fk[1]), 2 * abs(fk[2])
        psi4 = -np.angle(fk[2]) / 4      # f ~ a4 cos(4t - arg) -> cos 4(t + psi4) with psi4 = -arg/4
        dpsi = ((psi4 - psi0 + np.pi / 4) % (np.pi / 2) - np.pi / 4) * DEG
        print(f"      {lab} {nm}: |cos 2t| {a2:.3e}, |cos 4t| {a4:.3e} (ratio {a4/a2:.3e}); cos 4t phase psi4 = {psi4*DEG:.4f} deg vs psi0 = {psi0*DEG:.4f} deg (diff mod 90: {dpsi:+.4f})")

print("\n   C5  random Hermitian eta (not a function of H_nu) compresses to E non-scalar, with its own frame")
for _ in range(3):
    Mz = rng.normal(size=(4, 4)); eta = (Mz + Mz.T) / 2
    U = sample_U(t12 / DEG, t13 / DEG, t23 / DEG, 0)
    he = U[:, 1:3].T @ eta @ U[:, 1:3]
    print(f"      h_eta = [[{he[0,0]:+.4f},{he[0,1]:+.4f}],[.,{he[1,1]:+.4f}]]: non-scalar (|D|+|off| = {abs(he[0,0]-he[1,1]) + 2*abs(he[0,1]):.3f}), "
          f"eigenframe angle {0.5*math.degrees(math.atan2(2*he[0,1], he[0,0]-he[1,1])):+.3f} deg from the (nu2, nu3) frame")

# ---------------------------------------------------------------- PART B
print("\nPART B  consistency check: Q_act = m4^2 P_E |u4><u4| P_E vs the eps-term; frame picked by P_E u4")
B2 = B3 = B3b = 0.0
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
    for dd in (0, 180):
        for _ in range(300):
            U = sample_U(t12 / DEG, t13 / DEG, t23 / DEG, dd); N = U[:3, :]; u4 = N[:, 3]
            B3 = max(B3, abs(N[:, 1] @ u4 + U[3, 1] * U[3, 3]), abs(N[:, 2] @ u4 + U[3, 2] * U[3, 3]))
            t = rng.uniform(0, np.pi); c, s = np.cos(t), np.sin(t)
            Nr = N.copy(); Nr[:, 1], Nr[:, 2] = c * N[:, 1] - s * N[:, 2], s * N[:, 1] + c * N[:, 2]
            B2 = max(B2, np.abs(np.abs(Nr[:, [0, 3]]) - np.abs(N[:, [0, 3]])).max())
            # U_s2 -> 0 rotation: P_E u4 parallel to n3
            ts = math.atan2(U[3, 1], U[3, 2]); c, s = np.cos(ts), np.sin(ts)
            n2 = c * N[:, 1] - s * N[:, 2]; n3 = s * N[:, 1] + c * N[:, 2]
            Ep = np.stack([n2, n3], 1); w = Ep @ np.linalg.solve(Ep.T @ Ep, Ep.T @ u4)
            B3b = max(B3b, np.linalg.norm(np.cross(w, n3)) / (np.linalg.norm(w) * np.linalg.norm(n3)))
check("B2  |N_a1|, |N_a4| invariant under the in-E rotation", B2 < 1e-14, f"max {B2:.1e}")
check("B3  <n_i|u4> = -U_si U_s4 (i = 2, 3, real case)", B3 < 1e-15, f"max {B3:.1e}")
check("B3  rotating to U_s2 = 0: P_E u4 parallel to n3 (sin of angle)", B3b < 1e-12, f"max {B3b:.1e}")

NMC = 200000; CH = 50000
box = [(.011, .032), (.0016, .0051), (0.0, .071)]
print(f"\n   null: {NMC} draws, |U_e4|^2 ~ U{box[0]}, |U_mu4|^2 ~ U{box[1]}, |U_tau4|^2 ~ U{box[2]}, random signs; theta23' from the picked frame vs random frame t ~ U[0, pi)")
print("   variant   d    m4^2  ratio ||Q_act||/||eps-term|| (5/50/95%)   |  theta23' in 3sig window: A3 (n3'||P_E u4) | A2 (n2'||P_E u4) | random frame |  dtheta12' (A3, med) dtheta13' (A3, med)  [deg]")
res = {}
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
    d = dsplit(order, dm21, dm3l)
    for dd in (0, 180):
        cnt = {"A3": 0, "A2": 0, "rand": 0}; ratios = {1.0: [], 1.7: []}; d12 = []; d13 = []
        for c0 in range(0, NMC, CH):
            n = CH
            ae = rng.uniform(*box[0], n); am = rng.uniform(*box[1], n); at = rng.uniform(*box[2], n)
            sg = rng.choice([-1.0, 1.0], size=(n, 3))
            t14, t24, t34 = angles_from_u4(ae, am, at, sg)
            U = U4b(np.full(n, t12 / DEG), np.full(n, t13 / DEG), np.full(n, t23 / DEG), t14, t24, t34, dd)
            N = U[:, :3, :]; n2 = N[:, :, 1]; n3 = N[:, :, 2]; u4 = N[:, :, 3]
            g11 = (n2 * n2).sum(1); g12 = (n2 * n3).sum(1); g22 = (n3 * n3).sum(1)
            b1 = (n2 * u4).sum(1); b2 = (n3 * u4).sum(1); det = g11 * g22 - g12**2
            ca = (g22 * b1 - g12 * b2) / det; cb = (-g12 * b1 + g11 * b2) / det      # w = ca n2 + cb n3
            w = ca[:, None] * n2 + cb[:, None] * n3
            eps = (d / 2) * (n3[:, :, None] * n3[:, None, :] - n2[:, :, None] * n2[:, None, :])
            epsn = np.linalg.norm(eps.reshape(n, -1), axis=1)
            for m4 in ratios:
                ratios[m4].append(m4 * (w * w).sum(1) / epsn * 1.0 / abs(1.0))
            def read(t):
                c, s = np.cos(t), np.sin(t)
                n2r = c[:, None] * n2 - s[:, None] * n3; n3r = s[:, None] * n2 + c[:, None] * n3
                return n2r, n3r
            for key, t in (("A3", np.arctan2(ca, cb)), ("A2", np.arctan2(-cb, ca)), ("rand", rng.uniform(0, np.pi, n))):
                n2r, n3r = read(t)
                th23 = np.degrees(np.arctan2(np.abs(n3r[:, 1]), np.abs(n3r[:, 2])))
                cnt[key] += np.sum((th23 >= w3[0]) & (th23 <= w3[1]))
                if key == "A3":
                    th12 = np.degrees(np.arctan2(np.abs(n2r[:, 0]), np.abs(n3r[:, 0] * 0 + N[:, 0, 0])))
                    d12.append(th12 - t12); d13.append(np.degrees(np.arcsin(np.minimum(np.abs(n3r[:, 0]), 1))) - t13)
        fr = {k: v / NMC for k, v in cnt.items()}; res[(lab, dd)] = fr
        rq = {m: np.percentile(np.concatenate(ratios[m]) * (1.0), [5, 50, 95]) for m in ratios}
        d12 = np.concatenate(d12); d13 = np.concatenate(d13)
        print(f"   {lab:8s} {dd:3d}  1.0   [{rq[1.0][0]:7.2f} {rq[1.0][1]:7.2f} {rq[1.0][2]:7.2f}]                   | {fr['A3']:.4f} | {fr['A2']:.4f} | {fr['rand']:.4f} | {np.median(d12):+8.3f} {np.median(d13):+8.3f}")
        print(f"   {'':8s} {'':3s}  1.7   [{rq[1.7][0]:7.2f} {rq[1.7][1]:7.2f} {rq[1.7][2]:7.2f}]")
print("\n   fraction ratios A3/random, A2/random per cell:")
alive = True
for k, fr in res.items():
    r3, r2 = fr["A3"] / max(fr["rand"], 1e-12), fr["A2"] / max(fr["rand"], 1e-12)
    print(f"      {k[0]:8s} d={k[1]:3d}: A3/rand {r3:6.3f}, A2/rand {r2:6.3f}")
    alive &= (r3 > 2 and r2 > 2)
print(f"   pre-registered threshold (> 2x random-frame fraction for both options in all cells): {'MET' if alive else 'NOT MET'}")

print("\n" + "=" * 78)
if FAIL:
    print("RUN FAILED validation:", FAIL); sys.exit(1)
print("RUN COMPLETE (validation passed).")
