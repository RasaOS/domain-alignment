#!/usr/bin/env python3
"""
validate-t2-question.py -- VALIDATOR (crew flavor-obstruction-lab, item #16): independent reproduction of
t2_question.py (calculator-3, item #15, R1-T2).

Own code; nothing imported from majorana_lib.py or t2_question.py. Comparison values are parsed from the
calculator's capture run-2026-10-23-t2.txt (printed precision), or quoted from its README.

Different route:
  * Angles and delta without Takagi: eigenvectors of m^dag m = U D^2 U^dag; delta from J (sign) and |U_tau1|^2
    (cosine; the calculator uses |U_mu1|^2); masses = sqrt of the eigenvalues.
  * PART 1: (i) frame-freedom dimensions by the closed forms sum n_k^2 (commutant of D^2) and sum n_k(n_k-1)/2
    (real orthogonal on degenerate, nonzero blocks), checked against a Kronecker-vectorized rank; (ii) the
    m_nu-allowed direction taken as the explicit real rotation U -> U R_pair(phi) (Majorana phases inside U), and
    the ANALYTIC law d theta/d phi (psi) = cos(psi/2) * d theta/d phi (0): the generator conjugated by the Majorana
    factor has real part cos(psi/2) of the psi = 0 generator. Ground truth: V R12(phi) = R23 R13 R12(th12+phi),
    so dth12/dphi(0) = 1 exactly on the solar pair.
  * PART 2: rho = min_D ||odd(D m D)||/||m|| by a vectorized 3-D phase grid (32^3) + Nelder-Mead polish of the best
    6 grid points; rho_min over (alpha21, alpha31) by a 24x24 grid + Nelder-Mead from the best 4 (calculator: BFGS
    multistart inside Nelder-Mead from 6 starts).
  * PART 3a: a DIFFERENT null distribution: isotropic Gaussian in the Frobenius metric on an explicit 6-real-dim
    basis of the odd space {O = O^T, S O* S = -O} (Im m_ee, Im m_mutau, m_mumu = -m_tautau*, m_emu = -m_etau*),
    in the seed's reflection basis, ||dm|| = rho_min ||m|| (same matching rule as the calculator). 2000 draws per
    pattern x delta-sign (16000 per cell), rng seed 11.
  * PART 3b: own bisection for the eta that reaches data theta23; signs at eta = +-1e-4.
  * PART 4: |m_ee| from the closed form |c12^2 c13^2 m1 + s12^2 c13^2 m2 e^{-i a21} + s13^2 m3 e^{-i(a31 - 2 delta)}|.
Inputs (shared by construction, relayed): NuFIT 6.0 central values per the paper-crew transcription; 3-sigma
theta23 ranges as quoted in theta23-rg-running/README.md; Sum <= 0.12 eV.
Run: files/venv/bin/python calculations/theta23-majorana-phase/validate-t2-question.py
"""
import os
import re
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
D2R = np.pi / 180
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


NUFIT = [("NO IC19", "NO", 33.68, 8.52, 48.5, 177, 7.49, 2.534, (41.0, 50.5)),
         ("NO IC24", "NO", 33.68, 8.56, 43.3, 212, 7.49, 2.513, (41.3, 49.9)),
         ("IO IC19", "IO", 33.68, 8.58, 48.6, 285, 7.49, -2.510, (41.4, 50.6)),
         ("IO IC24", "IO", 33.68, 8.59, 47.9, 274, 7.49, -2.484, (41.5, 49.8))]
PATTERNS = [(0.0, 0.0), (np.pi, 0.0), (0.0, np.pi), (np.pi, np.pi)]
ML_GRID = [0.0, 0.001, 0.005, 0.01, 0.02, 0.03, 0.05]
SW = [0, 2, 1]                                     # mu <-> tau swap as an index map


def masses(order, ml, dm21, dm3l):
    dm21, dm3l = dm21 * 1e-5, dm3l * 1e-3
    if order == "NO":
        return np.array([ml, np.sqrt(ml**2 + dm21), np.sqrt(ml**2 + dm3l)])
    m2 = np.sqrt(ml**2 - dm3l)
    return np.array([np.sqrt(m2**2 - dm21), m2, ml])


def pmns(t12, t13, t23, d, a21=0.0, a31=0.0):
    s12, c12, s13, c13, s23, c23 = np.sin(t12), np.cos(t12), np.sin(t13), np.cos(t13), np.sin(t23), np.cos(t23)
    e = np.exp(1j * d)
    V = np.array([[c12 * c13, s12 * c13, s13 / e],
                  [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
                  [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]])
    return V * np.exp(0.5j * np.array([0, a21, a31]))[None, :]


def mnu(U, m):
    return U.conj() @ np.diag(m) @ U.conj().T


def angles(M, order="NO"):
    w, V = np.linalg.eigh(M.conj().T @ M)
    idx = [0, 1, 2] if order == "NO" else [1, 2, 0]
    w, V = w[idx], V[:, idx]
    A = np.abs(V)
    t13 = np.arcsin(min(A[0, 2], 1.0)); t12 = np.arctan2(A[0, 1], A[0, 0]); t23 = np.arctan2(A[1, 2], A[2, 2])
    s12, c12, s23, c23, s13, c13 = np.sin(t12), np.cos(t12), np.sin(t23), np.cos(t23), np.sin(t13), np.cos(t13)
    J = np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0]))
    den = 2 * s12 * c12 * s23 * c23 * s13
    cd = (s12**2 * s23**2 + c12**2 * c23**2 * s13**2 - A[2, 0]**2) / den if den > 1e-14 else 1.0
    sd = J / (den / 2 * c13**2) if den > 1e-14 else 0.0
    return dict(th12=np.degrees(t12), th13=np.degrees(t13), th23=np.degrees(t23),
                delta=np.degrees(np.arctan2(sd, cd)) % 360, m=np.sqrt(np.clip(w, 0, None)))


def ang_dist(a, b):
    return abs((a - b + 180) % 360 - 180)


# ------------------------------------------------------------- rho (own minimiser)
I, Jx = np.triu_indices(3)
GN = 32
_g = np.linspace(-np.pi, np.pi, GN, endpoint=False)
GX = np.stack(np.meshgrid(_g, _g, _g, indexing="ij"), -1).reshape(-1, 3)


def odd2(M, X):
    """||odd(D M D)||_F^2 for phase vectors X (n,3); odd(M) = (M - S M* S)/2."""
    ph = X[:, :, None] + X[:, None, :]
    Mp = M[None] * np.exp(1j * ph)
    Ms = np.conj(Mp[:, SW][:, :, SW])
    return 0.25 * np.sum(np.abs(Mp - Ms) ** 2, axis=(1, 2))


def rho(M, npol=6, grid=GX, maxiter=1500):
    v = odd2(M, grid)
    best = None
    sc = np.linalg.norm(M) ** 2
    for k in np.argsort(v)[:npol]:
        r = minimize(lambda x: odd2(M, x[None])[0] / sc, grid[k], method="Nelder-Mead",
                     options=dict(xatol=1e-10, fatol=1e-16, maxiter=maxiter))
        if best is None or r.fun < best.fun:
            best = r
    return np.sqrt(max(best.fun, 0)), best.x


GC = GX[::7]                     # coarse grid for the outer alpha search


def rho_min_alpha(U_of, m):
    ag = np.linspace(-np.pi, np.pi, 24, endpoint=False)
    vals = []
    for a in ag:
        for b in ag:
            M_ = mnu(U_of(a, b), m)
            vals.append((np.sqrt(odd2(M_, GC).min()) / np.linalg.norm(M_), a, b))   # grid-only inner
    vals.sort()
    best = None
    for _, a, b in vals[:4]:
        r = minimize(lambda al: rho(mnu(U_of(*al), m), npol=1, grid=GC, maxiter=300)[0], [a, b], method="Nelder-Mead",
                     options=dict(xatol=1e-6, fatol=1e-10, maxiter=150))
        if best is None or r.fun < best.fun:
            best = r
    rfin, _ = rho(mnu(U_of(*best.x), m))
    return rfin, (best.x + np.pi) % (2 * np.pi) - np.pi


# ------------------------------------------------------------- capture parsing
CAP = open(os.path.join(HERE, "run-2026-10-23-t2.txt")).read().splitlines()
cap_p2, cap_p3a, cap_p3b = {}, {}, []
cur = None
for ln in CAP:
    m_ = re.match(r"\s+(NO|IO) (IC19|IC24): th23", ln)
    if m_:
        cur = f"{m_.group(1)} {m_.group(2)}"
    m_ = re.match(r"\s+(0\.\d{3})\s+(0\.\d{3})\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+\S+\s+([\d.]+)\s+([\d.]+)", ln)
    if m_ and cur:
        f = [float(x) for x in m_.groups()]
        cap_p2[(cur, f[0])] = dict(rows=f[2:6], rmin=f[6], rth=f[7], rd=f[8])
    m_ = re.match(r"\s+(NO|IO) (IC19|IC24) m_l ([\d.]+) rho ([\d.]+): P\(measured octant\) ([\d.]+)", ln)
    if m_:
        cap_p3a[(f"{m_.group(1)} {m_.group(2)}", float(m_.group(3)))] = (float(m_.group(4)), float(m_.group(5)))
    m_ = re.match(r"\s+(NO|IO) (IC19|IC24)\s+([\d.]+)\s+\((\d),(\d)\)\s+([+-]\d+)\s+([+-]\d)\s+([+-]\d)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)", ln)
    if m_:
        g = m_.groups()
        cap_p3b.append(dict(lab=f"{g[0]} {g[1]}", ml=float(g[2]), a=(int(g[3]), int(g[4])), d0=int(g[5]),
                            sp=int(g[6]), sm=int(g[7]), eta=None if g[8].startswith("none") else float(g[8]),
                            drift=None if g[11] == "-" else float(g[11])))
print(f"parsed capture: PART 2 rows {len(cap_p2)}, PART 3a cells {len(cap_p3a)}, PART 3b rows {len(cap_p3b)}")
check("capture parsed completely (28 / 12 / 96)", len(cap_p2) == 28 and len(cap_p3a) == 12 and len(cap_p3b) == 96)

# ============================================================= PART 1
print("\n" + "=" * 84)
print("PART 1: frame freedom and d theta / d phi along the m_nu-allowed direction (NO IC19, m_l = 0.01)")
print("=" * 84)
lab, order, t12, t13, t23, dl, dm21, dm3l, r3 = NUFIT[0]
mL = masses(order, 0.01, dm21, dm3l)


def kron_rank(D, kind):
    """real null dimension of G -> residual on u(3), G = i H with H Hermitian (9 real params), by SVD rank."""
    basis = []
    for k in range(3):
        H = np.zeros((3, 3), complex); H[k, k] = 1; basis.append(1j * H)
    for k, l in ((0, 1), (0, 2), (1, 2)):
        H = np.zeros((3, 3), complex); H[k, l] = H[l, k] = 1; basis.append(1j * H)
        H = np.zeros((3, 3), complex); H[k, l] = 1j; H[l, k] = -1j; basis.append(1j * H)
    imgs = []
    for G in basis:
        L = (G @ D @ D - D @ D @ G) if kind == "H" else (G.T @ D + D @ G)
        imgs.append(np.concatenate([L.real.ravel(), L.imag.ravel()]))
    sv = np.linalg.svd(np.array(imgs).T, compute_uv=False)
    return 9 - int(np.sum(sv > 1e-10 * sv.max()))


for pair, pn in (((1, 2), "nu2-nu3"), ((0, 1), "nu1-nu2")):
    md = mL.copy(); md[pair[1]] = md[pair[0]]
    res = {}
    for kind, cf_l, cf_d in (("H", 3, 5), ("m", 0, 1)):
        nl, nd = kron_rank(np.diag(mL), kind), kron_rank(np.diag(md), kind)
        res[kind] = (nl, nd)
        print(f"  {pn} {'H_nu' if kind == 'H' else 'm_nu'}: null dim lifted {nl} (closed form {cf_l}), degenerate {nd} (closed form {cf_d})")
        check(f"  {pn} {kind} dimension counts match closed forms and capture", nl == cf_l and nd == cf_d)


def dth(pair, psi, h=1e-6):
    a = [0.0, 0.0, 0.0]; a[pair[1]] = psi
    U = pmns(t12 * D2R, t13 * D2R, t23 * D2R, dl * D2R, a[1], a[2])
    i, j = pair
    def R(phi):
        Rm = np.eye(3); Rm[i, i] = Rm[j, j] = np.cos(phi); Rm[i, j] = -np.sin(phi); Rm[j, i] = np.sin(phi)
        return Rm
    md = mL.copy(); md[j] = md[i]
    # angles of the rotated frame itself (m is invariant along this direction, so read the frame directly)
    def frame_angles(Uf):
        A = np.abs(Uf)
        return np.degrees([np.arctan2(A[0, 1], A[0, 0]), np.arcsin(A[0, 2]), np.arctan2(A[1, 2], A[2, 2])])
    inv = np.max(np.abs(mnu(U @ R(0.3), md) - mnu(U, md)))
    return (frame_angles(U @ R(h)) - frame_angles(U @ R(-h))) / (2 * h) * D2R, inv   # deg per deg


cap_p1 = {0: (0.1245, -0.5538, 0.8414), 90: (0.0834, -0.3711, 0.5950), 180: (-0.0065, 0.0290, -0.0000),
          270: (-0.0926, 0.4121, -0.5950)}
d0, inv0 = dth((1, 2), 0.0)
SG = np.sign(cap_p1[0][2] / d0[2])   # generator orientation is arbitrary (calculator: SVD null vector); align to it
print(f"  generator orientation relative to the calculator's: {SG:+.0f} (all derivatives below multiplied by it)")
d0 = SG * d0
print(f"  m_nu invariant along U -> U R23(phi) at degeneracy: max|dm| = {inv0:.1e}")
check("degenerate-pair real rotation leaves m_nu invariant (tol 1e-16 eV)", inv0 < 1e-16)
worst = 0.0
for psi_deg in (0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330):
    d, _ = dth((1, 2), psi_deg * D2R)
    d = SG * d
    law = np.cos(psi_deg * D2R / 2) * d0
    worst = max(worst, abs(d[2] - law[2]))      # the record's law is for dth23 only
    if psi_deg in cap_p1:
        c = np.array(cap_p1[psi_deg])
        print(f"  nu2-nu3 psi={psi_deg:3d}: (dth12,dth13,dth23) = ({d[0]:+.4f}, {d[1]:+.4f}, {d[2]:+.4f});"
              f" cos(psi/2) law ({law[0]:+.4f}, {law[1]:+.4f}, {law[2]:+.4f}); capture ({c[0]:+.4f}, {c[1]:+.4f}, {c[2]:+.4f})"
              f"; max|dev from capture| {np.max(np.abs(d - c)):.1e}")
print(f"  max |dth23 FD - 0.8414 cos(psi/2) law| over 12 psi values: {worst:.2e}"
      " (dth12, dth13 do NOT follow the law: the imaginary part of the generator moves them, e.g. dth13 at psi=180)")
dev_cap = max(np.max(np.abs(SG * dth((1, 2), p * D2R)[0] - np.array(c))) for p, c in cap_p1.items())
check("nu2-nu3 derivatives match the capture to its 4 dp (tol 6e-5) at psi = 0, 90, 180, 270", dev_cap < 6e-5)
ds, _ = dth((0, 1), 0.0)
ds = np.sign(ds[0]) * ds
print(f"  nu1-nu2 psi=0: |dth12/dphi| = {ds[0]:.10f} (ground truth 1: V R12(phi) = R23 R13 R12(th12+phi)); dth13, dth23 = {ds[1]:.1e}, {ds[2]:.1e}")
check("solar ground truth dth12/dphi = 1 (tol 1e-8)", abs(ds[0] - 1) < 1e-8 and abs(ds[1]) < 1e-8 and abs(ds[2]) < 1e-8)
dS = max(abs(np.sign(dth((0, 1), 0.0)[0][0]) * dth((0, 1), p * D2R)[0][0] - np.cos(p * D2R / 2) * ds[0]) for p in range(0, 360, 30))
print(f"  nu1-nu2: max |FD - cos(psi/2) law| = {dS:.1e}")
check("cos(psi/2) law holds for dth23 (nu2-nu3) and dth12 (nu1-nu2) (tol 1e-8)", worst < 1e-8 and dS < 1e-8)

print("\n  reflection seed (th23 45, delta +90, data th12/th13), degenerate pair, frame U R_pair(phi), phi in [0,pi], 181 pts:")
cap_refl = {((1, 2), 0, 0): (42.17, 8.520, 33.260), ((1, 2), 1, 0): (0.0, 0.067, 34.617),
            ((1, 2), 0, 1): (0.0, 0.067, 34.617), ((1, 2), 1, 1): (42.17, 8.520, 33.260)}
okr = True
for (pair, a, b), (cdev, c13lo, c13hi) in cap_refl.items():
    U = pmns(t12 * D2R, t13 * D2R, 45 * D2R, 90 * D2R, a * np.pi, b * np.pi)
    i, j = pair
    devs, t13s = [], []
    for phi in np.linspace(0, np.pi, 181):
        Rm = np.eye(3); Rm[i, i] = Rm[j, j] = np.cos(phi); Rm[i, j] = -np.sin(phi); Rm[j, i] = np.sin(phi)
        A = np.abs(U @ Rm)
        devs.append(abs(np.degrees(np.arctan2(A[1, 2], A[2, 2])) - 45)); t13s.append(np.degrees(np.arcsin(A[0, 2])))
    print(f"    ({a},{b}): max|th23-45| = {max(devs):.3e}  th13 {min(t13s):.3f}-{max(t13s):.3f}   (capture {cdev}, {c13lo}-{c13hi})")
    okr &= abs(max(devs) - cdev) < 6e-3 and abs(min(t13s) - c13lo) < 6e-4 and abs(max(t13s) - c13hi) < 6e-4
check("reflection-seed scan matches capture (dev to 0.01 deg printed, th13 range to 3 dp)", okr)

# ============================================================= PART 2
print("\n" + "=" * 84)
print("PART 2: rho = min_D ||odd(DmD)||/||m||: trivial patterns (all m_l), rho_min over alpha and rho_th23/rho_delta (m_l 0, 0.01, 0.03)")
print("=" * 84)
gen = np.random.default_rng(3)
Z = gen.normal(size=(3, 3)) + 1j * gen.normal(size=(3, 3)); Z = Z + Z.T
a_, b_ = gen.normal(size=2); r_, s_ = gen.normal(size=2) + 1j * gen.normal(size=2)
Bm = np.array([[a_, r_, np.conj(r_)], [r_, s_, b_], [np.conj(r_), b_, np.conj(s_)]])
Br = np.diag(np.exp(1j * gen.uniform(-np.pi, np.pi, 3))) @ Bm @ np.diag(np.exp(1j * gen.uniform(-np.pi, np.pi, 3)))
Dh = np.exp(1j * gen.uniform(-np.pi, np.pi, 3)); Br = np.diag(Dh) @ Bm @ np.diag(Dh)
print(f"  ground truth: rho(rephased BMV) = {rho(Br)[0]:.1e} (expect 0); rho(generic) = {rho(Z)[0]:.4f} (> 0)")
check("rho = 0 on a rephased BMV matrix (tol 1e-7)", rho(Br)[0] < 1e-7)
worst_rows, worst_min, lower = 0.0, 0.0, []
REQ = {}
for lab, order, t12, t13, t23, dl, dm21, dm3l, r3 in NUFIT:
    dnear = 90 if ang_dist(dl, 90) < ang_dist(dl, 270) else 270
    for ml in ML_GRID:
        m = masses(order, ml, dm21, dm3l)
        rows = [rho(mnu(pmns(t12 * D2R, t13 * D2R, t23 * D2R, dl * D2R, a, b), m))[0] for a, b in PATTERNS]
        c = cap_p2[(lab, ml)]
        worst_rows = max(worst_rows, max(abs(x - y) for x, y in zip(rows, c["rows"])))
        if ml in (0.0, 0.01, 0.03):
            rm, ast = rho_min_alpha(lambda a, b: pmns(t12 * D2R, t13 * D2R, t23 * D2R, dl * D2R, a, b), m)
            rth = min(rho(mnu(pmns(t12 * D2R, t13 * D2R, t23 * D2R, dnear * D2R, a, b), m))[0] for a, b in PATTERNS)
            rd = min(rho(mnu(pmns(t12 * D2R, t13 * D2R, 45 * D2R, dl * D2R, a, b), m))[0] for a, b in PATTERNS)
            REQ[(lab, ml)] = rm
            dmin = rm - c["rmin"]
            worst_min = max(worst_min, abs(dmin), abs(rth - c["rth"]), abs(rd - c["rd"]))
            if dmin < -1e-4:
                lower.append((lab, ml, rm, c["rmin"]))
            print(f"  {lab} m_l {ml:5.3f} Sum {m.sum():.3f}: rows " + " ".join(f"{x:.4f}" for x in rows) +
                  f" | rho_min {rm:.4f} (capture {c['rmin']:.4f}) a*/pi ({ast[0]/np.pi:+.3f},{ast[1]/np.pi:+.3f})"
                  f" | rho_th23 {rth:.4f} ({c['rth']:.4f}) rho_delta {rd:.4f} ({c['rd']:.4f})")
print(f"  max |rows - capture| over 4 variants x 7 m_l x 4 patterns: {worst_rows:.1e};"
      f" max |rho_min, rho_th23, rho_delta - capture| (12 cells): {worst_min:.1e}")
check("trivial-pattern rho rows match capture (tol 1.5e-4: printed 4 dp + minimiser)", worst_rows < 1.5e-4)
check("rho_min, rho_th23, rho_delta match capture (tol 1.5e-4)", worst_min < 1.5e-4)
print(f"  cells where my rho_min is lower than the capture's by > 1e-4: {lower if lower else 'none'}")

# ============================================================= PART 3a
print("\n" + "=" * 84)
print("PART 3a: null with a different distribution (isotropic in Frobenius on the 6-dim odd space), matched norm")
print("=" * 84)
rng = np.random.default_rng(11)


def odd_basis():
    B = []
    E = np.zeros((3, 3), complex); E[0, 0] = 1j; B.append(E)
    E = np.zeros((3, 3), complex); E[1, 2] = E[2, 1] = 1j; B.append(E)
    for z in (1, 1j):
        E = np.zeros((3, 3), complex); E[1, 1] = z; E[2, 2] = -np.conj(z); B.append(E)
        E = np.zeros((3, 3), complex); E[0, 1] = E[1, 0] = z; E[0, 2] = E[2, 0] = -np.conj(z); B.append(E)
    return [b / np.linalg.norm(b) for b in B]


OB = odd_basis()
oddchk = max(np.max(np.abs(b + b[SW][:, SW].conj())) for b in OB)
gram = np.array([[np.real(np.vdot(x, y)) for y in OB] for x in OB])
print(f"  odd basis: max|O + S O* S| = {oddchk:.1e}; Gram - 1 = {np.max(np.abs(gram - np.eye(6))):.1e}")
check("odd basis is odd and orthonormal (tol 1e-15)", oddchk < 1e-15 and np.max(np.abs(gram - np.eye(6))) < 1e-15)
N3 = 2000
devs3 = []
for lab, order, t12, t13, t23, dl, dm21, dm3l, r3 in NUFIT:
    upper = t23 > 45
    for ml in (0.0, 0.01, 0.03):
        m = masses(order, ml, dm21, dm3l)
        rq = REQ[(lab, ml)]
        o = i3 = cs = n = 0
        for a, b in PATTERNS:
            for sg in (1, -1):
                M0 = mnu(pmns(t12 * D2R, t13 * D2R, 45 * D2R, sg * 90 * D2R, a, b), m)
                r0, x = rho(M0)
                Mr = np.diag(np.exp(1j * x)) @ M0 @ np.diag(np.exp(1j * x))
                for _ in range(N3):
                    c = rng.normal(size=6)
                    O = sum(ci * bi for ci, bi in zip(c, OB))
                    O *= rq * np.linalg.norm(Mr) / np.linalg.norm(O)
                    an = angles(Mr + O, order)
                    o += (an["th23"] > 45) == upper
                    i3 += r3[0] <= an["th23"] <= r3[1]
                    cs += np.sign(np.cos(an["delta"] * D2R)) == np.sign(np.cos(dl * D2R))
                    n += 1
        P = o / n
        cr, cp = cap_p3a[(lab, ml)]
        devs3.append(abs(P - 0.5))
        print(f"  {lab} m_l {ml:.2f} rho {rq:.4f} (capture {cr:.4f}): P(octant) {P:.3f} (capture {cp:.3f}) |"
              f" P(in 3sig) {i3/n:.3f} | P(sign cos delta = data) {cs/n:.3f}")
se = np.sqrt(0.25 / (8 * N3))
print(f"  max |P(octant) - 0.5| over 12 cells = {max(devs3):.3f} (binomial s.e. {se:.4f} per cell)")
check("P(measured octant) at chance in all 12 cells under the alternative null (|P-0.5| < 4 s.e.)", max(devs3) < 4 * se)

# ============================================================= PART 3b
print("\n" + "=" * 84)
print("PART 3b: tau-Yukawa probe m -> E m E, E = diag(1,1,e^-eta): signs at eta = +-1e-4, eta to data th23, drift")
print("=" * 84)
mis_sign, mis_eta, mis_drift, nrow = 0, 0.0, 0.0, 0
rule_ok = True
summ = {}
for row in cap_p3b:
    lab, ml, (a, b), d0 = row["lab"], row["ml"], row["a"], row["d0"]
    var = [v for v in NUFIT if v[0] == lab][0]
    _, order, t12, t13, t23, dl, dm21, dm3l, r3 = var
    m = masses(order, ml, dm21, dm3l)
    M0 = mnu(pmns(t12 * D2R, t13 * D2R, 45 * D2R, d0 * D2R, a * np.pi, b * np.pi), m)
    th = lambda eta: angles(np.diag([1, 1, np.exp(-eta)]) @ M0 @ np.diag([1, 1, np.exp(-eta)]), order)["th23"]
    sp, sm = int(np.sign(th(1e-4) - 45)), int(np.sign(th(-1e-4) - 45))
    rule = (1 if order == "NO" else -1)
    rule_ok &= (sp == rule and sm == -rule)
    mis_sign += (sp != row["sp"]) or (sm != row["sm"])
    es = 1.0 if np.sign(t23 - 45) == sp else -1.0          # eta > 0 moves th23 by sign sp
    g = lambda e: th(es * e) - t23
    grid = np.logspace(-4, 0.5, 400)
    vals = np.array([g(e) for e in grid])
    k = np.where(np.sign(vals[:-1]) != np.sign(vals[1:]))[0]
    eta = None
    if len(k):
        lo, hi = grid[k[0]], grid[k[0] + 1]
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if np.sign(g(mid)) == np.sign(g(lo)) else (lo, mid)
        eta = es * 0.5 * (lo + hi)
    if (eta is None) != (row["eta"] is None):
        mis_eta = np.inf
    elif eta is not None:
        mis_eta = max(mis_eta, abs(eta - row["eta"]))
        mm = angles(np.diag([1, 1, np.exp(-eta)]) @ M0 @ np.diag([1, 1, np.exp(-eta)]), order)["m"]
        r0 = (m[1]**2 - m[0]**2) / abs(m[2]**2 - m[1]**2)
        dr = (mm[1]**2 - mm[0]**2) / abs(mm[2]**2 - mm[1]**2) / r0 - 1
        mis_drift = max(mis_drift, abs(dr - row["drift"]))
        key = lab if order == "NO" else "IO"
        lo_, hi_, dlo, dhi = summ.get(key, (np.inf, 0, np.inf, -np.inf))
        summ[key] = (min(lo_, abs(eta)), max(hi_, abs(eta)), min(dlo, dr), max(dhi, dr))
    nrow += 1
print(f"  {nrow} rows: sign mismatches vs capture {mis_sign}; sign(th23-45) = sign(eta) sign(Dm2_atm) at every row: {rule_ok}")
print(f"  max |eta - capture| = {mis_eta:.1e} (capture printed to 4 dp); max |drift - capture| = {mis_drift:.1e} (3 dp)")
for k_, (lo_, hi_, dlo, dhi) in summ.items():
    print(f"    {k_}: |eta| {lo_:.3f}-{hi_:.3f}, drift of dm21/|dm_atm| {dlo:+.2f} .. {dhi:+.2f} (factor {1+dlo:.1f}-{1+dhi:.1f})")
check("probe signs and sign rule reproduce at all 96 rows", mis_sign == 0 and rule_ok)
check("eta to data th23 matches capture (tol 6e-5) and drift (tol 6e-4)", mis_eta < 6e-5 and mis_drift < 6e-4)

# ============================================================= PART 4
print("\n" + "=" * 84)
print("PART 4: |m_ee| closed form vs matrix element, m_l = 0, th23 45, delta 90")
print("=" * 84)
for lab, order, t12, t13, t23, dl, dm21, dm3l, r3 in (NUFIT[0], NUFIT[2]):
    m = masses(order, 0.0, dm21, dm3l)
    c12, s12, c13, s13 = np.cos(t12 * D2R), np.sin(t12 * D2R), np.cos(t13 * D2R), np.sin(t13 * D2R)
    cf = [abs(c12**2 * c13**2 * m[0] + s12**2 * c13**2 * m[1] * np.exp(-1j * a) + s13**2 * m[2] * np.exp(-1j * (b - np.pi)))
          for a, b in PATTERNS]
    me = [abs(mnu(pmns(t12 * D2R, t13 * D2R, 45 * D2R, 90 * D2R, a, b), m)[0, 0]) for a, b in PATTERNS]
    print(f"  {lab}: closed form " + " ".join(f"{x:.5f}" for x in cf) + " | matrix " + " ".join(f"{x:.5f}" for x in me))
    capv = {"NO IC19": (0.00150, 0.00371), "IO IC19": (0.0485, 0.0184)}[lab]
    print(f"    distinct values {sorted(set(np.round(me, 5)))}; capture/README set {capv}")
    check(f"  {lab} closed form == matrix element (tol 1e-15) and the README set (tol 6e-6 / 6e-5)",
          max(abs(x - y) for x, y in zip(cf, me)) < 1e-15 and
          all(min(abs(v - x) for x in me) < (6e-6 if order == "NO" else 6e-5) for v in capv))

print("\n" + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
