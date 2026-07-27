#!/usr/bin/env python3
"""
"THERE IS NO VACUUM OF NOTHING — we are fish in the water." Fully vet the substrate-vacuum:
pin the medium's density/stiffness NUMERICALLY, and confront it with the real tests.

CKR's healthy reframe: the vacuum is a MEDIUM with properties, so its ONE scale supplies the
input the scale-freedom theorem always required — the framework's job is then the dimensionless
structure ON TOP. This calc does the vetting, honestly labelling every number DERIVED vs INPUT
vs CONSTRAINED:
  §1 the medium's scale = the PLANCK scale (IF gravity is its elastic response): density,
     stiffness, energy density — and the elastic relation c² = stiffness/density. (These are
     INPUT — defined by measured G,ℏ,c — not derived; scale-freedom, satisfied not broken.)
  §2 the COSMOLOGICAL CONSTANT problem: a Planck-stiff vacuum predicts a vacuum energy ~10¹²³×
     the observed dark energy — the first hard, quantified problem the substrate-vacuum must face.
  §3 the LORENTZ test ("where's the grain of the water?"): a Planck-grained vacuum ⇒ modified
     photon dispersion ⇒ a gamma-ray-burst time delay. Fermi-LAT already EXCLUDES linear Planck
     granularity ⇒ the substrate must be Lorentz-invariant (not a naive lattice).
  §4 CKR's "harmonic phased array to amplify this": a phased array amplifies FIELDS, but the
     Planck stiffness means even the strongest lab field distorts the substrate by ~10⁻³⁰ — the
     SAME stiffness wall as §2. Amplification is for DETECTION (LIGO), not generation.
  §5 "gravity = distortion in the coupling of structure with the medium": the effective-index /
     strain picture — coherent, reproduces light-bending/redshift, but effective + strength input.
"""
import numpy as np
G   = 6.67430e-11        # m^3 kg^-1 s^-2  (CODATA)  — INPUT
hbar= 1.054571817e-34    # J s                        — INPUT
c   = 2.99792458e8       # m/s                        — INPUT
def approx(a,b,t=1e-3): return abs(a-b)<=t*max(1.0,abs(b))

print("="*76); print(" §1  The medium's scale = the PLANCK scale (density / stiffness) — INPUT, not derived"); print("="*76)
lP   = np.sqrt(hbar*G/c**3)          # Planck length  (the STIFFNESS/response scale — not the grain)
mP   = np.sqrt(hbar*c/G)             # Planck mass
EP_J = mP*c**2                       # Planck energy (J)
EP_GeV = EP_J/1.602176634e-10        # Planck energy in GeV
rhoP = mP/lP**3                      # Planck mass density  = c^5/(hbar G^2)
stiff= rhoP*c**2                     # Planck pressure / energy density = bulk stiffness (Pa = J/m^3)
print(f"  IF gravity is the substrate's elastic response, dimensional analysis fixes its STIFFNESS")
print(f"  scale to the Planck scale (the only length from G,ℏ,c):")
print(f"    response scale   ℓ_P = √(ℏG/c³)   = {lP:.3e} m   (the stiffness scale — NOT necessarily the")
print(f"                                                    lattice GRAIN; §3 disfavors a literal grain here)")
print(f"    medium DENSITY   ρ_P = c⁵/(ℏG²)   = {rhoP:.3e} kg/m³")
print(f"    medium STIFFNESS K   = ρ_P c²     = {stiff:.3e} Pa   (= Planck energy density J/m³)")
print(f"    Planck energy    E_P             = {EP_GeV:.3e} GeV")
# DEFINITIONAL (not a check): K is ASSIGNED as ρ_P·c², so K/ρ_P = c² identically — it just says
# 'ρc² is the right dimensional combination for a wave-speed-c medium', verifying nothing physical.
c2_from_medium = stiff/rhoP
g1 = approx(c2_from_medium, c**2)
print(f"  DEFINITIONAL (K≡ρc², not an independent test): stiffness/density = {c2_from_medium:.3e} = c²"
      f"  [{'ok' if g1 else 'FAIL'}]")
print(f"  HONEST VALENCE: scale-freedom is UNTOUCHED here — we INPUT the measured G,ℏ,c, the Planck")
print(f"  scale falls out by dimensional analysis (zero framework content — any student gets it from")
print(f"  those three constants), and we RELABEL it 'the medium's density/stiffness'. Inputting one")
print(f"  scale is the neutral baseline EVERY dimensionful theory performs — neither an achievement")
print(f"  nor a failure. The framework contributes the INTERPRETATION ('there is a medium'), NOT the")
print(f"  number. Its actual job remains the dimensionless RATIOS riding on this input scale.")

print(); print("="*76); print(" §2  The cosmological-constant problem: a Planck-stiff vacuum over-predicts by ~10¹²³"); print("="*76)
H0   = 67.4*1e3/(3.0857e22)          # Hubble constant s^-1 (67.4 km/s/Mpc)
rho_crit = 3*H0**2/(8*np.pi*G)       # critical density kg/m^3
Omega_L = 0.685
rho_L_energy = Omega_L*rho_crit*c**2 # observed dark-energy density  J/m^3
ratio = stiff/rho_L_energy
g2 = (1e120 < ratio < 1e126)
print(f"  observed dark-energy density (Λ)          = {rho_L_energy:.3e} J/m³")
print(f"  naive substrate (Planck) energy density   = {stiff:.3e} J/m³")
print(f"  ratio (predicted / observed)              = {ratio:.2e}  ≈ 10^{np.log10(ratio):.0f}  [{'ok' if g2 else 'FAIL'}]")
print(f"  ⇒ a Planck-stiff vacuum-medium over-predicts the vacuum energy by ~120 orders — the")
print(f"    COSMOLOGICAL-CONSTANT problem. Real, unsolved, and shared by ALL vacuum-medium theories")
print(f"    (not specific to this framework) — but the substrate-vacuum MUST eventually answer it.")
print(f"    (Framing-dependent but both standard: ~10¹²³ using the Planck-density/Λ ratio here;")
print(f"    ~10¹²⁰ using the QFT zero-point energy density with a Planck cutoff.)")

print(); print("="*76); print(" §3  The Lorentz test — 'where is the grain of the water?' (Fermi-LAT already bites)"); print("="*76)
# a Planck-grained vacuum ⇒ energy-dependent photon speed v=c[1−(E/E_QG)^n]; over a cosmological
# distance this is a spectral time delay Δt ≈ (E/E_QG)^n · T.  GRB 090510: E~31 GeV, z≈0.9.
E_ph_GeV = 31.0
T_travel = 7.3e9*3.156e7             # look-back time ~7.3 Gyr in s (order-of-magnitude LIV baseline)
dt_linear = (E_ph_GeV/EP_GeV)**1 * T_travel
dt_quad   = (E_ph_GeV/EP_GeV)**2 * T_travel
fermi_bound_s = 0.1                  # Fermi-LAT: no delay seen at the ~0.1 s level (E_QG,1>7.6 E_P)
g3 = (dt_linear > fermi_bound_s) and (dt_quad < fermi_bound_s)
print(f"  GRB 090510: a {E_ph_GeV:.0f} GeV photon over a ~7.3 Gyr baseline (order-of-magnitude — the exact")
print(f"  delay carries an O(1) redshift/cosmology integral at z≈0.9). Planck-grain delay:")
print(f"    LINEAR (n=1): Δt = (E/E_P)·T   = {dt_linear:.2f} s")
print(f"    QUADRATIC(n=2): Δt = (E/E_P)²·T = {dt_quad:.2e} s")
print(f"  Fermi-LAT saw NO such delay (E_QG,1 > 7.6 E_Planck for linear LIV; Vasileiou et al. 2013 —")
print(f"  the original Abdo et al. 2009 bound was ~1.2 E_P, which also excludes it): the ~{dt_linear:.1f} s")
print(f"  linear signature is EXCLUDED under either bound. [{'ok' if g3 else 'FAIL'}]")
print(f"  ⇒ the substrate CANNOT be a naive Planck-scale lattice (linear Lorentz violation is ruled")
print(f"    out); it must be LORENTZ-INVARIANT by construction (or its grain is quadratic/sub-Planck,")
print(f"    Δt~{dt_quad:.0e} s, unconstrained). THIS is the real, falsifiable frontier of 'no vacuum")
print(f"    of nothing' — the water is real, but its grain is invisible so far, and that constrains it.")

print(); print("="*76); print(" §4  'A harmonic phased array to amplify this' — blocked by the SAME stiffness wall"); print("="*76)
# a phased array amplifies FIELDS (∝N² focus, or Q resonance). The gravity it sources from field
# energy density u over size L is a spacetime strain h ~ G u L² / c⁴. Try the strongest lab field.
u_field = 3e14                        # J/m³: energy density at extreme focused-laser intensity ~1e23 W/m²
L = 1.0                               # m
h_strain = G*u_field*L**2/c**4
g4 = (h_strain < 1e-25)               # utterly negligible
print(f"  best amplified lab field energy density   u ≈ {u_field:.0e} J/m³ (extreme focused laser)")
print(f"  as a fraction of the substrate stiffness  u/K = {u_field/stiff:.1e}  (~10⁻⁹⁹ of Planck)")
print(f"  spacetime strain it sources (h~GuL²/c⁴)   h ≈ {h_strain:.1e}  over L={L:.0f} m  [{'ok' if g4 else 'FAIL'}]")
print(f"  ⇒ even the strongest amplified field distorts the substrate by ~10⁻³⁰ — negligible, and")
print(f"    for the SAME reason §2 fails: the medium is Planck-STIFF (~10¹¹³ Pa), and no phased array")
print(f"    reaches remotely near Planck energy density. Amplification helps you DETECT substrate")
print(f"    ripples (LIGO reaches h~10⁻²¹ by coherent/interferometric gain), NOT generate strong ones.")
print(f"    You cannot 'amplify G' — G is fixed; you can only build a bigger field, which the stiffness")
print(f"    ignores.")

print(); print("="*76); print(" §5  'gravity = distortion in the coupling of structure with the medium'"); print("="*76)
print("  This is coherent as the EFFECTIVE-MEDIUM / varying-index picture of gravity (Eddington/")
print("  Dicke): a spatial distortion of the structure↔medium coupling acts as a varying effective")
print("  refractive index; matter/light follow its geodesics ⇒ reproduces LIGHT-BENDING and")
print("  gravitational REDSHIFT (the kinematics of GR). It matches the defect-gravity picture")
print("  (mass strains the medium; the strain IS the field). HONEST LIMITS (unchanged): it is")
print("  EFFECTIVE (the medium obeys its own elasticity, not Einstein–Hilbert); the coupling")
print("  STRENGTH = the medium's stiffness = an INPUT; and the medium's sound (spin-0/1) is not the")
print("  spin-2 graviton. So 'gravity = coupling distortion' is a good PICTURE, not a new derivation.")

assert g1 and g2 and g3 and g4, "a gate failed"
print(); print("="*76); print(" VERDICT — the numbers are the Planck scale (INPUT G,ℏ,c re-expressed); the tests bite"); print("="*76)
print("  DENSITY/STIFFNESS (what CKR asked for): IF the substrate is the gravitational vacuum, its")
print(f"  STIFFNESS scale is the PLANCK scale — density ~{rhoP:.1e} kg/m³, stiffness ~{stiff:.1e} Pa,")
print(f"  ℓ~{lP:.1e} m, with K=ρc² (the right dimensional combination). But these are the measured")
print("  G,ℏ,c re-expressed by dimensional analysis — INPUT, not derived, and NOT framework content:")
print("  scale-freedom is UNTOUCHED (inputting one scale is what every dimensionful theory does). The")
print("  framework contributes the LABEL 'there is a medium', not the number. Its reachable job stays")
print("  the dimensionless RATIOS riding on this input scale (e.g. the φ³ limit-cycle ratio; mass ratios).")
print()
print("  THE SUBSTRATE-VACUUM MUST SURVIVE TWO HARD, QUANTIFIED TESTS:")
print("   (1) COSMOLOGICAL CONSTANT: a Planck-stiff vacuum over-predicts vacuum energy by ~10¹²³.")
print("   (2) LORENTZ INVARIANCE: Fermi-LAT excludes linear Planck granularity — the substrate must")
print("       be Lorentz-invariant by construction (its grain is invisible so far). This is the real,")
print("       falsifiable frontier of 'there is no vacuum of nothing'.")
print("  AND: a harmonic phased array cannot amplify gravity (Planck stiffness ⇒ h~10⁻³⁰ from the")
print("  strongest lab field); amplification is for DETECTION, not generation. Gravity-as-coupling-")
print("  distortion is a coherent effective-medium PICTURE (light-bending/redshift), strength = input.")
print("  Honest full vetting: numbers pinned to Planck/input; two constraints quantified; no free G.")
print("  (Computed assessment, not a canon ruling.)")
print("done.")
