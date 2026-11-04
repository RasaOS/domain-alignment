# R1 derivation — theorist's file for R1

- **Part 1** (item #3): Spec Q-B, the triadic functional E_△ as a mixing predictor.
- **Part 2** (item #7): the wave-2 spec, listing which canon sources of non-commuting structure
  could give fit-free mixing. The lead asked for `files/R1-wave2-spec.md`, but this role may write
  only this file, so Part 2 lives here.
- **Part 3** (item #13): the ways canon admits for sectors to differ (Q5), with parameter counts
  and a trial factor for the C6/C7 scan. It also corrects Part 2's C7 premise (§3.1).
- **Part 4** (item #20): the synthesis. The generalised no-go as a theorem with proof, the minimal
  structure the triple would need, how each candidate addition reduces, errata to Parts 1–3, and
  the ranked questions for Chazz. Part 4 follows the read-aloud rule for equations; Parts 1–3
  predate it.
- **Part 5** (item #23): point-by-point answers to `files/R1-adversary.md` objections 20–31, a
  fix-forward that supersedes the affected Part 4 text (Part 4 is kept as written), and the key
  canon check of the M = D_F ± H pair.
- **Part 6** (item #28): the hand-off list for Chazz. (a) every canon text change the crew's topics
  motivate, as proposals only; (b) the final ranked question list.

---

# Part 1 — Spec Q-B: the triadic functional E_△ as a mixing predictor

Item #3 (R1, plan stage). Theorist; read-only; no numbers run by me. Every claim below is
either quoted from `content/` / `calculations/` (cited by file:line) or is algebra I show.

## 1. The statement

The theory, in its own words (`content/framework/operator-system.md:79-106`):

> Binary operators produce triadic emergent structure (three principal angles, SO(3) relations,
> 3-way closure). For three Hermitians:
> `E_△(R₁,R₂,R₃) = E₁₂ + E₂₃ + E₃₁,  E_ij = ‖H_iR_j − R_iH_j‖²`
> … What the triadic sum genuinely adds over the pairwise case is **cyclic frustration**:
> min E_△ > 0 even when all three sectors are isospectral, because their three pairwise
> co-diagonalizations are mutually incompatible. This … is the **Triadic Closure Law's** actual
> mathematical content.

The flavor setting (`content/framework/flavor-alignment.md:27-29`):

> Sector Hermitians H_f = Y_f Y_f† (f ∈ {e, ν, u, d}): eigenvalues = mass spectra; **relative
> orientation of eigenbases = mixing matrices** (U_PMNS = U_e†U_ν).

What item #3 asks: can minimizing E_△ (3 sectors) or its K₄ extension (u, d, e, ν) over the sector
rotations, with mass spectra as input, *output* a mixing matrix (CKM / PMNS)? E_△ is the one
internal object (`files/R1-survey-internal.md:129-132`) that might forbid the zero-mixing minimum
that every pairwise functional relaxes to (`flavor-alignment.md:82-98`, `calculations/flavor-transport/`).

Short answer from the algebra below, still to be confirmed numerically: **no, not with
spectra-only input.** With diagonal (spectra-only) inputs E_△ is unfrustrated for every
orientation of every graph, and its minimizer is a common diagonal sign matrix, which reads as zero
mixing. The frustration exists only if the inputs H_i already carry different eigenbases, and in
the flavor reading those relative eigenbases *are* the CKM/PMNS. So mixing is an input, not an
output, unless the theory names non-diagonal H_i from somewhere other than the measured Yukawas
(Gap G1).

## 2. Assumptions

| # | Assumption | Stated in |
|---|---|---|
| A1 | E_ij = ‖H_iR_j − R_iH_j‖²_F, E_△ = E₁₂ + E₂₃ + E₃₁ (cyclic order as written) | `operator-system.md:85`; `EQUATIONS.md:158` |
| A2 | n sectors → one E_ij per pair, K_n; general n-sector alignment | `operator-system.md:88-97` |
| A3 | Pairwise E_direct(R) = ‖H₁R − RH₂‖², min over O(d) = Σ(λ↑(H₁) − λ↑(H₂))² (Hoffman–Wielandt) | `operator-system.md:60`; `calculations/triadic-simplex/README.md:15-16,77-80` |
| A4 | H_f = Y_fY_f† (so H_f ⪰ 0), eigenvalues = mass² spectra; mixing = relative eigenbases, U_PMNS = U_e†U_ν | `flavor-alignment.md:27-29` |
| A5 | R real orthogonal ("rotation R", "SO(3)") | `operator-system.md:81`; the triadic-simplex script's own choice (`triadic_simplex.py:22`) |
| A6 | The real content is cyclic frustration, min E_△ > 0 at equal spectra | `operator-system.md:102-106` |

A4 is the only flavor identification of the H_i. The canon does not say which sectors form the
triad (Gap G2), what is read off from the R_i (Gap G3), or whether R is real-orthogonal or unitary
for flavor (Gap G5).

## 3. Derivation

**Step 1 (algebra): expand E_ij.** For orthogonal R_i, R_j:
‖H_iR_j‖² = tr H_i², ‖R_iH_j‖² = tr H_j², so

  E_ij = tr H_i² + tr H_j² − 2 tr(R_jᵀ H_i R_i H_j).

**Step 2 (algebra): E_ij is not a function of one relative rotation.** In edge (i,j), R_i sits
in R_iH_j, as the map applied after H_j. In edge (k,i) it sits in H_kR_i, as the map applied
before H_k. So R_i does two different jobs in the two edges at vertex i. Two consequences:
- E_ij ≠ E_ji in general (cross terms tr(R_jᵀH_iR_iH_j) vs tr(R_iᵀH_jR_jH_i)), so **edge
  orientation matters**. Canon writes the cycle E₁₂ + E₂₃ + E₃₁; the triadic-simplex script uses
  `all_pairs` i<j, i.e. E₁₂ + E₁₃ + E₂₃ (`triadic_simplex.py:100-105`). These are different
  functionals (Gap G4).
- E_△ is invariant under one *common* weak-basis change H_i → WH_iWᵀ for all i (substitute
  R_k → WR_kWᵀ; the cross term returns unchanged). It is **not** invariant under independent
  changes H_i → O_iH_iO_iᵀ. So min E_△ depends on the spectra **and** on the relative eigenbases
  U_iᵀU_j, which are exactly the weak-basis invariants that A4 calls the mixing matrices.

**Step 3 (algebra): a lower bound on each edge.** By von Neumann's trace inequality, for any
orthogonal R_i, R_j: tr(R_jᵀH_iR_iH_j) ≤ Σ_k σ_k↓(H_i) σ_k↓(H_j). Hence

  E_ij ≥ Σ_k (σ_k↓(H_i) − σ_k↓(H_j))²  =: B_ij,

and for H ⪰ 0 (A4) singular values equal eigenvalues, so B_ij is the Hoffman–Wielandt value of A3.
Therefore min E_△ ≥ Σ_edges B_ij, for every graph and every orientation.

**Step 4 (algebra): when one edge reaches its bound.** Write H_i = U_iΛ_iU_iᵀ (Λ_i sorted
descending, ⪰ 0). The edge (i,j) bound is reached when U_iᵀR_iU_j = I and U_iᵀR_jU_j = I, i.e.
**R_i = R_j = U_iU_jᵀ**. This holds up to sign/permutation freedom inside degenerate eigenvalues
and simultaneous signs.

**Step 5 (algebra): frustration criterion.** All edges reach their bounds at once only if the
edge demands are consistent. Canon cycle (12)(23)(31): need R₁ = R₂ = U₁U₂ᵀ, R₂ = R₃ = U₂U₃ᵀ,
R₃ = R₁ = U₃U₁ᵀ, so U₁U₂ᵀ = U₂U₃ᵀ = U₃U₁ᵀ. Script orientation (12)(13)(23): need
U₁U₂ᵀ = U₁U₃ᵀ = U₂U₃ᵀ, which forces U₁ = U₂ = U₃ (up to the degenerate/sign freedom).
**Frustration (min E_△ > Σ B_ij) comes from differing input eigenbases, not from spectra.**

**Step 6 (algebra): spectra-only input is unfrustrated, and the minimizer gives zero mixing.**
If the input is spectra only, the natural encoding is diagonal H_i = Λ_i (U_i = I). Then R_i = I
for all i reaches every edge bound, so

  min E_△ = Σ_edges Σ_k (λ_ik − λ_jk)²,  attained at R_i = D (one common diagonal sign matrix),

for n = 3 and for K₄ (u, d, e, ν), in either orientation. Signs cannot help: with R_i = D_i
diagonal, E_ij = Σ_k [λ_ik² + λ_jk² − 2 s_ik s_jk λ_ik λ_jk]. Each k is an Ising triangle with
couplings J = λ_ikλ_jk, whose product around any cycle is Π λ² ≥ 0, so it is never frustrated.
This holds even for sign-indefinite spectra (e.g. a Majorana ν mass with signs), taking
s_ik = sign(λ_ik). Whatever readout is chosen (R_iᵀR_j, or R_i itself), it is diagonal up to signs,
so **all mixing angles are 0**. This is the triadic analogue of `flavor-alignment.md:82-98`, where
the pairwise minimum is the aligned, minimal-mixing corner.

**Step 7 (algebra): basis-ful input is circular under A4.** If the H_i are the physical
Y_fY_f† in a common weak basis, A4 says their relative eigenbases are V_CKM (u,d) and U_PMNS (e,ν).
min E_△ is then a function of the measured mixing, so it cannot output it. A non-circular use needs
H_i whose eigenbases come from a source the theory names other than the Yukawas (lattice
operators, the Φ̂ grading, charge assignments, …). The canon does not name one (G1).

**Step 8 (record check, algebra on the committed script): the "isospectral" frustration number.**
`triadic_simplex.py:182` builds the "isospectral" sectors as `rand_orth(d).T @ H0 @ rand_orth(d)`
with **two independent** random orthogonals. That is QᵀH₀Q′, not a similarity transform: the
results are non-symmetric matrices with H₀'s singular values, not Hermitians with H₀'s spectrum. So
the recorded `min E_△ = 4.39 > 0` "at equal spectra" (`README.md:98-100`, canon
`operator-system.md:102-104`) was not computed on Hermitian isospectral inputs. Step 5 predicts that
frustration still occurs for genuine Hermitian isospectral inputs with *different* eigenbases
(QᵢH₀Qᵢᵀ), and **vanishes** for isospectral inputs with a shared eigenbasis. The canon sentence
needs a rerun before anything leans on it. This is a record defect, not a physics correction.

## 4. Register

| Result | Register | Status |
|---|---|---|
| Steps 1–6: edge bound, frustration criterion, spectra-only ⇒ unfrustrated, zero-mixing minimizer (n = 3, K₄, both orientations) | algebra only for now; rigorous once validated | proposed; needs the calculator run (§7) |
| Step 7: basis-ful input under A4 is circular | rigorous (follows from Step 2's invariance and A4) | algebra |
| Step 8: the 4.39 test used non-Hermitian inputs | rigorous (reading of committed code) | needs rerun with QᵢH₀Qᵢᵀ |
| "Cyclic frustration is the Triadic Closure Law's content" (A6) | rigorous as math (frustration exists for differing eigenbases); its reading as a *closure law* is interpretive and stays canon in that register | unchanged |

## 5. EQUATIONS.md rows touched (proposed, not edited)

- **Row :158 Triadic alignment functional**, status "rigorous · derived (pairwise E_direct +
  frustration)". Proposed, conditional on the rerun:
  - (a) qualify the frustration as "min E_△ > Σ pairwise HW bounds iff the sectors' eigenbases are
    mutually inconsistent (Step 5); zero for commuting/diagonal inputs";
  - (b) once the Hermitian rerun confirms it, replace "even at equal spectra" with "even at equal
    spectra **with different eigenbases**";
  - (c) record that the cyclic order matters, E₃₁ vs E₁₃ (E_ij ≠ E_ji).
- **Row :157 Alignment functional (E_direct)**: untouched. The HW anchor stands
  (`README.md:77-80`, run on symmetric inputs).
- **Reconciliations** (`EQUATIONS.md:307-311`, the v0.20.4 entry): would gain a line on the
  frustration test's inputs if Step 8 is confirmed.
- No new row unless Chazz supplies a non-circular source for the H_i (G1). In that case a
  "triadic flavor functional" row would get its own canonical home.

## 6. Gaps: questions for Chazz

- **G1 (decisive).** Where do the H_i's eigenbases come from in the flavor use of E_△? If they are
  the measured Y_fY_f†, the mixing is input (Step 7). If they are spectra only, the minimum is zero
  mixing (Step 6). Is there a third source the theory intends (lattice/Φ̂ operators, charges, the
  sub-cycle sectors of v0.27.0)?
- **G2.** Which three sectors form the triad: (u, d, ?), (e, ν, ?), (u, d, e) or (d, e, ν)? Is
  the four-sector version K₄ on (u, d, e, ν), or a cycle u→d→e→ν→u?
- **G3.** What is read off as the mixing matrix: R_iᵀR_j, R_i itself, or U_i after rotation
  (the eigenbasis of R_iᵀH_iR_i)? The canon gives no readout for E_△.
- **G4.** Is the cyclic orientation E₁₂ + E₂₃ + E₃₁ deliberate? The functional depends on it, and
  the committed script uses E₁₂ + E₁₃ + E₂₃.
- **G5.** Real orthogonal R (as written) or unitary R (needed for a CP phase)?
- **G6.** Is the intended functional really ‖H_iR_j − R_iH_j‖ (two rotations, each doing two jobs),
  or a typo for a relative-frame form such as ‖R_iᵀH_iR_i − R_jᵀH_jR_j‖? The second is a function
  of relative rotations only and is *never* frustrated (rotate every H_i to its sorted diagonal),
  so it has no cyclic-frustration content at all. Which one the theory means decides whether A6
  survives.

## 7. Setup for the calculator

**The falsifiable question.** With spectra-only input (diagonal H_i = mass² eigenvalues, PDG
central values, any common scale) and real-orthogonal R_i, does min E_△ give any nonzero mixing
angle, or any frustration (min > Σ B_ij)? Ask it for three cases:
- (a) a 3-sector canon cycle;
- (b) the 3-sector script orientation;
- (c) K₄ on (u, d, e, ν).

**Prediction (Steps 3–6): no.** min E_△ = Σ_edges B_ij to machine precision; the minimizer is a
common diagonal sign matrix; every readout in G3 gives θ_ij = 0.

**Gates against ground truth, run before reading any flavor number:**
1. HW gate: pairwise min E_direct = Σ(λ↑ − λ↑)² on random symmetric pairs (reuse
   `triadic-simplex` Part A).
2. Edge-bound gate (Step 3): for random symmetric H_i and 10⁴ random (R_i, R_j), E_ij ≥ B_ij always.
3. Commuting gate: diagonal H_i ⇒ min E_△ = Σ B_ij, with the descent started from random R_i.
4. Corrected frustration gate (Step 8): Hermitian isospectral H_i = Q_iH₀Q_iᵀ with independent
   Q_i ⇒ min E_△ > 0 (predicted); with a shared Q ⇒ min = 0 (predicted). Also rerun the committed
   QᵢᵀH₀Qⱼ′ construction to show where the 4.39 came from.
5. Orientation gate (Step 2): the same random inputs under the cyclic and i<j orientations give
   different minima.

**Minimizer:** the existing exact block-Procrustes coordinate descent
(`triadic_simplex.py:108-133`), generalised to an arbitrary oriented edge list, with ≥ 40 restarts
and both O(d) components (det = ±1).

**What would refute the prediction:** any spectra-only run with min E_△ > Σ B_ij beyond numerical
tolerance, or a minimizer whose readout has a mixing angle away from 0 outside a degenerate
eigenspace. Either one breaks Step 3 or Step 6 and reopens this item.

**What the result would mean.** If the prediction holds, E_△ is ruled out as a zero-parameter
mixing predictor under A4's identification. It stays alive only through an answer to G1 or G6.
Those are questions for Chazz; the calculator cannot settle them.

---

# Part 2 — Wave-2 spec: where can non-commuting flavor structure come from, fit-free?

Item #7 (R1, plan stage). Read-only; nothing run. Algebra is marked **(algebra)**, quotes are
cited by file:line, and every literature citation is **from memory, not opened**: the literature
member should open each one before any of it goes into a durable record.

## 0. The constraint that wave 2 has to get round

**Generalised Step 6 (algebra).** Mixing is U_iᵀU_j, the relative eigenbasis of two sector
operators (`flavor-alignment.md:27-29`). Suppose every sector operator is built from one commuting
family: diagonal spectra, functions of one operator, or members of one abelian algebra. Then all of
them share an eigenbasis, U_iᵀU_j is a signed permutation, and every angle is 0° or 90°. Any
functional invariant under one common conjugation (E_direct, E_comm, E_△, every trace potential)
inherits this. A mixing prediction therefore needs **two non-commuting operators that the setup
itself fixes, one per sector**. For each candidate, the question is whether canon supplies that pair.

## 1. Candidates

### C1. Sub-cycle sector projectors P_m (same or distinct contexts)
- **Canon:** V_m = m·ℤ_N, P_m kills off-sector modes, and V_m is the fixed-point set of translation
  by N/m (`selection-rule.md:112-135`).
- **Algebra:** every P_m is Fourier-diagonal (circulant in position space).
  - Distinct m in one context commute.
  - Distinct contexts N₁, N₂ embed into ℤ_L, L = lcm (mode n of ℤ_{N₁} becomes mode n·L/N₁),
    where they are again Fourier-diagonal and commute. Overlaps are 0/1.
- **0-param prediction:** zero mixing.
- **Literature:** none needed; this closes by algebra.
- **Calculator question:** ‖[P_m(N₁), P_{m′}(N₂)]‖ embedded in ℤ_lcm, over all m | N₁, m′ | N₂,
  N ≤ 60. Predicted 0 to machine precision; a nonzero value refutes the algebra.
- **Rank: dead (algebra).** One cheap run would close it on the record.

### C2. Φ̂ grading against the geometric projector algebra
- **Canon:**
  - D_geom = Φ̂ is the number operator, Φ̂|n⟩ = n|n⟩ (`spectral-triple.md:31,50-57`).
  - A_geom = Alg(Ĉ₃₆₀, B̂_N, P̂_φ) (`:26-30`).
  - Ĉ₃₆₀ and B̂_N are Fourier-diagonal (H_geom is spanned by |n⟩).
- **Algebra:**
  - Φ̂, Ĉ₃₆₀ and B̂_N all commute.
  - P̂_φ's basis is not stated (Q2).
  - In any case this is the geometric fiber, not the flavor ℂ³. Canon gives no map from fiber modes
    to generations (Q1).
- **0-param prediction:** zero mixing as stated.
- **Rank: dead unless Q1/Q2 open it.**

### C3. Clock vs shift on ℤ_N (position vs Fourier bases)
- **Canon:** ℤ_N carries both translation (the sub-cycle law, `selection-rule.md:134`) and
  position-diagonal operators (functions on ℤ_N, `spectral-triple.md:61`). This Weyl–Heisenberg pair
  is the only non-commuting pair the ring supplies.
- **Algebra:** their relative basis is the DFT.
  - For N = 3, with one sector position-diagonal and one circulant: U = (1/√3)ω^{jk},
    |U_ij|² = 1/3, giving θ₁₂ = θ₂₃ = 45° and θ₁₃ = 35.26°.
  - A real circulant has spectrum (a+2b, a−b, a−b). That degenerate pair is exactly Theorem 1's
    1⊕2 structure (`flavor-alignment.md:35-47`). PMNS then has a fixed column (1,1,1)/√3 plus a
    free rotation, i.e. the TM2 family.
- **0-param prediction:** trimaximal (excluded by θ₁₃), or TM2 with 1 free angle.
- **Literature:**
  - Trimaximal: Cabibbo PLB 72 (1978) 333; Wolfenstein PRD 18 (1978) 958.
  - TM2: Grimus–Lavoura 0809.0226; Albright–Rodejohann 0812.0436. TM2 is strained on NuFIT 6.0
    θ₁₂ (`R1-survey-external.md:75`).
- **Calculator question:** none new. Known patterns count as dead.
- **Rank: dead (known).** One structural note for Chazz: canon's own ring reproduces Theorem 1's
  degenerate pair through circulance, with no seesaw needed.

### C4. Residual Z_N (charged leptons) × Z₂×Z₂ (neutrinos), N from a context
- **Canon:**
  - Each context's cycle is its own (CLAUDE.md projector-context rule; `selection-rule.md` §13).
    Flavor space has its own cycle, not ℤ₃₆₀ (`flavor-alignment.md:103-104`), but canon does not
    say what it is (Q3).
  - Canon contains Z_N (translation) and one Z₂, the reflection n → −n in Aut(ℤ_N)
    (`selection-rule.md:128-129`).
  - It contains no Klein Z₂×Z₂.
- **Algebra/literature:**
  - The residual-symmetry method takes PMNS to be the mismatch of G_e and G_ν inside a finite group
    (Lam, PRL 101 (2008) 121602, 0804.2622).
  - All finite-group fully-fixed patterns are classified (Fonseca–Grimus, JHEP 09 (2014) 033,
    1405.3678). From memory: a trimaximal-type column is forced, and a viable fit needs large
    Δ(6n²).
  - N = 3 → A₄/S₄ → TBM (Harrison–Perkins–Scott PLB 530 (2002) 167). N = 5 → A₅ → golden ratio.
    Both are excluded at LO (`R1-survey-external.md:62`).
- **0-param prediction:** whatever the classification gives for the group canon's N generates. The
  classification is exhaustive, so no N produces a new pattern.
- **Calculator question,** only if Chazz names a flavor N other than 3 or 5: the fully fixed PMNS for
  ⟨T_N, S, U⟩, scored on NuFIT 6.0. Ground truth: N = 3 → TBM, N = 5 → GR.
- **Rank: dead (known, classified)** unless canon supplies the Klein group from somewhere new. It
  does not today.

### C5. μ–τ reflection from canon's reality condition
- **Canon:** reality a₋ₙ = āₙ, closure under n → −n (`selection-rule.md:128`).
- **Algebra:** suppose the three generations are the modes n ∈ {−1, 0, +1} of a ℤ_N. Then
  "reflection ∘ complex conjugation" is the μ–τ reflection symmetry (μ ↔ τ*, e fixed). It fixes
  θ₂₃ = 45°, δ = ±90° and trivial Majorana phases; θ₁₂ and θ₁₃ stay free.
- **Conflict with canon:** the canon flavor points are {1, 2, 5} (`spectral-triple.md:36`).
  **(algebra)** No N > 2 makes {1, 2, 5} closed under n → −n mod N; every pairing forces N | 2. So
  the canon points break this reflection, and the route opens only if generations are labelled
  {0, ±1} (Q4).
- **Literature:** Harrison–Scott, PLB 547 (2002) 219, hep-ph/0210197. Known; partial (2 relations,
  0 params).
- **Calculator question:** score θ₂₃ = 45°, δ = −90° on NuFIT 6.0, both orderings, as a
  relation-tier check. Not new.
- **Rank: dead as novel.** It is the most canon-native of the known routes.

### C6. D_F(κ) eigenbasis vs the A_F = ℂ³ diagonal basis
- **Canon:** (D_F)_ij = κ^{|n_i−n_j|} with n = {1, 2, 5}, κ ≈ 0.24, and A_F = ℂ³ diagonal in the
  point basis (`spectral-triple.md:36-40`). A_F and D_F do not commute. This is the one
  non-commuting pair the flavor triple supplies for free.
- **Algebra:**
  - D_F = [[1, κ, κ⁴], [κ, 1, κ³], [κ⁴, κ³, 1]] has unit diagonal.
  - Take one sector point-diagonal and the other ∝ D_F. The 1–2 block [[1, κ], [κ, 1]] is then
    maximally mixed (45°) at leading order for any κ ≠ 0, with κ³ and κ⁴ corrections.
  - The spectrum is 1 ± κ, 1, quasi-degenerate. That already fails charged-lepton masses
    (`yukawa-hierarchy/`; `spectral-triple.md:192-199`).
  - Canon §5's θ₁₂ ≈ κ(1+α₁)/2 (`:185`) is a different quantity: it includes H_vev.
- **0-param prediction:** with κ fixed, a full PMNS from eigvecs(D_F). My expectation, not
  computed: θ₁₂ near 45° with θ₂₃ and θ₁₃ small. That pattern is excluded.
- **Literature:**
  - κ^{|i−j|} is the Kac–Murdock–Szegő matrix (1953).
  - Froggatt–Nielsen entries are ε^{q_i+q_j} (products, not distances; `R1-survey-external.md:59`).
  - I know of no published use of this unit-diagonal κ^{|n_i−n_j|} texture as a mixing matrix.
    Not checked; ask literature.
- **Gap:** which sector is point-diagonal and which carries D_F? Canon gives one D_F for all
  sectors, and by §0 that gives zero mixing (Q5).
- **Calculator question:** angles of eigvecs(D_F(κ)) at κ = 0.24, then scanned over κ ∈ (0, 1) for
  any κ that puts all three angles inside NuFIT 6.0 3σ together.
  - Ground truth: κ → 0 gives identity (degenerate); the 2×2 limit gives 45°.
  - Refuted if no κ fits all three angles together.
  - If it survives with 1 parameter, it reaches the neutrino-only tier only if κ is theory-fixed
    (Q6).
- **Rank: 2nd.** Cheap, canon-native, not known to be published, and likely excluded by θ₁₂.

### C7. The cubic invariant det H = ⅓Tr(H³) fixing the VEV direction
- **Canon:**
  - Tr(H²) = 2[Δ₁₂²κ² + Δ₁₃²κ⁸ + Δ₂₃²κ⁶].
  - det H = 2Δ₁₂Δ₁₃Δ₂₃κ⁸ = ⅓Tr(H³), "a candidate Tr(H³) coupling"
    (`spectral-triple.md:175-180,202-204`).
  - M_f = D_F + H_vev (`:181`).
- **Algebra:**
  - Take V = μ²Tr(H²) + c·det H + λ(Tr(H²))². Since Tr(H⁴) = ½Tr(H²)², the quartic adds nothing.
  - On a ray Δ = r·u with Q(u) = Tr(H²) = 1: V = μ²r² + c r³ C(u) + λ r⁴.
  - The minimizing **direction** u extremises C(u) on the Q-sphere, **independent of μ², c, λ**;
    the couplings set only the scale r.
  - So given κ, the VEV ratios Δ₁₂ : Δ₁₃ : Δ₂₃ are fixed with **zero** continuous parameters
    (constraint Δ₁₃ = Δ₁₂ + Δ₂₃ if Δ_ij = a_i − a_j). This is the only route in canon that turns κ
    into a parameter-free direction, not just an ordering.
- **Caveat (algebra):**
  - A *free* traceless Hermitian H with a trace potential minimises on a conjugation orbit. For the
    cubic adjoint potential that orbit is diag(1, 1, −2)-type (Li, PRD 9 (1974) 1723), which fixes
    no eigenbasis.
  - Canon's H is not free: it has κ-weighted entries and zero diagonal. So the orbit argument does
    not apply, and M_f = D_F + H_vev has a fixed eigenbasis.
- **Mixing still needs two sectors (§0).** With one H_vev and one D_F for every sector, U_u = U_d
  and mixing is zero. A sector difference (e.g. M_u = D_F + H, M_d = D_F − H, as for H vs H̃) is
  not in canon (Q5).
- **Sign gap (Q7):**
  - If literally H_ij ∝ (a_i − a_j)κ^{|n_i−n_j|}, then H is real antisymmetric: det H ≡ 0, the
    cubic term vanishes identically, and Hermiticity needs a factor i.
  - The canon det formula implies a symmetric H with entries Δ_ij κ^{d_ij}.
  - Which one is meant decides whether C7 exists at all.
- **0-param prediction (given κ, Q5, Q7):**
  - (i) lepton mass ratios from eig(D_F + r·H(u*)), with r a fit scale;
  - (ii) with Q5 answered, mixing angles.
- **Literature:** cubic flavon potentials are standard. I know of no published κ-weighted
  zero-diagonal form. Not checked; ask literature.
- **Calculator question:**
  - Extremise C(u) on Q(u) = 1 (1-dim after the Δ constraint) at κ = 0.24.
  - Report u*, the eigenvalue ratios of D_F + r·H(u*) over r, and whether any r gives m_e/m_τ and
    m_μ/m_τ together within 10%.
  - Ground truth, checked before reading κ = 0.24: at κ → 1 the problem is permutation-symmetric,
    so u* must respect that.
  - Refuted if no r reproduces both ratios. `yukawa-hierarchy/` found that κ carries ~6% of the
    hierarchy, so failure is likely. Not computed by me.
- **Rank: 1st (least unlikely).** It is the only untested route that is not a known pattern. It is
  still likely to fail on masses, and its mixing part waits on Q5.

### C8. A Koide-type relation from the triple
- **Canon:** §5 contains no Koide relation. Tr(H⁴) = ½Tr(H²)² is Cayley–Hamilton for a traceless
  3×3 (`spectral-triple.md:178-179`).
- **Algebra:**
  - For Y = t𝟙 + Y₀ (Y₀ traceless): Q = TrY²/(TrY)² = 1/3 + TrY₀²/(9t²). So Q = 2/3 ⇔
    TrY₀² = (TrY)²/3.
  - Reading √m = eig(D_F) (an interpretation canon does not make; Q8): t = 1 and
    TrY₀² = 2(κ² + κ⁶ + κ⁸), so Q ≈ 1/3 + 2κ²/9 ≈ 0.346 at κ = 0.24.
  - Koide would need κ ≈ 1.2. These are hand estimates for the calculator to confirm.
- **Literature:**
  - Koide, Lett. Nuovo Cim. 34 (1982) 201.
  - Brannen's circulant √m_k ∝ 1 + √2 cos(δ + 2πk/3) with δ ≈ 2/9 (2006, unpublished note). This
    is a ℤ₃ Fourier structure, and canon fixes neither the √2 nor δ.
- **Calculator question:** Q(eig(D_F(κ))) at κ = 0.24, and the κ that gives 2/3. Predicted 0.346
  and ≈ 1.2.
- **Rank: dead (algebra)** under the only reading available.

## 2. Ranking against the `R1-survey-external.md` §6 tiers

| Rank | Candidate | Continuous params | Tier it could reach | Chance (my judgment) | Blocking gap |
|---|---|---|---|---|---|
| 1 | C7 cubic det H VEV direction | 0 given κ (+1 scale) | relation (mass ratios); neutrino-only only after Q5 | low | Q5, Q7 |
| 2 | C6 eigvecs(D_F) as PMNS | 0 if κ fixed, else 1 | neutrino-only (if κ fixed) | low (θ₁₂ ≈ 45° expected) | Q5, Q6 |
| 3 | C5 μ–τ reflection | 0 (2 relations) | relation, **not new** | survives data, fails novelty | Q4 |
| — | C3 clock/shift DFT, TM2 | 0 / 1 | none (known) | dead | — |
| — | C4 residual Z_N × Klein | 0 | none (classified) | dead | Q3 |
| — | C1 sector projectors | — | none | dead (commute) | — |
| — | C2 Φ̂ / geometric projectors | — | none | dead as stated | Q1, Q2 |
| — | C8 Koide from D_F | 0 | none | dead (Q ≈ 0.346) | Q8 |

**Bottom line.** As canon stands, no source I can find plausibly beats any §6 tier. The two live
leads, C7 and C6, are canon-native and apparently unpublished. Neither can predict mixing until
Chazz rules on how sectors differ (Q5), and C7 also needs the sign of H fixed (Q7).

**Recommended order:**
1. Run C1 and C8 (cheap closures).
2. Run C7's mass-ratio part (needs only κ and Q7).
3. Hold the mixing parts of C6 and C7 until Q5 is answered.

## 3. Register

- Every "dead (algebra)" verdict is algebra, not yet validated; each becomes rigorous only once its
  calculator question is run.
- Every "dead (known)" verdict rests on literature recalled from memory, which still needs opening.
- Nothing here is in the interpretive register. The C3 remark (canon's ring reproduces Theorem 1's
  1⊕2 structure via circulance) is algebra.

## 4. EQUATIONS.md (proposed, not edited)

- None now.
- If C7's direction result is validated, the Higgs-trace entry for `spectral-triple.md` §5 would
  gain "det H fixes the VEV direction (coupling-independent)".
- C8 changes nothing either way, because canon claims no Koide relation.

## 5. Questions for Chazz (gaps, not filled)

- **Q1.** Is there a map from fiber modes n (ℤ_N) to the three generations, or is flavor ℂ³ wholly
  separate from the phase fiber?
- **Q2.** In which basis does P̂_φ (the phase-coherence projector) act?
- **Q3.** What is flavor space's own cycle N? (`flavor-alignment.md:103-104` says ℤ₃₆₀ is not it.)
- **Q4.** Are generations labelled {1, 2, 5} (canon) or by modes {0, ±1}? Only the latter admits C5.
- **Q5 (decisive for mixing).** How do sectors (u, d, e, ν) differ in the triple: different flavor
  points, different κ, ±H_vev, a seesaw? With one D_F and one H_vev for all, mixing is zero (§0).
- **Q6.** Is κ ≈ 0.24 fixed by the theory or fitted? (`coupling-coincidence/` treats its links to
  other couplings as coincidence.)
- **Q7.** Is H_ij ∝ (a_i − a_j)κ^{d_ij} meant literally (antisymmetric, det ≡ 0), or symmetric with
  entries Δ_ij κ^{d_ij}, as the det formula implies?
- **Q8.** Should √m be read as eig(D_F), eig(M_f), or something else?

---

# Part 3 — How canon lets sectors differ (Q5), enumerated, not chosen

Item #13 (R1, plan stage). Read-only; nothing run. This part lists options and chooses none. Every
canon option cites its line. Anything canon does not state is in §3.4, labelled **modification**.

## 3.1 First, a correction to Part 2's C7 premise (algebra, from canon text)

Canon defines the Higgs as the internal fluctuation **H = [D_F, A_F]_ij = (a_i − a_j)(D_F)_ij**
and calls it "a 3×3 off-diagonal Hermitian" (`spectral-triple.md:91-94`).

- **(algebra) Sign of the commutator.** For diagonal A_F = diag(a) and symmetric D_F,
  [D_F, A_F]_ij = (D_F)_ij(a_j − a_i). That is (a_i − a_j)(D_F)_ij only up to an overall sign.
- **(algebra) This H is antisymmetric.** With real a it is real antisymmetric (anti-Hermitian).
  Requiring Hermiticity forces the differences a_i − a_j to be purely imaginary, so
  H = i·(real antisymmetric). Then h₁₂h₂₃h₃₁ = −iΔ₁₂Δ₂₃Δ₃₁κ⁸ is purely imaginary, and since
  det H = 2Re(h₁₂h₂₃h₃₁) for a zero-diagonal Hermitian, **det H ≡ 0**.
- **Consequence.** On the single-commutator H of `:91`, the cubic term of C7 vanishes identically,
  and C7 does not exist.
- **Where C7 survives.** Canon's general one-form A = Σ_k a_k[D, b_k] (`spectral-triple.md:87`)
  gives H_ij = c_ij(D_F)_ij, where c is any Hermitian matrix with zero diagonal
  (c_ij = Σ_k a_{k,i}(b_{k,j} − b_{k,i})): 3 complex entries, 6 reals. Then:
  - det H = 2Re(c₁₂c₂₃c₃₁)κ⁸, which is not identically zero;
  - Tr H² = 2Σ|c_ij|²κ^{2d_ij}.
- **Parameter count on the general fluctuation (algebra).**
  - Rephasing by diagonal unitaries in A_F removes 2 of the 3 phases; arg(c₁₂c₂₃c₃₁) is invariant.
  - Extremising C on the Q-sphere fixes the three magnitudes, and fixes the invariant phase at 0 or
    π (to maximise |Re|).
  - **So C7 on the general fluctuation is 0 continuous parameters given κ.**
  - The direction is no longer subject to the constraint Δ₁₃ = Δ₁₂ + Δ₂₃, because the c_ij are
    independent.
- **Consequence for B1 below.** At that extremum H can be rephased to real, so it equals its own
  complex conjugate.
- This replaces Q7 with a sharper question, **Q7′**: is the Higgs the single commutator of `:91`
  (C7 void) or the general fluctuation of `:87` (C7 live, 0 params)? Canon's
  Tr(H²)/det formulas (`:176-177,203`) are written in Δ_ij = a_i − a_j but match the general form
  with c_ij → Δ_ij taken symmetric, so they are internally inconsistent with `:91`.

## 3.2 What canon actually states about sectors (complete, by search)

- **Distinct sector Hermitians exist.** H_f = Y_fY_f† for f ∈ {e, ν, u, d}
  (`flavor-alignment.md:27`). Their construction is not given.
- **The triple is one-generation and lepton-only.** "3 modes (one-generation prototype; 18 after
  chiral doubling)" (`spectral-triple.md:226`). The triple "cannot even produce" quark mixing
  (`:146-147`). κ belongs to "lepton flavor (κ ≈ √(m_μ/m_τ), a mass-ratio fit)" (`:145`).
- **There is one D_F and one H_vev:** M = D_F⁽⁰⁾ + H_vev (`:181`, `:232`). No per-sector index
  appears anywhere in spectral-triple.md.

So **canon states no mechanism that makes two fermion sectors' mass matrices differ.** Every option
below is either a canon structure that canon does not assign to sectors (§3.3) or a modification
(§3.4).

## 3.3 Canon structures that could separate sectors (canon text; the sector assignment is not canon)

| # | Option | Canon text | What differs between the two sectors | Continuous params | Discrete multiplicity | Applies to | Algebra note |
|---|---|---|---|---|---|---|---|
| S1 | **J-conjugate blocks** M vs M̄ in the chiral extension | D_F = offdiag(M, M†; M̄, M̄†), M = D_F⁽⁰⁾ + H_vev (`spectral-triple.md:229-234`); J = complex conjugation (`:48`) | M vs complex-conjugate M̄ | 0 (C7 general) / 1 (the invariant phase, if not fixed) | 1 | C6, C7 | Real M ⇒ M̄ = M ⇒ zero mixing. C6's D_F is real ⇒ zero. At the C7 extremum H rephases to real ⇒ zero (§3.1). Non-zero only with the free invariant phase (S2). Canon's J pairs particle/antiparticle, not u/d; using it as u/d is an assignment canon does not make. |
| S2 | **Three free VEV phases** φ₁₂, φ₂₃, φ₁₃ | "δ ≈ φ₁₂+φ₂₃−φ₁₃ is a sum of three free VEV phases" (`:188`) | M complex, so M ≠ M̄ (feeds S1) | 1 physical (2 removed by rephasing, algebra; it is canon's own δ combination) | 1 | C7 (+S1) | Canon calls them free, so this costs 1 continuous parameter. |
| S3 | **Alignment operator** A = αH_e + βH_ν | `flavor-alignment.md:61-66` | Selects the μ–τ basis inside a degenerate ν block. It does not itself make sectors differ. | 1 (β/α) | 1 | needs a degenerate H_ν (S4/S5) | Its functional's minimum is minimal mixing, θ₂₃ → 0 (`flavor-alignment.md:82-98`). |
| S4 | **Seesaw with rank-one heavy Majorana** | "e.g. seesaw scenarios with rank-one heavy Majorana masses" (`flavor-alignment.md:35-37`) | ν sector = seesaw-transformed, e sector = M | not stated by canon. At least the heavy-state coupling direction (unit ℂ³ mod phase: 4 reals) + 1 heavy scale, unless canon fixes the direction (gap Q9) | Dirac matrix = M or D_F (Q10): 2 | C6, C7 | Gives Theorem 1's 2-dim eigenspace. Then S3 or Theorem 1's angle is needed. |
| S5 | **Theorem 1's free angle** θ in the degenerate ν plane | `flavor-alignment.md:42-47` | Rotates H_ν inside E; θ₂₃ shifts by θ | 1 | 1 | wherever H_ν is 1⊕2 | Canon calls it *invisible* to spectral data. Leaving it free costs 1 parameter. |
| S6 | **A different context modulus → a different fiber structure** | "a different context modulus selects a different fiber structure" (`spectral-triple.md:109-110`); {1,2,5} = ℤ₃₆₀ founding instance (`:103-105`) | Each sector on its own context N_f, with its own flavor points | 0 | **undefined.** Canon gives no rule taking N to the three points (how {1,2,5} follows from 360 is not stated) (Q11) | C6, C7 | Cannot be scanned until Q11 is answered. |
| S7 | **Sub-cycle sector m per species** | V_m = m·ℤ_N, d(N) sectors (`selection-rule.md:112-135`); contextual P_{m(x,t)} (`:116`) | Each species keeps only the flavor points divisible by m | 0 | d(360) = 24 | — | **Dead (algebra):** m = 1 keeps {1,2,5}, m = 2 keeps {2}, m = 5 keeps {5}, every other m keeps ∅. Three generations survive only at m = 1, the same for every sector, so there is no difference. |
| S8 | **Inner-fluctuation reading** (§3.1) | `:87` vs `:91` | not a sector difference; it decides whether C7 exists | 0 | 2 (single commutator / general) | C7 | The single-commutator reading makes C7 void. |

## 3.4 Modifications (not in canon, labelled as such; each needs Chazz's ruling)

| # | Modification | What differs | Continuous params | Discrete multiplicity | Applies to | Source of the idea |
|---|---|---|---|---|---|---|
| M1 | **±H_vev:** M_a = D_F + H, M_b = D_F − H (H vs H̃ analogue) | sign of the fluctuation | 0 | 1 (swapping a↔b conjugates U, same angles; algebra) | C7 | SM H vs H̃ = iσ₂H*; canon's algebra is abelian ℂ³ with no doublet (`spectral-triple.md:222`), so there is no H̃ in canon |
| M2 | **Point-diagonal vs D_F** (C6 as stated): one sector M = diag (A_F), the other D_F | which operator each sector carries | 0 | 2 (which sector is diagonal; algebra: the two give conjugate U, same angles) → effectively 1 | C6 | Part 2 C6 |
| M3 | **Per-sector κ_f = √(m₂f/m₃f)**, extending `:145` to each sector | κ per sector | 0 new (masses become inputs, no longer predictions) | 1 | C6, C7 | analogy to `:145` |
| M4 | **Per-sector flavor points**, 3-subsets of a declared candidate set | points per sector | 0 | C(k,3)² for k candidates (e.g. k = 6 → 400) | C6, C7 | S6 without a canon rule |
| M5 | **Seesaw with direction pinned to a flavor point** (heavy state couples to |1⟩, |2⟩ or |5⟩) | ν sector | 0 + 1 heavy scale | 3 | C6, C7 | S4 with the free direction removed |
| M6 | **Relative-frame E_△** (Part 1 G6) as the inter-sector selector | functional form | 0 | 1 | — | never frustrated by Part 1's algebra, so it gives zero mixing. Listed for completeness; dead. |

## 3.5 Trial factor for the C6/C7 scan

Count only **0-continuous-parameter** configurations; a configuration that needs a fit parameter
is not a zero-parameter trial, so report it separately with its dof. C7 also counts only under the
general-fluctuation reading (§3.1); under `:91` it is void.

| Family | Configurations |
|---|---|
| S1 at the C7 extremum | 1, predicted zero mixing (algebra), kept as a gate |
| S7 | 0 (dead by algebra) |
| M1 (C7) | 1 |
| M2 (C6) | 1 |
| M3 × {C6, C7} | 2 |
| M5 × {C6, C7} | 3 × 2 = 6 (+1 heavy scale; a scale, not counted as a trial) |
| M4 | 0 until a candidate set is declared; otherwise C(k,3)² × 2 |

- **T₀ (excluding M4) = 1 + 1 + 2 + 6 = 10 zero-parameter configurations.** The S1 gate is
  excluded because zero mixing is predicted.
- Global p for any one hit: p_glob ≈ 1 − (1 − p_local)^T₀.
- With M4 at k = 6, T ≈ 810. A local 3σ hit would then be meaningless, so M4 should not be scanned
  without a canon rule (Q11).
- **One-parameter configurations, reported separately with dof:** S2 (invariant phase) × {M1, S1};
  S3 (β/α); S5 (θ). These are fits, judged against the lepton tier, not the zero-parameter claim.
- The look-elsewhere rule follows `R1-survey-external.md:131-132`: discrete choices are counted and
  penalised.

## 3.6 Register

- §3.1 (single-commutator H ⇒ det H ≡ 0; general fluctuation ⇒ 0-param direction): algebra from
  canon text. Rigorous once the calculator checks det H on both readings.
- §3.3/§3.4 algebra notes (S1 real ⇒ zero, S7 dead, M1/M2 swap ⇒ same angles): algebra, not yet
  validated.
- The tables are enumerations, not results; no register applies.

## 3.7 EQUATIONS.md (proposed, not edited)

If §3.1 is confirmed, the Higgs-trace row(s) sourced from `spectral-triple.md` §5 need a note:
"det H = 2Δ₁₂Δ₁₃Δ₂₃κ⁸ holds for the general (symmetric-c) fluctuation; for the single commutator
H = [D_F, A_F] of §3, det H ≡ 0." That is a doc-consistency fix for Chazz to rule on, not a physics
change.

## 3.8 New questions for Chazz

- **Q7′ (replaces Q7).** Is the Higgs the single commutator [D_F, A_F] (`spectral-triple.md:91`;
  det H ≡ 0, so C7 is void) or the general fluctuation Σa_k[D_F, b_k] (`:87`; C7 live, 0 params)?
- **Q9.** For the seesaw of `flavor-alignment.md:35-37`, what fixes the heavy state's coupling
  direction?
- **Q10.** Is the neutrino Dirac matrix the same M as the charged leptons', or D_F alone?
- **Q11.** What rule takes a context modulus N to the three flavor points? How does {1, 2, 5}
  follow from 360?
- **Q5 stands.** Canon states no sector-difference mechanism (§3.2). Every 0-parameter route
  above is a modification.

---

# Part 4 — Synthesis: the no-go theorem, what the triple would need, and the questions for Chazz

Item #20 (R1, plan stage). Read-only; nothing run by me. Every number quoted here comes from a
committed topic and cites it. Every equation is given in symbols and then read aloud.

## 4.1 The statement

The four validated topics all point to one structural fact. Mixing is the *relative orientation of
eigenbases* (`flavor-alignment.md:27-29`), and every construction the triple has offered builds its
sector operators from **one commuting family**. Below:
- §4.3 states that fact as a theorem;
- §4.4 says what a 0-parameter prediction would need instead;
- §4.5 sorts each candidate addition into one of three classes: reduces to a known (and now
  excluded) flavor-symmetry construction, was scored and excluded, or is untested and blocked on
  Chazz.

## 4.2 Assumptions

| # | Assumption | Stated in |
|---|---|---|
| B1 | Each sector f has a Hermitian operator M_f on the flavor space ℂ³ (read aloud: M sub f, the sector-f mass operator, acting on complex three-space, the space of the three generations) | `flavor-alignment.md:27` (as H_f = Y_fY_f†) |
| B2 | The mixing between sectors f and g is V_fg = U_f†U_g, with U_f the unitary whose columns are M_f's eigenvectors, ordered by a fixed labelling convention (read aloud: V sub f-g, the mixing matrix, equals U sub f dagger times U sub g; U sub f is the matrix of sector f's eigenvectors, and dagger is the conjugate transpose) | `flavor-alignment.md:28-29` (U_PMNS = U_e†U_ν) |
| B3 | The triple supplies one D_F, one A_F = ℂ³ (diagonal), one H_vev; no per-sector index | `spectral-triple.md:36-40,91-94,181,232`; Part 3 §3.2 |
| B4 | Standard linear algebra: commuting Hermitian matrices are simultaneously unitarily diagonalisable (spectral theorem) | mathematics, not theory |

## 4.3 The theorem and its proof

**Theorem (commuting no-go).** Suppose all sector operators {M_f} lie in one commutative algebra
𝒞, so [M_f, M_g] = 0 for every pair. Read aloud: the commutator of M sub f and M sub g, that is
M sub f times M sub g minus M sub g times M sub f, is zero for every pair of sectors f and g; 𝒞
(script C) is the commutative algebra they all belong to. Then:

1. **(non-degenerate case)** If M_f and M_g each have three distinct eigenvalues, then
   V_fg = P·D. Read aloud: the mixing matrix V sub f-g equals a permutation matrix P times a
   diagonal phase matrix D. So every mixing angle is 0° or 90° (read aloud: zero or ninety
   degrees), and no CP phase is defined.
2. **(degenerate case)** If M_f has a repeated eigenvalue, the block of U_f inside that
   eigenspace is not fixed by M_f. The corresponding angle is free, not predicted.

**Proof.**
- *Step 1 (given: B4).* There is one unitary W with W†M_fW = Λ_f diagonal for every f. Read aloud:
  W dagger times M sub f times W equals Λ sub f (capital lambda sub f), a diagonal matrix of
  sector f's eigenvalues, with the same W for all sectors.
- *Step 2 (algebra).* If Λ_f has distinct entries, M_f's eigenvectors are W's columns up to order
  and phase: U_f = W·P_f·D_f. Read aloud: U sub f equals W times a permutation P sub f times a
  diagonal phase matrix D sub f.
- *Step 3 (algebra).* V_fg = U_f†U_g = D_f†·(P_fᵀP_g)·D_g. Read aloud: V sub f-g equals D sub f
  dagger, times P sub f transpose times P sub g, times D sub g. That is a permutation dressed by
  phases, which gives claim 1.
- *Step 4 (algebra).* If Λ_f has a repeated eigenvalue, then for any unitary X acting only inside
  that eigenspace, U_f·X diagonalises M_f equally well. U_f is fixed only up to X, which gives
  claim 2. This is exactly the residual SO(2) of `flavor-alignment.md` Theorem 1 (`:35-47`).
- ∎

**Contrapositive: what non-trivial mixing needs (algebra).** If a construction gives a fixed angle
strictly between 0° and 90°, then some pair of its sector operators does not commute:
[M_f, M_g] ≠ 0 (read aloud: the commutator of M sub f and M sub g is not zero). The reason is that
pairwise-commuting Hermitian matrices generate a commutative algebra, so the theorem applies.

**The four validated instances.**

| # | Instance | Why it falls under the theorem | Result on record | Topic |
|---|---|---|---|---|
| I1 | Spectra-only triadic functional E_△ | inputs are diagonal ⇒ all in the diagonal algebra; the minimiser is a common sign matrix | min E_△ = Σ B_ij (read aloud: the minimum of E-triangle equals the sum over edges of the Hoffman–Wielandt bounds B sub i-j) to ≤ 8.6e-16 of scale, every angle 0, 12/12 cases; reproduced by an independent minimiser | `calculations/triangle-frustration-spectra/` (record + validator) |
| I2 | Single D_F / one H_vev for every sector | all M_f equal ⇒ trivially commuting | zero mixing, by algebra (Part 3 §3.2). The one non-commuting pair the triple has (A_F vs D_F, C6) gives fixed mixing that is excluded: 0 joint-3σ hits over κ ∈ (0, 1) × 36 assignments × 4 NuFIT rows | `calculations/flavor-triple-candidates/` (C6) |
| I3 | Sub-cycle sector projectors P_m of any contexts | all Fourier-diagonal (circulant) ⇒ commuting | max ‖[P_m, P_m′]‖ = 1.259e-15 (read aloud: the largest size of the commutator of two sector projectors is about one times ten to the minus fifteen, i.e. round-off), 1830 context pairs N ≤ 60 | `calculations/flavor-triple-candidates/` (C1) |
| I4 | Democratic det H direction | on the general fluctuation the det-H extremum is \|H₁₂\| = \|H₂₃\| = \|H₁₃\| = 1/√6 for every κ, i.e. H ∝ J − 𝟙 (read aloud: the three off-diagonal Higgs entries all have size one over root six, so H is proportional to J minus the identity, where J is the all-ones matrix). J − 𝟙 commutes with every permutation of generations; its spectrum (2, −1, −1) is degenerate, so by claim 2 its eigenbasis is free in a plane | none of the scored configurations inside 3σ; best zero-parameter χ² 6409.6 at 3 dof (read aloud: chi-squared six thousand four hundred and nine point six on three degrees of freedom) | `calculations/flavor-sector-modifications/` (verdict line 15) |

**A caveat that the theorem makes precise.** With diagonal inputs whose entries are listed in
*independent orders*, E_△ is frustrated: (min − ΣB)/scale is up to 2.3e-1
(`calculations/triangle-frustration-spectra/run-2026-10-24.txt:44-46`; adversary objection 7). This
fits the theorem. Re-ordering a diagonal is conjugation by a permutation matrix, so differently
ordered inputs have *different eigenbases*, which is Part 1 Step 5. That "mixing" comes from the
labelling convention, not from the theory. It is a well-posedness defect of E_ij = ‖H_iR_j − R_iH_j‖²
(read aloud: E sub i-j equals the squared size of H sub i times R sub j minus R sub i times H sub j):
it is not invariant under relabelling one sector's generations. Logged as G7 below.

## 4.4 What the triple would need for a 0-parameter mixing prediction (necessary conditions)

- **N1 (from the contrapositive; algebra).** Two sectors f, g with [M_f, M_g] ≠ 0.
- **N2 (the definition of "0 parameters").** The relative orientation of M_f and M_g is fixed by
  discrete data the theory supplies: a group element, a lattice map, or a matrix with fixed
  entries. A continuous angle or ratio counts as a parameter.
- **N3 (from claim 2; algebra).** Each angle to be predicted must sit outside every degenerate
  eigenspace, or the degeneracy must be lifted by something that is itself parameter-free. Canon's
  own lifter, A = αH_e + βH_ν, costs β/α and its functional minimises at θ₂₃ → 0
  (`flavor-alignment.md:61-66,82-98`), so it does not qualify.
- **N4 (well-posedness).** The readout must not depend on how generations are labelled (§4.3
  caveat).

These are necessary, not sufficient. C6 meets N1, N2 (given κ) and N3, and is excluded by data.

**Reduction lemma (literature, OPENED per `files/R1-literature.md`).** Suppose N2 is met by
symmetry: each M_f is the generic Hermitian invariant under a residual subgroup G_f of a finite
group G ⊂ U(3) (read aloud: G, a finite group of three-by-three unitary matrices). Then U_f is
fixed by G_f alone, and V_fg is the G_f/G_g mismatch. That is the residual-symmetry construction
(Lam 0804.2622). For Klein G_ν = Z₂ × Z₂ (read aloud: Z two cross Z two), every finite-group
pattern is classified (Fonseca–Grimus 1405.3678, OPENED-pdf):
- 17 sporadic patterns, plus one series C₂ = Δ(6n²) TM2 with δ ∈ {0, π} (read aloud: delta, the
  CP phase, equal to zero or pi);
- the series obeys the sum rule θ₂₃ = 45° ∓ θ₁₃/√2 (King–Neder–Stuart 1305.3200, OPENED-pdf; read
  aloud: theta two-three equals forty-five degrees minus-or-plus theta one-three over root two);
- at NuFIT 6.0's θ₁₃ that gives θ₂₃ = 38.9–39.2° or 50.8–51.1°, outside every NuFIT 6.0 3σ range
  (41.0–50.6°). This is a hand number in `R1-literature.md:15-19`, pending calculator confirmation
  per its §5.

**So any addition that meets N2 by a finite residual symmetry with Klein G_ν is already classified,
and at 0 continuous parameters it is excluded.** A canon route could escape the classification
only by fixing the orientation with non-group data (as C6 does with κ-weights), or by a G_ν that is
not Klein.

## 4.5 Each candidate addition: does it reduce to something known?

All of these are **options, not rulings**. None is canon (Part 3 §3.2).

| Addition | Meets N1/N2? | Continuous params | Reduces to | Status (source) |
|---|---|---|---|---|
| Flavor-context N + Klein (C4) | yes, by group | 0 | residual symmetry; Fonseca–Grimus classified | excluded at NuFIT 6.0 (`R1-literature.md` §1; hand sum rule, confirm pending) |
| Clock vs shift on ℤ₃ (C3) | yes | 0 / 1 | trimaximal (Cabibbo; Wolfenstein) / TM2 | trimaximal excluded by θ₁₃; TM2 "substantially outside 3σ" (Zhang 2511.15654, FETCH-summary, `R1-literature.md:20-21`) |
| Generations = modes {0, ±1} + reality reflection (C5) | partial (fixes θ₂₃ = 45°, δ = ±90°; read aloud: theta two-three forty-five degrees, delta plus-or-minus ninety) | 2 (θ₁₂, θ₁₃ free) | μ–τ reflection (Harrison–Scott, confirmed in `R1-literature.md` §3.2) | known; not 0-param; canon points {1, 2, 5} are not reflection-closed (Part 2 C5) |
| Point-diagonal vs D_F (C6/M2) | yes (κ-weights, non-group) | 0 if κ fixed | not published per searches; D_F is a KMS submatrix (`R1-literature.md` §3.2, §3.4) | excluded: 0 joint-3σ hits (`flavor-triple-candidates`) |
| det-H direction (C7), constrained symmetric reading | fixes a direction; mixing needs Q5 | 0 + scale | not published per searches | masses fail: best relative deviations 5.09 / 5.29 (`flavor-triple-candidates`) |
| det-H direction (C7), general fluctuation | gives H ∝ J − 𝟙, κ-free | 0 + scale | democratic texture: known; recalled from memory (Harari–Haut–Weyers 1978), **not opened** | scored and excluded (`flavor-sector-modifications`) |
| ±H_vev (M1), J-conjugate + phase (S1×S2), seesaw pinned (M5), per-sector κ (M3) | yes | 0–2 | none known | none inside 3σ; best 1–2-parameter χ² 1466.6 at 2 dof (`flavor-sector-modifications` verdict) |
| Per-sector flavor points (S6/M4) | would, if canon gave the rule | 0 | unknown | **untested**; blocked on Q11 (unruled scan has T ≈ 810, read aloud: trial factor about eight hundred and ten) |
| E_△ with non-circular input eigenbases (G1) | would, if canon named them | 0 | unknown | **untested**; blocked on G1 |

**Bottom line (register in §4.7).** As canon stands, the triple cannot predict mixing (the
theorem plus B3). Every 0-parameter addition tried so far falls into one of two groups:
- excluded by data: C6, C7 (both readings), M1–M5;
- reduces to a classified flavor-symmetry construction that is excluded at 0 parameters: C3, C4,
  and the democratic C7.

Two doors remain untested, and both are closed until Chazz supplies a rule: per-sector flavor
points (Q11), and a non-circular source of sector eigenbases (G1/Q5).

## 4.6 Errata to Parts 1–3 (recorded here, earlier text left as written)

- **Part 2 C8.** "Koide would need κ ≈ 1.2" is wrong. Q = 2/3 holds when κ² + κ⁶ + κ⁸ = 3/2 (read
  aloud: kappa squared plus kappa to the sixth plus kappa to the eighth equals three halves), which
  gives κ = 0.8676 (read aloud: kappa equals zero point eight six seven six). My hand estimate kept
  only κ². Source: `flavor-triple-candidates` (C8 row); adversary objection 11.
- **Part 3 §3.1.** "C7 on the general fluctuation is 0 continuous parameters given κ" is true, but
  the direction does not depend on κ at all. The extremum is democratic, H ∝ J − 𝟙
  (`flavor-sector-modifications`; adversary objection 10). Part 2 C7's hope that κ fixes a
  direction holds only on the constrained reading Δ_ij = a_i − a_j, where the direction is
  |a₁−a₂| : |a₂−a₃| : |a₁−a₃| = 1 : 23.18 : 24.18 (read aloud: the three VEV differences are in
  ratio one to twenty-three point one eight to twenty-four point one eight).
- **Part 1 Step 6.** "R_i = I reaches every edge bound" needs the diagonals listed in one common
  sorted order. With independent orders the inputs differ by permutation bases, and Step 5's
  frustration applies (§4.3 caveat).
- **Part 2 C4/C5.** The cites recalled from memory are now opened (`R1-literature.md`). Two
  changes: the Δ(6n²) series is the only viable 2014 family, and it fails NuFIT 6.0 by its sum
  rule; C5's μ–τ reflection leaves θ₁₂ and θ₁₃ free (2 parameters), so it is not a 0-parameter
  relation.

## 4.7 Register

| Claim | Register |
|---|---|
| Theorem (both claims) and contrapositive | rigorous: standard linear algebra (B4) plus algebra; validated in instances I1–I4 |
| I1, I3 | rigorous (validated, with independent reproductions on record) |
| I2 (C6 excluded), I4 (democratic, excluded) | rigorous (numerically validated in the cited topics) |
| N1, N3 | rigorous (follow from the theorem) |
| N2, N4 | definitions/well-posedness requirements, not results |
| Reduction lemma | literature (sources OPENED per `R1-literature.md`); the NuFIT 6.0 exclusion of the C₂ series is a hand number awaiting calculator confirmation |
| "Democratic texture is known" | literature recalled from memory, **not opened** |
| "As canon stands, the triple cannot predict mixing" | rigorous given B3 (a reading of canon text) and the theorem |

Nothing in Part 4 is interpretive register.

## 4.8 EQUATIONS.md (proposed, not edited)

- Row :158 (triadic functional): as in Part 1 §5. Add "not invariant under relabelling one
  sector's generations (G7)".
- Higgs-trace entries from `spectral-triple.md` §5: as in Part 3 §3.7. Add: "on the general
  fluctuation the det-H extremum is democratic, H ∝ J − 𝟙, κ-independent
  (`flavor-sector-modifications`)".
- A possible new row, if Chazz wants the no-go in canon: "commuting no-go: [M_f, M_g] = 0 for all
  sectors ⇒ V_fg = P·D", with home `flavor-alignment.md`, register rigorous · derived. This is a
  proposal; it changes canon only by Chazz's decision.

## 4.9 Questions only Chazz can answer (merged Q1–Q11, Q7′, G1–G7), ranked by what each unlocks

1. **Q5 + G1 (merged).** How do the sectors (e, ν, u, d) differ, and where do their eigenbases come
   from, if not from the measured Yukawas?
   - *Unlocks:* every mixing test. Without it, the theorem says the triple predicts none.
2. **Q11.** What rule takes a context's cycle N to its three flavor points? How does {1, 2, 5}
   follow from 360?
   - *Unlocks:* the per-sector-points scan (S6/M4) at trial factor 1 instead of ≈ 810. This is the
     one canon-adjacent, non-group door left open.
3. **Q3 + literature point 3 (merged).** What is flavor space's own cycle N, and does canon's
   flavor context contain a Klein Z₂ × Z₂?
   - *Unlocks:* a direct residual-symmetry computation for canon's N. The classification predicts
     it lands in an excluded pattern, so an answer most likely *closes* the route rather than
     opening it.
4. **Q6.** Is κ fixed by the theory or fitted?
   - *Decides:* whether every κ-route counts 0 or 1 parameter. No test needs it now; C6 is excluded
     at every κ.
5. **Q9 + Q10 (merged).** For the seesaw (`flavor-alignment.md:35-37`): what fixes the heavy
   state's direction, and is the ν Dirac matrix M or D_F?
   - *Unlocks:* a 0-parameter version of S4. The pinned variants (M5) were scored and excluded.
6. **G6 + G4 + G7 + G3 + G5 (merged, E_△ form).** Which form of E_ij is meant (two-rotation or
   relative-frame), with which orientation, should it be relabel-invariant, what is read off, and
   is R real or unitary?
   - *Matters only after G1:* with spectra-only input the functional is closed in every form.
7. **Q7′.** Is the Higgs the single commutator [D_F, A_F] (det H ≡ 0) or the general fluctuation
   Σa_k[D_F, b_k] (democratic det-H direction)?
   - *Unlocks no test:* both readings are now closed. It is a doc-consistency ruling for
     `spectral-triple.md` §3 vs §5.
8. **Q4, Q1, Q2 (merged).** Generation labels {1, 2, 5} vs modes {0, ±1}, the map from fiber modes
   to generations, and P̂_φ's basis.
   - *Unlocks:* only C5 (known, 2 free angles) or C2 (open only if P̂_φ is position-diagonal).
     Low value.
9. **Q8.** Is √m read as eig(D_F) or as eig(M_f)?
   - *Closed either way under the reading tested:* Koide is not met at κ = 0.24, and at κ = 0.8676
     the masses miss.
10. **Scope (`R1-survey-external.md` §7, `R1-literature.md` §7).** Which tier is the target? Do
    discrete choices count as parameters? Majorana or Dirac? Is a partial relation acceptable?
    - *Sets* the bar any future route is judged against.

---

# Part 5 — Answers to adversary objections 20–31, fix-forward, and the M = D_F ± H check

Item #23 (R1, plan stage). Read-only; nothing run by me. Where Part 5 differs from Part 4, **Part 5
supersedes it**; Part 4 is left as written for the record. The objections are in
`files/R1-adversary.md` Part 4 (lines 516-834). Every equation is given in symbols and then read
aloud. Citations marked UNVERIFIED are from memory, mine or the adversary's.

## 5.1 Point-by-point

**Obj 20 (the no-go is textbook; don't put it in canon). Accepted.**
- The theorem is the standard weak-basis-invariant statement. Its sharp form is the Jarlskog
  commutator: det[H_u, H_d] ∝ J·Π(mass-squared differences). Read aloud: the determinant of the
  commutator of H sub u and H sub d is proportional to J, the Jarlskog invariant, times the product
  of the mass-squared differences. Jarlskog PRL 55 (1985) 1039, UNVERIFIED.
- Register changes from "rigorous" to **standard (mainstream), cited**. It is not a result of the
  triple.
- The §4.8 proposal to add a canon row in `flavor-alignment.md` is **withdrawn**: a no-go placed in
  a framework file is a hedge in the core (CLAUDE.md fidelity rules).
- If Chazz wants the point in canon, the sanctioned surface is a `vocabulary.md` translation row
  ("misalignment ↔ non-commuting mass matrices / Jarlskog"). That is his ruling.

**Obj 21 (commuting non-normal Yukawas mix). Accepted; checked by hand.**
- The setup: Y_f = 𝟙 + N and Y_g = 𝟙 + 2N with N = [[0,1],[0,0]]. Read aloud: Y sub f is the
  identity plus N, and Y sub g is the identity plus two N, where N is the two-by-two matrix with a
  single 1 in the top-right corner.
- They commute: Y_fY_g = Y_gY_f = [[1,3],[0,1]].
- Their squares: Y_fY_f† = [[2,1],[1,1]] and Y_gY_g† = [[5,2],[2,1]]. Read aloud: Y sub f times Y
  sub f dagger is the matrix two, one; one, one, and similarly five, two; two, one.
- These do not commute, and the relative angle is 9.22° with 0 parameters.
- **Restatement (supersedes §4.3 and §4.4 N1).** The theorem holds on the Hermitian squares
  H_f = Y_fY_f† (read aloud: H sub f equals Y sub f times Y sub f dagger). The correct N1 is
  [H_f, H_g] ≠ 0 (read aloud: the commutator of H sub f and H sub g is nonzero). Commuting
  *building blocks* (Y's, or the algebra they are drawn from) do not imply commuting H's when a Y is
  non-normal, i.e. Y Y† ≠ Y†Y (read aloud: Y times Y-dagger differs from Y-dagger times Y).
- This opens door D1 (§5.3). Its canon instance is §5.2.

**Obj 22 (Majorana: claim 2 false; Majorana phases survive). Accepted, with one refinement.**
- **Majorana phases.** Claim 1's "no CP phase is defined" holds for Dirac neutrinos only. For
  Majorana ν, the diagonal D in V = P·D (read aloud: V equals P times D) carries physical Majorana
  phases.
- **Claim 2.** For a Majorana m_ν (complex symmetric, Takagi-diagonalised: Uᵀm_νU = diag, read
  aloud: U-transpose times m-nu times U is diagonal), the matrix m_ν carries more data than its
  Hermitian square H_ν = m_νm_ν†. Inside an H_ν-degenerate pair the residual freedom is O(2), not
  U(2), and a pseudo-Dirac pair (opposite CP parity) fixes a 45° angle *relative to m_ν's own
  orientation*.
- **Refinement (algebra).**
  - m_ν → R m_ν Rᵀ, with R a rotation inside the plane, leaves H_ν = m²𝟙 unchanged. Read aloud: m
    sub nu goes to R times m sub nu times R-transpose, and H sub nu stays m squared times the
    identity.
  - It rotates the Takagi vectors by R, so it shifts the angle. This is Theorem 1's freedom again,
    now acting on m_ν.
  - So the angle is fixed only if **the theory supplies m_ν itself** (its orientation in E), not
    just H_ν.
- **Restated claim 2 (supersedes §4.3).** If only H_f is supplied, an angle inside a degenerate
  eigenspace is free. A Majorana m_ν that is itself supplied can fix it.
- This is door D2 (§5.3).

**Obj 23 (canon's lifter is parameter-free at exact degeneracy). Accepted.**
- With H_ν restricted to E proportional to the identity, β drops out of A = αH_e + βH_ν. Read aloud:
  A equals alpha times H sub e plus beta times H sub nu. The record validated this ("eigenvectors
  independent of β, 1.1e-16", `flavor-sector-modifications` G6).
- That lifter, S3, was scored as Z3–Z5 and excluded. **N3 is restated (supersedes §4.4):** a
  degenerate angle must be lifted by something parameter-free. Canon's lifter at exact degeneracy is
  one such, and it is excluded by data.
- S3 joins the §5.4 table.

**Obj 24 (N4 is unsatisfiable as worded). Accepted.** N4 is replaced by:
- **N4a:** labelling is fixed by a stated physical convention (mass order; the solar-pair rule).
- **N4b:** any functional used to *select* bases must be invariant under relabelling each sector's
  eigenvectors together with its eigenvalues.

E_△ fails N4b (G7). PMNS itself satisfies N4a.

**Obj 25 (lemma scope; sum rule already confirmed). Accepted.**
- **Scope.** The bold sentence of §4.4 is scoped to "finite G ⊂ U(3), Klein G_ν, mixing fully fixed
  by the residual groups".
- **The sum rule is confirmed by a run, not only by hand.** `flavor-sector-modifications` G1 gives
  θ₂₃ = 39.1662° / 38.9192° at θ₁₃ = 8.18° / 8.52°, outside all four NuFIT 6.0 3σ ranges (README
  :165). Read aloud: theta two-three is 39.17 or 38.92 degrees when theta one-three is 8.18 or 8.52
  degrees.
- **Exits added as rows in §5.4:**
  - (i) Dirac ν with a non-Klein abelian G_ν. It opens only if Chazz rules Dirac.
  - (ii) G_ν = Z₂ × CP (read aloud: Z two times CP). Known; 1 continuous parameter, so not
    0-parameter. Hagedorn–Meroni–Molinaro is FETCH-summary in `R1-literature.md:120-122`, not
    OPENED (the adversary's correction).
  - (iii) Non-group data: see obj 29.
- **The φ-context (adversary Part 2 obj 8).** Canon names a golden φ-orbit / ℤ[φ] context for
  quasicrystals (CLAUDE.md projector-context rule) but gives no map from it to flavor (Q1). The
  known φ flavor pattern is golden-ratio mixing, excluded at LO (`R1-survey-external.md:62`). That
  is an expectation, not a result.

**Obj 26 (four missing doors). Accepted.** The new door table is §5.3.

**Obj 27 (stale numbers). Accepted.** Corrections that supersede Part 4:
- **C7 mass miss:** relative deviation 5.292 / 5.292 at the minimax r = ±1.3317
  (`flavor-triple-candidates` README :15, :150), not 5.09 / 5.29.
- **C6:** "excluded" is thin. The closest approach is 0.370° outside the 3σ box at κ = 0.9527 (a
  fitted κ, so 1 parameter), with a permuted assignment, IC19 NO and θ₁₃ = 7.81° (README :15).
  Read aloud: kappa equals 0.9527.
- **I3 scope:** cyclic contexts N ≤ 60 under the mode embedding only, not "any contexts".

**Obj 28 (I4 is not an instance; wrong χ²). Accepted; checked by hand.**
- **Hand check.** (D_F J)_ij = ρ_i and (J D_F)_ij = ρ_j, where ρ_i is row i's sum (read aloud: rho
  sub i). At κ = 0.24, ρ = (1 + κ + κ⁴, 1 + κ + κ³, 1 + κ³ + κ⁴) = (1.2433, 1.2538, 1.0171).
- **Consequence.** These are unequal, so [D_F, J] ≠ 0 (read aloud: D sub F does not commute with J).
  So M = D_F + r(J − 𝟙) does not commute with the point-diagonal sector, and the scored C7
  configurations mix and are excluded **by data, not by the theorem**.
- **The 6409.6 belongs elsewhere.** It is Z4 (S3 on |2⟩), not a C7 configuration, and is dropped
  from I4.
- **Split instance table (supersedes §4.3):**
  - *Theorem instances (commuting H's):* I1 spectra-only E_△; I3 projectors (cyclic N ≤ 60, mode
    embedding); single D_F for every sector; the S1 gate G5 (M̄ = M, read aloud "M-bar equals M",
    a signed permutation to 1.6e-15).
  - *Non-commuting constructions excluded by data (under Part 3's scope, obj 31):* C6; C7 with
    M = D_F + r(J − 𝟙); Z1–Z5 (incl. S3); P1–P7.

**Obj 29 (non-group escape is the texture class). Accepted.**
- A matrix with entries fixed by discrete data, with masses supplying the eigenvalues, belongs to
  the known texture / mass-relation class: Fritzsch, GST θ_C ≈ √(m_d/m_s) (read aloud: theta sub C
  is about the square root of m sub d over m sub s), and texture zeros.
- All 169 six-zero quark textures are excluded (1911.08835, `R1-survey-external.md:57`). C6 is a
  member of this class.
- The escape in §4.4 now reads "a new member of a known, largely excluded class", not
  "unclassified".

**Obj 30 (quark side: D₁₄ gives θ_C = π/14). Accepted; folded in.**
- **The known result.** Dihedral residual symmetry gives θ_C = π/14 and θ₁₃ = θ₂₃ = 0 at 0
  continuous parameters. Read aloud: D sub 14 gives theta sub C equal to pi over fourteen, and theta
  one-three and theta two-three equal to zero. Numerically sin(π/14) = 0.2225 against
  |V_us| ≈ 0.225 (read aloud: the sine of pi over fourteen is 0.2225; the measured magnitude of V
  sub u-s is about 0.225).
- **Cites (UNVERIFIED):** Blum–Hagedorn–Lindner 0709.3450; Holthausen–Lim 1306.4356. Literature
  should open one before it is quoted.
- **The crew's only CKM output is this known result.** `flavor-emergence-baseline` G7 found
  V_ckm = rot12(2π/28) identically, and 2π/28 = π/14. Read aloud: V sub CKM equals a rotation in
  the one-two plane by two pi over twenty-eight, which is pi over fourteen.
- 28 does not divide 360, so under the projector-context rule π/14 would need its own declared
  context; it is not a ℤ₃₆₀ mode.
- **Canon has no quark route.** The triple is lepton-only (`spectral-triple.md:146-147,226`).

**Obj 31 (§4.5 inherits Part 3 verdicts without scope). Accepted.** §5.4 states the M1–M5 / P
rows as: "none inside 3σ on the scanned grid, under ruling C, M > 0, e = m_D, E2 form (Part 3
scope; adversary obj 13–19 open)". It quotes box membership, not χ² 1466.6.

## 5.2 Key canon check: is M = D_F ± H a canon-native non-commuting pair?

**What canon writes.**
- The Higgs is H = [D_F, A_F], with entries (a_i − a_j)(D_F)_ij (`spectral-triple.md:91-93`).
  Read aloud: H is the commutator of D sub F and A sub F, so its i-j entry is a sub i minus a sub j,
  times the i-j entry of D sub F.
- Canon calls it "Hermitian" (`:93`). M = D_F⁽⁰⁾ + H_vev (`:181`, `:232`). The chiral Dirac block is
  D_F = offdiag(M, M†; M̄, M̄†) (`:232`). Read aloud: the chiral Dirac operator has M, M-dagger,
  M-bar and M-bar-dagger in its off-diagonal blocks.

**Algebra 1: on canon's literal text, H is real antisymmetric.** With real VEVs a_i, H_ji = −H_ij
(read aloud: H sub j-i equals minus H sub i-j), so Hᵀ = −H and H† = −H. Then:
- M = D_F + H is real and **non-normal**. MM† − M†M = 2[H, D_F]. Read aloud: M times M-dagger
  minus M-dagger times M equals two times the commutator of H and D sub F. This is nonzero
  whenever H ≠ 0, since H is off-diagonal and D_F has distinct off-diagonal weights; not a proof
  for every a, so the calculator should check the norm.
- M† = D_F − H. **Both D_F + H and D_F − H already sit in canon's chiral block, as M and M†.**
- Their Hermitian squares are H₊ = MM† and H₋ = M†M. With S = D_F² − H² (symmetric) and
  K = [H, D_F] (symmetric):
  - H₊ = S + K and H₋ = S − K (read aloud: H-plus equals S plus K, and H-minus equals S minus K);
  - H₊ − H₋ = 2K = 2[H, D_F], which is the lead's ±2[H, D_F];
  - [H₊, H₋] = 2[K, S] (read aloud: the commutator of H-plus and H-minus equals two times the
    commutator of K and S), generically nonzero.
- So **yes, this is a non-commuting Hermitian pair built only from canon objects.** It is the obj 21
  mechanism, with a non-normal Y and commuting ingredients (D_F and A_F do not even commute here,
  but the pair arises without any added structure).

**Algebra 2: what canon uses the pair for.**
- In the chiral block, M and M† are the left→right and right→left maps of the **same** fermion.
  MM† is its left-handed mass-squared and M†M its right-handed one.
- Their relative eigenbasis is that one sector's **left–right misalignment** (the SVD rotation pair
  of M), not an inter-sector mixing. With no right-handed charged current it is not the PMNS. The
  SM does not observe it; the triple's own observables are not stated.
- Using M for e and M† for ν (or for u/d) is the Part 3 **modification M1**, now on the literal
  antisymmetric H. **Canon-native as objects, a modification as an assignment.**
- If H is instead made Hermitian as iH (read aloud: i times H), then M = D_F + iH is Hermitian and
  M† = M. The pair then becomes M vs M̄ = D_F − iH, which is Part 3's S1. M is genuinely complex,
  because arg(M₁₂M₂₃M₃₁) is generically not 0 or π, so here S1 does mix, unlike at the C7 extremum.

**Algebra 3: mass spectra are identical in the two sectors. This is decisive for any full model.**
- In both readings the second sector is a transpose or conjugate of the first: M† = Mᵀ (real case)
  or M̄ (Hermitian case). The singular values / eigenvalues are therefore identical: m_ν ∝ m_e,
  sector by sector. Read aloud: the neutrino mass ratios equal the charged-lepton mass ratios.
- **Hand check:** a full lepton model would need m₂/m₃ ≈ √(Δm²₂₁/Δm²₃₁) ≈ 0.17 (NO, m₁ ≈ 0) and
  m_μ/m_τ ≈ 0.059 at once. Read aloud: m two over m three, about the square root of delta m squared
  two-one over delta m squared three-one, is about 0.17, while m mu over m tau is about 0.059. A
  single ratio cannot equal both, so **the e/ν assignment is excluded on masses for every
  parameter value.**
- The same holds for u/d: m_c/m_t ≈ 0.004 vs m_s/m_b ≈ 0.02, both from memory, UNVERIFIED. A
  trivial seesaw (M_R ∝ 𝟙, read aloud: the heavy mass matrix proportional to the identity) does not
  rescue it: H_ν becomes ∝ (MM†)² in the real case, giving ratio 0.059² ≈ 0.0035 for m₂/m₃. Also
  hand algebra; the calculator should confirm.

**Algebra 4: honest continuous-parameter count.**
- **VEV a ∈ ℝ³ modulo a common shift:** 2 reals, i.e. a direction ψ on the ellipse Tr(H²) = const
  plus the scale r of H relative to D_F. Read aloud: psi, the direction angle, and r, the ratio of
  the Higgs size to D sub F.
- **The potential does not fix ψ on this reading (algebra).** det H ≡ 0 (Part 3 §3.1) and
  Tr(H⁴) = ½(Tr H²)² (read aloud: the trace of H to the fourth equals half the square of the trace
  of H squared). So V = μ²Tr(H²) + λ(Tr H²)² depends on Tr(H²) alone, and **ψ is a flat
  direction**.
- **Consequence for canon.** On this reading, canon §5's "VEV analysis → |a₁−a₂| ≪ …"
  (`spectral-triple.md:180`) cannot follow from V. That is a gap for Chazz (Q12 below), not a
  correction.
- **r is set by μ²/λ against D_F's normalisation:** a ratio of couplings, so a parameter.
- **κ:** canon itself calls it "a mass-ratio fit" (`:145`). It is 0 if Chazz fixes it, else 1.
- **Total: 2 (ψ, r) + κ = 2 or 3 continuous parameters**, plus 2 discrete readings (real-antisymmetric
  M vs M†, or Hermitian-iH M vs M̄). The swap of which sector gets + conjugates U and leaves the
  angles unchanged (algebra).

**Calculator question (Q-γ).** For κ = 0.24, scan ψ ∈ [0, π) and r ∈ ℝ under both readings.
Compute V = U₊†U₋ (read aloud: V equals U-plus dagger times U-minus, with U± the eigenvectors of
H±), the angles θ₁₂, θ₁₃, θ₂₃ (read aloud: theta one-two, one-three, two-three) and δ.
- **Ask:** is there any (ψ, r) with all three angles inside NuFIT 6.0 3σ at once? Report its δ and
  the trial factor 2.
- **Gates:**
  - r = 0 gives M = D_F, symmetric, so zero mixing;
  - ‖[H₊, H₋]‖ = 2‖[K, S]‖ to round-off (read aloud: the size of the commutator of H-plus and
    H-minus equals twice the size of the commutator of K and S);
  - the singular values of M and M† agree to round-off (Algebra 3);
  - the Hermitian-iH reading reproduces S1's mixing at the same (ψ, r).
- **Ground truth for the angles:** small r gives angles of order r·κ in the 1–2 plane. This is my
  expectation, not a computed number.
- **What it settles.** Mixing only. Even a hit is a 2–3-parameter fit for 3 angles (+δ) whose mass
  spectra are already excluded by Algebra 3. It cannot beat any §6 tier. A miss closes the door for
  leptons outright.
- **Value: low.** I would run it only because it is the one canon-native non-commuting pair, and a
  closed record is worth having.

## 5.3 The door list, redone (supersedes §4.5's "two doors")

Each door has a gate: the ruling it needs. "Canon" or "modification" is marked by line cite.

| # | Door | Canon or modification | Continuous params | Gate (who decides) | Status / next step |
|---|---|---|---|---|---|
| D1 | **Non-normal Y in one algebra**, canon instance M vs M† (or M̄) with M = D_F + H (§5.2) | objects canon (`spectral-triple.md:91,232`); e/ν assignment = modification M1 | 2–3 (ψ, r, κ) | Chazz: Q5 (assignment), Q7′ (H reading), Q12 | **masses excluded by algebra** (identical spectra); mixing-only Q-γ open, low value |
| D2 | **Majorana Takagi on Theorem 1's plane** | Majorana is canon-suggested only via the seesaw mention (`flavor-alignment.md:35-37`); m_ν's orientation is not in canon | 0 if canon supplies m_ν; else 1 (its orientation in E) | Chazz: Majorana/Dirac (`R1-literature.md:224`), and m_ν's texture | see Q-δ below |
| D3 | **Quark / CKM** | canon has no quark sector (`spectral-triple.md:146-147,226`) | — | Chazz: scope (lepton-only target?) | **no canon route**; the only crew CKM output is the known D₁₄ θ_C = π/14 (obj 30) |
| D4 | **Mass-only relations** (C7 masses, C8 Koide) | C7 canon-adjacent (`:202-204`), C8 not canon | 0 + scale | — | **closed by data, not by the theorem**: C7 5.292/5.292; C8 κ* = 0.8676 misses masses |
| D5 | Per-sector flavor points (S6/M4) | canon admits per-context fibers (`:109-110`); the rule is not given | 0 | Chazz: Q11 | untested; T ≈ 810 without the rule |
| D6 | E_△ with non-circular eigenbases | canon functional (`operator-system.md:85`); the source is not given | 0 | Chazz: G1/Q5 | untested |
| D7 | Dirac ν, non-Klein abelian G_ν | not canon | 0 | Chazz: Dirac; Q3 | classified territory beyond F–G's Klein case; literature should open before any run |
| D8 | Z₂ × CP residual | not canon | 1 | — | known (1-param), reduces to the literature's 1-param tier, not a 0-param door |
| D9 | φ-context map to flavor | canon names the context (CLAUDE.md), not a flavor map | 0 | Chazz: Q1 | expected to land on golden-ratio mixing (excluded at LO); untested |

**Calculator question (Q-δ), for D2, the best of the other new doors.**
- **Algebra first.** Suppose Theorem 1's E is *exactly* the μ–τ plane in the charged-lepton basis
  (canon says "in the μ–τ plane", `flavor-alignment.md:45-46`), and m_ν|_E is pseudo-Dirac. Then
  PMNS is block-diagonal: 1 ⊕ R(45°) (read aloud: one, plus a forty-five-degree rotation in the
  two-three block). So θ₂₃ = 45°, θ₁₂ = θ₁₃ = 0. θ₂₃ is inside NuFIT 6.0 3σ (41.0–50.6°), but
  θ₁₃ = 0 is excluded (measured ≈ 8.5°). **Excluded at this level by algebra.**
- **Ask:** Takagi-diagonalise m_ν = m₁ ⊕ m·[[0,1],[1,0]] with e diagonal. Read aloud: m-nu is m-one
  in the first slot, plus m times the swap matrix in the μ–τ block. Confirm the angles are
  (0°, 0°, 45°) and that any real rotation of m_ν inside E (m_ν → R m_ν Rᵀ) shifts θ₂₃ while
  leaving H_ν unchanged (the refinement in obj 22).
- **Gates:** the Takagi result satisfies Uᵀm_νU = diag to round-off; H_ν is m²𝟙 on E.
- **Refutes the algebra:** any θ₁₃ ≠ 0 from the exact-plane construction.
- **Count:** 0 parameters if canon supplies m_ν's orientation; otherwise 1, the obj 22 refinement.
  A nonzero θ₁₃ needs E tilted off the μ–τ plane, which is more parameters or a canon rule Chazz has
  not given.

## 5.4 §4.5 table, fixed forward (supersedes §4.5)

| Addition | Params | Reduces to | Status (scoped) |
|---|---|---|---|
| C4 flavor N + Klein | 0 | residual symmetry, Fonseca–Grimus (finite G, Klein G_ν, full fixing) | excluded; sum rule **run-confirmed** (`flavor-sector-modifications` G1) |
| C3 clock/shift ℤ₃ | 0 / 1 | trimaximal / TM2 | excluded (θ₁₃) / outside 3σ (Zhang 2511.15654, FETCH-summary) |
| C5 modes {0, ±1} + reflection | 2 | μ–τ reflection (Harrison–Scott) | known, not 0-param |
| C6 point-diagonal vs D_F | 0 (κ fixed) / 1 | texture class (obj 29) | no joint-3σ hit; closest 0.370° outside at fitted κ = 0.9527 (thin) |
| C7 constrained reading | 0 + scale | — | masses miss, 5.292 / 5.292 |
| C7 general reading | 0 + scale | democratic texture (memory, not opened) | D_F + r(J − 𝟙) non-commuting, excluded by data under Part 3 scope |
| S3 canon lifter at exact degeneracy (Z3–Z5) | 0 | — | excluded by data |
| M1–M5, S1×S2 (P rows) | 1–2 | — | none inside 3σ on the scanned grid, under ruling C, M > 0, e = m_D, E2 form (Part 3 scope; adversary obj 13–19 open) |
| D1 M vs M† (canon objects) | 2–3 | non-normal Y (obj 21) | masses excluded by algebra; Q-γ open |
| D2 Majorana Takagi | 0 / 1 | pseudo-Dirac / L_μ−L_τ-type (UNVERIFIED) | exact μ–τ plane excluded by θ₁₃ = 0 (algebra); Q-δ confirm |
| D3 CKM | 0 | D₁₄ dihedral (UNVERIFIED cites) | known Cabibbo-only; no canon route |
| D5, D6, D9 | 0 | unknown / GR expected (D9) | untested; gated on Q11, G1, Q1 |
| D7 Dirac non-Klein; D8 Z₂ × CP | 0 / 1 | literature | not canon; literature first |

**Bottom line, restated (supersedes §4.5).**
- **For Hermitian, Dirac, normal sector operators:** as canon stands, the triple cannot predict
  mixing. This is the standard commuting statement (obj 20) applied to canon's single D_F / single
  H_vev (B3).
- **The canon-native escape (D1)** exists: canon's literal H makes M non-normal, and M, M† are both
  in canon. But canon uses them for one sector's L/R. Assigning them to two sectors forces
  identical spectra, which is excluded on masses (algebra).
- **Every scored 0-parameter configuration is excluded** within its stated scope.
- **Every symmetry route reduces to a classified, known construction.**
- **Open doors are all gated on Chazz:** D5 (Q11), D6 (G1/Q5), D9 (Q1), D2 (Majorana + m_ν), and
  the scope of D3.

## 5.5 Register

| Claim | Register |
|---|---|
| Commuting no-go (on H_f) | **standard (mainstream), cited** (obj 20). Not a result of the triple |
| Obj 21 counterexample; obj 28 row sums | rigorous (2×2 / 3×3 hand algebra, checked) |
| §5.2 Algebra 1 (H antisymmetric ⇒ M non-normal, H± = S ± K, [H₊, H₋] = 2[K, S]) | algebra; numerical confirmation in Q-γ gates |
| §5.2 Algebra 3 (identical spectra ⇒ e/ν excluded on masses) | algebra + hand numbers (m_μ/m_τ, Δm² ratio); calculator should confirm |
| §5.2 Algebra 4 (ψ flat; count 2–3) | algebra |
| Obj 22 refinement (m_ν orientation is Theorem 1's freedom) | algebra |
| D2 exact-plane θ₁₃ = 0 | algebra; Q-δ confirm |
| Sum-rule exclusion (C4) | rigorous (run-confirmed in `flavor-sector-modifications` G1) |
| D₁₄, Jarlskog, democratic, L_μ−L_τ, quark mass ratios | literature/memory, **UNVERIFIED** |

Nothing in Part 5 is interpretive register.

## 5.6 EQUATIONS.md (proposed, not edited)

- **Withdrawn:** the §4.8 "commuting no-go" canon row (obj 20).
- **Kept from Parts 1, 3, 4:** row :158 notes; the Higgs-trace note on det H by reading.
- **New proposal, a doc-consistency note for Chazz:** on the literal `spectral-triple.md:91` H
  (real antisymmetric), canon's "Hermitian" (`:93`) needs either a factor i or complex VEVs. And
  V = μ²Tr(H²) + λTr(H⁴) leaves the VEV direction flat, so the `:180` VEV hierarchy needs a source.
  Proposal only.

## 5.7 Questions for Chazz, updated (supersedes §4.9's list where they differ)

New:
- **Q12.** On the single-commutator H the potential leaves the VEV direction flat. What fixes
  |a₁−a₂| ≪ |a₁−a₃|, |a₂−a₃| (`spectral-triple.md:180`)?
- **Q13.** Is the triple's M† (`:232`) only the right-handed map of the same fermion, or does canon
  intend M and M† (or M and M̄) as two sectors? The answer decides whether D1 is canon or the M1
  modification.

Ranked list, by what each unlocks:
1. **Q5 + G1 + Q13.** How do sectors differ? Are M/M† or M/M̄ two sectors? Where do eigenbases come
   from? *Unlocks* every mixing test. D1's masses are already excluded, so a "yes" to Q13 closes D1
   rather than opening it.
2. **Q11** (rule N → flavor points). *Unlocks* D5 at trial factor 1.
3. **Majorana or Dirac, and does canon give m_ν's texture?** *Unlocks* D2 (Q-δ) and D7.
4. **Q3 + Klein + Q1** (flavor N, Klein in canon, the φ-context map). *Unlocks* C4 for canon's N,
   and D9. Both are expected to close.
5. **Q6** (κ fixed?). *Decides* 0 vs 1 parameter on every κ route.
6. **Q9 + Q10** (seesaw direction, Dirac matrix). *Unlocks* 0-parameter S4.
7. **Q7′ + Q12.** *Doc consistency* (§3 vs §5; the VEV source). No test is unlocked.
8. **G3–G7** (E_△ form). *Matters only after G1.*
9. **Q4, Q2, Q8.** Low value; see §4.9.
10. **Scope.** Target tier; quarks in or out (D3); do discrete choices count; partial relations.

done (Part 5).

---

# Part 6 — Hand-off for Chazz: proposed canon changes and the final question list

Item #28 (R1, plan stage). **Proposals only: nothing in `content/` is edited.** Each row gives the
file:line, the current wording (quoted, abridged with …), the proposed wording, and the topic that
motivates it. Where a change needs a ruling first, the row says which question. Every equation is
given in symbols and then read aloud. Register follows the CLAUDE.md fidelity rules: each change is
a correction of a *claim about mathematics* that a topic tested, never a change to the theory's
voice or tenets. Where a line is a theory choice (e.g. which Higgs is meant), the row is a question,
not a rewrite.

## 6.1 Proposed canon text changes

### A. Triadic functional (operator-system.md, EQUATIONS.md)

| # | Where | Current wording | Proposed wording | Motivating topic | Needs ruling? |
|---|---|---|---|---|---|
| A1 | `operator-system.md:102-104` | "cyclic frustration: min E_△ > 0 even when all three sectors are isospectral, because their three pairwise co-diagonalizations are mutually incompatible" | "cyclic frustration: min E_△ > 0 even when all three sectors are isospectral **with differing eigenbases**, because their three pairwise co-diagonalizations are mutually incompatible. With a shared eigenbasis (or spectra-only, diagonal input in one common order) min E_△ equals the sum of the pairwise Hoffman–Wielandt bounds and the minimiser is a common sign matrix." Read aloud for the new clause: the minimum of E-triangle equals the sum, over the edges, of the pairwise Hoffman–Wielandt bounds B sub i-j. | `triangle-frustration-spectra/` (record + validator: 12/12 spectra-only cases at Σ B_ij to ≤ 8.6e-16; Hermitian isospectral independent-Q frustrated 5.06 / 5.85; shared Q gives 0) | no |
| A2 | `operator-system.md:85` (the E_ij definition) | "E_△(R₁,R₂,R₃) = E₁₂ + E₂₃ + E₃₁, E_ij = ‖H_iR_j − R_iH_j‖²" | Keep the formula. Add one sentence: "E_ij ≠ E_ji, so the cyclic order is part of the definition; and E_△ is not invariant under relabelling one sector's eigenvectors alone (a single-sector relabelling moves the minimum by up to 6.66e-2 of scale)." Read aloud: E sub i-j is not equal to E sub j-i. | Part 1 Step 2; `triangle-frustration-spectra/` labellings run (item #15: single-sector relabel moves min ≤ 6.66e-2; orientation gate 5/5) | **G6/G4/G7** first: if Chazz meant the relative-frame form, A2 changes to that formula instead |
| A3 | `EQUATIONS.md:158` "Reads as" / status cell | "its real content is **cyclic frustration** (min E_△ > 0 even at equal spectra)" | "… (min E_△ > 0 at equal spectra **with differing eigenbases**; zero for commuting/diagonal inputs; orientation-dependent)" | as A1–A2 | no (A1); G7 for the orientation clause |
| A4 | `EQUATIONS.md:310` (Reconciliations, v0.20.4 entry) | "content is **cyclic frustration** (min E_△ > 0 at equal spectra)" | same qualifier as A3, plus "The original 4.39 was computed on non-Hermitian QᵀH₀Q′ inputs (`triangle-frustration-spectra/`)." Read aloud: Q-transpose times H-nought times Q-prime, with two different random rotations. | `triangle-frustration-spectra/` (4.390791 reproduced on non-symmetric inputs, ‖H − Hᵀ‖ = 3.0) | no |
| A5 | `calculations/triadic-simplex/README.md:98-100` (a lab-notebook record, not canon; the capture itself is never edited) | "three **isospectral** sectors still give `min E_△ = 4.39 > 0`" | Append a pointer note below the record (README only, not the run capture): "The 4.39 inputs were `rand_orth.T @ H0 @ rand_orth` with independent Q's (non-symmetric). Hermitian isospectral rerun: `triangle-frustration-spectra/`." | `triangle-frustration-spectra/` | no |

### B. The spectral triple's Higgs (spectral-triple.md §3/§5, EQUATIONS.md)

| # | Where | Current wording | Proposed wording | Motivating topic | Needs ruling? |
|---|---|---|---|---|---|
| B1 | `spectral-triple.md:91-94` | "[D_F, A_F]_ij = (a_i − a_j)(D_F)_ij … the Higgs is the internal fluctuation H = [D_F, A_F], a 3×3 off-diagonal Hermitian 'alignment misfit' operator" | **Option (i), single commutator:** "… H = i[D_F, A_F] (real VEVs a_i), Hermitian, off-diagonal; then det H ≡ 0." Read aloud: H equals i times the commutator of D sub F and A sub F, and the determinant of H is identically zero. **Option (ii), general fluctuation:** "… H = Σ_k a_k[D_F, b_k] (self-adjoint), H_ij = c_ij(D_F)_ij with c Hermitian, zero diagonal." Read aloud: H is the sum over k of a sub k times the commutator of D sub F and b sub k, so its i-j entry is c sub i-j times the i-j entry of D sub F. Either way, note that the literal [D_F, A_F] with real a_i is antisymmetric, not Hermitian. | Part 3 §3.1; `flavor-sector-modifications/` gate (det H = 6e-18 on the single commutator; = 2Re(c₁₂c₂₃c₃₁)κ⁸ on the general fluctuation) | **Q7′** (which H) |
| B2 | `spectral-triple.md:176-177` and `:203` (Tr H², det H formulas) | "Tr(H²) = 2[Δ₁₂²κ² + Δ₁₃²κ⁸ + Δ₂₃²κ⁶]"; "det(H) = 2Δ₁₂Δ₁₃Δ₂₃κ⁸ = ⅓Tr(H³)" | Under (i): keep Tr(H²) (it holds with Δ_ij = a_i − a_j), and replace the det line with "det H ≡ 0 for the single-commutator Higgs; the cubic invariant vanishes". Under (ii): write both in c_ij, i.e. Tr(H²) = 2Σ\|c_ij\|²κ^{2d_ij} and det H = 2Re(c₁₂c₂₃c₃₁)κ⁸. Read aloud: the trace of H squared is twice the sum of the squared sizes of c sub i-j times kappa to the twice-distance; the determinant is twice the real part of c one-two times c two-three times c three-one, times kappa to the eighth. | Part 3 §3.1; `flavor-sector-modifications/`; `higgs-traces/` (Cayley–Hamilton part stands) | **Q7′** |
| B3 | `spectral-triple.md:179-180` | "VEV analysis → \|a₁−a₂\| ≪ \|a₁−a₃\|, \|a₂−a₃\|; v ≈ \|a₁−a₂\|·κ" | Under (i): "With Tr(H⁴) = ½Tr(H²)² and det H ≡ 0, the potential depends on Tr(H²) alone, so the VEV direction is flat; the hierarchy \|a₁−a₂\| ≪ … is an input, not an output of V." Under (ii) with a cubic term: "the det-H extremum is democratic, \|H₁₂\| = \|H₂₃\| = \|H₁₃\| = 1/√6, κ-independent". Read aloud: all three off-diagonal Higgs entries have size one over root six. If one keeps the constrained symmetric reading Δ_ij = a_i − a_j: "the det-H extremum gives \|a₁−a₂\| : \|a₂−a₃\| : \|a₁−a₃\| = 1 : 23.18 : 24.18 at κ = 0.24, which reproduces the stated hierarchy, but the resulting masses miss both lepton ratios (relative deviation 5.29)". | Part 5 §5.2 Algebra 4; `flavor-triple-candidates/` (C7: 1 : 23.18 : 24.18; minimax 5.292 at r = ±1.3317); `flavor-sector-modifications/` (democratic 0.40824829 at every κ) | **Q7′, Q12** |
| B4 | `spectral-triple.md:202-204` (§5 correction note) | "the genuine triadic invariant is **cubic**: det(H) = 2Δ₁₂Δ₁₃Δ₂₃κ⁸ = ⅓Tr(H³), a candidate Tr(H³) coupling" | Append: "On the single-commutator H of §3 this invariant vanishes identically; it is non-zero only on the general fluctuation, where its extremum is the democratic direction (κ-independent)." | as B1–B3 | **Q7′** |
| B5 | `EQUATIONS.md:323-334` (Reconciliations, v0.20.3 Yukawa/Higgs entry) | "det(H) = 2Δ₁₂Δ₁₃Δ₂₃κ⁸ = ⅓Tr(H³)" | Add the same reading-dependence line as B4, citing `flavor-sector-modifications/`. | as B1–B4 | **Q7′** |

### C. Stale "all Yukawa hierarchies" lines

These lines predate the v0.20.3 overclaim sweep, which already established that κ sets the
*ordering* only and the α VEV terms carry ≈94% of the hierarchy (`yukawa-hierarchy/`;
`spectral-triple.md:192-199`). They are doc-sync fixes, patch level.

| # | Where | Current wording | Proposed wording | Motivating topic |
|---|---|---|---|---|
| C1 | `spectral-triple.md:38-40` | "κ ≈ 0.24 — one geometric coupling encoding all Yukawa hierarchies" | "κ ≈ 0.24 — one geometric coupling setting the Yukawa *ordering* (magnitudes are fit by the VEV terms; see the §5 note)" | `yukawa-hierarchy/`; `flavor-triple-candidates/` (C6: eig D_F spans 0.76–1.24 only) |
| C2 | `vocabulary.md:161` | "κ ≈ 0.24 encodes all Yukawa hierarchies from one geometric coupling" | "κ ≈ 0.24 sets the Yukawa ordering from one geometric coupling (magnitudes fit; spectral-triple §5)" | same |
| C3 | `EQUATIONS.md:161` (Alignment Spectral Triple row) | "one geometric coupling κ_A setting all the Yukawa mass hierarchies" | "one geometric coupling κ_A setting the Yukawa mass *ordering* (magnitudes fit — v0.20.3)" | same |
| C4 | `SYMBOLS.md:141` (κ_A row) | "Also the one geometric constant setting Yukawa hierarchies in the spectral triple." | "Also the one geometric constant setting the Yukawa *ordering* in the spectral triple (magnitudes fit)." | same |
| C5 | `spectral-triple.md:224` and `:227` (§7 comparison table) | "Fermion masses … geometric: κ^{\|nᵢ−nⱼ\|}, κ ≈ 0.24"; "Predictivity … high (κ, nᵢ, μ, λ)" | ":224 → geometric *ordering* from κ^{\|nᵢ−nⱼ\|}; magnitudes fit by α VEV terms"; ":227 → the parameter list should include the VEV terms (3 α + scale, `yukawa-hierarchy/`) and the free VEV phases (`:188`)". Read aloud for the texture: kappa to the power of the distance between flavor points n sub i and n sub j. | `yukawa-hierarchy/`; Part 3 S2 |

### D. Flavor-alignment scope notes (consistency, not theory)

| # | Where | Current wording | Proposed wording | Motivating topic | Needs ruling? |
|---|---|---|---|---|---|
| D1 | `flavor-alignment.md:35-47` (Theorem 1) | "rotations R(θ) within E … leave H_ν … invariant … θ₂₃ shifts by θ" | Optional scope sentence: "If neutrinos are Majorana, the same freedom acts on the mass matrix as m_ν → R m_ν Rᵀ; a supplied m_ν (not only H_ν) can fix the angle." Read aloud: m sub nu goes to R times m sub nu times R-transpose. | Part 5 obj 22 + refinement (algebra; no topic run yet: Q-δ) | **Majorana/Dirac** ruling; and only if Chazz wants it in canon |
| D2 | `flavor-alignment.md:61-66` (Theorem 2 / A = αH_e + βH_ν) | "the unique minimal relational operator … A = αH_e + βH_ν (up to real scaling)" | Optional addition: "At exact degeneracy (H_ν\|_E ∝ 𝟙) β drops out and A's eigenbasis in E is that of H_e; that selection is parameter-free and is excluded by NuFIT 6.0 (`flavor-sector-modifications/` Z3–Z5)." Read aloud: H sub nu restricted to E proportional to the identity. | `flavor-sector-modifications/` G6 (β-independent to 1.1e-16) and Z3–Z5 | no; patch-level |

### E. Withdrawn and not proposed

- **E1. Withdrawn:** a canon row for the commuting no-go (Part 4 §4.8). It is the standard
  Jarlskog-type statement, det[H_u, H_d] ∝ J × Π(mass-squared differences) (read aloud: the
  determinant of the commutator of H sub u and H sub d is proportional to J, the Jarlskog
  invariant, times the product of mass-squared differences). Placing it in a framework file would
  be a hedge in the core. The only sanctioned surface is an optional `vocabulary.md` translation row
  ("misalignment ↔ non-commuting mass matrices / Jarlskog invariant"), and that is Chazz's choice.
- **E2. Not proposed:** any wording that makes the survivor P4c-e1-T1 (`flavor-sector-modifications`
  fix-forward) a canon prediction. It is post-hoc and rests on an unruled type-I reading
  M_R⁻¹ = 𝟙 − yP_n (read aloud: the inverse heavy mass matrix equals the identity minus y times the
  projector onto flavor point n). Per adversary objections 32–38 it has 3 continuous parameters,
  is dominated by Littlest Seesaw CSD(3), sits on a negative-mass lightest RH state, and is
  unreproduced in its family. It goes to Chazz as a question (6.2, item 6), not as text.
- **E3. Not proposed:** the CKM D₁₄ result θ_C = π/14 (read aloud: theta sub C equals pi over
  fourteen). It is mainstream (UNVERIFIED cites), and 28 does not divide 360, so it is not canon
  structure. It should appear only in crew/record text, as "the baseline's Cabibbo reproduces the
  known D₁₄ value".

**Version note.** A1–A5 and C1–C5 are doc-sync corrections (patch). B1–B5 depend on Q7′ and
would be a patch once ruled. D1–D2 are optional patch additions. Nothing here is an additive
ingestion (no minor bump).

## 6.2 The final question list (merged Q1–Q13, G1–G7, scope), ranked by the test each answer unlocks

1. **How do the sectors differ, and where do their eigenbases come from?** (Q5 + G1 + Q13)
   - Do e, ν (and u, d) get different D_F / H / flavor points / κ? Are M and M† (or M̄) meant as
     two sectors, or only as one sector's left/right maps?
   - *Unlocks:* every mixing test. As canon stands (one D_F, one H), the triple predicts no mixing.
     A "yes, M and M† are two sectors" closes D1 rather than opening it, because the two sectors'
     spectra are then identical (Part 5 §5.2 Algebra 3; calculator check Q-γ).
2. **What rule takes a context's cycle N to its three flavor points, and how does {1, 2, 5}
   follow from 360?** (Q11)
   - *Unlocks:* the per-sector flavor-point scan (D5) at trial factor 1 instead of ≈ 810. This is
     the one canon-adjacent, non-group route still untested.
3. **Majorana or Dirac neutrinos, and does canon give the Majorana mass matrix's texture?**
   (literature point 2 + obj 22)
   - *Unlocks:* D2 (calculator Q-δ: the exact μ–τ pseudo-Dirac case is expected to give θ₁₃ = 0,
     excluded), D7 (Dirac non-Klein residual groups), and the D1 scope note.
4. **Is κ fixed by the theory or fitted?** (Q6)
   - *Decides:* 0 vs 1 continuous parameter on every κ route. The C6 closest approach (0.370°
     outside the 3σ box) needs κ = 0.9527, not 0.24, so this answer decides whether that point is
     even admissible.
5. **Which Higgs: the single commutator i[D_F, A_F], or the general fluctuation Σa_k[D_F, b_k]?
   And what fixes the VEV hierarchy?** (Q7′ + Q12)
   - *Unlocks:* B1–B5 text. No new test: both readings are scored (det H ≡ 0 vs democratic, both
     closed).
6. **The fix-forward survivor P4c-e1-T1: is the type-I reading M_R⁻¹ = 𝟙 − yP_n canon, and is
   pinning the heavy state to flavor point |5⟩ (with U_e = 𝟙) a choice canon makes?** (Q9 + Q10 +
   adversary obj 32–38)
   - *Unlocks:* whether that 2-parameter island (χ² 2.04 on 2 dof, angles 33.94 / 8.60 / 42.25°)
     counts as anything. Read aloud: chi-squared 2.04 on two degrees of freedom; theta one-two
     33.94, theta one-three 8.60, theta two-three 42.25 degrees. It is post-hoc, dominated by LS
     CSD(3), and may fail the Σm_ν bound (hand 0.074 eV, UNVERIFIED bound). Even a "yes" leaves it
     below the neutrino-only tier.
7. **What is flavor space's own cycle N, does the flavor context contain a Klein Z₂ × Z₂, and is
   there a map from the φ-context to flavor?** (Q3 + literature point 3 + Q1)
   - *Unlocks:* a direct residual-symmetry computation (C4) and D9. The Fonseca–Grimus
     classification and golden-ratio exclusion say both will most likely *close*.
8. **The triadic functional's intended form: two-rotation or relative-frame; cyclic order; should
   it be relabel-invariant; what is read off; real or unitary R?** (G6, G4, G7, G3, G5, G2)
   - *Unlocks:* A2's wording. It matters for tests only after item 1 / G1, since spectra-only input
     is closed in every form.
9. **Scope.** Which tier is the target (lepton, neutrino-only, unified)? Are quarks in scope (D3:
   canon has no quark sector)? Do discrete choices count as parameters? Is a partial relation
   (Koide-type) an acceptable outcome? (`R1-survey-external.md` §7, `R1-literature.md` §7)
   - *Sets* the bar for every future route.
10. **Low-value residue.** Generation labels {1, 2, 5} vs modes {0, ±1} (Q4; only reopens the known
    μ–τ reflection), P̂_φ's basis (Q2), and the √m reading (Q8; Koide fails at κ = 0.24, and at
    κ = 0.8676 the masses miss).

## 6.3 Register

- 6.1 rows are proposals. Each motivating number is from a committed topic, cited, and validated
  where the topic has an independent reproduction (`triangle-frustration-spectra/`,
  `flavor-triple-candidates/`, `flavor-sector-modifications/`).
- The algebra-only items, which are not yet run, are D1 (Majorana orientation) and the B3 "flat
  direction" statement (Part 5 §5.2 Algebra 4).
- UNVERIFIED cites: Jarlskog, D₁₄ (Blum–Hagedorn–Lindner; Holthausen–Lim), the democratic texture,
  and the Σm_ν bound.
- No 6.1 change touches an interpretive-register line, a tenet, or an aphorism.

done (Part 6).
