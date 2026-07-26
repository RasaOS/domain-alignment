#!/usr/bin/env python3
"""
Audit D — Higgs-sector closed-form traces (spectral-triple.md §5, §3).

Claim under audit (framework file):
    Tr(H^2) = 2[ D12^2 k^2 + D13^2 k^8 + D23^2 k^6 ]
    Tr(H^4) contains a "triadic coupling term" 4|D12 D23 D13| k^8

where H = [D_F, A_F] is the internal Higgs fluctuation on flavor points
n_i = {1,2,5}, (D_F)_ij = k^{|n_i-n_j|}, A_F = diag(a1,a2,a3), and the
first-order (Connes-Lott) form gives H_ij = (a_i - a_j) (D_F)_ij.

Distances: |1-2|=1, |1-5|=4, |2-5|=3  ->  k^{2|.|} : k^2, k^8, k^6.

This script builds H as an explicit 3x3 matrix (both the physically
stated Hermitian/symmetric build and the literal antisymmetric commutator
build), computes Tr(H^2) and Tr(H^4) symbolically AND numerically, and
compares to the claimed closed forms. Ground-truth anchor:
Tr(H^2) = 2 sum_{i<j} H_ij^2 for a real symmetric off-diagonal matrix.
"""
import sympy as sp
import numpy as np

# ---- symbols -------------------------------------------------------------
a1, a2, a3, k = sp.symbols('a1 a2 a3 kappa', real=True)

n = [1, 2, 5]
a = [a1, a2, a3]

def dist(i, j):
    return abs(n[i] - n[j])

# D_ij = kappa^{|n_i - n_j|}  (D_F, symmetric, positive)
def D(i, j):
    return k**dist(i, j)

# Delta_ij = a_i - a_j
D12 = a1 - a2
D13 = a1 - a3
D23 = a2 - a3

print("=== Setup ===")
print("flavor points n =", n)
print("distances: |1-2|=%d  |1-5|=%d  |2-5|=%d" % (dist(0,1), dist(0,2), dist(1,2)))
print("D_F entries: D12=k^%d  D13=k^%d  D23=k^%d" % (dist(0,1), dist(0,2), dist(1,2)))
print()

# ---- Build H two ways ----------------------------------------------------
# (S) Hermitian/symmetric build (what the text says: "off-diagonal Hermitian").
#     Off-diagonal magnitude Delta_ij * k^dist, symmetrized so H_ij = H_ji.
Hs = sp.Matrix(3, 3, lambda i, j: 0 if i == j else (a[i] - a[j]) * D(i, j))
# Symmetrize signs to make it genuinely Hermitian(real symmetric):
Hsym = sp.Matrix(3, 3, lambda i, j: 0 if i == j else sp.Abs(a[i] - a[j]) * D(i, j))

# (A) Literal antisymmetric commutator build: H_ij = (a_i - a_j) k^dist.
#     For real a_i this is antisymmetric (H_ji = -H_ij).
Ha = Hs  # same construction; (a_i-a_j) is antisymmetric -> Ha is antisymmetric

print("=== Validation anchor: Tr(H^2) = 2 sum_{i<j} H_ij^2 (symmetric build) ===")
Hchk = Hsym
lhs = sp.expand((Hchk*Hchk).trace())
rhs = sp.expand(2*sum(Hchk[i, j]**2 for i in range(3) for j in range(i+1, 3)))
print("Tr(H^2)          =", lhs)
print("2*sum_{i<j}H_ij^2 =", rhs)
print("identity holds   :", sp.simplify(lhs - rhs) == 0)
print()

# ---- Claimed closed forms ------------------------------------------------
claim_TrH2 = 2*(D12**2*k**2 + D13**2*k**8 + D23**2*k**6)
triadic_claim = 4*sp.Abs(D12*D23*D13)*k**8

# ============ Tr(H^2) ============
print("=== Tr(H^2) ===")
TrH2_sym = sp.expand((Hsym*Hsym).trace())
TrH2_anti = sp.expand((Ha*Ha).trace())
print("actual (Hermitian build)     :", TrH2_sym)
print("actual (antisym literal build):", TrH2_anti)
print("claimed                      :", sp.expand(claim_TrH2))
print("MATCH (Hermitian vs claim)   :", sp.simplify(TrH2_sym - claim_TrH2) == 0)
print("antisym build == -claim      :", sp.simplify(TrH2_anti + claim_TrH2) == 0)
print()

# ============ Tr(H^4) ============
print("=== Tr(H^4) ===")
TrH4_sym = sp.expand((Hsym**4).trace())
TrH4_anti = sp.expand((Ha**4).trace())
print("actual Tr(H^4) (Hermitian build):")
print("   ", TrH4_sym)
print("actual Tr(H^4) (antisym build)  :")
print("   ", TrH4_anti)
print("sym == antisym                  :", sp.simplify(TrH4_sym - TrH4_anti) == 0)
print()

# Is Tr(H^4) exactly 2*(Tr(H^2)/... )? Test the identity Tr(H^4) = (1/2) Tr(H^2)^2
half_sq = sp.expand(sp.Rational(1,2)*claim_TrH2**2)  # using claim's magnitude form
half_sq_true = sp.expand(sp.Rational(1,2)*TrH2_sym**2)
print("Tr(H^4) == (1/2) Tr(H^2)^2 ?    :", sp.simplify(TrH4_sym - half_sq_true) == 0)
print()

# Does the triadic term 4|D12 D23 D13| k^8 appear in Tr(H^4)?
# Strategy: substitute concrete numeric a_i so that D12*D23*D13 != 0 and check
# the coefficient of k^8 against what the claim predicts, AND check Tr(H^4)
# for any monomial linear in each of D12,D13,D23 (i.e. a genuine bcd term).
print("=== Triadic cross-term test ===")
# The genuine triple product b*c*d where b=D12 k, c=D13 k^4, d=D23 k^3:
bcd = sp.expand(D12*D13*D23*k**8)
print("triple product b*c*d = D12*D13*D23 * k^8 (k-power = k^{1+4+3}=k^8)")
# Where does bcd actually live?
TrH3_sym = sp.expand((Hsym**3).trace())
detH = sp.expand(Hsym.det())
print("Tr(H^3) (Hermitian build)       :", TrH3_sym)
print("det(H)  (Hermitian build)       :", detH)
print()

# Extract coefficient of k^8 in Tr(H^4):
polyk = sp.Poly(TrH4_sym, k)
c8 = polyk.coeff_monomial(k**8)
print("coefficient of k^8 in Tr(H^4)   :", sp.expand(c8))
print("claimed k^8 triadic coeff       :", sp.expand(4*D12*D23*D13))
print("match?                          :",
      sp.simplify(c8 - 4*D12*D23*D13) == 0)
print()

# ---- Numerical cross-check ----------------------------------------------
print("=== Numerical check (kappa=0.24, random a_i) ===")
rng = np.random.default_rng(20260719)
kv = 0.24
av = rng.normal(size=3)
nn = [1, 2, 5]
Hn = np.zeros((3, 3))
for i in range(3):
    for j in range(3):
        if i != j:
            Hn[i, j] = abs(av[i]-av[j]) * kv**abs(nn[i]-nn[j])  # Hermitian build
TrH2_n = np.trace(Hn @ Hn)
TrH4_n = np.trace(np.linalg.matrix_power(Hn, 4))
d12, d13, d23 = av[0]-av[1], av[0]-av[2], av[1]-av[2]
claim_TrH2_n = 2*(d12**2*kv**2 + d13**2*kv**8 + d23**2*kv**6)
claim_TrH4_full_n = 0.5*claim_TrH2_n**2      # the CORRECT closed form
triadic_only_n = 4*abs(d12*d23*d13)*kv**8    # the CLAIMED triadic term alone
print("a_i =", av, " kappa =", kv)
print("Tr(H^2) numeric              :", TrH2_n)
print("Tr(H^2) claimed              :", claim_TrH2_n, " diff:", TrH2_n-claim_TrH2_n)
print("Tr(H^4) numeric              :", TrH4_n)
print("Tr(H^4) = 0.5*Tr(H^2)^2      :", claim_TrH4_full_n, " diff:", TrH4_n-claim_TrH4_full_n)
print("[claimed triadic 4|..|k^8]   :", triadic_only_n,
      " -- magnitude vs Tr(H^4):", triadic_only_n/TrH4_n)
print()

# antisymmetric numeric build for completeness
Ha_n = np.zeros((3, 3))
for i in range(3):
    for j in range(3):
        if i != j:
            Ha_n[i, j] = (av[i]-av[j]) * kv**abs(nn[i]-nn[j])
print("antisym Tr(H^2) numeric      :", np.trace(Ha_n@Ha_n), " (= -claim:", -claim_TrH2_n, ")")
print("antisym Tr(H^4) numeric      :", np.trace(np.linalg.matrix_power(Ha_n,4)))
