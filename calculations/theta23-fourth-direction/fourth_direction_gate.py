#!/usr/bin/env python3
"""
theta23-fourth-direction - T4 GATE (R1-T4, candidate D4, item #31).  No flavor verdict, no question.

(i)   3+1 unitary U = R34 R24(d24) R14(d14) R23 R13(d13) R12: unitarity, closed-form fourth column
      (U_e4=s14, U_mu4=c14 s24, U_tau4=c14 c24 s34, U_s4=c14 c24 c34 in modulus), closure sum = 1,
      and reduction to the standard 3x3 PMNS when s14=s24=s34=0.
(ii)  Active block N = U[:3,:3]: N N^dag = 1 - |u4><u4|, u4 = U[:3,3], to 1e-12 (seeded random draws).
(iii) SBL limit: full four-flavour P(mu->e) = |sum_i U*_mi U_ei e^{-i m_i^2 L/2E}|^2 vs
      4|U_e4|^2|U_mu4|^2 sin^2(dm41 L/4E).  Exact (1e-12) when dm21 = dm31 = 0; with finite
      dm21, dm31 the deviation is measured on a stated L/E range.
(iv)  Placeholder table for 3+1 global-fit bounds: NOT computed here (literature inputs, relayed).
Context declaration: no cycle projector; plain unitary algebra.  Deterministic (seed 20261023).
Exit 0 iff every check passes.
"""
import sys
import numpy as np
import scipy

rng = np.random.default_rng(20261023)
FAIL = []


def check(name, ok, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAIL.append(name)


def R(i, j, th, ph=0.0):
    """4x4 complex rotation in the (i,j) plane (0-based), phase on the (i,j) element."""
    m = np.eye(4, dtype=complex)
    c, s = np.cos(th), np.sin(th)
    m[i, i] = c; m[j, j] = c
    m[i, j] = s * np.exp(-1j * ph); m[j, i] = -s * np.exp(1j * ph)
    return m


def U4(t12, t13, t23, t14, t24, t34, d13, d14, d24):
    return R(2, 3, t34) @ R(1, 3, t24, d24) @ R(0, 3, t14, d14) @ R(1, 2, t23) @ R(0, 2, t13, d13) @ R(0, 1, t12)


def pmns(t12, t13, t23, d):
    c12, s12, c13, s13, c23, s23 = np.cos(t12), np.sin(t12), np.cos(t13), np.sin(t13), np.cos(t23), np.sin(t23)
    e = np.exp(-1j * d)
    return np.array([[c12*c13, s12*c13, s13*e],
                     [-s12*c23 - c12*s23*s13/e, c12*c23 - s12*s23*s13/e, s23*c13],
                     [s12*s23 - c12*c23*s13/e, -c12*s23 - s12*c23*s13/e, c23*c13]])


def draw(scale=1.0):
    a = rng.uniform(0, np.pi / 2, 3)
    s = rng.uniform(0, 0.4 * scale, 3)           # small active-sterile angles, 0..~23 deg
    p = rng.uniform(0, 2 * np.pi, 3)
    return (*a, *s, *p)


print("# T3+1 gate: unitary parametrization, active block, SBL limit")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

print("\nPART 1  (i) parametrization")
N_DRAW = 2000
dU = dC = dRow = 0.0
for _ in range(N_DRAW):
    p = draw(); U = U4(*p)
    t12, t13, t23, t14, t24, t34, d13, d14, d24 = p
    dU = max(dU, np.abs(U @ U.conj().T - np.eye(4)).max(), np.abs(U.conj().T @ U - np.eye(4)).max())
    col = np.abs(U[:, 3])
    exp = np.array([np.sin(t14), np.cos(t14)*np.sin(t24), np.cos(t14)*np.cos(t24)*np.sin(t34),
                    np.cos(t14)*np.cos(t24)*np.cos(t34)])
    dC = max(dC, np.abs(col - exp).max(), abs((col**2).sum() - 1))
check("unitarity U U^dag = U^dag U = 1", dU < 1e-12, f"{N_DRAW} draws, max {dU:.1e}")
check("fourth column moduli = (s14, c14 s24, c14 c24 s34, c14 c24 c34) and closure sum = 1", dC < 1e-12, f"max {dC:.1e}")
dP = 0.0
for _ in range(500):
    a = draw(); U = U4(a[0], a[1], a[2], 0, 0, 0, a[6], 0, 0)
    dP = max(dP, np.abs(U[:3, :3] - pmns(a[0], a[1], a[2], a[6])).max(), np.abs(U[3, :] - [0, 0, 0, 1]).max())
check("angles 14,24,34 -> 0 reduces to the standard 3x3 PMNS (delta = d13)", dP < 1e-12, f"max {dP:.1e}")

print("\nPART 2  (ii) active block N = U[:3,:3] is non-unitary: N N^dag = 1 - |u4><u4|")
dN = dN2 = 0.0; minU = 1.0
for _ in range(N_DRAW):
    U = U4(*draw()); N = U[:3, :3]; u4 = U[:3, 3]
    dN = max(dN, np.abs(N @ N.conj().T - (np.eye(3) - np.outer(u4, u4.conj()))).max())
    dN2 = max(dN2, np.abs(N.conj().T @ N - (np.eye(3) - np.outer(U[3, :3].conj(), U[3, :3]))).max())
    minU = min(minU, np.abs(N @ N.conj().T - np.eye(3)).max())
check("N N^dag = 1 - |u4><u4|", dN < 1e-12, f"{N_DRAW} draws, max {dN:.1e}")
check("N^dag N = 1 - |s><s|, s = U[3,:3]^*  (column-side companion)", dN2 < 1e-12, f"max {dN2:.1e}")
check("non-unitarity is real (control: N N^dag != 1 in generic draws)", minU > 0, f"min over draws of max|N N^dag - 1| = {minU:.2e} > 0")
tr = []
for _ in range(200):
    U = U4(*draw()); N = U[:3, :3]; u4 = U[:3, 3]
    tr.append(abs(np.trace(N @ N.conj().T) - (3 - (np.abs(u4)**2).sum())))
check("Tr N N^dag = 3 - sum_a |U_a4|^2", max(tr) < 1e-12, f"max {max(tr):.1e}")

print("\nPART 3  (iii) SBL limit P(mu->e)")
KM = 1.26693  # phase = KM * dm2[eV^2] * L[km] / E[GeV]  (= dm2 L / 2E with hbar c, in 2 * dm2 L/4E)


def P_full(U, a, b, dm2, LE):
    ph = 2 * KM * np.asarray(dm2)[None, :] * LE[:, None]          # m_i^2 L/2E, i = 1..4 (relative to m1)
    A = (U[a, :].conj() * U[b, :])[None, :] * 0 + 0
    A = (np.conj(U[a, :])[None, :] * U[b, :][None, :] * np.exp(-1j * ph)).sum(axis=1)
    return np.abs(A)**2


def P_sbl(U, dm41, LE):
    return 4 * abs(U[0, 3])**2 * abs(U[1, 3])**2 * np.sin(KM * dm41 * LE)**2


LE = np.linspace(0.0, 2.0, 801)               # L/E in km/GeV; dm41 = 1 eV^2 -> first max at KM*LE = pi/2 -> LE = 1.24
dm41 = 1.0
d_exact = 0.0
for _ in range(300):
    U = U4(*draw())
    # alpha = mu (index 1) -> beta = e (index 0): amplitude sum_i U*_{mu i} U_{e i}
    pf = P_full(U, 1, 0, [0, 0, 0, dm41], LE)
    d_exact = max(d_exact, np.abs(pf - P_sbl(U, dm41, LE)).max())
check("dm21 = dm31 = 0: full four-flavour = 4|Ue4|^2|Umu4|^2 sin^2 (exact)", d_exact < 1e-12, f"300 draws x 801 L/E points, max {d_exact:.1e}")

dm21, dm31 = 7.4e-5, 2.5e-3
print(f"   finite dm21 = {dm21}, dm31 = {dm31}, dm41 = {dm41} eV^2; deviation measured on L/E in [0, LEmax] km/GeV")
dev = {}
for LEmax in (0.2, 0.5, 1.0, 2.0):
    g = np.linspace(0, LEmax, 401); worst = 0.0; peak = 0.0
    for _ in range(300):
        U = U4(*draw())
        pf = P_full(U, 1, 0, [0, dm21, dm31, dm41], g); ps = P_sbl(U, dm41, g)
        worst = max(worst, np.abs(pf - ps).max()); peak = max(peak, ps.max())
    dev[LEmax] = worst
    print(f"   L/E <= {LEmax:3.1f} km/GeV (dm31 phase <= {2*KM*dm31*LEmax:.4f} rad): max |P_full - P_sbl| = {worst:.3e} (max P_sbl over draws {peak:.3f})")
check("deviation shrinks with the 3-flavour phase: dev(0.2) < dev(1.0) < dev(2.0)", dev[0.2] < dev[1.0] < dev[2.0], f"{dev[0.2]:.2e} < {dev[1.0]:.2e} < {dev[2.0]:.2e}")
check("SBL regime stated: dev <= 2e-2 for dm31-phase <= 2*KM*dm31*LEmax at L/E <= 1 km/GeV", dev[1.0] <= 2e-2, f"dev(L/E<=1) = {dev[1.0]:.2e}")

print("\nPART 4  (iv) 3+1 global-fit bounds on |U_a4|^2 at dm41^2 ~ 1 eV^2: PLACEHOLDER (literature inputs, NOT computed here)")
print("   | source | dm41^2 [eV^2] | |U_e4|^2 | |U_mu4|^2 | |U_tau4|^2 | level | status |")
print("   |--------|---------------|----------|-----------|------------|-------|--------|")
for _ in range(3):
    print("   | (pending: paper crew relay) | | | | | | unfilled |")

print("\n" + "=" * 78)
if FAIL:
    print("GATE FAILED:", FAIL); sys.exit(1)
print("GATE PASSED; T4 question pending.")
