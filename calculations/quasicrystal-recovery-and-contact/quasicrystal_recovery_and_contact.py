#!/usr/bin/env python3
"""
TEST-FIRST (CKR chose the quasicrystal substrate over the divisor lattice):
before rewriting canon, test two things the choice implicitly claims —
  A. RECOVERY: what does 'only harmonics that divide the cycle persist' BECOME on a
     quasicrystal? Which of the divisor framework's content survives, and which drops?
  B. CONTACT: does the quasicrystal substrate make contact with MEASURED reality in a
     way the divisor lattice never did? (Real i-QCs exist; and they carry a unique,
     measured excitation — the PHASON — that maps onto the framework's 'everything is
     phase' ontology; the divisor/periodic lattice has NO phason.)
  C. LEDGER: keep the same honesty — does switching escape the scale-freedom wall? (No.)

Nothing here asserts canon. It measures what the switch buys and costs.
"""
import numpy as np
phi  = (1 + 5**0.5) / 2
phc  = (1 - 5**0.5) / 2                 # Galois conjugate 1-phi = -1/phi
def approx(a, b, t=1e-9): return np.all(np.abs(np.asarray(a)-np.asarray(b)) <= t)
def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors(n): return sorted(d for d in range(1,n+1) if n%d==0)

# ======================================================================
print("="*72); print(" A. RECOVERY — what 'divide the cycle' BECOMES on the quasicrystal"); print("="*72)
# 'divide the cycle' is an ALGEBRAIC (subgroup) law, not a diffraction law:
# subgroups of ℤ/N ↔ divisors of N (Lagrange). Its self-similar analog on the
# quasicrystal is the φ-INFLATION tower φⁿ·ℤ[φ] — a single multiplicative branch.
N = 360
divs = divisors(N)
# subgroups of ℤ/N are exactly one per divisor (cyclic group): count = d(N)
n_subgroups = len(divs)
gA1 = (n_subgroups == 24) and (factor(360) == {2:3,3:2,5:1})
print(f"  DIVISOR framework: cycle ℤ/{N}, {N}=2³·3²·5.")
print(f"    sub-cycles = subgroups of ℤ/{N} ↔ divisors of {N} (Lagrange): {n_subgroups} of them.")
print(f"    they form a DIVISOR LATTICE = product of CHAINS of length 4,3,2 (one axis per prime;")
print(f"    the divisibility poset of 2³·3²·5, 24 nodes, rank-3). [{'ok' if gA1 else 'FAIL'}]")
print()
# quasicrystal analog of nested sub-cycles = the model-SET inflation chain φⁿΛ (φΛ ⊂ Λ).
# NOTE (adversarial-verifier fix E1): the *module* ℤ[φ] does NOT nest — φ is a UNIT
# (N(φ)=φ·φ'=−1, φ⁻¹=φ−1∈ℤ[φ]), so φⁿ·ℤ[φ]=ℤ[φ] for every n. What nests is the Delone/
# model SET Λ (φΛ ⊂ Λ, a strictly decreasing chain) — the acceptance-window scaling.
Nphi = phi*phc                                   # norm of φ = φ·φ' = −1  ⇒ φ is a unit
unit_check = approx(phi*(phi-1), 1.0)            # φ·(φ−1)=1 ⇒ φ⁻¹=φ−1 ∈ ℤ[φ]
print(f"  QUASICRYSTAL: self-similar sub-structure = the model-SET chain φⁿ·Λ (φΛ ⊂ Λ):")
print(f"    φ is a UNIT of ℤ[φ] — N(φ)=φ·φ'={Nphi:.0f}, φ⁻¹=φ−1 ({'ok' if unit_check else 'FAIL'}) — so the")
print(f"    MODULE does NOT nest (φⁿ·ℤ[φ]=ℤ[φ] ∀n); the NESTING lives on the point SET Λ.")
print(f"    it is a SINGLE-generator (rank-1) inflation orbit ×φ (integer ×φ³ on the primitive")
print(f"    icosahedral E∥, see six-d-embedding §4a), contrasted with the multi-prime grid.")
print(f"    (caveat: the FAITHFUL algebraic analog of the divisor grid is the ℤ[φ] IDEAL monoid,")
print(f"     which DOES branch on ℤ[φ]'s primes; the single φ-branch is the PHYSICAL inflation")
print(f"     self-similarity, a defensible choice for a physics substrate — not a forced collapse.)")
print()
print("  RECOVERED: the IDEA of nested, self-similar sub-structure ('cycles within cycles'),")
print("             as the φⁿΛ inflation chain.")
print("  DROPPED:   the specific integers — 360, the count 24, Base-60 — have NO analog in the")
print("             φ-inflation orbit (geometric, not arithmetic). That numerology does not")
print("             survive as fundamental; it was an artifact of choosing the modulus 360.")
print()
# small-prime residue {2,3,5}: near-trivial — a same-primes-different-origin tie, not carryover.
for g,order in [("I (rotations)",60),("I_h (full)",120)]:
    print(f"    |{g}| = {order} = {factor(order)}  — its primes are the icosahedral axis orders")
print("  ⇒ {2,3,5} appears on BOTH sides but for UNRELATED reasons: in 360 as a composite")
print("    circle-number's factors, in the icosahedron as rotation-axis orders. A same-primes")
print("    COINCIDENCE, not a carryover — and near-trivial: 2 and 3 sit in almost every finite")
print("    symmetry group; only 5 (five-fold) is a genuine quasicrystal signature. 360 itself")
print("    (2³·3²·5, its 24 divisors, Base-60) does NOT survive.")

# ======================================================================
print(); print("="*72); print(" B. CONTACT WITH REALITY — realization, τ-scaling, and the PHASON"); print("="*72)
# B1 — realization. Our six-d axes (from six-d-embedding) ARE the standard primitive
# icosahedral quasicrystal, which is PHYSICALLY REALIZED (Shechtman 1984, Nobel 2011).
print("  B1 REALIZATION (honest: contact-via-import, NOT a novel prediction):")
print("     under bridge (i)'s minimal-symmetry-breaking reduction, the framework is realized AS")
print("     a standard icosahedral quasicrystal (six-d-embedding: 6 five-fold axes, |cos|=1/√5).")
print("     Icosahedral was CHOSEN in that reduction, not forced by 'divide the cycle' — so the")
print("     framework lands on *a* realized i-QC, not uniquely on THE i-QC. That structure is REAL:")
print("     Al-Mn (Shechtman '84), Al-Pd-Mn, Al-Cu-Fe, Zn-Mg-Ho, Cd-Yb. The DIVISOR lattice matches")
print("     NO known physical substrate — so the framework's endpoint is at least physically")
print("     realizable, which the divisor framework's never was. (Realization ≠ prediction.)")
print()
# B2 — τ-scaling: a MEASURED, scale-free feature — a FAITHFULNESS check on the import (same
# category as B1), not an independent second contact. Reuse the axes.
A  = np.array([[0,0,1,1,phi, phi],[1,1,phi,-phi,0,0],[phi,-phi,0,0,1,-1]], float)
Ap = np.array([[0,0,1,1,phc, phc],[1,1,phc,-phc,0,0],[phc,-phc,0,0,1,-1]], float)
N6 = np.array(np.meshgrid(*([[-1,0,1]]*6), indexing='ij')).reshape(6,-1).T
kpar = np.linalg.norm(N6 @ A.T, axis=1)
fam = [float(x) for x in sorted(set(np.round(kpar[kpar>1e-6],3)))[:6]]
print("  B2 τ-SCALING (a faithfulness check on the import — same category as B1, not a prediction):")
print(f"     real i-QC diffraction is SELF-SIMILAR under scaling by τ=φ={phi:.4f} (textbook, measured).")
print(f"     |k∥| shells (sample): {fam}")
gB2 = approx(phi**3, 4.2360679, 1e-6)
print(f"     the integer-inflation EIGENVALUE on E∥ is φ³={phi**3:.4f} (six-d §4a verified φ³∈GL(6,ℤ);")
print(f"     φ,φ² are NOT integer maps — so ×φ³ is minimal for THIS primitive/P-type module. Real")
print(f"     high-quality F-type i-QCs [Al-Pd-Mn, Al-Cu-Fe] invert by ×φ; the TYPE-INDEPENDENT")
print(f"     statement is the τ=φ self-similarity of peak POSITIONS). [{'ok' if gB2 else 'FAIL'}]")
print()
# B3 — THE PHASON. Split the claim: (i) the EXISTENCE of a second, internal phase-like field is
# FORCED by cut-and-project (real, measured, genuine structural contact); (ii) the IDENTITY
# 'framework-phase = phason' is SPECULATIVE (name carries zero weight; concrete falsifier below).
print("  B3 THE PHASON (a genuine structural lead — split into what's forced vs what's speculative):")
theta=np.arctan(1/phi); c,s=np.cos(theta),np.sin(theta)
u_par, u_perp = np.array([c,s]), np.array([-s,c])   # the physical / internal axes in ℝ²
H=10; hs=np.array([(m,n) for m in range(-H,H+1) for n in range(-H,H+1)])
kp = 2*np.pi*( hs[:,0]*c + hs[:,1]*s)      # physical wavevector (phonon couples here)
kq = 2*np.pi*(-hs[:,0]*s + hs[:,1]*c)      # internal wavevector = Galois conjugate (phason)
m = np.abs(kp)>1e-9
orthog = u_par @ u_perp                     # E∥ ⊥ E⊥ : exactly 0 (orthogonal complements)
corr_signed = np.corrcoef(kp[m], kq[m])[0,1]   # signed corr over the symmetric module ≈ 0
gB3a = (abs(orthog) < 1e-12) and (abs(corr_signed) < 0.05)
print(f"     E∥ ⊥ E⊥: the physical and internal axes are ORTHOGONAL, u∥·u⊥ = {orthog:+.1e} (EXACT —")
print(f"     this is the load-bearing fact). k∥ and k⊥ are thus INDEPENDENT coordinates ⇒ the")
print(f"     substrate carries TWO phase fields, not one. [{'ok' if gB3a else 'FAIL'}]")
print(f"     (the signed corr(k∥,k⊥)={corr_signed:+.3f} is ≈0 BY CONSTRUCTION — a symmetric-sampling")
print(f"      identity, cov ∝ cs·(Var n−Var m)=0 — an illustration of the orthogonality, not a test.)")
# phonon: shift all atoms in E∥ by u∥ → each Bragg peak phase shifts by k∥·u∥ (∝ k∥).
# phason: shift the window in E⊥ by u⊥ → each Bragg peak phase shifts by k⊥·u⊥ (∝ k⊥).
u = 0.05
phonon_resp = kp*u                          # δ(phase) under a physical shift
phason_resp = kq*u                          # δ(phase) under an internal (window) shift
# verify the responses track DIFFERENT wavevectors: phonon∝k∥, phason∝k⊥, and since k∥⊥k⊥
# the two responses are themselves independent.
corr_resp = np.corrcoef(phonon_resp[m], phason_resp[m])[0,1]
gB3b = (approx(phonon_resp/ u, kp) and approx(phason_resp/u, kq) and abs(corr_resp)<0.1)
print(f"     phonon: peak phase shifts ∝ k∥ (physical displacement, acoustic ω→0, PROPAGATING).")
print(f"     phason: peak phase shifts ∝ k⊥ (window rearrangement) — DIFFUSIVE/over-damped at long")
print(f"             wavelength (ω~−iDk², NOT propagating). MEASURED signature: phason strain")
print(f"             broadens/shifts weak (large-k⊥) peaks (diffuse scattering); seen in real i-QCs.")
print(f"     the two responses are independent (corr={corr_resp:+.3f}). [{'ok' if gB3b else 'FAIL'}]")
print(f"     A PERIODIC / DIVISOR lattice has k⊥≡0 (no internal space) ⇒ NO phason. (Phasons exist in")
print(f"     ALL aperiodic/superspace crystals, so 'unique' is UNIQUE vs the periodic/divisor lattice,")
print(f"     the relevant comparison here — not 'unique to quasicrystals' among aperiodic structures.)")
print()
print("  (i) FORCED / GENUINE STRUCTURAL CONTACT: adopting the i-QC substrate makes E⊥ non-optional,")
print("      so a SECOND, independent, internal phase-like field (the phason) exists as a THEOREM —")
print("      real, measured, and impossible on the divisor lattice. That is a genuine, falsifiable")
print("      structural difference between the two substrate choices, independent of any naming.")
print("  (ii) SPECULATIVE / the identity 'framework's phase = phason' (flagged, NOT asserted):")
print("      the framework is a phase theory (force=∇φ, mass=phase inertia). BUT the two 'phases' are")
print("      DIFFERENT OBJECTS: the phason's phase is the perp-space phase of the DENSITY MODULATION")
print("      (where atoms sit in the window); the framework's is a QUANTUM/WAVE phase. The 'phase'+")
print("      '-on' name carries ZERO evidential weight. The framework's single phase maps more")
print("      naturally to the PHONON; the phason is a SECOND phase the framework did not contain or")
print("      demand — inherited from the substrate, not predicted.")
print("      CONCRETE FALSIFIER (the real test): mass=phase-inertia most naturally implies a")
print("      PROPAGATING mode, but measured phasons are DIFFUSIVE/over-damped — a direct tension.")
print("      A genuine test = DERIVE a specific phason property (elastic-constant ratio, diffusive")
print("      dispersion, k⊥-coupling) from a framework axiom and check it against the measured phason")
print("      hydrodynamics. That derivation does NOT exist yet — so this is a lead, not a result.")

# ======================================================================
print(); print("="*72); print(" C. LEDGER — same honesty applied to the new substrate"); print("="*72)
print("  SCALE-FREEDOM IS UNCHANGED: the quasicrystal substrate is still scale-free. φ, the")
print("  self-similar ratios, the symmetry, the phason are all DIMENSIONLESS structure — no mass,")
print("  no length, no coupling drops out. Switching substrates does NOT escape the wall; it")
print("  reorganizes the house. (A real i-QC has a lattice constant; the framework still can't")
print("  predict it — that needs an input, exactly as before.)")
print()
print("  WHAT THE SWITCH BUYS:")
print("   · RIGOR — the persistence law is a theorem (model-set diffraction), not a postulate.")
print("   · COHERENCE — one law, not two opposed ones; φ is the substrate's signature, not an add-on.")
print("   · REALIZATION — the substrate is realizABLE as a real, observed structure (i-QCs); the")
print("     divisor lattice is not a known physical substrate. (Realization, not prediction.)")
print("   · A PROSPECTIVE FALSIFIABLE HANDLE — the phason is a real, measured excitation the")
print("     framework's phase ontology COULD map onto. The framework does NOT predict it (it is")
print("     inherited from the adopted substrate, B1's status), and the identity is untested with")
print("     a live hurdle (inertia⇒propagating vs measured phasons diffusive). This is the first")
print("     PLACE the theory could touch data — a candidate contact, NOT contact already made.")
print("  WHAT IT COSTS:")
print("   · the 360 / 24 / Base-60 divisor numerology does NOT survive as fundamental (recovered")
print("     only as the crystalline/rational limit, and the specific integers drop). {2,3,5}")
print("     survives as the icosahedral alphabet; 360 does not.")

gates = dict(gA1=gA1, gA_unit=bool(unit_check), gB2=gB2, gB3a=gB3a, gB3b=gB3b)
assert all(gates.values()), f"a gate failed: {gates}"
print(); print("="*72); print(" VERDICT (calibrated after adversarial verification)"); print("="*72)
print("  RECOVERY: the quasicrystal recovers the IDEA of self-similar nesting — as the model-SET")
print("  inflation chain φⁿΛ (NOT the module ℤ[φ], which doesn't nest: φ is a unit) — and DROPS the")
print("  360/24/Base-60 numerology (no analog in a geometric φ-orbit). {2,3,5} recurs only as a")
print("  same-primes coincidence (icosahedral axis orders), not a carryover; 360 does not survive.")
print()
print("  CONTACT: honest and bounded. The substrate is physically REALIZABLE (real i-QCs exist;")
print("  the divisor lattice is not a known physical substrate) and reproduces the measured τ=φ")
print("  self-similarity — but both are contact-via-IMPORT (bridge (i) chose icosahedral), not")
print("  predictions, and the switch does NOT escape scale-freedom (no mass/length/coupling).")
print()
print("  THE PHASON — split honestly: the EXISTENCE of a second internal phase field is FORCED by")
print("  the substrate, real, and measured (genuine structural contact the divisor lattice can't")
print("  match). The IDENTITY 'framework's phase = phason' is SPECULATIVE — the two 'phases' are")
print("  different objects (density-modulation vs quantum/wave), the name carries no weight, and")
print("  there is a live falsifier (inertia⇒propagating vs measured phasons diffusive). It is the")
print("  first PLACE the theory could touch data — a candidate contact, not contact made.")
print()
print("  NET: the switch buys rigor + coherence + realizability + a PROSPECTIVE falsifiable handle;")
print("  it costs the divisor numerology; it does not break the scale-freedom wall. THE SHARP NEXT")
print("  TEST is concrete: derive a phason property (elastic-constant ratio, diffusive dispersion)")
print("  from a framework axiom and check it against measured i-QC phason hydrodynamics.")
print("  (Computed assessment, not a canon ruling — the substrate + the phason identification are")
print("   CKR's to decide.)")
print("done.")
