#!/usr/bin/env python3
"""
BRIDGE (ii) / the 6-D embedding: does the icosahedral φ-quasicrystal — the
endpoint of bridge (i) — arise from a PERIODIC (commensurate) ℤ⁶ lattice, and
does that construction CONNECT the icosahedral {2,3,5} to the divisor-lattice
{2,3,5}, or are they different objects merely sharing a label?

Two separable questions, answered separately:
  A. TENSION (commensurate vs incommensurate): is the incommensurate φ-quasicrystal
     literally the shadow of an INTEGER lattice ℤ⁶, with φ entering only via the
     Galois conjugation √5 → −√5 of ℚ(√5)?  → if yes, the tension is RESOLVED:
     'divide the cycle' (commensurate) lives upstairs in ℤ⁶; φ is a projection artifact.
  B. BRIDGE (ii): does the 6 of ℤ⁶ and the {2,3,5} of the icosahedral construction
     map onto the divisor lattice of 360 = 2³·3²·5 (dimension = #primes = 3, extents
     = exponents)?  → i.e. is the group→lattice identification natural, or coincidence?

Standard construction (primitive icosahedral, Katz–Duneau / cut-and-project):
  ℝ⁶ = E∥ ⊕ E⊥, two 3-D spaces carrying the two Galois-conjugate 3-D irreps of the
  icosahedral group; E⊥ = σ(E∥) with σ: √5 ↦ −√5, i.e. φ ↦ φ' = (1−√5)/2 = −1/φ.
"""
import numpy as np

phi  = (1 + 5**0.5) / 2          # golden ratio
phc  = (1 - 5**0.5) / 2          # Galois conjugate 1-phi = -1/phi
def approx(a, b, t=1e-9): return np.all(np.abs(np.asarray(a) - np.asarray(b)) <= t)

# The 6 five-fold axis directions of the icosahedron (one per antipodal pair),
# and their Galois conjugates (φ → φ').  Columns of A (3×6) / Ap (3×6).
A  = np.array([[0,0,1,1,phi, phi],
               [1,1,phi,-phi,0,0],
               [phi,-phi,0,0,1,-1]], dtype=float)
Ap = np.array([[0,0,1,1,phc, phc],
               [1,1,phc,-phc,0,0],
               [phc,-phc,0,0,1,-1]], dtype=float)

print("="*72); print(" 1. The orthogonal split ℝ⁶ = E∥ ⊕ E⊥ (a genuine ℤ⁶ / hypercubic basis)"); print("="*72)
# b_i = (a_i, φ a'_i) ∈ ℝ⁶ ; claim: the 6 columns are mutually orthogonal, equal-norm
B = np.vstack([A, phi*Ap])                      # 6×6, columns b_i
G = B.T @ B
off = G - np.diag(np.diag(G))
g1 = approx(off, 0.0, 1e-9) and approx(np.diag(G), np.diag(G)[0], 1e-9)
print(f"  columns b_i = (a_i, φ·a'_i) ∈ ℝ⁶ :  Gram off-diagonal max = {np.abs(off).max():.2e}")
print(f"  equal norms |b_i|² = {np.diag(G)[0]:.6f} = 4+2φ = {4+2*phi:.6f}")
print(f"  => the 6 b_i are an ORTHOGONAL equal-norm basis ⇒ a scaled ℤ⁶ hypercubic")
print(f"     lattice, split orthogonally into E∥ (rows 0-2) ⊕ E⊥ (rows 3-5). [{'ok' if g1 else 'FAIL'}]")

print(); print("="*72); print(" 2. E∥ columns ARE the icosahedral 5-fold axes (pairwise cos = ±1/√5)"); print("="*72)
norms = (A*A).sum(0)
cos_offdiag = []
for i in range(6):
    for j in range(i+1,6):
        cos_offdiag.append((A[:,i]@A[:,j]) / (np.sqrt(norms[i])*np.sqrt(norms[j])))
cos_offdiag = np.array(cos_offdiag)
inv_sqrt5 = 1/np.sqrt(5)
g2 = approx(norms, 2+phi, 1e-9) and np.all(np.abs(np.abs(cos_offdiag) - inv_sqrt5) < 1e-9)
print(f"  all |a_i|² = 2+φ = {2+phi:.6f} : {approx(norms, 2+phi)}")
print(f"  all pairwise |cos| = 1/√5 = {inv_sqrt5:.6f} : {np.all(np.abs(np.abs(cos_offdiag)-inv_sqrt5)<1e-9)}")
print(f"     (1/√5 = arccos {np.degrees(np.arccos(inv_sqrt5)):.3f}° — the icosahedral 5-fold-axis angle)")
print(f"  => the 6 physical-space columns are the icosahedron's six 5-fold axes. [{'ok' if g2 else 'FAIL'}]")

print(); print("="*72); print(" 3. THE MECHANISM: E⊥ = Galois conjugate of E∥ (φ enters via √5↦−√5)"); print("="*72)
# Ap is literally A with phi replaced by its conjugate — verify φ' = 1-φ = -1/φ
g3 = approx(phc, 1-phi) and approx(phc, -1/phi) and approx(phi*phc, -1.0)
print(f"  φ' = 1−φ = {1-phi:.6f} = −1/φ = {-1/phi:.6f} ; φ·φ' = {phi*phc:.3f} (= −1)  [{'ok' if g3 else 'FAIL'}]")
print(f"  E⊥ is obtained from E∥ by the field automorphism σ of ℚ(√5): √5 ↦ −√5.")
print(f"  ⇒ the lattice ℤ⁶ is defined over ℤ (INTEGERS — commensurate); the irrational φ")
print(f"    of the quasicrystal is ENTIRELY a projection artifact of the Galois-conjugate")
print(f"    direction E⊥. Commensurate upstairs; φ only in the shadow.")

print(); print("="*72); print(" 4a. φ-inflation is an INTEGER lattice map (exact self-similarity upstairs)"); print("="*72)
# Seek integer M (6×6) inducing scale s on E∥ and σ(s) on E⊥ : B_full · M = diag(sI, σ(s) I) · B_full
Bfull = np.vstack([A, Ap])                       # 6×6, rows: E∥ (σ=+), E⊥ (σ=−)
Binv  = np.linalg.inv(Bfull)
found = {}
for name, s, sc in [("φ", phi, phc), ("φ²", phi**2, phc**2), ("φ³", phi**3, phc**3)]:
    D = np.diag([s,s,s, sc,sc,sc])
    M = Binv @ D @ Bfull                          # the map in the ℤ⁶ basis
    Mr = np.rint(M)
    is_int = approx(M, Mr, 1e-8)
    det = np.linalg.det(Mr)
    found[name] = (is_int, det, M)
    tag = "INTEGER" if is_int else f"not integer (max frac {np.abs(M-Mr).max():.3f})"
    print(f"  scale {name:>2} on E∥ (σ({name}) on E⊥): M is {tag}"
          + (f", det={det:+.0f}" if is_int else ""))
# the smallest integer inflation:
inflation = next((n for n in ("φ","φ²","φ³") if found[n][0]), None)
g4a = inflation is not None
if g4a:
    M = np.rint(found[inflation][2]).astype(int)
    ev = np.sort(np.linalg.eigvals(M.astype(float)).real)
    s = {"φ":phi,"φ²":phi**2,"φ³":phi**3}[inflation]; sc={"φ":phc,"φ²":phc**2,"φ³":phc**3}[inflation]
    print(f"  => smallest integer inflation is scale {inflation}: M ∈ GL(6,ℤ), det={found[inflation][1]:+.0f},")
    print(f"     eigenvalues {np.round(ev,4)} = {{{inflation}(×3)={s:.4f}, σ({inflation})(×3)={sc:.4f}}}. [{'ok' if g4a else 'FAIL'}]")
    print(f"     The incommensurate {inflation}-inflation of the quasicrystal IS an integer")
    print(f"     linear map on ℤ⁶ — self-similarity is commensurate upstairs.")

print(); print("="*72); print(" 4b. The icosahedral GROUP acts on ℤ⁶ by integer matrices (5-fold = signed perm)"); print("="*72)
# Rotation by 2π/5 about axis a1 (normalized) must permute the 6 axis-LINES {±a_i}.
def rot(axis, ang):
    u = axis/np.linalg.norm(axis); x,y,z = u; c,s2 = np.cos(ang), np.sin(ang); C=1-c
    return np.array([[c+x*x*C, x*y*C-z*s2, x*z*C+y*s2],
                     [y*x*C+z*s2, c+y*y*C, y*z*C-x*s2],
                     [z*x*C-y*s2, z*y*C+x*s2, c+z*z*C]])
R5 = rot(A[:,0], 2*np.pi/5)
# express R5·a_i as a signed unit combination of the a_j  (integer signed permutation)
P = np.zeros((6,6), dtype=int); ok_perm = True
for i in range(6):
    v = R5 @ A[:,i]
    matched = False
    for j in range(6):
        for sgn in (+1,-1):
            if approx(v, sgn*A[:,j], 1e-8):
                P[j,i] = sgn; matched = True; break
        if matched: break
    if not matched: ok_perm = False
order5 = ok_perm and approx(np.linalg.matrix_power(P,5), np.eye(6,dtype=int))
# does the integer group element commute with the integer inflation? (ℤ[φ]-linearity)
commute = g4a and approx(P @ M, M @ P) if g4a else False
g4b = ok_perm and order5 and commute
print(f"  R5 = rotation 2π/5 about a₁ maps each axis a_i to ±a_j (signed permutation): {ok_perm}")
print(f"  P is integer, P⁵ = I (order 5): {order5}")
print(f"  P commutes with the inflation M (both ℤ[φ]-linear): {commute}")
print(f"  => the icosahedral group AND the φ-inflation are BOTH integer maps on the same")
print(f"     ℤ⁶ — the whole structure is commensurate upstairs. [{'ok' if g4b else 'FAIL'}]")

print(); print("="*72); print(" 4c. Cut-and-project: the 3-D shadow is a genuine quasicrystal (5-fold, φ-scaled)"); print("="*72)
# accept lattice points whose E⊥ projection falls in a ball window; project to E∥.
R = 4; rng = range(-R, R+1)
pts, perps = [], []
grid = np.array(np.meshgrid(*([list(rng)]*6), indexing='ij')).reshape(6,-1).T   # (N,6) integer
proj_par  = grid @ A.T          # (N,3) physical
proj_perp = grid @ Ap.T         # (N,3) internal
win = 1.4                        # ball window radius in E⊥
acc = np.where(np.linalg.norm(proj_perp, axis=1) <= win)[0]
S_par  = proj_par[acc]
S_perp = proj_perp[acc]
# φ-inflation self-similarity: φ·(physical) has internal scaled by φ' (contraction) ⇒ still in window
infl_perp = phc * S_perp
still_in  = np.linalg.norm(infl_perp, axis=1) <= win + 1e-9
frac_closed = still_in.mean()
# 5-fold: shortest nonzero physical vectors should cluster along the 6 axis directions
d = np.linalg.norm(S_par, axis=1)
nz = S_par[d > 1e-6]; dn = d[d > 1e-6]
shortest = nz[np.argsort(dn)[:12]]
# count how many of the 12 shortest align with an axis line ±a_i
axis_hits = 0
for v in shortest:
    for i in range(6):
        cang = abs(v @ A[:,i]) / (np.linalg.norm(v)*np.sqrt(norms[i]))
        if cang > 1-1e-6: axis_hits += 1; break
g4c = (len(acc) > 100) and (frac_closed > 0.99) and (axis_hits >= 10)
print(f"  ℤ⁶ box [-{R},{R}]⁶ = {len(grid)} points ; accepted (|E⊥|≤{win}) = {len(acc)} model-set points")
print(f"  φ-inflation closure: {frac_closed*100:.1f}% of accepted points stay accepted under φ-scaling")
print(f"     (exact: internal scales by φ'={phc:.4f}, |φ'|<1 ⇒ contracts into the window)")
print(f"  of the 12 shortest physical vectors, {axis_hits}/12 lie along the icosahedral 5-fold axes")
print(f"  => the shadow is a model set consistent with an icosahedral quasicrystal. [{'ok' if g4c else 'FAIL'}]")
print(f"     CAVEAT (verifier): this is CORROBORATING, not load-bearing — 100% closure holds for")
print(f"     ANY origin-symmetric window under a |φ'|<1 contraction, and 12/12-on-axes is near-")
print(f"     tautological (basis vectors ±e_i project to ±a_i by construction). The real proof of")
print(f"     commensurate self-similarity is the integer M (§4a) + commuting P (§4b). Also: a ball")
print(f"     window is a valid model set but not the physical rhombic-triacontahedron i-phase.")

assert g1 and g2 and g3 and g4a and g4b and g4c, "a gate failed"

print(); print("="*72); print(" 4d. SCOPE of §4a (steelman/completeness): φ³ is PRIMITIVE-lattice-specific"); print("="*72)
print("  φ and φ² gave non-integer M with maxfrac EXACTLY 0.5 — the signature that those")
print("  powers map primitive→(face/body-)centered icosahedral, not primitive→primitive.")
print("  On the FACE-CENTRED (F) icosahedral lattice (real AlPdMn quasicrystals) φ ITSELF is")
print("  the integer inflation. So 'smallest inflation = φ³' is a property of the CHOSEN")
print("  primitive lattice — NOT a divisor fact, and the only arithmetic '2' here is the P→F")
print("  centring index 2, not anything from {2,3,5}-as-primes.")
print("  And note: the surviving self-similarity is φ³ — an IRRATIONAL Pisot factor")
print(f"  (eigenvalues {phi**3:.4f} / {phc**3:.4f}). What is integer is the lattice MAP M, not the")
print("  SCALE. So 'commensurate' upstairs means integer-lattice-preserving, NOT rational-ratio.")

print(); print("="*72); print(" 5. VERDICT A — the MATHEMATICAL tension resolves; the framework's LAW does not"); print("="*72)
print("  WHAT IS TRUE (survives every red-team): the incommensurate icosahedral φ-quasicrystal")
print("  IS the cut-and-project shadow of an honest INTEGER lattice ℤ⁶; φ enters only via the")
print(f"  Galois conjugation σ:√5↦−√5 (E⊥=σ(E∥)); even the {inflation}-inflation is an integer")
print("  M∈GL(6,ℤ) and the icosahedral group is an integer signed-permutation P commuting with M.")
print("  ⇒ the objection 'φ is IRREDUCIBLY incommensurate' is DEFEATED. (But this is standard —")
print("    every icosahedral quasicrystal is a model set; being a projection of a periodic")
print("    higher-D lattice is the DEFINITION, so it carries ~zero framework-specific content.)")
print()
print("  THE EQUIVOCATION (four of five verifiers caught it): 'commensurate' has TWO senses —")
print("    (a) crystallographic: the lattice is integer-generated/periodic  ✓  (this is proven)")
print("    (b) the framework's:  'divide the CYCLE' = a divisor selection on a MODULUS (360, D₃₆₀)")
print("  ℤ⁶ is FREE and INFINITE — it has NO cycle, NO modulus, NO divisor relation. So the")
print("  tension resolved is IRRATIONAL-vs-INTEGER, *not* φ-vs-the-divide-the-cycle law. And the")
print("  operative selection rule upstairs is the acceptance WINDOW (|E⊥|≤r) — a geometric cut —")
print("  NOT 'harmonics that divide the cycle'. Resolving the tension SUBSTITUTES the standard")
print("  quasicrystal window-mechanism for the framework's core law: it DISPLACES the law, it")
print("  does not vindicate it.")
print()
print("  THE COST LEDGER (what the framework pays to buy 'commensurate upstairs'):")
print("   1. it abandons 360 = 2³·3²·5 and the 3-D divisor lattice as fundamental — the")
print("      fundamental object becomes uniform hypercubic ℤ⁶ with NO divisor structure, NO 360;")
print("   2. it relocates the substrate from OBSERVED 3-D to UNOBSERVABLE periodic 6-D (E⊥ has no")
print("      ontological status in the tenets);")
print("   3. the observable 3-D substrate stays incommensurate; 'resolved upstairs' relocates the")
print("      tension into an auxiliary space, it does not make reality commensurate.")
print("  ⇒ VERDICT A = PARTIAL. Math tension resolved (standardly); the divisor-commensurate law")
print("    is DISPLACED. And A's success IS B's failure: buying ℤ⁶ is exactly what severs 360.")

print(); print("="*72); print(" 6. VERDICT B — BRIDGE (ii): do the two {2,3,5}s actually connect?"); print("="*72)
def euler_phi(n):
    return sum(1 for k in range(1,n+1) if np.gcd(k,n)==1)
def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def numdiv(n):
    c=1
    for e in factor(n).values(): c*=e+1
    return c
print("  Minimal INTEGER-lattice (crystallographic) embedding dimension by symmetry:")
print("    n-fold cyclic → Euler-φ(n) = deg ℚ(ζ_n):", end="  ")
for n in (5,8,10,12,7):
    print(f"{n}-fold→{euler_phi(n)}-D", end="  ")
print("\n    icosahedral (3-D, needs 5-fold) → 6-D = the 3+3' Galois-paired irreps of ℚ(√5).")
print()
print("  The {2,3,5} accounting in the 6-D embedding vs the divisor lattice of 360:")
print("    ┌ role ─────────────┬ 6-D icosahedral embedding ─────┬ divisor lattice 2³·3²·5 ┐")
print("    │  '2'              │ [ℚ(√5):ℚ]=2 = # Galois copies   │ the PRIME 2 (exp 3)     │")
print("    │  '3'              │ dim E∥ = spatial irrep = 3      │ the PRIME 3 (exp 2)     │")
print("    │  '5'              │ radicand of √5 / the 5-fold     │ the PRIME 5 (exp 1)     │")
print("    │  dimension        │ 6 = 2·3 (ℤ⁶); physical 3        │ 3 = # distinct primes   │")
print("    └───────────────────┴─────────────────────────────────┴─────────────────────────┘")
print("  '2' and '5' play entirely unrelated roles (field degree / radicand vs prime factors);")
print("  the only MEANING-coincidence is '3 = spatial dimension' — and 3-D is the EXPLANANDUM,")
print("  not evidence. Dimensions don't even align (embedding 6=2·3 vs divisor-lattice dim 3).")
print()
print("  — STEELMAN (computed, so it isn't hand-waved): the honest reading is COMMON CAUSE, not")
print("    bare coincidence — both objects are 5-SMOOTH because both sit at the prime-5 frontier.")
rad360 = 1
for p in factor(360): rad360*=p
tri_faces = 30                      # rhombic triacontahedron faces = shadow of the 6-cube
ico_edges = 30                      # icosahedron edges
print(f"    · rad(360) = {rad360} = 2·3·5 ; and the ACCEPTANCE WINDOW (shadow of the 6-cube) is the")
print(f"      rhombic triacontahedron: {tri_faces} faces = {ico_edges} icosahedron edges = rad(360).")
print(f"      ⇒ the SQUAREFREE core {{2,3,5}} IS natively present in the embedding.")
print(f"    · |I|=60={factor(60)}, |I_h|=120={factor(120)}, 360={factor(360)}: share 2³ and 5,")
print(f"      differ by one power of 3; 360 = 3·120 = 60·6 = 12·30 (V·E) — all 5-smooth.")
print(f"    · 360 is the SMALLEST integer with 24 divisors: max d(m) for m<360 is "
      f"{max(numdiv(m) for m in range(1,360))}, d(360)={numdiv(360)}.")
w_e8 = factor(2**14 * 3**5 * 5**2 * 7)   # |Weyl(E8)| = 696729600
print(f"    · E8 rescue FAILS: |Weyl(E8)| primes = {sorted(w_e8)} — introduces 7, foreign to 360;")
print(f"      the H3⊂H4⊂E8 tower DILUTES the {{2,3,5}} content, not sharpens it.")
print(f"    · flag the 24-collision (do NOT build on it): d(360)={numdiv(360)} AND A₅ has 24")
print(f"      order-5 elements — unrelated mechanisms (4·3·2 exponent-product vs 6 axes×4 rot);")
print(f"      24=|S₄| is OCTAHEDRAL, ubiquitous. Coincidence.")
print()
print("  WHY THE STEELMAN DIES: 5-smoothness is a FILTER, not a MAP — a common cause forces a")
print("  shared alphabet {2,3,5} WITHOUT deriving one object from the other. The embedding")
print("  natively reaches rad(360)=30 (squarefree) and STOPS; the exponent-lift to 2³·3²·5 is")
print("  supplied DOWNSTAIRS by number theory (360 = smallest 24-divisor number — a NON-geometric")
print("  fact), and 120/720/30 are equally natural 5-smooth icosahedral outputs with no privilege.")
print("  No entry carries the embedding's multiplicity-3 for '2' or multiplicity-2 for '3'.")
print()
print("  ⇒ BRIDGE (ii) is NOT built. Calibrated from 'coincidence' to 'COMMON CAUSE at the")
print("    prime-5 frontier; rad(360)=30 present; 360 re-expressible but non-privileged' — same")
print("    bottom line: NO structure-preserving map. The {2,3,5} match is a shared alphabet, not")
print("    a derivation. (Open branch, resolution (c): the divisor lattice may be SUPERSEDED by")
print("    the quasicrystal, not connected to it — and 'divide the cycle' may be the wrong")
print("    operationalization, replaced on a quasicrystal by φ-self-similar Fourier selection.)")
print("done.")
