#!/usr/bin/env python3
"""
THE PHASON TEST — the first attempt to make CKR's framework touch MEASURED data.
Two computable contacts with real icosahedral-quasicrystal (i-QC) physics:

  §1 PHONON SECTOR (elastic isotropy, scale-free): does icosahedral symmetry FORCE
     the phonon elastic tensor to be ISOTROPIC (only 2 constants, like a liquid/glass)?
     Real i-QCs ARE measured to be elastically isotropic — a famous, unusual fact. This
     follows from our own ℓ=6 result (crystallographic-restriction): elasticity is a
     rank-4 (ℓ≤4) property, and icosahedral's first anisotropic invariant is ℓ=6 > 4,
     so no anisotropy can appear. Computed via SO(3) character projection.

  §2 PHASON SECTOR (the inertia test): the framework says 'mass = phase inertia'. An
     INERTIAL phase field obeys a wave equation ⇒ PROPAGATING modes ω = c·k (like the
     acoustic phonon). But real long-wavelength phasons are DIFFUSIVE ⇒ ω = −i·D·k²
     (over-damped, relaxational; Lubensky-Ramaswamy-Toner 1985; de Boissieu neutron
     data on i-AlPdMn). So the framework's inertial phase matches the PHONON; the
     phason can be 'the framework's phase' ONLY IF the framework's internal/hidden
     phase is NON-inertial. The data forces a real choice on the framework.

Scale-free throughout (a count; dimensionless dispersion FORMS). Not a canon ruling.
"""
import numpy as np
def approx(a,b,t=1e-9): return np.all(np.abs(np.asarray(a)-np.asarray(b))<=t)

# ---- SO(3) character projection (reused from crystallographic-restriction) ----
def chi(l, theta):
    if approx(theta % (2*np.pi), 0.0): return 2*l+1
    return np.sin((l+0.5)*theta)/np.sin(theta/2)
GROUPS = {   # (rotation angle, multiplicity) for the chiral polyhedral rotation groups
  "octahedral O (cubic)": [(0.0,1),(np.pi/2,6),(np.pi,9),(2*np.pi/3,8)],
  "icosahedral I":        [(0.0,1),(2*np.pi/5,12),(4*np.pi/5,12),(2*np.pi/3,20),(np.pi,15)],
}
def n_inv(elems, l):    # # of G-invariant spherical harmonics of degree l
    G = sum(c for _,c in elems)
    return round(sum(c*chi(l,th) for th,c in elems)/G)

print("="*72); print(" §1 PHONON SECTOR — does icosahedral symmetry FORCE elastic isotropy?"); print("="*72)
# The elasticity tensor (21 independent comps) decomposes under SO(3) as
#   2·(ℓ=0) ⊕ 2·(ℓ=2) ⊕ 1·(ℓ=4)   [dim 2·1 + 2·5 + 1·9 = 21]  (Backus/Forte–Vianello).
# # independent elastic constants for point group G = 2·a0 + 2·a2 + a4, a_ℓ = n_inv(ℓ,G).
print("  elasticity tensor decomposes under SO(3) as 2·(ℓ=0) ⊕ 2·(ℓ=2) ⊕ 1·(ℓ=4) (dim 21).")
print("  #constants(G) = 2·a₀ + 2·a₂ + a₄, a_ℓ = # of G-invariant degree-ℓ harmonics:")
print()
counts = {}
print(f"    {'group':22s}  a0 a2 a4   #elastic constants   isotropic?")
for name, elems in GROUPS.items():
    a0,a2,a4 = n_inv(elems,0), n_inv(elems,2), n_inv(elems,4)
    nC = 2*a0 + 2*a2 + a4
    counts[name] = nC
    print(f"    {name:22s}   {a0}  {a2}  {a4}        {nC}            {'YES (=isotropic, 2)' if nC==2 else 'no (anisotropic)'}")
# isotropic reference:
a0i,a2i,a4i = 1,0,0
print(f"    {'isotropic SO(3)':22s}   {a0i}  {a2i}  {a4i}        {2*a0i+2*a2i+a4i}            YES (λ, μ)")
g1 = (counts["icosahedral I"] == 2) and (counts["octahedral O (cubic)"] == 3)
print()
print(f"  ⇒ ICOSAHEDRAL: a₂=a₄=0 (first invariant ℓ=6 > 4) ⇒ {counts['icosahedral I']} constants = ELASTICALLY")
print(f"    ISOTROPIC. CUBIC: a₄=1 (cubic has an ℓ=4 invariant) ⇒ {counts['octahedral O (cubic)']} constants, anisotropic.")
print(f"    [{'ok' if g1 else 'FAIL'}]  This is the SAME ℓ=6 fact from crystallographic-restriction. It")
print(f"    is CONSISTENT WITH a measured property: real i-QCs (Al-Pd-Mn, Al-Cu-Fe...) ARE elastically")
print(f"    isotropic in the PHONON sector. BUT it is NON-DISCRIMINATING — elastic isotropy follows")
print(f"    from ANY icosahedral medium (pure group theory) and is shared by glasses/liquids; it does")
print(f"    NOT distinguish CKR's framework from a generic icosahedral solid. Contact-via-import, not")
print(f"    a prediction. (And '2 constants' is the phonon sector only; the full i-QC tensor has 5:")
print(f"    2 phonon + 2 phason K₁,K₂ + 1 coupling K₃ — see §3, the discriminating direction.)")

print(); print("="*72); print(" §2 PHASON SECTOR — the inertia test (corrected: over-damped, NOT non-inertial)"); print("="*72)
# A GAPLESS (Goldstone) phase field with BOTH inertia and damping obeys
#   ρ ∂²w/∂t² + Γ ∂w/∂t = K ∇²w   ⇒   ρω² + iΓω − Kk² = 0.
# Two roots: ω = (−iΓ ± √(4ρKk² − Γ²)) / (2ρ). The measured phason is the SLOW root.
def roots(k, rho, Gamma, K):
    disc = np.sqrt((4*rho*K*k**2 - Gamma**2).astype(complex))
    return (-1j*Gamma + disc)/(2*rho), (-1j*Gamma - disc)/(2*rho)
Gamma, K = 4.0, 1.0
kk = np.array([0.0, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0])
kstar = Gamma/(2*np.sqrt(1.0*K))              # crossover k* (for ρ=1) = 2.0
print("   Phonon (physical, momentum-conserving) is inertial-undamped ⇒ ω=±c·k, PROPAGATING — fine,")
print("   the framework's 'mass=phase inertia' maps to it. The question is the PHASON (internal).")
print("   Model a phason that DOES carry inertia (ρ≠0) AND is damped (Γ≠0):")
print()
# compare a MASSIVE phason (ρ=1) vs a nearly-massless one (ρ=0.001): SAME long-λ dispersion.
w_slow_massive = np.array([roots(x, 1.0,   Gamma, K)[0] for x in kk])
w_slow_light   = np.array([roots(x, 1e-3,  Gamma, K)[0] for x in kk])
print(f"     k                     : {[float(x) for x in kk]}")
print(f"     ω_slow  (ρ=1, MASSIVE) : {[complex(round(z.real,3), round(z.imag,3)) for z in w_slow_massive]}")
print(f"     ω_slow  (ρ→0, massless): {[complex(round(z.real,3), round(z.imag,3)) for z in w_slow_light]}")
print(f"     −iKk²/Γ  (ρ-independent): {[complex(0.0, round(-K*x**2/Gamma,3)) for x in kk]}")
# at long λ both equal the SAME diffusive −iKk²/Γ; the inertia is invisible (ρω²~k⁴ ≪ Γω~k²).
# at k well below k*, the MASSIVE and MASSLESS phason coincide (inertia invisible):
longwave = kk < 0.6*kstar                     # k ≪ k* : the honest hydrodynamic regime
rho_invisible = approx(w_slow_massive[longwave], w_slow_light[longwave], 5e-2)
# above k*, the MASSIVE phason develops a PROPAGATING branch (Re ω ≠ 0); the massless one never does:
prop_branch = (np.abs(w_slow_massive[kk > kstar].real).max() > 0.1) and \
              (np.abs(w_slow_light[kk > kstar].real).max() < 1e-6)
g2 = rho_invisible and prop_branch
print()
print(f"   crossover k* = Γ/(2√(ρK)) = {kstar:.2f}. For k ≪ k*: the inertial term ρω²(~k⁴) is SWAMPED")
print(f"   by the damping Γω(~k²), so BOTH the massive (ρ=1) and massless (ρ→0) phason give the SAME")
print(f"   measured ω=−iKk²/Γ — the inertia is INVISIBLE at long wavelength: {rho_invisible}")
print(f"   For k ≳ k*: the MASSIVE phason develops a PROPAGATING branch (Re ω≠0): {prop_branch}  [{'ok' if g2 else 'FAIL'}]")
print()
print(f"   ROOT CAUSE (rigorous): phason diffusivity is the absence of a conserved MOMENTUM conjugate")
print(f"   to the phason field (Lubensky-Ramaswamy-Toner 1985) — NOT literally 'zero mass'. Measured")
print(f"   long-λ phasons are diffusive (de Boissieu, neutron spin-echo, i-AlPdMn); at shorter λ they")
print(f"   cross over toward propagating (generalized hydrodynamics).")

assert g1 and g2, "a gate failed"

print(); print("="*72); print(" VERDICT (calibrated after adversarial verification — §2 was TOO HARSH)"); print("="*72)
print("  §1 (PHONON): a real, scale-free match to data, but NON-DISCRIMINATING. Icosahedral")
print("     symmetry forces phonon elastic ISOTROPY (2 constants), and real i-QCs are measured")
print("     isotropic — the ℓ=6 result showing up as a physical property. BUT elastic isotropy")
print("     follows from ANY icosahedral medium (and glasses have it too), so it does not")
print("     distinguish CKR's framework from a generic icosahedral solid. Contact-via-import.")
print()
print("  §2 (PHASON): CORRECTED (was too harsh; now guard the OTHER direction too). The earlier")
print("     'phason diffusive ⇒ framework's internal phase must be NON-inertial' does NOT follow —")
print("     for a gapless mode the inertial ρω²(~k⁴) is SWAMPED by damping Γω(~k²) at long λ, so a")
print("     MASSIVE-but-over-damped phason gives the SAME measured ω=−iDk² as an inertia-free one")
print("     (verified: massive ρ=1 and massless ρ→0 coincide below k*). The data cannot see the")
print("     inertia. BUT the honest status is 'mass=phase inertia is NOT EXCLUDED', not 'survives':")
print("     standard phason dynamics is FIRST-ORDER (Model A, Γ∂ₜw=K∇²w, NO inertial term); keeping")
print("     'mass=phase inertia' means ADDING a ρ∂ₜ²w term that is invisible at long λ — compatibility")
print("     by an unfalsifiable-at-long-λ parameter, not support. Root cause of diffusivity: no")
print("     conserved momentum conjugate to the phason (Lubensky-Ramaswamy-Toner), not 'zero mass'.")
print()
print("  ⇒ PHASON-IDENTITY STATUS: ALIVE-BUT-NON-DISCRIMINATING (not dead — the harsh 'non-inertial'")
print("    verdict is withdrawn; not confirmed — nothing here is framework-specific). Three readings,")
print("    all viable: (a) internal phase inertia-free ⇒ it is the phason; (b) framework's phase is")
print("    the phonon, phason a second thing; (c) internal phase inertial-but-over-damped ⇒ it is the")
print("    phason with 'mass=phase inertia' NOT EXCLUDED. Reading (c)'s propagating branch above")
print("    k*=Γ/2√(ρK) is FALSIFIABLE but NON-DISCRIMINATING: a massless Maxwell-Cattaneo/telegraph")
print("    mode (finite relaxation time τ, ZERO mass) gives the IDENTICAL branch (k*=1/2√(τD)). So")
print("    seeing a propagating phason confirms 'finite relaxation time', NOT 'mass=phase inertia' —")
print("    the same non-discriminating trap as §1. (My earlier 'CKR-favorable' label was over-generous.)")
print()
print("  THE SHARP, DISCRIMINATING NEXT TEST (what §1 could NOT give): apply the SAME icosahedral")
print("  group theory to the INTERNAL (phason) sector → 2 phason elastic constants K₁,K₂ (verified")
print("  by character projection: 2 phonon + 2 phason + 1 coupling = the 5 i-QC elastic constants).")
print("  The dimensionless ratio K₂/K₁ is DISCRIMINATING (it separates a real i-QC from an isotropic")
print("  glass, which §1's phonon isotropy cannot) — BUT symmetry fixes only the NUMBER (2), NOT the")
print("  ratio: K₂/K₁ is MATERIAL-dependent, bounded only by phason stability. So to make it a")
print("  PREDICTION the framework must supply an internal-sector variational/closure principle beyond")
print("  symmetry. That is the first place a discriminating dimensionless prediction could live —")
print("  and whether the closure rule pins K₂/K₁ into a sub-band is the next calc. Scale-freedom wall")
print("  unbroken. (Computed, not a canon ruling — which reading (a)/(b)/(c) holds is CKR's to decide.)")
print("done.")
