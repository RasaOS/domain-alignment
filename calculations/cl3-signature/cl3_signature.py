#!/usr/bin/env python3
"""
cl3-signature — does the triadic closure of 3 spatial dimensions produce
a single emergent 4th element, and does it carry a time-like signature
(square = -1)?

Question (from the '4D from triadic closure' thread): take the geometric
(Clifford) algebra Cl(3,0) of three orthonormal directions e1,e2,e3.
Their full product (the pseudoscalar I = e1 e2 e3) is one new emergent
element. Does I^2 = -1 (time-like / phase-like), and does the even
subalgebra close into the quaternions?

Standard representation: e_i -> Pauli matrices sigma_i  (Cl(3,0) ~ M2(C)).
This makes every claim an exact matrix identity.

Ground truth: Pauli relations sigma_i sigma_j = delta_ij I + i eps_ijk sigma_k.

numpy (2x2 complex matrices).
"""

import numpy as np

I2 = np.eye(2, dtype=complex)
s1 = np.array([[0, 1], [1, 0]], dtype=complex)
s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
s3 = np.array([[1, 0], [0, -1]], dtype=complex)
e = [s1, s2, s3]                       # e_i = sigma_i  (basis vectors of Cl(3,0))

def eq(A, B, tol=1e-12):
    return np.allclose(A, B, atol=tol)

print("=" * 72)
print(" GROUND TRUTH — Pauli / Clifford relations  e_i e_j + e_j e_i = 2 delta_ij")
print("=" * 72)
eps = lambda i, j, k: (i-j)*(j-k)*(k-i)/2
ok = True
for i in range(3):
    for j in range(3):
        anticomm = e[i] @ e[j] + e[j] @ e[i]
        ok = ok and eq(anticomm, 2*(i == j)*I2)
print(f"  {{e_i, e_j}} = 2 delta_ij  ->  {'PASS' if ok else 'FAIL'}"
      f"  (Euclidean signature +,+,+ : each e_i^2 = +1)")
for i in range(3):
    assert eq(e[i] @ e[i], I2)
assert ok, "ground-truth gate FAILED"

print()
print("=" * 72)
print(" RESULT 1 — the pseudoscalar (triadic closure of all three)")
print("=" * 72)
Ipseudo = e[0] @ e[1] @ e[2]           # I = e1 e2 e3
print(f"  I = e1 e2 e3 =\n{Ipseudo}")
print(f"  I == i * identity ?  {eq(Ipseudo, 1j*I2)}")
print(f"  I^2 = \n{Ipseudo @ Ipseudo}")
print(f"  I^2 == -1 ?  {eq(Ipseudo @ Ipseudo, -I2)}   <-- TIME-LIKE / phase-like closure")
# central: commutes with each e_i
central = all(eq(Ipseudo @ e[i], e[i] @ Ipseudo) for i in range(3))
print(f"  I commutes with every e_i (central) ?  {central}")

print()
print("=" * 72)
print(" RESULT 2 — the even subalgebra closes into the quaternions H")
print("=" * 72)
# bivectors
b_i = e[1] @ e[2]      # e2 e3
b_j = e[2] @ e[0]      # e3 e1
b_k = e[0] @ e[1]      # e1 e2
for nm, B in [("e2e3", b_i), ("e3e1", b_j), ("e1e2", b_k)]:
    print(f"  ({nm})^2 == -1 ?  {eq(B @ B, -I2)}")
# quaternion product table (up to orientation): check each product is +/- the third
def pm(A, B):
    if eq(A, B): return "+3rd"
    if eq(A, -B): return "-3rd"
    return "???"
print(f"  (e2e3)(e3e1) = {pm(b_i @ b_j, b_k)} (e1e2)   "
      f"[i j = +/- k : quaternion closure, sign = orientation]")
print(f"  (e3e1)(e1e2) = {pm(b_j @ b_k, b_i)} (e2e3)")
print(f"  (e1e2)(e2e3) = {pm(b_k @ b_i, b_j)} (e3e1)")
# dimension of even subalgebra spanned by {1, b_i, b_j, b_k} over R = 4 = dim H
basis = [I2, b_i, b_j, b_k]
M = np.array([b.flatten() for b in basis])
# real dimension: stack real & imag parts, rank
realM = np.vstack([M.real, M.imag])
print(f"  dim_R span{{1, e2e3, e3e1, e1e2}} = {np.linalg.matrix_rank(realM)}"
      f"  (== 4 = dim of quaternions H)")

print()
print("=" * 72)
print(" RESULT 3 — the 3D cross product is the pseudoscalar dual of the wedge")
print("=" * 72)
rng = np.random.default_rng(3)         # fixed seed (Date/random unavailable elsewhere)
a = rng.standard_normal(3); b = rng.standard_normal(3)
def vec(v): return v[0]*e[0] + v[1]*e[1] + v[2]*e[2]
wedge = (vec(a) @ vec(b) - vec(b) @ vec(a)) / 2     # bivector a ^ b
cross = np.cross(a, b)
dual = Ipseudo @ vec(cross)                          # I * (a x b)
print(f"  a x b (numpy)      = {cross}")
print(f"  a ^ b  ==  I (a x b) ?  {eq(wedge, dual)}"
      f"   (the cross product IS the pseudoscalar dual of the wedge — a 3D-only luxury)")

print()
print("=" * 72)
print(" HONEST CAVEAT")
print("=" * 72)
print("  I^2 = -1 and the even subalgebra ~ H are EXACT and old (Clifford 1878).")
print("  What is NOT shown: that this emergent -1 element IS physical time, or")
print("  that it explains the Lorentzian signature of spacetime. That is the")
print("  interpretive leap (why-Lorentzian is an open problem). Register:")
print("  rigorous algebra, exploratory physics.")

print()
print("done.")
