"""
charge-coupling-not-dimension
=============================
SHARPEN the ghc-dimensional-basis result: the "missing 4th axis" that
ghc found (rank({G,hbar,c} over M,L,T,Q) = 3 < 4) -- is it a missing
DIMENSION, or a missing dimensionless COUPLING?

This does NOT refute ghc. It shows ghc's rank-3 gap is invariantly a
missing NUMBER (alpha), and the "4th dimension" was an SI unit-convention
artifact. The ghc conclusion ("EM is an independent input") STANDS, refined.

BLOCK 1 -- dimension (SI) vs coupling (Gaussian):
  * SI declares charge Q a 4th base unit BY CONVENTION -> that is why ghc
    got rank 3<4. It is a bookkeeping choice, not physics.
  * GAUSSIAN units define charge THROUGH mechanics: Coulomb F = q1 q2 / r^2
    (no 4*pi*eps0) => [q]^2 = [F][r]^2 = M L^3 T^-2 => [e] = M^1/2 L^3/2 T^-1,
    a pure MECHANICAL monomial. Solve the exponent equations: e = G^a hbar^b c^d.
    The solution is e = hbar^1/2 c^1/2 = sqrt(hbar c) -- G-exponent EXACTLY 0.
    So over (M,L,T) the matrix {G,hbar,c,e} has rank 3: e adds NO new axis.
  * alpha = e^2/(hbar c) is then dimensionless AND carries G-exponent 0.
    => alpha is a pure EM number that {G,hbar,c} do NOT fix (dimensionally
       alpha could be anything; sqrt(alpha) = e/sqrt(hbar c) is measured),
       and EM is decoupled from gravity (G) as a NUMBER, not a dimension.

BLOCK 2 -- where a topological "charge" could live (LOCATE it; derive nothing):
  * "charge = phase-twist" (resonance-equations.md; charge-flux-rederivation).
    Compute the U(1) winding number for phi(s) = n s, S^1 -> S^1:
    (1/2pi) closed-integral dphi = n (integer). Done numerically for several n.
  * The spin/orientation sector carries only a 2-VALUED charge: a 2pi rotation
    in SU(2) is -I, 4pi is +I (pi_1(SO(3)) = Z_2). Computed via Pauli exp.
  * CITED homotopy: pi_1(U(1))=Z, pi_1(T^k)=Z^k, pi_2(SO(3))=0 (no monopole
    from pure orientation), pi_3(SO(3))=Z.
  => integer EM-like topological charge lives in the ABELIAN sectors (U(1)
     phase, phason torus); NOT in orientation/spin (pi_2=0). This LOCATES
     charge-topology; it does NOT derive alpha or charge quantization -- the
     integer winding is the topology of an ASSUMED U(1) order parameter.

Numpy only. Deterministic. No network.
"""

import numpy as np

gates = []
def gate(name, ok, detail=""):
    tag = "[ok]" if ok else "[FAIL]"
    print(f"  {tag} {name}" + (f"  {detail}" if detail else ""))
    gates.append((name, bool(ok)))

def cited(name, detail):
    print(f"  [CITED] {name}  {detail}")

# dimension vectors over (M, L, T), columns ordered (M, L, T)
G_MLT    = np.array([-1, 3, -2], dtype=float)   # G:    M^-1 L^3 T^-2
HBAR_MLT = np.array([ 1, 2, -1], dtype=float)   # hbar: M L^2 T^-1  (action)
C_MLT    = np.array([ 0, 1, -1], dtype=float)   # c:    L T^-1

# ==========================================================================
print("=" * 70)
print("BLOCK 1a -- SI: charge is a DECLARED 4th base unit (the ghc gap)")
print("=" * 70)
# In SI, Q is an independent base dimension by CONVENTION. Reproduce ghc's
# rank-3-of-4 gap over (M,L,T,Q): G,hbar,c all carry Q-exponent 0.
dim_MLTQ = {
    "c":    np.array([ 0, 1, -1, 0], dtype=float),
    "hbar": np.array([ 1, 2, -1, 0], dtype=float),
    "G":    np.array([-1, 3, -2, 0], dtype=float),
}
ghc_Q = np.array([dim_MLTQ["c"], dim_MLTQ["hbar"], dim_MLTQ["G"]])
rank_SI = np.linalg.matrix_rank(ghc_Q)
print(f"  rank({{G,hbar,c}} over (M,L,T,Q_declared)) = {rank_SI} of 4")
print("  -> the '4th axis' Q is present ONLY because SI posits it as a base unit.")
gate("SI reproduces ghc: rank 3 < 4 (Q declared a base dimension)", rank_SI == 3,
     f"rank={rank_SI}")

# ==========================================================================
print("=" * 70)
print("BLOCK 1b -- GAUSSIAN: Coulomb makes charge a MECHANICAL monomial")
print("=" * 70)
# Gaussian Coulomb law: F = q1 q2 / r^2  (no 4 pi eps0).
# => [q]^2 = [F] [r]^2.  [F] = M L T^-2, [r]^2 = L^2.
force_MLT = np.array([1, 1, -2], dtype=float)   # M L T^-2
r2_MLT    = np.array([0, 2,  0], dtype=float)   # L^2
q2_MLT    = force_MLT + r2_MLT                  # [q]^2 = [F][r]^2
e_MLT     = q2_MLT / 2.0                         # [q]  = M^1/2 L^3/2 T^-1
print(f"  [q]^2 = [F][r^2] = (M L T^-2)(L^2) = {q2_MLT.astype(int)}  (M,L,T)  = M L^3 T^-2")
print(f"  [e]   = M^{e_MLT[0]:.1f} L^{e_MLT[1]:.1f} T^{e_MLT[2]:.1f}   (a pure mechanical monomial)")
gate("Gaussian [e] = (1/2, 3/2, -1) over (M,L,T)",
     np.allclose(e_MLT, [0.5, 1.5, -1.0]), f"{e_MLT}")

# Solve  A @ [a_G, a_hbar, a_c]^T = [e]   =>  e = G^a hbar^b c^d
A = np.column_stack([G_MLT, HBAR_MLT, C_MLT])   # 3x3, columns G,hbar,c
x = np.linalg.solve(A, e_MLT)                   # [a_G, a_hbar, a_c]
print(f"  solve e = G^a hbar^b c^d  ->  a_G={x[0]:+.3f}  a_hbar={x[1]:+.3f}  a_c={x[2]:+.3f}")
print(f"  => e = hbar^1/2 c^1/2 = sqrt(hbar c)   (G-exponent is EXACTLY 0)")
gate("charge monomial exponents = (a_G,a_hbar,a_c) = (0, 1/2, 1/2)",
     np.allclose(x, [0.0, 0.5, 0.5]), f"{x}")
gate("charge carries NO G  (a_G == 0: EM decoupled from gravity dimensionally)",
     abs(x[0]) < 1e-12, f"a_G={x[0]:+.3e}")

# Over (M,L,T), e adds no axis: {G,hbar,c,e} still rank 3.
mat_ghce = np.array([G_MLT, HBAR_MLT, C_MLT, e_MLT])
rank_gauss = np.linalg.matrix_rank(mat_ghce)
print(f"  rank({{G,hbar,c,e}} over (M,L,T)) = {rank_gauss}  (e adds NO new axis)")
gate("Gaussian: rank({G,hbar,c,e}) == 3  (charge is NOT a new dimension)",
     rank_gauss == 3, f"rank={rank_gauss}")

# ==========================================================================
print("=" * 70)
print("BLOCK 1c -- alpha: dimensionless AND G-free => a missing COUPLING")
print("=" * 70)
# alpha = e^2 / (hbar c)  (Gaussian).  Dimension vector:
alpha_dim = 2 * e_MLT - (HBAR_MLT + C_MLT)      # [e^2] - [hbar c]
print(f"  [alpha] = 2[e] - [hbar c] = {alpha_dim.astype(int)}  (M,L,T)  -> dimensionless")
gate("alpha = e^2/(hbar c) is dimensionless (zero dim vector)",
     np.allclose(alpha_dim, [0, 0, 0]), f"{alpha_dim}")
# alpha's G-exponent: alpha = G^(2a_G) hbar^(2a_hbar - 1) c^(2a_c - 1)
alpha_G_exp = 2 * x[0]
print(f"  alpha as a G,hbar,c monomial: G-exponent = 2*a_G = {alpha_G_exp:+.3f}")
gate("alpha has G-exponent 0  ({G,hbar,c} cannot fix the EM number alpha)",
     abs(alpha_G_exp) < 1e-12, f"G-exp={alpha_G_exp:+.3e}")

# Numeric anchor: alpha in CGS-Gaussian (e in statC/esu). GROUND TRUTH ~ 1/137.036.
E_ESU = 4.80320e-10     # statC (esu)     elementary charge, Gaussian
HBAR_CGS = 1.054572e-27 # erg s           reduced Planck constant
C_CGS = 2.997925e10     # cm s^-1         speed of light
alpha_num = E_ESU**2 / (HBAR_CGS * C_CGS)
ALPHA_TRUE = 1.0 / 137.035999   # CODATA ground truth
print(f"  alpha (CGS numeric) = {alpha_num:.6e} = 1/{1/alpha_num:.3f}")
print(f"  CODATA ground truth = {ALPHA_TRUE:.6e} = 1/137.036")
gate("alpha_num within 0.1% of CODATA 1/137.036",
     abs(alpha_num - ALPHA_TRUE) / ALPHA_TRUE < 1e-3, f"{alpha_num:.4e}")

# ==========================================================================
print("=" * 70)
print("BLOCK 2a -- U(1) winding number: the abelian topological charge")
print("=" * 70)
# charge = phase-twist (resonance-equations.md). For phi(s) = n s on S^1 -> S^1,
# winding W = (1/2pi) closed-int dphi = n (integer). Compute from the phase of
# z(s) = exp(i n s) by summing principal-branch angle increments (robust, no
# a-priori knowledge of n injected).
def winding(n, N=100000):
    s = np.linspace(0.0, 2*np.pi, N, endpoint=False)
    z = np.exp(1j * n * s)
    dz = np.angle(z[1:] * np.conj(z[:-1]))        # principal-branch dphi steps
    # close the loop (last -> first)
    dz_close = np.angle(z[0] * np.conj(z[-1]))
    total = (dz.sum() + dz_close) / (2 * np.pi)
    return total

for n in [1, 2, 3, -2]:
    W = winding(n)
    ok = abs(W - n) < 1e-6
    print(f"  n={n:+d}: winding W = {W:+.6f}  (integer target {n})")
    gate(f"winding(phi=n*s) == n for n={n:+d}  (pi_1(U(1))=Z)", ok, f"W={W:+.4f}")

# ==========================================================================
print("=" * 70)
print("BLOCK 2b -- spin sector carries only a 2-VALUED charge (pi_1(SO(3))=Z_2)")
print("=" * 70)
# A 2pi physical rotation lifts to -I in SU(2); 4pi to +I. Compute via
# U(theta) = exp(-i theta/2 sigma_z). This is the ONLY topological charge the
# orientation sector supplies (two-valued), unlike the integer U(1) winding.
sigma_z = np.array([[1, 0], [0, -1]], dtype=complex)
def su2_rot(theta):
    return np.array([[np.exp(-1j*theta/2), 0],
                     [0, np.exp(1j*theta/2)]], dtype=complex)
U_2pi = su2_rot(2*np.pi)
U_4pi = su2_rot(4*np.pi)
I2 = np.eye(2, dtype=complex)
print(f"  U(2pi) = diag({U_2pi[0,0]:+.3f}, {U_2pi[1,1]:+.3f})  ->  -I")
print(f"  U(4pi) = diag({U_4pi[0,0]:+.3f}, {U_4pi[1,1]:+.3f})  ->  +I")
gate("SU(2): U(2pi) = -I  (the 2-valued spinor sign, pi_1(SO(3))=Z_2)",
     np.allclose(U_2pi, -I2), "")
gate("SU(2): U(4pi) = +I  (only after 4pi does orientation charge close)",
     np.allclose(U_4pi, I2), "")

# ==========================================================================
print("=" * 70)
print("BLOCK 2c -- CITED homotopy of the order-parameter spaces")
print("=" * 70)
cited("pi_1(U(1)) = Z", "integer winding -> the abelian EM-like charge (Block 2a)")
cited("pi_1(T^k)  = Z^k", "phason-torus winding charges (k independent U(1)s)")
cited("pi_1(SO(3)) = Z_2", "orientation gives only the 2-valued spinor sign (Block 2b)")
cited("pi_2(SO(3)) = 0", "NO monopole/point-defect charge from pure orientation")
cited("pi_3(SO(3)) = Z", "texture/Hopf charge (a DIFFERENT, 3D invariant)")

# ==========================================================================
print("=" * 70)
print("GATE SUMMARY")
print("=" * 70)
n_ok = sum(1 for _, ok in gates if ok)
for name, ok in gates:
    print(f"  {'[ok]' if ok else '[FAIL]'} {name}")
print(f"\n  {n_ok}/{len(gates)} gates passed")
assert all(ok for _, ok in gates), "one or more gates FAILED"
print("  ALL GATES PASSED")
