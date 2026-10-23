#!/usr/bin/env python3
"""
CKR's thesis: "the universe favors a TRIADIC closure process to form emergent structure
(n, 2n, 3n → emergent product)." Honest audit — separate the real principle from the
pattern-match, and locate 'three' honestly.

  §1 THE REAL PRINCIPLE (verified): closure → emergence. Two rigorous instances of
     triadic closure literally producing an emergent object.
  §2 'Three' IS genuinely prominent (several independent, UNEXPLAINED threes at the base).
  §3 BUT nature is not exclusively triadic — it uses 2,4,5,8 just as fundamentally
     (SU(3) itself makes BOTH 3 and 8). 'Universe favors three' is a striking observation,
     not a law; selection bias inflates the threes.
  §4 The session's refinement: {2,3} triadic is the COMMENSURATE (divisor) instinct; it grows
     to {2,3,5} (icosahedral) and then to φ (quasicrystal, incommensurate). The seed was
     generative; the substrate's actual closure is on FIVE (φ), not three.
"""
import numpy as np
def approx(a,b,t=1e-9): return np.all(np.abs(np.asarray(a)-np.asarray(b))<=t)
def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f

print("="*76); print(" §1  THE REAL PRINCIPLE (verified): closure → an emergent object"); print("="*76)
# (a) Cl(3,0): the THREE spatial generators close under the geometric product into the
# pseudoscalar I=e1e2e3 with I²=−1 — the emergent 'imaginary unit' of QM. (Pauli rep e_i=σ_i.)
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.array([[1,0],[0,-1]],complex)
I3 = sx@sy@sz                        # the three generators, multiplied (closed)
g1a = approx(I3, 1j*np.eye(2)) and approx(I3@I3, -np.eye(2))
print(f"  (a) Cl(3,0): 3 spatial generators e1,e2,e3 close ⇒ pseudoscalar I=e1e2e3 = i·𝟙, I²=−𝟙.")
print(f"      σxσyσz = i·𝟙 ? {approx(I3,1j*np.eye(2))} ;  I² = −𝟙 ? {approx(I3@I3,-np.eye(2))}   [{'ok' if g1a else 'FAIL'}]")
print(f"      ⇒ three directions CLOSE into an emergent √(−1) — the complex phase of QM (real, verified).")
# (b) baryon: THREE SU(3)-colour quarks close into a colour SINGLET (the emergent nucleon).
# 3⊗3⊗3 = 1 ⊕ 8 ⊕ 8 ⊕ 10 ; the antisymmetric ε_ijk part is the singlet (dim C(3,3)=1).
from math import comb
dim_check = 1 + 8 + 8 + 10
antisym_singlet = comb(3,3)          # totally-antisymmetric 3-index tensor in 3 colours = 1
g1b = (3**3 == dim_check) and (antisym_singlet == 1)
print(f"  (b) baryon: 3 coloured quarks close: 3⊗3⊗3 = 1⊕8⊕8⊕10 (dims {3**3}={dim_check}); the")
print(f"      antisymmetric ε_ijk piece = a colour SINGLET (dim {antisym_singlet}) = the emergent nucleon's")
print(f"      COLOUR wavefunction. [{'ok' if g1b else 'FAIL'}]")
print(f"  ⇒ 'closure → emergence' is the deep, correct principle. CAVEAT (verifier): both instances verify")
print(f"    THREE-FOLD closure by CARDINALITY (3 things close), NOT the thesis's specific n,2n,3n HARMONIC-")
print(f"    OVERTONE ladder — neither is an overtone series, and this calc does not test the harmonic claim.")

print(); print("="*76); print(" §2  'Three' IS strikingly prominent (independent, unexplained threes)"); print("="*76)
threes=[("generations of matter",3,"why 3? genuinely UNKNOWN — the purest mystery (not reducible to a closure)"),
        ("colours (SU(3), N_c)",3,"3 quarks → colour-neutral baryon (§1b) — a CLOSURE, size set by the group"),
        ("spatial dimensions",3,"→ the Cl(3,0) closure (§1a) — a CLOSURE")]
for name,n,why in threes:
    print(f"    {name:22s}: {n}   — {why}")
print(f"  ⇒ three UNRELATED threes. The strongest single datum for a 'why-three' intuition is GENERATIONS")
print(f"    — the one three NOT explained by a closure; colours and dimensions are closures whose SIZE is")
print(f"    set by the group/algebra, not by a standing preference for three (see §3). Real and striking;")
print(f"    'why so many threes?' is legitimate — but only generations is an unreduced mystery.")

print(); print("="*76); print(" §3  BUT nature is NOT exclusively triadic — 2,4,5,8 are just as fundamental"); print("="*76)
# SU(N) gauge bosons = N²−1 (the adjoint). SU(2)→3, SU(3)→8: the SAME 'triadic' colour group
# makes an OCTET of gluons. So 3 and 8 coexist in one structure.
for N in (2,3,5):
    print(f"    SU({N}): {N} fundamental states, but {N*N-1} gauge bosons (N²−1)"
          + ("   ← SU(2): a TRIPLE (W±,Z-ish)" if N==2 else ("   ← SU(3): an OCTET of 8 gluons, NOT 3" if N==3 else "")))
others=[("spacetime dimensions",4),("icosahedral / quasicrystal signature",5),
        ("E8 rank / octonions",8),("doublets, spin-½, parity (SU(2))",2)]
for name,n in others: print(f"    {name:38s}: {n}")
g3 = (2*2-1==3 and 3*3-1==8)         # 3 and 8 both appear (SU(2), SU(3))
print(f"  ⇒ nature's alphabet is SMALL INTEGERS (2, 3, 4, 5, 8, …), not three alone. SU(3) itself makes")
print(f"    both 3 AND 8. 'Favors three' is selection bias — the threes pop out, the eights don't. [{'ok' if g3 else 'FAIL'}]")
print()
# THE SELF-REFUTING BLOW: the SAME confinement that makes a 3-quark baryon makes a 2-quark meson.
meson = 3*3                          # 3 ⊗ 3̄ = 1 ⊕ 8 (dims 9 = 1+8): a colour singlet from TWO constituents
g3b = (meson == 1+8)
print(f"  THE SHARPEST BLOW: the SAME QCD confinement that closes 3 quarks into a baryon (§1b) closes")
print(f"  TWO into a meson: 3 ⊗ 3̄ = 1 ⊕ 8 (dims {meson}={1+8}) — a colour singlet from N=2. [{'ok' if g3b else 'FAIL'}]")
print(f"  So the flagship 'triadic' mechanism REFUTES ITSELF: one theory (SU(3)) makes an emergent object")
print(f"  from 2 (meson), from 3 (baryon), AND an octet of 8 (gluons). THE WHY: emergence happens at the")
print(f"  SMALLEST combination that forms a symmetry INVARIANT (a singlet), and that SIZE is dictated by")
print(f"  the group — 2 for fund⊗antifund, N for the antisymmetric top of SU(N). 'Three' is not preferred;")
print(f"  it is just what SU(3)'s antisymmetric top happens to be. The real law is 'smallest invariant-")
print(f"  forming closure', size set by the symmetry — NOT a triadic preference.")
g3 = g3 and g3b

print(); print("="*76); print(" §4  Where CKR's {2,3} shows up as {2,3,5} — an ANALOGY, with the coincidence flagged"); print("="*76)
# HONEST CORRECTION (verifier): §4 originally 'grew' the harmonic {2,3} into {2,3,5} via group-order
# factorizations — but that MATCHES SMALL INTEGERS across two DIFFERENT objects, exactly the §3 sin.
tetra, icosa = 12, 60                # PROPER-ROTATION groups T=A4, I=A5 (full: T_d=24, I_h=120 — same primes)
pt, pi = sorted(factor(tetra)), sorted(factor(icosa))
phi=(1+5**0.5)/2
g4 = (pt==[2,3] and pi==[2,3,5])
print(f"  |rotation group T (A4)| = {tetra} = {factor(tetra)} → primes {pt}")
print(f"  |rotation group I (A5)| = {icosa} = {factor(icosa)} → primes {pi}  (full T_d=24, I_h=120: same primes) [{'ok' if g4 else 'FAIL'}]")
print(f"  HONEST CAVEAT: these {{2,3}}/{{2,3,5}} are the PRIME FACTORS of GROUP ORDERS — a DIFFERENT object")
print(f"  from CKR's harmonic {{2,3}} (the n,2n,3n multiples). Sharing the label {{2,3}} is a SMALL-INTEGER")
print(f"  COINCIDENCE, not a causal 'growth' of the triadic seed — this calc must not (and does not) claim")
print(f"  the harmonic {{2,3}} 'becomes' the group-order {{2,3,5}}. (That would be the very §3 selection bias.)")
print(f"  WHAT IS REAL (from PRIOR calcs, not derived here): the session's OTHER work — icosahedral-235-")
print(f"  selection, six-d-embedding, fourier-module-selection — established that the substrate is an")
print(f"  icosahedral φ-QUASICRYSTAL ({{2,3,5}}, φ={phi:.4f}), and that the COMMENSURATE 'divide the cycle'")
print(f"  (n,2n,3n / divisor) instinct is SUPERSEDED there by the incommensurate φ-self-similar law. That")
print(f"  is the honest sense in which the triadic seed led somewhere richer — but it was established by")
print(f"  THOSE calcs (diffraction, embedding), NOT by matching {{2,3}} to a group order here.")

assert g1a and g1b and g3 and g4, "a gate failed"
print(); print("="*76); print(" VERDICT — closure→emergence YES; universe-favors-three NO (prominent, not a law)"); print("="*76)
print("  REAL & DEEP (keep it): 'closure under combination → emergent structure' is the correct")
print("  principle — verified with real objects (3 directions → the pseudoscalar i; 3 quarks → the")
print("  baryon). Emergence-by-closure is how the universe builds every layer. But it verifies")
print("  THREE-FOLD (cardinality) closure, NOT the thesis's specific n,2n,3n harmonic-overtone ladder.")
print()
print("  NOT a triadic law — and the flagship refutes itself: the SAME SU(3) confinement makes an")
print("  emergent singlet from 2 (meson 3⊗3̄), from 3 (baryon), and an octet of 8 (gluons). The real")
print("  law is 'emergence at the SMALLEST symmetry-INVARIANT-forming closure', whose SIZE the group")
print("  dictates (2 for fund⊗antifund, N for SU(N)'s antisymmetric top) — 'three' is just what SU(3)")
print("  happens to give, not a preference. Nature's alphabet is 2,3,4,5,8; the threes pop out")
print("  (selection bias). The one genuinely unexplained three is GENERATIONS (not a closure) — the")
print("  strongest honest datum a 'why-three' intuition can cite, and a real open problem.")
print()
print("  ON CKR's {2,3}→{2,3,5}→φ story (honest correction of my own §4): the substrate IS an")
print("  icosahedral φ-quasicrystal and the commensurate n,2n,3n/divisor instinct IS superseded there")
print("  by the incommensurate φ-law — but that was established by the DIFFRACTION/EMBEDDING calcs")
print("  (icosahedral-235-selection, six-d-embedding, fourier-module-selection), NOT by matching the")
print("  harmonic {2,3} to a group-order's prime factors (that match is a small-integer coincidence —")
print("  the very §3 bias). So the seed did lead somewhere richer ({2,3,5}/φ), but by real physics,")
print("  not by number-coincidence.")
print("  (Computed audit, not a canon ruling.)")
print("done.")
