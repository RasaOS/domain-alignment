"""
ghc-dimensional-basis
=====================
Do {G, hbar, c} define the substrate, and what is missing?

Four blocks, every gate touches a real object:

  1. DIMENSION MATRIX over (M,L,T). |det| = 2 (nonzero) => the three
     constants are dimensionally INDEPENDENT => a COMPLETE basis for
     mechanics. This is the "they fix a scale" result.

  2. INVERT the exponent matrix and reconstruct the Planck units as
     monomials G^a hbar^b c^d. Verify the exponents match the textbook
     Planck monomials AND the numbers match CODATA to ~1%.

  3. THE MISSING AXIS (charge). Extend the dimension system to (M,L,T,Q).
     {G,hbar,c} all carry Q-exponent 0 => rank 3 < 4 over MLTQ => they
     CANNOT span charge. alpha = e^2/(4*pi*eps0*hbar*c) is dimensionless
     but requires e (a Q-bearing constant): adding e raises the rank to 4.

  4. THE DIMENSIONLESS GAPS. The physics lives in the pure numbers that
     sit ON TOP of the Planck ruler: m_p/m_P, rho_Lambda/rho_P, the
     gravity/EM ratio for two protons, and alpha ~ 1/137. Computed/cited,
     not gated against the framework (it predicts none of them).

Numpy only. Deterministic. No network.
"""

import numpy as np

# --------------------------------------------------------------------------
# CODATA / measured inputs (SI). These are MEASURED, re-expressed below --
# nothing here is derived from the framework.
# --------------------------------------------------------------------------
G      = 6.674e-11        # m^3 kg^-1 s^-2   Newton constant
HBAR   = 1.0546e-34       # J s             reduced Planck constant
C      = 2.9979e8         # m s^-1          speed of light
KE     = 8.988e9          # N m^2 C^-2      Coulomb constant  (= 1/4 pi eps0)
E_CHG  = 1.602e-19        # C               elementary charge
M_P    = 1.6726e-27       # kg              proton mass
RHO_L  = 6.0e-27          # kg m^-3         dark-energy (Lambda) density ~0.69 rho_crit

# CODATA reference Planck values (for the ~1% numeric gate)
LP_REF  = 1.616e-35       # m
TP_REF  = 5.39e-44        # s
MP_REF  = 2.176e-8        # kg

gates = []
def gate(name, ok, detail=""):
    tag = "[ok]" if ok else "[FAIL]"
    print(f"  {tag} {name}" + (f"  {detail}" if detail else ""))
    gates.append((name, bool(ok)))

def cited(name, detail):
    print(f"  [CITED] {name}  {detail}")

# ==========================================================================
print("=" * 70)
print("BLOCK 1 -- dimension matrix over (M,L,T): is {G,hbar,c} a basis?")
print("=" * 70)
# dimension vectors, columns ordered (M, L, T)
dim_MLT = {
    "c":    np.array([ 0, 1, -1], dtype=float),   # velocity  L/T
    "hbar": np.array([ 1, 2, -1], dtype=float),   # action    M L^2 / T
    "G":    np.array([-1, 3, -2], dtype=float),   # M^-1 L^3 T^-2
}
# rows = the three constants, cols = (M,L,T)
M3 = np.array([dim_MLT["c"], dim_MLT["hbar"], dim_MLT["G"]])
det = np.linalg.det(M3)
print(f"  matrix (rows c,hbar,G ; cols M,L,T):\n{M3.astype(int)}")
print(f"  det = {det:+.6f}   |det| = {abs(det):.6f}")
gate("|det| == 2  (=> dimensionally independent => complete MLT basis)",
     round(abs(det)) == 2 and abs(abs(det) - 2.0) < 1e-9,
     f"|det|={abs(det):.3f}")

# ==========================================================================
print("=" * 70)
print("BLOCK 2 -- invert: rebuild Planck units as monomials G^a hbar^b c^d")
print("=" * 70)
# Exponent matrix A: columns are the dim-vectors of [G, hbar, c] over (M,L,T).
# Solve  A @ [a_G, a_hbar, a_c]^T = target_dimension  for each Planck unit.
A = np.column_stack([dim_MLT["G"], dim_MLT["hbar"], dim_MLT["c"]])  # 3x3
Ainv = np.linalg.inv(A)

targets = {
    "ell_P (L)": np.array([0, 1, 0], dtype=float),
    "t_P   (T)": np.array([0, 0, 1], dtype=float),
    "m_P   (M)": np.array([1, 0, 0], dtype=float),
}
# textbook exponents in the SAME [G, hbar, c] order
known = {
    "ell_P (L)": np.array([ 0.5,  0.5, -1.5]),   # sqrt(hbar G / c^3)
    "t_P   (T)": np.array([ 0.5,  0.5, -2.5]),   # sqrt(hbar G / c^5)
    "m_P   (M)": np.array([-0.5,  0.5,  0.5]),   # sqrt(hbar c / G)
}
const_vals = {"G": G, "hbar": HBAR, "c": C}
solved_ok = True
for label, tgt in targets.items():
    x = Ainv @ tgt   # [a_G, a_hbar, a_c]
    match = np.allclose(x, known[label], atol=1e-9)
    solved_ok &= match
    print(f"  {label}:  G^{x[0]:+.2f} hbar^{x[1]:+.2f} c^{x[2]:+.2f}   "
          f"(textbook {known[label]}) match={match}")
gate("exponent-solve reproduces the textbook Planck monomials", solved_ok)

# numeric reconstruction from the SOLVED exponents (not hardcoded formulas)
def monomial(x):
    return (G ** x[0]) * (HBAR ** x[1]) * (C ** x[2])
ellP = monomial(Ainv @ targets["ell_P (L)"])
tP   = monomial(Ainv @ targets["t_P   (T)"])
mP   = monomial(Ainv @ targets["m_P   (M)"])
print(f"  ell_P = {ellP:.4e} m   (CODATA {LP_REF:.3e})")
print(f"  t_P   = {tP:.4e} s   (CODATA {TP_REF:.3e})")
print(f"  m_P   = {mP:.4e} kg  (CODATA {MP_REF:.3e})")
def within(a, b, frac): return abs(a - b) / abs(b) < frac
gate("ell_P within 1% of CODATA", within(ellP, LP_REF, 0.01), f"{ellP:.4e}")
gate("t_P   within 1% of CODATA", within(tP,   TP_REF, 0.01), f"{tP:.4e}")
gate("m_P   within 1% of CODATA", within(mP,   MP_REF, 0.01), f"{mP:.4e}")

# Planck density and stiffness (the substrate scale, per substrate-vacuum-and-lorentz)
rhoP  = C**5 / (HBAR * G**2)          # kg m^-3
presP = C**7 / (HBAR * G**2)          # Pa  (= rhoP * c^2)
print(f"  rho_P (Planck density)   = {rhoP:.4e} kg/m^3   (cite substrate-vacuum-and-lorentz ~5.15e96)")
print(f"  c^7/(hbar G^2) (stiffness)= {presP:.4e} Pa      (~4.63e113)")
gate("Planck density within 1% of 5.155e96 kg/m^3", within(rhoP, 5.155e96, 0.01), f"{rhoP:.4e}")
gate("Planck stiffness within 1% of 4.633e113 Pa",  within(presP, 4.633e113, 0.01), f"{presP:.4e}")

# ==========================================================================
print("=" * 70)
print("BLOCK 3 -- the missing axis: charge (M,L,T,Q)")
print("=" * 70)
# dimension vectors over (M, L, T, Q).  G,hbar,c all carry Q-exponent 0.
dim_MLTQ = {
    "c":    np.array([ 0, 1, -1, 0], dtype=float),
    "hbar": np.array([ 1, 2, -1, 0], dtype=float),
    "G":    np.array([-1, 3, -2, 0], dtype=float),
    "e":    np.array([ 0, 0,  0, 1], dtype=float),   # elementary charge carries Q
}
ghc  = np.array([dim_MLTQ["c"], dim_MLTQ["hbar"], dim_MLTQ["G"]])
ghce = np.array([dim_MLTQ["c"], dim_MLTQ["hbar"], dim_MLTQ["G"], dim_MLTQ["e"]])
r_ghc  = np.linalg.matrix_rank(ghc)
r_ghce = np.linalg.matrix_rank(ghce)
print(f"  rank({{G,hbar,c}} over MLTQ)   = {r_ghc}   (of 4 axes)")
print(f"  rank({{G,hbar,c,e}} over MLTQ) = {r_ghce}")
gate("rank({G,hbar,c}) over MLTQ == 3  (cannot span charge)", r_ghc == 3, f"rank={r_ghc}")
gate("rank({G,hbar,c,e}) == 4  (e is the independent 4th axis)", r_ghce == 4, f"rank={r_ghce}")

# alpha is dimensionless but is NOT a G^a hbar^b c^d monomial:
# the only dimensionless monomial of {G,hbar,c} is the trivial one (rank 3 over
# MLT => nullspace is {0}) whose value is exactly 1, and alpha != 1.
nulldim = 3 - np.linalg.matrix_rank(M3)   # dimension of dimensionless-monomial space
alpha = KE * E_CHG**2 / (HBAR * C)        # = e^2/(4 pi eps0 hbar c)
print(f"  dimensionless-monomial space of {{G,hbar,c}} has dim {nulldim} "
      f"=> only the trivial monomial (value 1)")
print(f"  alpha = {alpha:.6e}  = 1/{1/alpha:.2f}   != 1  => alpha is NOT a G,hbar,c monomial")
gate("no nontrivial dimensionless {G,hbar,c} monomial (nullspace dim 0)", nulldim == 0)
gate("alpha != 1  (=> requires the charge input e, not reachable from G,hbar,c)",
     abs(alpha - 1.0) > 0.9, f"alpha={alpha:.4e}")

# ==========================================================================
print("=" * 70)
print("BLOCK 4 -- the dimensionless gaps (structure ABOVE the ruler)")
print("=" * 70)
# These are CITED/computed ratios. The framework predicts NONE of them --
# they are the pure numbers the Planck ruler does not fix.
r_mass = M_P / mP
r_cc   = RHO_L / rhoP
r_gem  = (G * M_P**2) / (KE * E_CHG**2)   # gravity/EM between two protons
cited("m_proton / m_Planck   (mass hierarchy)", f"= {r_mass:.3e}")
cited("rho_Lambda / rho_Planck (cosmological constant)", f"= {r_cc:.3e}")
cited("G m_p^2 / (k_e e^2)    (gravity/EM, two protons)", f"= {r_gem:.3e}")
cited("alpha  (fine-structure)", f"= {alpha:.4e} = 1/{1/alpha:.1f}")
# sanity: these are consistency checks that the ratios landed in the cited
# order of magnitude (a real computed check on m_p, m_P etc., not a tautology).
gate("m_p/m_P in decade [1e-20, 1e-19]", 1e-20 <= r_mass <= 1e-19, f"{r_mass:.2e}")
gate("rho_L/rho_P near 1e-123 (within 2 decades)", 1e-125 <= r_cc <= 1e-121, f"{r_cc:.2e}")
gate("gravity/EM near 8e-37 (within a decade)", 1e-37 <= r_gem <= 1e-36, f"{r_gem:.2e}")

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
