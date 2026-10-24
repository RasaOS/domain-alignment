#!/usr/bin/env python3
"""
theta23-sum-rules - Minakata-Smirnov hep-ph/0405088 order-1 (Sec 3.1, Eq 27) follow-up to the D7 gate (item #40 A).
Source read from the arXiv TeX: Gamma_delta = diag(1, 1, e^{i delta}) (Sec 2, Eq after Eq 9); U = V_CKM^dag Gamma_delta R23^m R12^m (Eq 27/mns-nu1).
Here delta IS the Gamma phase g (the gate's earlier comparison used the extracted PMNS delta, which is not the paper's delta).
Tests: Eq 30, Eq 33, Eq 34, Eq 36 with the CKM scaled lambda -> eps lambda (Vcb ~ eps^2, Vub ~ eps^3) to read the order of the residuals,
and a scan over 12 sign / Gamma-placement variants for Eq 36.  Context: no cycle projector.  Deterministic.
"""
import math, sys
import numpy as np
import scipy


def R(i, j, th, ph=0.0):
    m = np.eye(3, dtype=complex); c, s = math.cos(th), math.sin(th)
    m[i, i] = c; m[j, j] = c; m[i, j] = s * np.exp(-1j * ph); m[j, i] = -s * np.exp(1j * ph)
    return m


def moduli_angles(U):
    A = np.abs(U); s13 = A[0, 2]; c13 = math.sqrt(1 - s13**2)
    return math.asin(A[0, 1] / c13), math.asin(s13), math.asin(A[1, 2] / c13)


def ckm(eps):
    thC = math.asin(0.22501 * eps); Vcb = 0.04183 * eps**2; Vub = 0.003732 * eps**3
    return R(1, 2, math.asin(Vcb)) @ R(0, 2, math.asin(Vub), 1.147) @ R(0, 1, thC), thC, Vcb, Vub


print("# MS order 1: Gamma_delta = diag(1,1,e^{i delta}) from the TeX; delta = the Gamma phase")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
Rm = R(1, 2, math.pi / 4) @ R(0, 1, math.pi / 4)

print("\nPART 1  residuals of the paper's first-order formulas vs CKM scale eps (lambda -> eps lambda, Vcb ~ eps^2, Vub ~ eps^3); max over delta in 0..2pi (13 pts)")
print("   eps     leading size (1/2 sin^2 thC)   Eq30 sin th_sun   Eq33 |sin th13|   Eq34 |Ue3|^2 vs tan^2thC|Umu3|^2   Eq36 D23")
res = {}
for eps in (1.0, 0.5, 0.25, 0.125):
    V, thC, Vcb, Vub = ckm(eps); e30 = e33 = e34 = e36 = 0.0
    for g in np.linspace(0, 2 * math.pi, 13):
        U = V.conj().T @ np.diag([1, 1, np.exp(1j * g)]) @ Rm
        t12, t13, t23 = moduli_angles(U)
        f30 = math.sin(math.pi / 4 - thC) + math.sin(thC) / 2 * (math.sqrt(2) - 1 - Vcb * math.cos(g))
        f33 = abs(-math.sin(thC) / math.sqrt(2) * (1 - Vcb * math.cos(g)) + Vub)
        f36 = 0.5 * math.sin(thC)**2 + math.cos(thC)**2 * Vcb * math.cos(g)
        e30 = max(e30, abs(math.sin(t12) - f30)); e33 = max(e33, abs(math.sin(t13) - f33))
        e34 = max(e34, abs(abs(U[0, 2])**2 - math.tan(thC)**2 * abs(U[1, 2])**2))
        e36 = max(e36, abs(0.5 - math.sin(t23)**2 - f36))
    res[eps] = (e30, e33, e34, e36)
    print(f"   {eps:5.3f}  {0.5 * math.sin(thC)**2:12.3e}              {e30:10.2e}        {e33:10.2e}        {e34:10.2e}                      {e36:10.2e}")
for k, nm in enumerate(("Eq30", "Eq33", "Eq34", "Eq36")):
    ex = [math.log(res[a][k] / res[b][k], 2) if res[b][k] > 0 else float('nan') for a, b in ((1.0, 0.5), (0.5, 0.25), (0.25, 0.125))]
    print(f"   {nm}: residual scales as eps^p with p = " + ", ".join(f"{p:.2f}" for p in ex))

print("\nPART 2  Eq 36 under 12 sign / Gamma-placement variants at eps = 0.25 (residual relative to the leading size)")
V, thC, Vcb, Vub = ckm(0.25)
import itertools
for s23, s12, gm in itertools.product((1, -1), (1, -1), (0, 1, 2)):
    Rv = R(1, 2, s23 * math.pi / 4) @ R(0, 1, s12 * math.pi / 4); worst = 0
    for g in np.linspace(0, 2 * math.pi, 13):
        G = [np.diag([1, 1, np.exp(1j * g)]), np.diag([1, np.exp(1j * g), 1]), np.diag([np.exp(1j * g), 1, 1])][gm]
        t12, t13, t23 = moduli_angles(V.conj().T @ G @ Rv)
        worst = max(worst, abs(0.5 - math.sin(t23)**2 - (0.5 * math.sin(thC)**2 + math.cos(thC)**2 * Vcb * math.cos(g))))
    print(f"   R23 sign {s23:+d}, R12 sign {s12:+d}, Gamma on index {gm}: max |D23 - Eq36| = {worst:.2e} (leading size {0.5 * math.sin(thC)**2:.2e})")

print("\nPART 3  what the construction gives instead (fit D23 = A sin^2 thC + B |Vcb| cos delta over delta, eps = 0.25, 0.125)")
for eps in (0.25, 0.125):
    V, thC, Vcb, Vub = ckm(eps); gs = np.linspace(0, 2 * math.pi, 25); y = []
    for g in gs:
        t12, t13, t23 = moduli_angles(V.conj().T @ np.diag([1, 1, np.exp(1j * g)]) @ Rm); y.append(0.5 - math.sin(t23)**2)
    M = np.stack([np.full_like(gs, math.sin(thC)**2), Vcb * np.cos(gs)], 1)
    coef, rs, *_ = np.linalg.lstsq(M, np.array(y), rcond=None)
    print(f"   eps = {eps}: A = {coef[0]:.4f} (paper 0.5000), B = {coef[1]:.4f} (paper cos^2 thC = {math.cos(thC)**2:.4f}); fit residual {np.abs(M @ coef - y).max():.2e}")
