#!/usr/bin/env python3
"""theta23-majorana-phase -- GATE ONLY (R1-T2, candidate D2).

Reproduces, numerically, two literature results before any T2 number is quoted:

GATE A  mu-tau reflection on a complex-symmetric Majorana mass matrix
        Grimus-Lavoura hep-ph/0305309 (GL) and Harrison-Scott hep-ph/0210197 (HS):
        GL Eq.(3)/(10): m_nu = [[a, r, r*], [r, s, b], [r*, b, s*]], a,b real  <=>  S m S = m*
        GL Eq.(8): U^T m U = diag(m1,m2,m3), m_j >= 0 (Takagi)
        GL Eq.(4) = HS Eq.(1): |U_mu j| = |U_tau j|
        GL Eq.(21): s23 = c23 = 1/sqrt2 ; GL Eq.(22): s13 cos(delta) = 0
        GL Eq.(13): S U* = U X, X diagonal, X_jj = +-1  (Majorana phase factors eta_j in {1, i})
        HS Eq.(6): J = u1 u2 u3 / 2
        GL Eqs.(25)-(27): U_e3 = 0  <=>  r^2 s* real
        converse (GL text after Eq.(22), HS sec. 2): theta23 = 45, delta = +-90 => Eq.(4)

GATE B  Casas-Espinosa-Ibarra-Navarro hep-ph/9910420 (CEIN): CP parity and the degenerate pair
        CEIN Eq.(14): dM/dt = -(kU M + M P + P^T M)
        CEIN Eqs.(15),(16),(18)-(20): dm_i/dt = -2 m_i Phat_ii - m_i Re kU ; dU/dt = U T,
              T_ij = Nab_ij Re Phat_ij + i Nab_ij^-1 Im Phat_ij + i Qhat_ij, Nab_ij = (m_i+m_j)/(m_i-m_j)
        CEIN Eqs.(125)-(128): exact degeneracy -> U' = U R12(Gamma), tan 2Gamma = 2 Re Phat12/(Phat22-Phat11)
        CEIN Eq.(91) + text p.8 and p.25-26: same CP parity (m_i ~ +m_j): |Nab| >> 1, U driven to the
              stable form Re(U'*_3i U'_3j) = 0 (the pair's mixing is unstable);
              opposite CP parity (m_i ~ -m_j, phi - phi' = pi): Nab ~ 0, T_ij under control, stable.
        CEIN Eq.(32): |U_ki|^2 + |U_kj|^2 approximately conserved when one T_ij dominates.

No T2 question is run here (item #13 is the gate only).
Deterministic: numpy rng seed 20261023. Prints PASS/FAIL per check; exit code 1 on any FAIL.
"""
import sys
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

rng = np.random.default_rng(20261023)
S = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex)  # GL Eq.(10) / HS Eq.(10) E_mutau
FAILS = []


def check(name, value, tol, cmp="lt"):
    ok = (value < tol) if cmp == "lt" else (value > tol)
    tag = "PASS" if ok else "FAIL"
    if not ok:
        FAILS.append(name)
    rel = "<" if cmp == "lt" else ">"
    print(f"  [{tag}] {name}: {value:.3e} (need {rel} {tol:g})")


def takagi(M):
    """GL Eq.(8): U^T M U = diag(m), m >= 0, ascending. Non-degenerate masses assumed.
    Columns = eigenvectors of M^dag M = U m^2 U^dag; phases fixed so (U^T M U)_jj is real >= 0."""
    w, V = np.linalg.eigh(M.conj().T @ M)
    d = np.diag(V.T @ M @ V)
    V = V * np.exp(-0.5j * np.angle(d))[None, :]
    return V, np.real(np.diag(V.T @ M @ V))


def pdg_params(U):
    """Angles, delta, and Majorana phases alpha21, alpha31 in the PDG convention
    U = P_l . V(th12,th13,th23,delta) . diag(1, e^{i a21/2}, e^{i a31/2}); P_l unphysical.
    Rephasing-invariant extraction (row products cancel P_l)."""
    A = np.abs(U)
    s13 = A[0, 2]
    c13 = np.sqrt(1 - s13**2)
    th13 = np.arcsin(s13)
    th12 = np.arctan2(A[0, 1], A[0, 0])
    th23 = np.arctan2(A[1, 2], A[2, 2])
    s12, c12, s23, c23 = np.sin(th12), np.cos(th12), np.sin(th23), np.cos(th23)
    J = np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0]))
    den = c12 * s12 * c23 * s23 * c13**2 * s13
    sd = J / den
    cd = (A[1, 0] ** 2 - s12**2 * c23**2 - c12**2 * s23**2 * s13**2) / (2 * s12 * c12 * c23 * s23 * s13)
    delta = np.arctan2(sd, cd)
    a21 = 2 * np.angle(U[0, 1] * np.conj(U[0, 0]))
    a31 = 2 * (np.angle(U[0, 2] * np.conj(U[0, 0])) + delta)
    wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
    return dict(th12=th12, th13=th13, th23=th23, delta=delta, a21=wrap(a21), a31=wrap(a31), J=J, sd=sd, cd=cd)


def dist_to_set(x, pts):
    """min distance of angle x (rad) to a set of angles, mod 2pi."""
    return min(abs((x - p + np.pi) % (2 * np.pi) - np.pi) for p in pts)


def bmv(a, b, r, s):
    """GL Eq.(3)."""
    return np.array([[a, r, np.conj(r)], [r, s, b], [np.conj(r), b, np.conj(s)]], dtype=complex)


def pdg_U(th12, th13, th23, delta, a21=0.0, a31=0.0):
    """GL Eqs.(16)-(20) with PDG Majorana factor diag(1, e^{i a21/2}, e^{i a31/2})."""
    s12, c12, s13, c13, s23, c23 = np.sin(th12), np.cos(th12), np.sin(th13), np.cos(th13), np.sin(th23), np.cos(th23)
    U23 = np.array([[1, 0, 0], [0, c23, s23], [0, -s23, c23]], dtype=complex)
    U13 = np.array([[c13, 0, s13 * np.exp(-1j * delta)], [0, 1, 0], [-s13 * np.exp(1j * delta), 0, c13]])
    U12 = np.array([[c12, s12, 0], [-s12, c12, 0], [0, 0, 1]], dtype=complex)
    return U23 @ U13 @ U12 @ np.diag([1, np.exp(0.5j * a21), np.exp(0.5j * a31)])


# =====================================================================================
print("=" * 84)
print("GATE A: mu-tau reflection (GL hep-ph/0305309 Eqs.3,4,8,10,13,21,22,25-27; HS hep-ph/0210197 Eqs.1,2,6)")
print("=" * 84)
N = 2000
worst = dict(sym=0, tak=0, mod=0, th23=0, s13cd=0, X=0, Xdiag=0, J=0, maj=0, dlt=0)
n_sd_pos = n_sd_neg = 0
maj_counts = {}
for _ in range(N):
    a, b = rng.normal(size=2)
    r, s = rng.normal(size=2) + 1j * rng.normal(size=2)
    M = bmv(a, b, r, s)
    worst["sym"] = max(worst["sym"], np.abs(S @ M @ S - M.conj()).max())  # Eq.(10)
    U, m = takagi(M)
    worst["tak"] = max(worst["tak"], np.abs(U.T @ M @ U - np.diag(m)).max() / m.max())  # Eq.(8)
    A = np.abs(U)
    worst["mod"] = max(worst["mod"], np.abs(A[1] - A[2]).max())  # Eq.(4)
    p = pdg_params(U)
    worst["th23"] = max(worst["th23"], abs(np.degrees(p["th23"]) - 45.0))  # Eq.(21)
    worst["s13cd"] = max(worst["s13cd"], abs(np.sin(p["th13"]) * p["cd"]))  # Eq.(22)
    worst["dlt"] = max(worst["dlt"], abs(abs(np.degrees(p["delta"])) - 90.0))
    n_sd_pos += p["sd"] > 0
    n_sd_neg += p["sd"] < 0
    X = U.conj().T @ (S @ U.conj())  # Eq.(13): X = U^dag S U*
    worst["Xdiag"] = max(worst["Xdiag"], np.abs(X - np.diag(np.diag(X))).max())
    worst["X"] = max(worst["X"], np.abs(np.abs(np.real(np.diag(X))) - 1).max() + np.abs(np.imag(np.diag(X))).max())
    u = A[0]
    worst["J"] = max(worst["J"], abs(abs(p["J"]) - 0.5 * u[0] * u[1] * u[2]))  # HS Eq.(6)
    worst["maj"] = max(worst["maj"], dist_to_set(p["a21"], [0, np.pi]), dist_to_set(p["a31"], [0, np.pi]))
    key = (int(round(np.real(X[0, 0]))), int(round(np.real(X[1, 1]))), int(round(np.real(X[2, 2]))),
           int(round(abs(p["a21"]) / np.pi)), int(round(abs(p["a31"]) / np.pi)))
    maj_counts[key] = maj_counts.get(key, 0) + 1
print(f"  {N} random BMV matrices, a,b ~ N(0,1) real; r,s ~ N(0,1)+iN(0,1)")
check("Eq.(10) max|S m S - m*|", worst["sym"], 1e-14)
check("Eq.(8)  Takagi residual max|U^T m U - diag(m)|/m3", worst["tak"], 1e-12)
check("Eq.(4)  max| |U_mu j| - |U_tau j| |", worst["mod"], 1e-10)
check("Eq.(21) max|theta23 - 45 deg| (deg)", worst["th23"], 1e-8)
check("Eq.(22) max|s13 cos delta|", worst["s13cd"], 1e-9)
check("        max| |delta| - 90 deg | (deg)", worst["dlt"], 1e-6)
print(f"         sign(sin delta): +1 in {n_sd_pos}, -1 in {n_sd_neg} of {N} draws (both signs occur: delta = +-90)")
check("Eq.(13) X = U^dag S U* off-diagonal max", worst["Xdiag"], 1e-10)
check("Eq.(13) X_jj = +-1: max(| |Re X_jj| - 1 | + |Im X_jj|)", worst["X"], 1e-10)
check("HS Eq.(6) max| |J| - u1 u2 u3 / 2 |", worst["J"], 1e-12)
check("Majorana phases: max distance of alpha21, alpha31 to {0, pi} (rad)", worst["maj"], 1e-6)
print("         (X11,X22,X33, |a21|/pi, |a31|/pi) : count")
for k in sorted(maj_counts):
    print(f"           {k} : {maj_counts[k]}")

# GL Eqs.(25)-(27): U_e3 = 0 <=> r^2 s* real. "U_e3" is the column GL call c3, the one with no
# e-component; the Takagi columns are mass-ordered, so the test is min_j |U_ej| (ordering is free).
ue3_real = 0.0
ue3_gen_min = 1.0
for _ in range(500):
    a, b = rng.normal(size=2)
    r = rng.normal() + 1j * rng.normal()
    s_abs = abs(rng.normal())
    s = s_abs * np.exp(1j * 2 * np.angle(r)) * rng.choice([1, -1])  # r^2 s* real
    U, _m = takagi(bmv(a, b, r, s))
    ue3_real = max(ue3_real, np.abs(U[0]).min())
    s2 = rng.normal() + 1j * rng.normal()
    U, _m = takagi(bmv(a, b, r, s2))
    ue3_gen_min = min(ue3_gen_min, np.abs(U[0]).min())
print("  GL Eqs.(25)-(27), 500 draws each:")
check("r^2 s* real    -> max over draws of min_j |U_ej|", ue3_real, 1e-10)
check("r^2 s* complex -> min over draws of min_j |U_ej| (nonzero)", ue3_gen_min, 1e-6, cmp="gt")

# converse: theta23=45, delta=+-90 => Eq.(4); and Majorana phases {0,pi} <=> a basis with S m S = m*
conv = 0.0
for _ in range(500):
    th12, th13 = rng.uniform(0.1, 1.4, size=2)
    U = pdg_U(th12, th13, np.pi / 4, rng.choice([np.pi / 2, -np.pi / 2]))
    conv = max(conv, np.abs(np.abs(U[1]) - np.abs(U[2])).max())
print("  converse (GL after Eq.(22); HS sec.2), 500 draws:")
check("theta23=45, delta=+-90 -> max| |U_mu j|-|U_tau j| |", conv, 1e-14)


def refl_residual(M):
    """min over flavour rephasings D=diag(1,e^{ib},e^{ic}) (and overall e^{ia}) of |S DMD S - (DMD)*|."""
    def f(x):
        D = np.diag(np.exp(1j * np.array([x[0], x[1], x[2]])))
        Mp = D @ M @ D
        return np.sum(np.abs(S @ Mp @ S - Mp.conj()) ** 2)
    best = min(minimize(f, rng.uniform(-np.pi, np.pi, 3), method="BFGS", options=dict(gtol=1e-14)).fun
               for _ in range(12))
    return np.sqrt(best)


print("  Majorana-phase direction (does a rephased S m S = m* exist?), th12=33.7, th13=8.5, m=(0.01,0.0130,0.0510):")
mvec = np.array([0.01, 0.0130, 0.0510])
trivial_max, nontriv_min = 0.0, 1.0
for a21, a31, dl in [(0, 0, np.pi / 2), (np.pi, 0, np.pi / 2), (0, np.pi, -np.pi / 2), (np.pi, np.pi, np.pi / 2)]:
    U = pdg_U(np.radians(33.7), np.radians(8.5), np.pi / 4, dl, a21, a31)
    res = refl_residual(U.conj() @ np.diag(mvec) @ U.conj().T)
    trivial_max = max(trivial_max, res)
    print(f"    a21={a21:.4f} a31={a31:.4f} delta={np.degrees(dl):+.0f}: residual {res:.3e}")
for a21, a31, dl in [(np.pi / 2, 0, np.pi / 2), (0, np.pi / 2, np.pi / 2), (np.pi / 2, 0, 0.0)]:
    U = pdg_U(np.radians(33.7), np.radians(8.5), np.pi / 4, dl, a21, a31)
    res = refl_residual(U.conj() @ np.diag(mvec) @ U.conj().T)
    nontriv_min = min(nontriv_min, res)
    print(f"    a21={a21:.4f} a31={a31:.4f} delta={np.degrees(dl):+.0f}: residual {res:.3e}")
check("trivial Majorana phases + delta=+-90: max residual", trivial_max, 1e-7)
check("nontrivial (pi/2) phase or delta=0: min residual", nontriv_min, 1e-4, cmp="gt")

neg = 1.0
for _ in range(500):
    Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    U, _m = takagi(Z + Z.T)
    neg = min(neg, np.abs(np.abs(U[1, 2]) - np.abs(U[2, 2])))
print("  negative control: 500 generic complex-symmetric m (no reflection symmetry):")
print(f"         min | |U_mu3| - |U_tau3| | = {neg:.3e}  (generic matrices do not satisfy Eq.(4); reported, not gated)")

# =====================================================================================
print()
print("=" * 84)
print("GATE B: CEIN hep-ph/9910420 -- RGEs for physical parameters, CP parity, degenerate pair")
print("=" * 84)


def run_M(M0, P, kU, t):
    """Exact solution of CEIN Eq.(14) for constant P, kU: M(t) = e^{-kU t} E^T M0 E, E = expm(-P t)."""
    E = expm(-P * t)
    return np.exp(-kU * t) * (E.T @ M0 @ E)


def T_cein(U, m, P):
    """CEIN Eqs.(17)-(20): T from U (Takagi), masses m, general P."""
    UPU = U.conj().T @ P @ U
    Ph = 0.5 * (UPU + UPU.conj().T)
    Qh = -0.5j * (UPU - UPU.conj().T)
    T = np.zeros((3, 3), dtype=complex)
    for i in range(3):
        T[i, i] = 1j * Qh[i, i]
        for j in range(3):
            if i != j:
                nab = (m[i] + m[j]) / (m[i] - m[j])
                T[i, j] = nab * np.real(Ph[i, j]) + 1j / nab * np.imag(Ph[i, j]) + 1j * Qh[i, j]
    return T, Ph


# B1: Eqs.(15),(16),(18) vs finite differences of the exact flow, generic complex P.
# kU real, as in the SM and MSSM (CEIN Eqs.(35),(37)). A complex kU puts a phase e^{-i Im(kU) t} on M,
# which the Takagi convention moves into U as an extra diagonal i Im(kU)/2 in T (shown separately, B1').
print("  B1  Eqs.(15),(16),(18)-(20) vs central finite differences of M(t) (generic complex P, real kU), 50 draws:")


def fd_check(kU_complex):
    w15 = w16 = w16x = 0.0
    for _ in range(50):
        Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        M0 = Z + Z.T
        P = 0.3 * (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
        kU = 0.2 * rng.normal() + (0.2j * rng.normal() if kU_complex else 0.0)
        U0, m0 = takagi(M0)
        T, Ph = T_cein(U0, m0, P)
        h = 1e-5
        Up, mp = takagi(run_M(M0, P, kU, h))
        Um, mm = takagi(run_M(M0, P, kU, -h))
        # align column signs (Takagi is unique up to +-1 per column)
        Up = Up * np.sign(np.real(np.sum(U0.conj() * Up, axis=0)))[None, :]
        Um = Um * np.sign(np.real(np.sum(U0.conj() * Um, axis=0)))[None, :]
        dm_num = (mp - mm) / (2 * h)
        dm_th = -2 * m0 * np.real(np.diag(Ph)) - m0 * np.real(kU)
        dU_num = (Up - Um) / (2 * h)
        w15 = max(w15, np.abs(dm_num - dm_th).max() / np.abs(dm_th).max())
        w16 = max(w16, np.abs(dU_num - U0 @ T).max() / np.abs(U0 @ T).max())
        Tx = T + 0.5j * np.imag(kU) * np.eye(3)
        w16x = max(w16x, np.abs(dU_num - U0 @ Tx).max() / np.abs(U0 @ Tx).max())
    return w15, w16, w16x


w15, w16, _ = fd_check(False)
check("Eq.(15) max rel |dm/dt num - formula|", w15, 1e-7)
check("Eq.(16)+(18) max rel |dU/dt num - U T|", w16, 1e-6)
w15c, w16c, w16xc = fd_check(True)
print("  B1' same with complex kU (outside SM/MSSM; reported, Eq.(15) still gated):")
check("Eq.(15) with complex kU (Re kU enters)", w15c, 1e-7)
print(f"         Eq.(16) as printed, complex kU: max rel residual {w16c:.3e}")
print(f"         Eq.(16) with T_ii += i Im(kU)/2:  max rel residual {w16xc:.3e}")

# SM-like P (CEIN Eq.(36)/(41)): P = kappa_tau diag(0,0,1); kU drops out of U (CEIN after Eq.(21))
kt = 1.0  # unit kappa_tau; running variable eps = kappa_tau * t (CEIN Eq.(44))
Ptau = np.diag([0, 0, 1.0]).astype(complex)

# B2: exact degeneracy -> U' = U R12(Gamma), Eq.(128)
print("  B2  Eqs.(125)-(128): exact degeneracy m1 = m2 (same sign), eps = 1e-9, real U0, 200 draws:")
wG = 0.0
for _ in range(200):
    th = rng.uniform(0.1, 1.4, size=3)
    U0 = np.real(pdg_U(th[0], th[1], th[2], 0.0))
    m0 = np.array([0.05, 0.05, 0.07 + 0.05 * rng.uniform()])
    M0 = U0 @ np.diag(m0) @ U0.T
    Ut, _m = takagi(run_M(M0.astype(complex), Ptau, 0.0, -1e-9))  # running down: t = -eps
    UPU = U0.T @ np.real(Ptau) @ U0
    G = 0.5 * np.arctan2(2 * UPU[0, 1], UPU[1, 1] - UPU[0, 0])  # Eq.(128)
    R12 = np.array([[np.cos(G), np.sin(G), 0], [-np.sin(G), np.cos(G), 0], [0, 0, 1]])
    Up = U0 @ R12
    # compare span-wise: |overlap| of each predicted column with the Takagi columns (Gamma vs Gamma+pi/2 order)
    ov = np.abs(Up.T @ Ut)
    wG = max(wG, 1 - max(min(ov[0, 0], ov[1, 1]), min(ov[0, 1], ov[1, 0])))
    # stable form condition Eq.(127): Re Phat'_12 = 0
    UPU2 = Up.T @ np.real(Ptau) @ Up
    wG = max(wG, abs(UPU2[0, 1]))
check("Eq.(128) Gamma predicts the post-running 1-2 frame: max(1 - |overlap|, |Re Phat'_12|)", wG, 1e-6)

# B3: CP parity and stability of the near-degenerate pair (CEIN p.8, p.25-26, Eqs.(32),(91),(116),(118)).
# Construction in CEIN's own convention: Eq.(6) V^T M V = diag(m~), m~ complex, so M = V* diag(m~) V^dag;
# V from Eq.(4) (theta1 = atmospheric, theta2 = reactor, theta3 = solar, delta).
# Takagi (m >= 0) is then CEIN Eq.(1)-(2): U = V diag(e^{-i phi/2}, e^{-i phi'/2}, 1) up to row phases.
print("  B3  CP parity of a near-degenerate pair, P = kappa_tau diag(0,0,1) (CEIN Eq.(36)), run eps_tau = 1e-3")
print("      (eps_tau = kappa_tau log(Lambda/MZ), CEIN Eq.(44); illustrative size, MSSM-large-tan(beta)-like).")
eps = 1e-3


def V_cein(t1, t2, t3, dl):
    """CEIN Eq.(4)."""
    s1, c1, s2, c2, s3, c3 = np.sin(t1), np.cos(t1), np.sin(t2), np.cos(t2), np.sin(t3), np.cos(t3)
    e = np.exp(1j * dl)
    return np.array([[c2 * c3, c2 * s3, s2 / e],
                     [-c1 * s3 - s1 * s2 * c3 * e, c1 * c3 - s1 * s2 * s3 * e, s1 * c2],
                     [s1 * s3 - c1 * s2 * c3 * e, -s1 * c3 - c1 * s2 * s3 * e, c1 * c2]])


T1, T2, T3 = np.radians(45.0), np.radians(8.5), np.radians(33.7)


def cp_run(pair, split, psi, dl):
    """|m~_i| = m0, m~_j = m0 (1+split) e^{i psi}: psi is the pair's relative Majorana phase
    (psi = 0 same CP parity, psi = pi opposite). Third mass 0.09. Returns dict of diagnostics."""
    i, j = pair
    k = 3 - i - j
    m0 = 0.05
    mt = np.zeros(3, dtype=complex)
    mt[i], mt[j], mt[k] = m0, m0 * (1 + split) * np.exp(1j * psi), 0.09
    V = V_cein(T1, T2, T3, dl)
    M0 = V.conj() @ np.diag(mt) @ V.conj().T
    U0, m_0 = takagi(M0)
    U1, m_1 = takagi(run_M(M0, Ptau, 0.0, -eps))  # Lambda -> MZ is t decreasing
    c0 = np.sort(np.argsort(np.abs(m_0 - m0))[:2])
    c1 = np.sort(np.argsort(np.abs(m_1 - m0))[:2])
    U1 = U1 * np.sign(np.real(np.sum(U0.conj() * U1, axis=0)))[None, :]
    T, _Ph = T_cein(U0, m_0, Ptau)
    Ulin = U0 @ expm(-eps * T)  # first order in eps (T frozen at Lambda)
    d = dict(a0=np.abs(U0[2, c0]), a1=np.abs(U1[2, c1]), alin=np.abs(Ulin[2, c0]),
             re0=np.real(np.conj(U0[2, c0[0]]) * U0[2, c0[1]]),
             re1=np.real(np.conj(U1[2, c1[0]]) * U1[2, c1[1]]),
             epsT=eps * np.abs(T).max(), epsTij=eps * abs(T[c0[0], c0[1]]))
    inv0 = np.abs(U0[:, c0[0]]) ** 2 + np.abs(U0[:, c0[1]]) ** 2
    inv1 = np.abs(U1[:, c1[0]]) ** 2 + np.abs(U1[:, c1[1]]) ** 2
    d["dinv"] = np.abs(inv1 - inv0).max()  # CEIN Eq.(32)
    d["dmod2"] = np.abs(np.abs(U1[:, c1]) ** 2 - np.abs(U0[:, c0]) ** 2).max()
    d["move"] = np.abs(d["a1"] - d["a0"]).max()
    d["linerr"] = np.abs(d["a1"] - d["alin"]).max()
    return d


def show(tag, d):
    print(f"      {tag}: |U3i|,|U3j| {d['a0'][0]:.6f},{d['a0'][1]:.6f} -> {d['a1'][0]:.6f},{d['a1'][1]:.6f}"
          f" | Re(U*3i U3j) {d['re0']:+.3e} -> {d['re1']:+.3e} | eps|T_ij| {d['epsTij']:.2e}"
          f" | |exact-1st order| {d['linerr']:.2e} | Eq.32 drift/|U|^2 change {d['dinv']:.2e}/{d['dmod2']:.2e}")


print("   B3a real case (delta = 0): CP parity = sign of the mass; split 1e-6 (|eps Nab| ~ 2e3)")
R = {}
for pair in [(0, 1), (1, 2)]:
    for psi in [0.0, np.pi]:
        R[(pair, psi)] = d = cp_run(pair, 1e-6, psi, 0.0)
        show(f"nu{pair[0]+1}-nu{pair[1]+1} psi={np.degrees(psi):5.1f}", d)
same = [R[(p, 0.0)] for p in [(0, 1), (1, 2)]]
opp = [R[(p, np.pi)] for p in [(0, 1), (1, 2)]]
check("same parity: min eps|T_ij| at Lambda (non-perturbative: >> 1)", min(d["epsTij"] for d in same), 10, cmp="gt")
check("same parity: min jump of |U_3i|,|U_3j| (pair mixing unstable)", min(d["move"] for d in same), 1e-2, cmp="gt")
check("same parity: max|Re(U'*3i U'3j)| at MZ (Eq.(91) stable form)", max(abs(d["re1"]) for d in same), 1e-3)
check("same parity: max Eq.(32) drift / |U|^2 change (dominance ratio)",
      max(d["dinv"] / d["dmod2"] for d in same), 5e-2)
check("opposite parity: max|Re(U*3i U3j)| at Lambda (already stable form)", max(abs(d["re0"]) for d in opp), 1e-9)
check("opposite parity: max eps|T| at Lambda (perturbative: T under control)", max(d["epsT"] for d in opp), 5e-2)
check("opposite parity: max |exact - first order| of |U_3i| (smooth, no jump)",
      max(d["linerr"] / max(d["epsT"] ** 2, 1e-12) for d in opp), 5.0)
print("         (last check is |exact - first order| / (eps|T|)^2: second-order remainder, O(1) expected)")

print("   B3b complex case delta = 60 deg, pair nu1-nu2: stable relative phase is CEIN Eq.(118), not pi")
dl = np.radians(60.0)
V = V_cein(T1, T2, T3, dl)
# CEIN Eq.(118): tan[(phi-phi')/2] = [sin2t3 (s1^2 - c1^2 s2^2) - sin2t1 cos2t3 s2 cos d] / (sin2t1 s2 sin d)
num = (np.sin(2 * T3) * (np.sin(T1) ** 2 - np.cos(T1) ** 2 * np.sin(T2) ** 2)
       - np.sin(2 * T1) * np.cos(2 * T3) * np.sin(T2) * np.cos(dl))
den = np.sin(2 * T1) * np.sin(T2) * np.sin(dl)
x118 = np.arctan(num / den)  # (phi-phi')/2 mod pi
# Eq.(116) with U = V diag(e^{-i phi/2}, e^{-i phi'/2}, 1): Re(V*31 V32 e^{i(phi-phi')/2}) = 0
r116 = max(abs(np.real(np.conj(V[2, 0]) * V[2, 1] * np.exp(1j * (x118 + n * np.pi)))) for n in [0, 1])
check("Eq.(118) solves Eq.(116): |Re(U*31 U32)| at (phi-phi')/2 from Eq.(118)", r116, 1e-14)
# m~_1 = m0 e^{i phi}, m~_2 = m0 e^{i phi'}; cp_run puts the phase on j=2: psi = phi' - phi = -2 x118
psi118 = -2 * x118
d118 = cp_run((0, 1), 1e-6, psi118, dl)
dpi = cp_run((0, 1), 1e-6, np.pi, dl)
show(f"psi = Eq.(118) ({np.degrees(psi118):+.2f})", d118)
show("psi = 180 (real-case opposite parity)", dpi)
check("Eq.(118) phase: eps|T| at Lambda (stable, perturbative)", d118["epsT"], 5e-2)
check("Eq.(118) phase: |exact - first order| / (eps|T|)^2", d118["linerr"] / d118["epsT"] ** 2, 5.0)
check("psi = pi with delta != 0: eps|T_12| (not stable: >> 1)", dpi["epsTij"], 10, cmp="gt")

print("   B3c non-degenerate control: split 0.3 (|eps Nab| ~ 8e-3), delta = 60 deg, any psi")
ctl = 0.0
for pair in [(0, 1), (1, 2)]:
    for psi in [0.0, np.pi / 2, np.pi]:
        d = cp_run(pair, 0.3, psi, np.radians(60.0))
        ctl = max(ctl, d["linerr"] / d["epsT"] ** 2)
        show(f"nu{pair[0]+1}-nu{pair[1]+1} psi={np.degrees(psi):5.1f}", d)
check("control: max |exact - first order| / (eps|T|)^2 (perturbative for any phase)", ctl, 5.0)

print()
if FAILS:
    print(f"GATE FAILED: {len(FAILS)} check(s): {FAILS}")
    sys.exit(1)
print("GATE PASSED: all checks. T2 question not run (pending the lead).")
