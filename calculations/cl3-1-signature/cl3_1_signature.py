#!/usr/bin/env python3
"""
cl3-1-signature — does the triadic closure FORCE the Lorentzian signature?

Follow-up to cl3-signature. There, the closure of 3 Euclidean directions
(Cl(3,0)) gave one emergent element I=e1e2e3 with I^2=-1. Open question:
if that emergent element becomes a genuine 4th DIMENSION, is the 4D
signature FORCED to be Lorentzian (-+++), or is Euclidean (++++) equally
allowed?

Claim tested: observed 3D space, arising as the "relative" (even) part of
a 4D geometric algebra, forces the 4th direction to have OPPOSITE
signature to the three -> Lorentzian, not Euclidean.

Method: build the spacetime algebra Cl(1,3) with explicit 4x4 Dirac gamma
matrices, metric eta = diag(+,-,-,-):
    gamma0^2 = +I,  gamma_k^2 = -I,  {gamma_mu, gamma_nu} = 2 eta_{mu,nu} I.
Then:
  - the pseudoscalar omega = g0 g1 g2 g3 (omega^2 = (-1)^q, q=3 -> -1),
  - the relative-space vectors sigma_k = gamma_k gamma0 (bivectors),
  - the identity  sigma_k^2 = - gamma_k^2 * gamma0^2  (the forcing).

Ground truth: Clifford relations {gamma_mu, gamma_nu} = 2 eta_{mu,nu} I.

numpy.
"""

import numpy as np

I2 = np.eye(2, dtype=complex)
Z2 = np.zeros((2, 2), dtype=complex)
s1 = np.array([[0, 1], [1, 0]], dtype=complex)
s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
s3 = np.array([[1, 0], [0, -1]], dtype=complex)
pauli = [s1, s2, s3]

def block(A, B, C, D):
    return np.block([[A, B], [C, D]])

# Dirac representation, metric (+,-,-,-)
g0 = block(I2, Z2, Z2, -I2)
g = [g0] + [block(Z2, sk, -sk, Z2) for sk in pauli]   # g[0]=g0, g[1..3]=gk
eta = np.diag([1.0, -1.0, -1.0, -1.0])

def eq(A, B, tol=1e-12):
    return np.allclose(A, B, atol=tol)

print("=" * 72)
print(" GROUND TRUTH — Clifford relations of Cl(1,3): {g_mu,g_nu}=2 eta I")
print("=" * 72)
ok = True
for mu in range(4):
    for nu in range(4):
        anticomm = g[mu] @ g[nu] + g[nu] @ g[mu]
        ok = ok and eq(anticomm, 2 * eta[mu, nu] * np.eye(4))
print(f"  {{g_mu,g_nu}} = 2 eta_{{mu,nu}} I  ->  {'PASS' if ok else 'FAIL'}")
print(f"  signatures:  g0^2 = +I ({eq(g[0]@g[0], np.eye(4))}),  "
      f"g_k^2 = -I ({all(eq(g[k]@g[k], -np.eye(4)) for k in (1,2,3))})")
assert ok, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULT 1 — the 4D pseudoscalar squares to -1 (Lorentzian marker)")
print("=" * 72)
omega = g[0] @ g[1] @ g[2] @ g[3]
print(f"  omega = g0 g1 g2 g3 :  omega^2 == -I ?  {eq(omega @ omega, -np.eye(4))}")
print(f"  (Dirac gamma5 = i*omega has gamma5^2 = +I: "
      f"{eq((1j*omega)@(1j*omega), np.eye(4))})")
print(f"  general rule for n=4:  omega^2 = (-1)^q  -> q=3 gives -1 (Lorentzian);")
print(f"                          Euclidean Cl(4,0) has q=0 -> omega^2 = +1.")

print()
print("=" * 72)
print(" RESULT 2 — 3D space IS the relative (even) part of spacetime")
print("=" * 72)
sigma = [g[k] @ g[0] for k in (1, 2, 3)]          # relative-space vectors
print("  relative-space vectors sigma_k = gamma_k gamma0:")
print(f"    sigma_k^2 == +I (Euclidean 3-space) ?  "
      f"{all(eq(sk @ sk, np.eye(4)) for sk in sigma)}")
euclid3 = all(eq(sigma[i] @ sigma[j] + sigma[j] @ sigma[i], 2*(i == j)*np.eye(4))
              for i in range(3) for j in range(3))
print(f"    {{sigma_i,sigma_j}} = 2 delta_ij I  ->  {euclid3}  "
      f"(the sigma_k regenerate Cl(3,0), the Pauli algebra)")
sp = sigma[0] @ sigma[1] @ sigma[2]
print(f"    3D pseudoscalar sigma1 sigma2 sigma3 squares to -1 ?  {eq(sp @ sp, -np.eye(4))}")
print(f"    == the 4D pseudoscalar omega ?  {eq(sp, omega) or eq(sp, -omega)}"
      f"  (same emergent element, shared by 3D and 4D)")
print("  => Cl(3,0) [3D space] = even subalgebra of Cl(1,3) [spacetime].")

print()
print("=" * 72)
print(" RESULT 3 — THE FORCING: which 4D signature yields Euclidean 3-space?")
print("=" * 72)
print("  Identity (exact):  sigma_k^2 = -(gamma_k^2)(gamma0^2).")
print("  Observed 3-space is Euclidean iff sigma_k^2 = +1.")
print()
print(f"  {'4D algebra':>14s} {'g_k^2':>7s} {'g0^2':>7s} {'sigma_k^2':>11s} {'relative 3-space':>18s}")
cases = [("Cl(4,0) Eucl", +1, +1),
         ("Cl(3,1)", +1, -1),
         ("Cl(1,3)", -1, +1),
         ("Cl(0,4)", -1, -1)]
for name, gk2, g02 in cases:
    sk2 = -(gk2) * (g02)
    verdict = "EUCLIDEAN (ok)" if sk2 == +1 else "wrong-sign (no)"
    print(f"  {name:>14s} {gk2:>+7d} {g02:>+7d} {sk2:>+11d} {verdict:>18s}")
print()
print("  Only OPPOSITE signatures (3 space of one sign, time of the other)")
print("  = LORENTZIAN give a proper Euclidean relative 3-space. Same-sign")
print("  Euclidean/anti-Euclidean 4D do NOT. So: IF observed 3-space is the")
print("  relative (even) part of the 4D closure, the 4th direction is FORCED")
print("  to be timelike -> Lorentzian signature, not Euclidean.")

print()
print("=" * 72)
print(" HONEST CAVEAT")
print("=" * 72)
print("  Rigorous: given (a) observed 3-space is Euclidean and (b) it is the")
print("  relative/even part of the 4D geometric algebra, the 4th signature is")
print("  forced Lorentzian. This DERIVES the signature split (3 vs 1), not")
print("  assumes it. NOT shown: that physical spacetime realizes this even-")
print("  part construction, nor the metric of GR, nor Lorentz-invariant")
print("  DYNAMICS (that is the separate causal-invariance result). Register:")
print("  rigorous algebra; the physical identification is exploratory.")

print()
print("done.")
