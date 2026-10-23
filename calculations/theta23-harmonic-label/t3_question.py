#!/usr/bin/env python3
"""
theta23-harmonic-label — T3 QUESTION (R1-T3, candidate D3, item #19).

Question, null and refutation: README.md "T3 question — written before the run"
(commit 285a9a8).  Spec: files/R1-plan.md "T3 question spec (manager ruling)".

Labels on FLAVOR states (e, mu, tau).  Q = diag(q_e, q_mu, q_tau) in the flavor
basis, one of
  linear  Phi = diag(0, n_mu, n_tau)                       (n_e = 0)
  C       cos(2 pi Phi / N),   S  sin(2 pi Phi / N)          (Hermitian parts of W)
E = span(nu2, nu3) of the data U (real: delta in {0, 180}).  Q_E = P_E Q P_E as a
real 2x2 in the (nu2, nu3) basis; its eigenframe is the eps-frame rotated by chi,
chi in (-45, 45].  Reading A: implied PDG angles of U with columns 2,3 rotated by
chi.  Reading B: theta23 free, solved from the alignment condition itself.
Solar pair (R2a): the same with E = span(nu1, nu2).

Context declaration (calculations/README.md D360 rule): the cycle N is a scanned
free input (N = 2..60) with its own Z_N; no N is privileged and Z_360 is not used.

Deterministic.  Exit 0 iff every validation check passes.
"""
import sys
import math
from fractions import Fraction
import numpy as np
import scipy

D2R = np.pi / 180
TOL = 1e-12
FAILS = []


def check(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAILS.append(name)


# NuFIT 6.0 central values as relayed in theta23-majorana-phase/t2_question.py:34-40
# (paper-crew transcription; dm21 1e-5 eV^2, dm3l 1e-3 eV^2, dm3l = dm31 NO / dm32 IO)
NUFIT = [
    # label,    ord,  th12,  th13, th23, delta, dm21, dm3l,   3-sigma th23
    ("NO IC19", "NO", 33.68, 8.52, 48.5, 177, 7.49, 2.534, (41.0, 50.5)),
    ("NO IC24", "NO", 33.68, 8.56, 43.3, 212, 7.49, 2.513, (41.3, 49.9)),
    ("IO IC19", "IO", 33.68, 8.58, 48.6, 285, 7.49, -2.510, (41.4, 50.6)),
    ("IO IC24", "IO", 33.68, 8.59, 47.9, 274, 7.49, -2.484, (41.5, 49.8)),
]
ONE_SIGMA = {"NO IC19": (48.5 - 0.9, 48.5 + 0.7)}   # the only 1-sigma relayed (R1-plan.md)
# charged-lepton masses, MeV (PDG)
M_L = ("0.51099895", "105.6583755", "1776.86")
NMAX = 60


def pdg(t12, t13, t23, d=0.0):
    s12, c12 = np.sin(t12 * D2R), np.cos(t12 * D2R)
    s13, c13 = np.sin(t13 * D2R), np.cos(t13 * D2R)
    s23, c23 = np.sin(t23 * D2R), np.cos(t23 * D2R)
    e = np.exp(1j * d * D2R)
    R23 = np.array([[1, 0, 0], [0, c23, s23], [0, -s23, c23]], dtype=complex)
    U13 = np.array([[c13, 0, s13 / e], [0, 1, 0], [-s13 * e, 0, c13]], dtype=complex)
    R12 = np.array([[c12, s12, 0], [-s12, c12, 0], [0, 0, 1]], dtype=complex)
    return R23 @ U13 @ R12


def angles(U):
    A = np.abs(U)
    t13 = np.degrees(np.arcsin(A[0, 2]))
    t12 = np.degrees(np.arctan2(A[0, 1], A[0, 0]))
    t23 = np.degrees(np.arctan2(A[1, 2], A[2, 2]))
    return t12, t13, t23


def fold(chi):
    """eigenframe angle mod 90 deg into (-45, 45]."""
    chi = np.where(chi > 45, chi - 90, chi)
    return np.where(chi <= -45, chi + 90, chi)


def chi_of(q, U, i, j):
    """misalignment of P_E diag(q) P_E vs the (u_i, u_j) frame, degrees. q: (..., 3)."""
    ui, uj = U[:, i].real, U[:, j].real
    a = q @ (ui * ui)
    b = q @ (ui * uj)
    d = q @ (uj * uj)
    chi = 0.5 * np.degrees(np.arctan2(2 * b, a - d))
    inert = np.hypot(2 * b, a - d) < TOL * np.max(np.abs(q), axis=-1)
    return fold(chi), inert


def implied(U, chi, i, j):
    """PDG angles of U with columns i, j rotated by chi (vectorised in chi)."""
    c, s = np.cos(chi * D2R), np.sin(chi * D2R)
    A = np.abs(U.real)
    cols = {k: U[:, k].real for k in range(3)}
    new_i = c[:, None] * cols[i] + s[:, None] * cols[j]
    new_j = -s[:, None] * cols[i] + c[:, None] * cols[j]
    full = {k: np.broadcast_to(cols[k], new_i.shape) for k in range(3)}
    full[i], full[j] = new_i, new_j
    e1, e2, e3 = (np.abs(full[k]) for k in range(3))
    t13 = np.degrees(np.arcsin(np.clip(e3[:, 0], 0, 1)))
    t12 = np.degrees(np.arctan2(e2[:, 0], e1[:, 0]))
    t23 = np.degrees(np.arctan2(e3[:, 1], e3[:, 2]))
    return t12, t13, t23


def rstar(U, i, j):
    """closed-form alignment ratio (q_tau - q_e)/(q_mu - q_e) for the (i, j) pair."""
    U = U.real
    return -U[1, i] * U[1, j] / (U[2, i] * U[2, j])


def hB(t23, dmu, dtau, t12, t13, sig):
    """reading-B alignment function: dmu U_mu2 U_mu3 + dtau U_tau2 U_tau3 at theta23 (real U)."""
    s12, c12 = np.sin(t12 * D2R), np.cos(t12 * D2R)
    s13, c13 = np.sin(t13 * D2R), np.cos(t13 * D2R)
    s23, c23 = np.sin(t23 * D2R), np.cos(t23 * D2R)
    Um2 = c12 * c23 - sig * s12 * s13 * s23
    Um3 = s23 * c13
    Ut2 = -c12 * s23 - sig * s12 * s13 * c23
    Ut3 = c23 * c13
    return dmu * Um2 * Um3 + dtau * Ut2 * Ut3


def roots_B(dmu, dtau, t12, t13, sig, n=9001):
    """all theta23 in (0, 90) solving hB = 0, per direction (dmu, dtau); vectorised bisection."""
    g = np.linspace(0.005, 89.995, n)
    H = hB(g[None, :], dmu[:, None], dtau[:, None], t12, t13, sig)
    sc = np.nonzero(np.sign(H[:, :-1]) * np.sign(H[:, 1:]) < 0)
    row, col = sc
    lo, hi = g[col].copy(), g[col + 1].copy()
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        fm = hB(mid, dmu[row], dtau[row], t12, t13, sig)
        flo = hB(lo, dmu[row], dtau[row], t12, t13, sig)
        left = np.sign(fm) * np.sign(flo) <= 0
        hi = np.where(left, mid, hi)
        lo = np.where(left, lo, mid)
    return row, 0.5 * (lo + hi)


def nu_masses(order, ml, dm21, dm3l):
    if order == "NO":
        return np.array([ml, math.sqrt(ml**2 + dm21), math.sqrt(ml**2 + dm3l)])
    m2 = math.sqrt(ml**2 - dm3l)
    return np.array([math.sqrt(m2**2 - dm21), m2, ml])


def qmin(lo, hi, qmax=10**6):
    """smallest denominator of a rational in [lo, hi]."""
    if lo > hi:
        lo, hi = hi, lo
    for q in range(1, qmax):
        p = math.ceil(lo * q - 1e-15)
        if p / q <= hi:
            return q
    return qmax


print("# T3 question: harmonic-label Q on nu2-nu3 (flavor-state labels)")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

# =====================================================================================
print("\nPART 0  validation (ground truth before any novel number)")
U0 = pdg(33.68, 8.52, 48.5, 0.0)
rt = max(abs(a - b) for a, b in zip(angles(U0), (33.68, 8.52, 48.5)))
check("PDG round trip", rt < TOL, f"{rt:.1e} deg")
check("U unitary (delta = 177)", np.max(np.abs(pdg(33.68, 8.52, 48.5, 177).conj().T @ pdg(33.68, 8.52, 48.5, 177) - np.eye(3))) < TOL, "ok")

# eps-term frame = (nu2, nu3) for any masses, both orderings, m_lightest grid
worst = 0.0
for lab, order, t12, t13, t23, dl, dm21, dm3l, _ in NUFIT:
    for sig_d in (0.0, 180.0):
        U = pdg(t12, t13, t23, sig_d).real
        for ml in (0.0, 0.001, 0.01, 0.05):
            m = nu_masses(order, ml, dm21 * 1e-5, dm3l * 1e-3)
            Hn = U @ np.diag(m**2) @ U.T
            B = U[:, 1:3]
            eps = B.T @ Hn @ B
            eps = eps - np.trace(eps) / 2 * np.eye(2)
            worst = max(worst, abs(eps[0, 1]) / abs(eps[0, 0]))
check("eps-term eigenframe = (nu2, nu3), all variants, delta 0/180, m_l 0..0.05", worst < 1e-12, f"max |offdiag|/|diag| {worst:.1e}")

# analytic chi vs eigh chi on random q
rng = np.random.default_rng(20261023)
qs = rng.standard_normal((2000, 3))
chiA, _ = chi_of(qs, U0, 1, 2)
chiE = []
for q in qs:
    B = U0[:, 1:3].real
    M = B.T @ np.diag(q) @ B
    w, v = np.linalg.eigh(M)
    ang = [math.degrees(math.atan2(v[1, k], v[0, k])) for k in range(2)]
    ang = [((a + 45) % 90) - 45 for a in ang]
    chiE.append(min(ang, key=abs) if abs(abs(ang[0]) - 45) > 1e-9 else ang[0])
dchi = np.max(np.abs(((chiA - np.array(chiE)) + 45) % 90 - 45))
check("analytic chi = eigh chi (2000 random q)", dchi < 1e-9, f"{dchi:.1e} deg")

# at r*, chi = 0 and implied angles = data (both pairs)
for (i, j, lab) in ((1, 2, "nu2-nu3"), (0, 1, "nu1-nu2")):
    rs = rstar(U0, i, j)
    c, _ = chi_of(np.array([[0.0, 1.0, rs]]), U0, i, j)
    a = implied(U0, c, i, j)
    dev = max(abs(a[0][0] - 33.68), abs(a[1][0] - 8.52), abs(a[2][0] - 48.5))
    check(f"{lab}: chi(r*) = 0, implied = data", abs(c[0]) < 1e-10 and dev < 1e-10, f"chi {c[0]:.1e}, dev {dev:.1e}")

# implied() vs explicit matrix rotation
chis = rng.uniform(-45, 45, 50)
dv = 0.0
for ch in chis:
    R = np.eye(3)
    cc, ss = math.cos(ch * D2R), math.sin(ch * D2R)
    R[1, 1], R[2, 1], R[1, 2], R[2, 2] = cc, ss, -ss, cc      # new col1 = c u1 + s u2
    ex = angles(U0.real @ R)
    im = implied(U0, np.array([ch]), 1, 2)
    dv = max(dv, max(abs(ex[k] - im[k][0]) for k in range(3)))
check("implied() = explicit U R23(chi) angles", dv < 1e-10, f"{dv:.1e} deg")

# reading B: at the data r*, a root of hB sits at the data theta23
rs = rstar(U0, 1, 2)
row, rB = roots_B(np.array([1.0]), np.array([rs]), 33.68, 8.52, 1.0)
check("reading B recovers data theta23 at r*", np.min(np.abs(rB - 48.5)) < 1e-9, f"roots {np.round(rB, 9)}")

# =====================================================================================
print("\nPART 1  structural facts")
# F1: Phi = p(H_e), exact rationals
x = [Fraction(s) ** 2 for s in M_L]
okF1 = True
for lab3 in ((0, 1, 2), (0, 7, 3), (5, -2, 11), (0, 59, 1)):
    for a in range(3):
        val = sum(Fraction(lab3[b]) * math.prod((x[a] - x[c]) / (x[b] - x[c]) for c in range(3) if c != b)
                  for b in range(3))
        okF1 &= (val == lab3[a])
check("F1 Lagrange p(m_a^2) = n_a exactly (Fractions, 4 label sets)", okF1, "exact")
# float: p(H_e) as a matrix polynomial, masses in GeV
xf = np.array([float(s) / 1000 for s in M_L]) ** 2
He = np.diag(xf)
lab3 = np.array([0.0, 7.0, 3.0])
coef = np.polyfit(xf, lab3, 2)
P = coef[0] * He @ He + coef[1] * He + coef[2] * np.eye(3)
check("F1 float p(H_e) = Phi (labels 0,7,3; GeV units)", np.max(np.abs(P - np.diag(lab3))) < 1e-8, f"max err {np.max(np.abs(P - np.diag(lab3))):.1e}")
# F2: exact mu-tau plane is frame-degenerate
E0 = np.eye(3)[:, 1:3]
off = max(abs((E0.T @ np.diag(q) @ E0)[0, 1]) for q in rng.standard_normal((1000, 3)))
check("F2 P_E0 f(H_e) P_E0 diagonal in (e_mu, e_tau), 1000 random f", off == 0.0, f"max |offdiag| {off}")
g = np.linspace(1, 89, 177)
s13zero = np.max(np.abs(hB(g, 1.0, 1.0, 33.68, 0.0, 1.0)))
check("F2' at theta13 = 0, r = 1 aligns every theta23 (no selection without the tilt)", s13zero < 1e-15, f"max |h| {s13zero:.1e}")
rs0 = [rstar(pdg(33.68, 0.0, t, 0.0), 1, 2) for t in (30.0, 45.0, 48.5, 60.0)]
check("F2' r* = 1 for every theta23 at theta13 = 0", max(abs(r - 1) for r in rs0) < 1e-12, f"{[round(r, 15) for r in rs0]}")
# F3: sectors add nothing
okr = okW = True
for N in range(2, NMAX + 1):
    for m in [d for d in range(1, N + 1) if N % d == 0]:
        L = range(0, N, m)
        rv = {Fraction(b, a) for a in L for b in L if a != 0 and a != b}
        rk = {Fraction(b // m, a // m) for a in L for b in L if a != 0 and a != b}
        okr &= rv == rk
        wv = {(round(math.cos(2 * math.pi * n / N), 12), round(math.sin(2 * math.pi * n / N), 12)) for n in L}
        M = N // m
        wk = {(round(math.cos(2 * math.pi * k / M), 12), round(math.sin(2 * math.pi * k / M), 12)) for k in range(M)}
        okW &= wv == wk
check("F3 V_m labels give the same r set as Z_{N/m} labels, N <= 60", okr, "ok")
check("F3 W on V_m of Z_N = W on Z_{N/m}, N <= 60", okW, "ok")

if FAILS:
    print(f"\nVALIDATION FAILED: {FAILS}; no novel number quoted")
    sys.exit(1)
print("  -> validation passed; novel numbers follow")

# =====================================================================================
print("\nPART 2  alignment ratios r* (closed form) per variant")
print("   variant  delta   r*_23 (nu2-nu3)    r*_12 (nu1-nu2)    r*_13 (nu1-nu3)")
for lab, order, t12, t13, t23, dl, *_ in NUFIT:
    for dd in (0.0, 180.0):
        U = pdg(t12, t13, t23, dd)
        print(f"   {lab}  {dd:5.0f}   {rstar(U, 1, 2):+.10f}   {rstar(U, 0, 1):+.10f}   {rstar(U, 0, 2):+.10f}")
print("\n   data delta: a real r solves the complex alignment only if A/B is real,")
print("   A = U*_mu2 U_mu3, B = U*_tau2 U_tau3.  arg(A/B) mod 180 (0 = solvable):")
for lab, order, t12, t13, t23, dl, *_ in NUFIT:
    U = pdg(t12, t13, t23, dl)
    A = np.conj(U[1, 1]) * U[1, 2]
    B = np.conj(U[2, 1]) * U[2, 2]
    ph = (np.degrees(np.angle(A / B)) + 90) % 180 - 90
    print(f"   {lab}  delta {dl:3d}:  arg(A/B) = {ph:+.4f} deg   |Im(A/B)|/|A/B| = {abs(np.imag(A / B)) / abs(A / B):.4e}")

# =====================================================================================
print("\nPART 3  the all-assignments null (N = 2..60, n_mu != n_tau, residues 0..N-1)")


def assignments(sectors):
    rows = []
    for N in range(2, NMAX + 1):
        ms = [d for d in range(1, N + 1) if N % d == 0] if sectors else [1]
        for m in ms:
            L = np.arange(0, N, m)
            a, b = np.meshgrid(L, L, indexing="ij")
            sel = a != b
            k = sel.sum()
            rows.append(np.column_stack([np.full(k, N), np.full(k, m), a[sel], b[sel]]))
    return np.vstack(rows)


def qvec(T, kind):
    N, nm, nt = T[:, 0].astype(float), T[:, 2].astype(float), T[:, 3].astype(float)
    if kind == "linear":
        return np.column_stack([np.zeros_like(N), nm, nt])
    am, at = 2 * np.pi * nm / N, 2 * np.pi * nt / N
    if kind == "C":
        return np.column_stack([np.ones_like(N), np.cos(am), np.cos(at)])
    return np.column_stack([np.zeros_like(N), np.sin(am), np.sin(at)])


SETS = {"all labels": assignments(False), "all m|N sectors pooled": assignments(True)}
for nm_, T in SETS.items():
    print(f"   {nm_}: {len(T)} tuples")

summary = {}
for setname, T in SETS.items():
    print(f"\n  --- {setname} ---")
    print("   kind    variant  dl  inert  distinct-r |  A: octant  A: 3sig  A: 3sig&|dth13|<0.5 |  B: >=1 root  B: root in 3sig  B: nearest-45 root in octant")
    for kind in ("linear", "C", "S"):
        q = qvec(T, kind)
        dmu, dtau = q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]
        live = np.hypot(dmu, dtau) > 1e-12
        ang = np.round(np.mod(np.arctan2(dtau[live], dmu[live]), np.pi), 11)
        uniq, inv = np.unique(ang, return_inverse=True)     # distinct r values
        for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
            for dd in (0.0, 180.0):
                U = pdg(t12, t13, t23, dd)
                chi, inert = chi_of(q, U, 1, 2)
                inert |= ~live
                a12, a13, a23 = implied(U, chi, 1, 2)
                ok = ~inert
                upper = t23 > 45
                octA = np.mean(((a23 > 45) == upper)[ok])
                winA = (a23 >= w3[0]) & (a23 <= w3[1]) & ok
                winA13 = winA & (np.abs(a13 - t13) < 0.5)
                # reading B on distinct directions, mapped back to tuples
                row, rts = roots_B(np.cos(uniq), np.sin(uniq), t12, t13, 1.0 if dd == 0 else -1.0)
                has = np.zeros(len(uniq), bool)
                inw = np.zeros(len(uniq), bool)
                near = np.full(len(uniq), np.nan)
                has[row] = True
                inw[row[(rts >= w3[0]) & (rts <= w3[1])]] = True
                o = np.lexsort((np.abs(rts - 45), row))
                first = np.ones(len(o), bool)
                first[1:] = row[o][1:] != row[o][:-1]
                near[row[o][first]] = rts[o][first]
                hasT, inwT, nearT = has[inv], inw[inv], near[inv]
                octB = np.mean((nearT[hasT] > 45) == upper) if hasT.any() else float("nan")
                summary[(setname, kind, lab, dd)] = (np.mean(winA[ok]), octA, np.mean(inwT))
                print(f"   {kind:6s}  {lab}  {dd:3.0f}  {int(inert.sum()):5d}  {len(uniq):9d} |"
                      f"  {octA:9.4f}  {np.mean(winA[ok]):7.4f}  {np.mean(winA13[ok]):19.4f} |"
                      f"  {np.mean(hasT):11.4f}  {np.mean(inwT):15.4f}  {octB:12.4f}")

# =====================================================================================
print("\nPART 4  best assignments per variant (all labels, reading A, |theta23' - data|)")
T = SETS["all labels"]
for kind in ("linear", "C", "S"):
    q = qvec(T, kind)
    for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
        for dd in (0.0, 180.0):
            U = pdg(t12, t13, t23, dd)
            chi, inert = chi_of(q, U, 1, 2)
            a12, a13, a23 = implied(U, chi, 1, 2)
            err = np.where(inert, np.inf, np.abs(chi))
            best = np.argsort(err, kind="stable")[:3]
            txt = "; ".join(f"N={T[b,0]} (n_mu,n_tau)=({T[b,2]},{T[b,3]}) chi={chi[b]:+.4f} th23'={a23[b]:.3f} th13'={a13[b]:.3f} th12'={a12[b]:.3f}" for b in best)
            print(f"   {kind:6s} {lab} d={dd:3.0f}: {txt}")

# divisor-angle share for C, S: labels that divide N (reduced angle 360/d)
print("\n   divisor-angle share (C, S): n_mu | N and n_tau | N (n > 0)")
divs = (T[:, 2] > 0) & (T[:, 3] > 0) & (T[:, 0] % np.maximum(T[:, 2], 1) == 0) & (T[:, 0] % np.maximum(T[:, 3], 1) == 0)
print(f"   share among all tuples: {divs.mean():.4f}")
for kind in ("C", "S"):
    q = qvec(T, kind)
    for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
        for dd in (0.0, 180.0):
            U = pdg(t12, t13, t23, dd)
            chi, inert = chi_of(q, U, 1, 2)
            _, _, a23 = implied(U, chi, 1, 2)
            sel = (~inert) & (a23 >= w3[0]) & (a23 <= w3[1])
            print(f"   {kind} {lab} d={dd:3.0f}: 3sig hits {int(sel.sum())} tuples, divisor share among hits {divs[sel].mean() if sel.any() else float('nan'):.4f}")

# =====================================================================================
print("\nPART 5  small-denominator test on r* (linear labels)")


def r_interval(t12, t13, sig, lo, hi, readB):
    """r-interval mapping theta23 window [lo, hi]."""
    if readB:   # r = g(theta23) explicit
        tt = np.linspace(lo, hi, 2001)
        r = -hB(tt, 1.0, 0.0, t12, t13, sig) / hB(tt, 0.0, 1.0, t12, t13, sig)
        return r.min(), r.max(), bool(np.all(np.diff(r) > 0) or np.all(np.diff(r) < 0))
    return None


for readB in (True,):
    print("   reading B (r = g(theta23), theta23 the only free angle):")
    for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
        for dd in (0.0, 180.0):
            sig = 1.0 if dd == 0 else -1.0
            wins = [("3sig", w3)] + ([("1sig", ONE_SIGMA[lab])] if lab in ONE_SIGMA else [])
            for wn, (lo, hi) in wins:
                rlo, rhi, mono = r_interval(t12, t13, sig, lo, hi, True)
                qd = qmin(rlo, rhi)
                wl, wh = t23 - lo, hi - t23
                nulls = []
                for c in np.arange(40.0, 50.0 + 1e-9, 0.01):
                    a_, b_, _ = r_interval(t12, t13, sig, c - wl, c + wh, True)
                    nulls.append(qmin(a_, b_))
                nulls = np.array(nulls)
                pval = np.mean(nulls <= qd)
                print(f"   {lab} d={dd:3.0f} {wn}: r in [{rlo:.8f}, {rhi:.8f}] (monotone {mono}); q_min = {qd};"
                      f" null P(q_min <= data) = {pval:.4f} (median null q_min {int(np.median(nulls))})")

print("\n   reading A (data E, frame-label rotation): r-interval with theta23' in the 3sigma window, containing r*")
for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
    for dd in (0.0, 180.0):
        U = pdg(t12, t13, t23, dd)
        rs = rstar(U, 1, 2)
        rg = rs + np.linspace(-0.5, 0.5, 200001)
        q = np.column_stack([np.zeros_like(rg), np.ones_like(rg), rg])
        chi, _ = chi_of(q, U, 1, 2)
        _, a13, a23 = implied(U, chi, 1, 2)
        inw = (a23 >= w3[0]) & (a23 <= w3[1])
        k0 = np.argmin(np.abs(rg - rs))
        lo_ = k0
        while lo_ > 0 and inw[lo_ - 1]:
            lo_ -= 1
        hi_ = k0
        while hi_ < len(rg) - 1 and inw[hi_ + 1]:
            hi_ += 1
        edge = lo_ == 0 or hi_ == len(rg) - 1
        qd = qmin(rg[lo_], rg[hi_])
        # null: same-width windows centred on theta23' = c, c in [40, 50]; component around the
        # grid point where theta23' is closest to c (ties broken toward r*)
        wl, wh = t23 - w3[0], w3[1] - t23
        nulls = []
        for c in np.arange(40.0, 50.0 + 1e-9, 0.01):
            k = np.argmin(np.abs(a23 - c) + 1e-9 * np.abs(rg - rs))
            inc = (a23 >= c - wl) & (a23 <= c + wh)
            if not inc[k]:
                continue
            l_, h_ = k, k
            while l_ > 0 and inc[l_ - 1]:
                l_ -= 1
            while h_ < len(rg) - 1 and inc[h_ + 1]:
                h_ += 1
            nulls.append(qmin(rg[l_], rg[h_]))
        nulls = np.array(nulls)
        print(f"   {lab} d={dd:3.0f}: r* = {rs:.8f}; 3sig r-interval [{rg[lo_]:.6f}, {rg[hi_]:.6f}]{' (hits scan edge)' if edge else ''};"
              f" q_min = {qd}; null P(q_min <= data) = {np.mean(nulls <= qd):.4f} over {len(nulls)} centres (median {int(np.median(nulls))});"
              f" theta13' over it [{a13[lo_:hi_+1].min():.3f}, {a13[lo_:hi_+1].max():.3f}]")

# =====================================================================================
print("\nPART 6  solar pair (R2a): same Q on E = span(nu1, nu2), reading A")
print("   no theta12 window was relayed; |dth12| shares are descriptive only")
for kind in ("linear", "C", "S"):
    q = qvec(T, kind)
    for lab, order, t12, t13, t23, dl, *_ in NUFIT:
        for dd in (0.0, 180.0):
            U = pdg(t12, t13, t23, dd)
            chi, inert = chi_of(q, U, 0, 1)
            a12, a13, a23 = implied(U, chi, 0, 1)
            ok = ~inert
            d12 = np.abs(a12 - t12)[ok]
            unchanged = max(np.max(np.abs(a13[ok] - t13)), np.max(np.abs(a23[ok] - t23)))
            print(f"   {kind:6s} {lab} d={dd:3.0f}: r*_12 = {rstar(U, 0, 1):+.6f};"
                  f" share |dth12|<1 deg {np.mean(d12 < 1):.4f}, <3 deg {np.mean(d12 < 3):.4f};"
                  f" median |dth12| {np.median(d12):.3f}; th13/th23 moved by {unchanged:.1e}")

# =====================================================================================
print("\nPART 7  one assignment in the 3sigma window in all four variants (fixed delta)")
for kind in ("linear", "C", "S"):
    q = qvec(T, kind)
    dmu, dtau = q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]
    live = np.hypot(dmu, dtau) > 1e-12
    for dd in (0.0, 180.0):
        allA = np.ones(len(T), bool)
        allB = np.ones(len(T), bool)
        for lab, order, t12, t13, t23, dl, dm21, dm3l, w3 in NUFIT:
            U = pdg(t12, t13, t23, dd)
            chi, inert = chi_of(q, U, 1, 2)
            _, _, a23 = implied(U, chi, 1, 2)
            allA &= (~inert) & live & (a23 >= w3[0]) & (a23 <= w3[1])
            inB = np.zeros(len(T), bool)
            idx = np.nonzero(live)[0]
            row, rts = roots_B(dmu[idx], dtau[idx], t12, t13, 1.0 if dd == 0 else -1.0)
            inB[idx[row[(rts >= w3[0]) & (rts <= w3[1])]]] = True
            allB &= inB
        for nm_, sel in (("A", allA), ("B", allB)):
            if kind == "linear" and sel.any():
                fr = {Fraction(int(b), int(a)) for a, b in zip(T[sel, 2], T[sel, 3]) if a != 0}
                low = min(fr, key=lambda f: (f.denominator, f.numerator))
                extra = f"; distinct r {len(fr)}, smallest-denominator r = {low} (N >= {max(low.numerator, low.denominator) + 1})"
            else:
                extra = ""
            print(f"   {kind:6s} d={dd:3.0f} reading {nm_}: {int(sel.sum())} of {len(T)} tuples ({sel.mean():.4f}) in all four windows{extra}")

print("\n" + "=" * 78)
print("RUN COMPLETE (validation passed).")
