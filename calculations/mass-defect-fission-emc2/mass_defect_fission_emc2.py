#!/usr/bin/env python3
"""
mass-defect-fission-emc2 — testing Wheeler ledger row I3.

CLAIM (Ken Wheeler, "Uncovering the Missing Secrets of Magnetism"):
    E = mc^2 is false. In a nuclear reaction NO matter is converted to
    energy; the blast is merely "released inertia."

TEST: Take the measured atomic masses (ground truth) of the D+T -> He-4 + n
fusion reaction, compute the mass defect Delta_m, convert it with the
u -> MeV/c^2 factor, and compare to the independently measured reaction
energy Q. If the mass defect predicts the measured energy, then mass IS
converted and E = mc^2 holds. Add the fission context (~200 MeV / U-235)
as a second, independent instance, and settle the "c^2 is a terminal
velocity" confusion by dimensional analysis.

Pure Python. No numpy/scipy. No file I/O. Only the constants given as
ground truth are used; nothing is invented.
"""

# ---------------------------------------------------------------------------
# GROUND TRUTH (atomic masses in unified atomic mass units, u)
# 1 u = 931.49410242 MeV/c^2   (the mass-energy equivalent of one u)
# ---------------------------------------------------------------------------
U_TO_MEV = 931.49410242          # MeV per u (this factor already carries c^2)

M_D   = 2.01410177812            # deuterium-2   (u)
M_T   = 3.01604928               # tritium-3     (u)
M_HE4 = 4.00260325413            # helium-4      (u)
M_N   = 1.00866491588            # neutron       (u)

Q_MEASURED = 17.59               # measured D+T -> He-4 + n reaction energy (MeV)

# fission context (ground truth):
FISSION_MEV      = 200.0         # ~ energy released per U-235 thermal fission (MeV)
FISSION_DM_OVER_M = 0.09         # ~ fractional mass loss per fission (percent)
A_U235           = 235          # nucleon count / mass number of U-235 (definitional);
                               #   m(U-235)/u ~= 235 to the precision this test needs


def banner(title):
    print("=" * 70)
    print(title)
    print("=" * 70)


# ---------------------------------------------------------------------------
# TEST 1 — the mass defect of D+T -> He-4 + n predicts the measured Q
# ---------------------------------------------------------------------------
banner("TEST 1  D + T  ->  He-4 + n   (mass defect vs measured Q)")

reactants = M_D + M_T
products  = M_HE4 + M_N
dm_u      = reactants - products          # mass LOST by the system (u)
q_pred    = dm_u * U_TO_MEV               # energy released, via E = dm * c^2 (MeV)

print(f"  reactants  m_D + m_T      = {reactants:.11f} u")
print(f"  products   m_He4 + m_n    = {products:.11f} u")
print(f"  mass defect  Delta_m      = {dm_u:.11f} u   (mass IS lost: > 0)")
print(f"  Delta_m * (MeV/c^2 per u) = {q_pred:.5f} MeV")
print(f"  measured Q                = {Q_MEASURED:.5f} MeV")
rel_err = abs(q_pred - Q_MEASURED) / Q_MEASURED
print(f"  relative error            = {rel_err*100:.4f} %   (gate: < 1%)")

# ---------------------------------------------------------------------------
# TEST 2 — sign of the defect: mass is lost and reappears as energy
# ---------------------------------------------------------------------------
banner("TEST 2  direction of conversion")

print(f"  Delta_m = {dm_u:.11f} u > 0  ->  the products weigh LESS than the")
print(f"  reactants. The missing mass ({dm_u:.6f} u) is exactly the energy")
print(f"  released, via E = Delta_m * c^2 = {q_pred:.3f} MeV.")
print("  Matter was converted to energy. This is not 'released inertia'")
print("  with mass conserved -- the scale reads less afterward.")

# ---------------------------------------------------------------------------
# TEST 3 — fission context: ~200 MeV per U-235 <-> Delta_m/m ~ 0.09%
# ---------------------------------------------------------------------------
banner("TEST 3  fission context  (U-235, ~200 MeV per atom)")

dm_fission_u  = FISSION_MEV / U_TO_MEV                 # mass lost per fission (u)
dm_over_m_pct = dm_fission_u / A_U235 * 100.0          # fractional loss (percent)

print(f"  energy per fission        = {FISSION_MEV:.1f} MeV")
print(f"  -> mass lost per fission  = {dm_fission_u:.6f} u")
print(f"  m(U-235) ~= A             = {A_U235} u   (mass number, definitional)")
print(f"  Delta_m / m               = {dm_over_m_pct:.4f} %")
print(f"  ground-truth Delta_m / m  = {FISSION_DM_OVER_M:.2f} %")
print("  A ~0.09% real mass loss per atom, multiplied over Avogadro-many")
print("  atoms, is the entire yield of a fission device. Small fraction,")
print("  enormous absolute energy -- because c^2 is a huge number.")

# ---------------------------------------------------------------------------
# TEST 4 — c^2 is a speed-squared (m^2/s^2), not a "terminal velocity"
# ---------------------------------------------------------------------------
banner("TEST 4  units of c^2  (dimensional analysis)")

print("  [c]   = m / s            (c is a SPEED)")
print("  [c^2] = (m/s)^2 = m^2/s^2  (a speed-squared, NOT a velocity)")
print("  [E]   = [m][c^2] = kg * m^2/s^2 = joule.  Dimensionally exact.")
print("  In this notebook the u -> MeV/c^2 factor already carries the c^2,")
print("  so the '/c^2' in the mass unit and the '*c^2' in E = m c^2 cancel:")
print("  that is precisely why Delta_m[u] * 931.494 lands directly in MeV.")
print("  'c^2 as a terminal velocity' is a category error -- a squared")
print("  speed is not a speed.")

# ---------------------------------------------------------------------------
# GROUND-TRUTH GATE
# ---------------------------------------------------------------------------
banner("GATE")

assert dm_u > 0, "mass defect must be positive (products lighter than reactants)"
print(f"  [OK] Delta_m = {dm_u:.6f} u > 0")

assert rel_err < 0.01, f"D+T Q off by {rel_err*100:.3f}% (> 1% gate)"
print(f"  [OK] D+T predicted Q {q_pred:.3f} MeV matches measured {Q_MEASURED} MeV (<1%)")

assert abs(dm_over_m_pct - FISSION_DM_OVER_M) < 0.01, \
    f"fission Delta_m/m = {dm_over_m_pct:.4f}% off from {FISSION_DM_OVER_M}%"
print(f"  [OK] fission Delta_m/m {dm_over_m_pct:.4f}% matches ~{FISSION_DM_OVER_M}%")

# ---------------------------------------------------------------------------
# VERDICT
# ---------------------------------------------------------------------------
banner("VERDICT")
print("  Mass IS converted; E = mc^2 confirmed.")
print(f"  D+T -> He-4 + n mass defect Delta_m = {dm_u:.4f} u gives")
print(f"  Delta_m * c^2 = {q_pred:.2f} MeV, matching the measured Q = {Q_MEASURED} MeV")
print(f"  to {rel_err*100:.3f}% (< 1%). Fission's ~{FISSION_MEV:.0f} MeV/atom is a real")
print(f"  Delta_m/m = {dm_over_m_pct:.3f}% (~0.09%) mass loss. c^2 is m^2/s^2, a")
print("  speed-squared, not a velocity. Wheeler's 'released inertia, no")
print("  mass converted' claim (ledger I3) is directly refuted by the")
print("  measured mass defect. CLAIM I3: REFUTED.")
