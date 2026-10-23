#!/usr/bin/env python3
"""
derive-coupling-rg: try to DERIVE a Wilsonian coupling-RG (a β function for a
coupling, with a possible nontrivial fixed point) from the framework's OWN
structure — the one route that could force a dimensionless value / a scale.

The decisive first question: a coupling-RG needs an INTERACTION (a nonlinearity);
a free (quadratic) theory has β = 0 (the Gaussian fixed point) and nothing runs.
  A. Is the framework's core free? Its drive 𝓕 = 𝓔 + λL is QUADRATIC, so the
     dynamics is linear/free ⇒ β = 0. Demonstrated via the connected 4-point
     (Wick: it vanishes for a free field — no interaction to renormalize).
  B. The one framework-native NONLINEARITY is the gcd/LCM composition (the
     multiplicative structure of the integers) — the only candidate interaction.
  C. That multiplicative/arithmetic structure LIVES ON the terrain of the
     Bost-Connes system (a GENUINE-but-incomplete lead, not an identity), which
     HAS a genuine phase transition — a critical (inverse) TEMPERATURE β_c = 1
     from the pole of ζ. BUT that is a THERMODYNAMIC/KMS transition, NOT the
     Wilsonian coupling-RG β-function fixed point asked for (different objects);
     it is OWNED (Bost-Connes 1995); β_c=1 is a DIMENSIONLESS ratio (not an
     absolute scale); the ζ pole comes from BC's log-n Hamiltonian, not gcd/LCM
     alone; and rigorously deriving the framework's version is a research program.

Deterministic. numpy only. No network.
"""
import sys, math
import numpy as np

rng = np.random.default_rng(11)

print("=" * 76)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("derive-coupling-rg — can the framework's structure derive a running coupling?")
print("=" * 76)

# ======================================================================
# A. Is the framework's core free? (quadratic 𝓕 ⇒ β = 0)
# ======================================================================
print("\n(A) THE FRAMEWORK'S CORE IS FREE: 𝓕=𝓔+λL is quadratic ⇒ β=0 (ANALYTIC)")
print("    CONTENT (analytic, load-bearing): 𝓕 quadratic ⇒ Gaussian measure ⇒ β=0, the")
print("    Gaussian fixed point ⇒ no interaction vertex ⇒ nothing to renormalize ⇒ no")
print("    coupling-RG. The number below is only an ILLUSTRATION — the field is Gaussian")
print("    BY CONSTRUCTION, so its connected 4-point is analytically 0; measuring ≈0 just")
print("    confirms the RNG is Gaussian. It is NOT independent validation (would 'pass'")
print("    regardless); the analytic Wick argument is what carries C1.")
# illustration: â_k Gaussian with variance ∝ 1/k² (from 𝓔=∫½|∇θ|²). Build θ(x),
# and measure the connected 4-point ⟨θ⁴⟩_c = ⟨θ⁴⟩ − 3⟨θ²⟩². For a FREE (Gaussian)
# field this is 0 (Wick's theorem): no 4-point interaction ⇒ nothing to renormalize.
Nx = 256
k = np.fft.fftfreq(Nx, d=1.0/Nx)
k[0] = 1e6                                        # drop zero mode (no restoring force)
var = 1.0 / k**2
samples = 40000
th0 = []
for _ in range(samples):
    ak = (rng.standard_normal(Nx) + 1j*rng.standard_normal(Nx)) * np.sqrt(var/2)
    th = np.real(np.fft.ifft(ak) * Nx)
    th0.append(th[0])
th0 = np.array(th0)
m2 = np.mean(th0**2)
m4 = np.mean(th0**4)
connected4 = m4 - 3*m2**2
print(f"    free-field ⟨θ²⟩ = {m2:.4f},  ⟨θ⁴⟩ = {m4:.4f},  3⟨θ²⟩² = {3*m2**2:.4f}")
print(f"    connected 4-point ⟨θ⁴⟩_c = ⟨θ⁴⟩ − 3⟨θ²⟩² = {connected4:.4f}  "
      f"(→ 0, rel {abs(connected4)/(3*m2**2):.2%})")
gA = abs(connected4)/(3*m2**2) < 0.05
print(f"    -> connected 4-point ≈ 0 (Wick), consistent with the analytic β=0. The")
print(f"       framework's core is FREE: nothing runs, no coupling-RG. (Illustration "
      f"consistent: {'yes' if gA else 'NO'}.)")

# ======================================================================
# B. the one native nonlinearity: gcd/LCM composition
# ======================================================================
print("\n(B) THE ONE FRAMEWORK-NATIVE NONLINEARITY: gcd/LCM composition")
pairs = [(12, 18), (8, 12), (6, 10)]
for a, b in pairs:
    print(f"    compose contexts {a},{b}:  gcd={math.gcd(a,b)}, lcm={a*b//math.gcd(a,b)}  "
          f"(nonlinear in a,b)")
print(f"    -> a coupling-RG needs an interaction; the ONLY nonlinearity native to the")
print(f"       framework is the gcd/LCM (multiplicative) composition of contexts. That")
print(f"       is the candidate interaction — and it is the multiplicative structure of")
print(f"       the integers.")

# ======================================================================
# C. the multiplicative structure = Bost-Connes: a real phase transition
# ======================================================================
print("\n(C) gcd/LCM lives on BOST-CONNES's terrain (multiplicative ℤ) — a real critical point")
def Z(beta, N=4000):
    # Bost-Connes partition function Z(β)=ζ(β)=Σ n^{−β}. Near β=1 the bare sum
    # converges far too slowly (ζ(1.01)≈100 needs ~10^40 terms); use Euler-Maclaurin.
    n = np.arange(1, N+1, dtype=np.float64)
    S = np.sum(n**(-beta))
    S += (N**(1-beta)/(beta-1) - 0.5*N**(-beta) + (beta/12.0)*N**(-beta-1)
          - (beta*(beta+1)*(beta+2)/720.0)*N**(-beta-3))
    return S
# CODE-CORRECTNESS CHECK ONLY: validate the ζ computation against exact closed forms.
# This confirms the code computes ζ; it is NOT evidence for a framework↔BC connection
# (it would pass regardless of whether Alignment Theory has anything to do with BC).
z2, z4 = Z(2.0), Z(4.0)
print(f"    code-check (ζ-fact, NOT BC-evidence): ζ(2) = {z2:.6f} (π²/6 = {math.pi**2/6:.6f}); "
      f"ζ(4) = {z4:.6f} (π⁴/90 = {math.pi**4/90:.6f})")
gval = abs(z2 - math.pi**2/6) < 1e-4 and abs(z4 - math.pi**4/90) < 1e-4
print("      β (inverse temp)    Z(β)=ζ(β)        1/(β−1)+γ (pole asymptote)")
gamma = 0.5772156649
for beta in [3.0, 2.0, 1.5, 1.1, 1.01, 1.001]:
    print(f"      {beta:6.3f}            {Z(beta):11.4f}      {1/(beta-1)+gamma:11.4f}")
diverges = Z(1.001) > 100 * z2 and abs(Z(1.001) - (1/0.001 + gamma)) / Z(1.001) < 0.01
gC = gval and diverges
print(f"    -> Z(β)=ζ(β) DIVERGES as β→1⁺ like 1/(β−1)+γ (the pole of ζ at s=1): the")
print(f"       Bost-Connes system HAS a genuine phase transition at critical")
print(f"       inverse-temperature β_c=1. IMPORTANT: this ζ pole comes from BC's log-n")
print(f"       Hamiltonian (H|n⟩=log n·|n⟩ ⇒ Z=Σn^{{−β}}=ζ), NOT from gcd/LCM alone —")
print(f"       gcd/LCM gives only the divisibility lattice, not the dynamics. So the")
print(f"       framework's structure LIVES ON BC's terrain but does NOT by itself")
print(f"       reproduce BC's transition. (ζ code-check: {'ok' if gC else 'FAIL'}.)")

allpass = gA and gC
print("\n" + "=" * 76)
print("VERDICT:", "checks consistent." if allpass else "CHECK FAILURE.")
print("A coupling-RG is NOT derivable from the framework's core as it stands: the core is")
print("a FREE (quadratic) theory — β=0, the Gaussian fixed point, nothing runs (analytic;")
print("the 4-point ≈0 is an illustration, not proof). A coupling-RG needs an INTERACTION,")
print("and the ONLY nonlinearity native to the framework is the gcd/LCM (multiplicative)")
print("composition. That structure LIVES ON the terrain of the Bost-Connes arithmetic")
print("system (the multiplicative structure of ℤ), which genuinely HAS a phase transition")
print("at critical inverse-temperature β_c=1 (the pole of ζ). BUT, brutally honest:")
print("(1) the connection is a GENUINE-but-incomplete LEAD, not an identity — BC is a full")
print("    C*-dynamical system (a C*-algebra + the log-n time evolution + KMS states +")
print("    the Ẑ*≅Gal(ℚ^ab/ℚ) symmetry); gcd/LCM supplies only the divisibility lattice,")
print("    and the ζ pole itself comes from the log-n Hamiltonian, not from gcd/LCM.")
print("(2) BC's transition is THERMODYNAMIC/KMS — a critical inverse-TEMPERATURE — NOT a")
print("    Wilsonian coupling-RG β-function fixed point (a coupling g running with ENERGY")
print("    SCALE μ). They are DIFFERENT objects, colliding only in the symbol β. Even the")
print("    generous stat-mech 'critical point ↔ RG fixed point' reading gives coarse-")
print("    graining RG (fixing critical EXPONENTS) — still a temperature ratio, never a")
print("    running coupling or a scale. So recasting BC as the asked-for coupling-RG is")
print("    itself the unbuilt part.")
print("(3) β_c=1 is a DIMENSIONLESS ratio, not an absolute scale (consistent with all our")
print("    prior results: the framework yields ratios); BC is OWNED physics (Bost-Connes")
print("    1995); building the framework's version is a RESEARCH PROGRAM; and tuning an")
print("    added interaction to have a fixed point is the numerology trap, not a")
print("    derivation. NET: 'derive a coupling-RG' → NO. We located a genuine")
print("THERMODYNAMIC/KMS critical point on the framework's arithmetic terrain (β_c=1, the")
print("ζ pole) and NAMED the correct frontier (Bost-Connes); whether it can be recast as")
print("a Wilsonian coupling-RG fixed point is unbuilt. The frontier is real and named; it")
print("is not crossed tonight.")
print("=" * 76)
