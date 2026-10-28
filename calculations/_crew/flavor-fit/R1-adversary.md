Verdict: proceed with changes

Five parts, one per challenge item. Part 1 = item #8 (flavor-emergence-baseline). Part 2 = item #11
(triangle-frustration-spectra + R1-derivation.md Part 2 C1-C8). Part 3 = item #19
(flavor-sector-modifications). Part 4 = item #22 (R1-derivation.md Part 4 synthesis). Part 5 = item #27 (the
fix-forward survivor P4c-e1-T1). Each part carries its own verdict and its own numbered objections; numbering
continues across parts (1-6, 7-12, 13-19, 20-31, 32-38) so every heading is unique. Parts 1-2 share the Blast radius /
Assumptions / What-would-change sections below Part 2; Parts 3, 4 and 5 have their own.

# Part 1 — item #8: flavor-emergence-baseline

Verdict (#8): proceed with changes

Scope: `calculations/flavor-emergence-baseline/` (README, run-2026-10-24.txt,
run-2026-10-24-validate.txt) against files/R1-survey-internal.md sec 2.2 and files/R1-audit.md.
Bottom line: the "fails every block" verdict survives. The CKM zeros are an exact identity (G7), and
theta13_l >= 16.4 deg over the whole eigenspace (stage B) against 8.56 +/- 0.11. Three supporting claims are
overstated, though: the 13-vs-12 tally, the trial factor, and the headline chi2. One of them trips the record's own
pre-registered refutation clause.

## 1. The "13 data-selected choices vs 12 observables" tally overcounts, and the fair count trips the record's own refutation clause

- **Charges are shift-invariant.** The masses are F_s = F_base * exp(-q) (`vendored/main_emergance_2.py:369-370`),
  and the observables are the ratios m1/m3 and m2/m3 (`:462-465`). A uniform shift q + (k,k,k) cancels exactly. Each
  sector therefore carries 2 independent integers, not 3: 6 charge choices, not 9. The validator found this already:
  every e-sector tie is a uniform shift, and the d sector's "4/729" is its 4 shifts (run-2026-10-24-validate.txt,
  L1 lines). The record's "1/729" for e against "4/729" for d is a symptom: one sector is counted modulo shifts and the
  other is not.
- **N_SOLAR and N_REACTOR are not shown to be tuned.** The record's own L3 puts (36,45) mid-grid: 56% of cells do at
  least as well. It counts them "because of their names" (README Interpretation, 5th bullet).
- **Fair count.** 6 charge differences + cab_denom + 1 permutation pair = 8, or up to 10 if the N's are granted. That
  is below the 12 scored observables.
- **This is the record's own refutation clause.** The pre-registration says: "If the data-selected discrete choices
  number fewer than the 12 scored observables, 'more inputs than observables' is wrong" (README, Question). The
  survey's broader "~20 inputs" count (R1-audit.md:3) counts every literal and is a different claim.
- **Cheaper path.** Restate L4 as "6 charge differences + 1-3 denominators + 1 perm pair = 8-10 data-selected choices
  against 12 observables". Withdraw the "13 > 12" sentence in the verdict. The honest-chi2 failure does not depend on
  it.

## 2. The "tuned against data" tests (L1-L3) use a score the author never optimized

- **Wrong score.** The author chose the charges against the code's own TARGETS, with sigma_log = 0.3 and
  sigma = 0.2 rad (`:346-353`, `:485-523`), not against Huang-Zhou plus PDG with 1e-4-dex sigmas.
- **What that means for the results.** "Chosen e charges are grid-best under the honest score" and "(36,45) not tuned
  under the honest score" both answer the wrong question. Whether a choice was fitted is a fact about the author's
  objective. L2 shows the right test is cheap: the code-sigma pull at n = 28 is -0.013 (run-2026-10-24.txt, L2 line).
- **Cheaper path.** Re-run L1 and L3 under em.chi2 with TARGETS. That settles whether 36/45 belong in the ledger. It
  is the only evidence that can move objection 1's count between 8 and 10.

## 3. The trial factor is inflated and decorative

- **Inflated.**
  - 9^9 counts shift-redundant charge triples. The distinct difference classes in {0..8}^3 number 9^3 - 8^3 = 217
    per sector, not 729.
  - 59^3 includes the two N's, which are not shown tuned (objection 1).
  - The 36 permutations give only 7 distinct PMNS triples (stage P), with 4 tied at the minimum (G8c).
  - Corrected narrow factor: 3*log10(217) + log10(59) + log10(36) = 7.01 + 1.77 + 1.56 = 10^10.3. That is 10^13.9 if
    the N's are counted, against the record's 10^15.457. The arithmetic is mine, from the record's own ranges. It was
    not run, so it is unlogged and must not be quoted until a capture holds it.
- **Decorative.** Against log10 p = -93810, any trial factor is irrelevant (README L4: log10(Np) = -93794). The
  look-elsewhere question that matters is a different one: what fraction of the discrete space reaches the code's own
  chi2 <= 11.9 under the code's own sigma? That would show the 11.90 is a selected value and not a prediction.
- **Cheaper path.** Replace L4 with that fraction, or drop it.

## 4. The headline chi2 (4.32e5, 4.08e9) mostly measures charged-lepton mass precision, not the model

- **One observable dominates.** mmu/mtau contributes 3.762e5 of 4.321e5, which is 87% (run-2026-10-24.txt per
  observable), at sigma_log10 = 0.0001.
- **The model is quantized far coarser.** Its masses move in steps of exp(-1) = 0.434 dex per unit charge. Any
  integer-exponent model lands O(10^3) sigma off unless it is lucky. The M_Z-to-1e12 drop (432124 to 52836) is
  likewise driven by the lepton sigma growing from 0.0004 to 0.0017 dex.
- **The caveat is already there.** The record says "magnitudes ... only orderings" (README "What they do not show"),
  but the frontmatter verdict leads with the magnitudes and the log10 p.
- **Separate issue: Gaussian pulls for theta23_l.** NuFIT's theta23 Delta-chi2 is non-Gaussian, with a two-octant
  structure. A 25.7-sigma Gaussian pull is not a NuFIT Delta-chi2.
- **Cheaper path.** Lead the verdict with the structural, error-model-free failures:
  - V_ckm = rot12(2pi/28) identically, so theta23_q = theta13_q = 0 exactly and Cabibbo is an input (G7).
  - theta13_l >= 16.4 deg and theta12_l <= 14.2 deg over the whole degenerate eigenspace (stage B).
  - Demote the summed chi2 to a footnote.

## 5. The PMNS failure is shown for the code's choices, not for the pipeline's discrete family

- **Each freedom was scanned alone.** L3 scans (N_SOLAR, N_REACTOR) on the captured eigenbasis only. Stage P scans
  permutations at fixed N. Stage B scans the eigenspace at fixed N and perm.
- **Joint freedom is the open part.** The 7 perm triples span theta23_l from 10.3 to 72.1 deg and theta13_l from 4.7
  to 71.9 deg (stage P). The joint freedom (5-dim eigenspace x 36 perms x N grid) was never minimized.
- **Why it matters.** "No cell reaches chi2 <= 11.34" is a claim about one basis. For R1 the relevant question is
  whether this family can emerge PMNS at all, and if a joint minimum does fit, that measures the family's
  flexibility.
- **Cheaper path.** Either scope the claim ("at the captured basis"), or run one joint minimization over
  eigenspace x perm x N and log it.

## 6. The topic re-establishes what was already known and does not touch the R1 goal

- **Already in the code's own output.** CKM theta23 = theta13 = 0 and the lepton angles 13.9 / 69.0 / 31.4 deg are
  printed in the code's own capture (`~/rAI/Flavor/research-development/v5/Paper-emergent-4-x11.txt:766,773,784-788`).
  They are also in the survey (R1-survey-internal.md:91-92).
- **Never claimed as a fit.** The source calls itself "still a toy" and scores against "rough ... SM-inspired
  targets" (Paper-emergent-4-x11.txt:35,37). Scoring it against a 1e-4-dex bar refutes a precision claim nobody made.
- **New and durable.** Two results:
  - G7: CKM is the Cabibbo input, identically.
  - G8: the lambda = 2 multiplicity-5 degeneracy, which makes the PMNS output build-dependent.
- **Not tested.** The record says so itself: "Nothing here tests the Alignment framework's spectral triple or
  alignment operator" (README "What they do not show"). The goal is emergence from the spectral triple and alignment
  operator.
- **Cheaper path.** Count this topic as closing the "honest likelihood" lead (R1-audit.md:4) and nothing more. Do not
  spend further crew items on this pipeline. Move to the canon-side leads. Note R1-derivation.md already shows
  E_triangle unfrustrated on spectra-only input.

# Part 2 — item #11: triangle-frustration-spectra + wave-2 dead verdicts (C1-C8)

Verdict (#11): proceed with changes

Scope: `calculations/triangle-frustration-spectra/` (README, run-2026-10-24.txt), files/R1-derivation.md Part 2
(:209-448), content/framework/operator-system.md:79-106, files/R1-survey-external.md.
**Web was refused for this role** (hook: "WebSearch is not a read-only tool"). Every citation below is therefore
**UNVERIFIED (from memory)**, like the theorist's. None was opened, and the literature member must open them before
any of this reaches a record. The algebra in objections 9, 10 and 11 is mine, by hand, not run.

Bottom line: the triangle topic is sound on what it ran. Its "predicts no mixing" verdict, though, is conditional on a
labelling convention, which the run itself shows matters. Of the wave-2 verdicts:
- C1's "dead (algebra)" is too strong.
- C4's "dead" conflates "known" with "excluded", and the same conflation leaves a hole in the external bar.
- C7's "κ-dependent, unpublished" direction collapses to the known democratic texture under one of the two readings.
- C8's κ for Koide is wrong (≈0.87, not ≈1.2).

## 7. triangle-frustration-spectra: "predicts no mixing" holds only for one generation-labelling convention, and the run shows the functional is not relabelling-covariant

- **Evidence.**
  - Gate 3's own observation line: diagonal inputs whose entries come in independent orders are frustrated, with
    (min − ΣB)/scale up to 2.3e-1 (run-2026-10-24.txt:44-46).
  - Canon's E_ij = ‖H_iR_j − R_iH_j‖² (operator-system.md:85) puts R_j beside H_i. Relabelling one sector's
    eigenvalues therefore cannot be absorbed into that sector's R alone.
  - So "zero mixing" is a property of "every sector ascending", not of "spectra only".
- **Where it bites physically.** Under inverted ordering, the ν masses in generation labels (m3 < m1 < m2) are a
  permuted order relative to ascending charged sectors. Only NO was run (README Method: "NuFIT 6.0 IC24 NO, m1 = 0").
  For IO, either generation-label order gives a frustrated input with possibly nonzero angles, or the convention has
  to be declared.
- **Smaller point.** "Say nothing about unitary R (G5)" (README "What they do not show") is too modest. The
  von Neumann bound holds for complex matrices, so diagonal inputs stay at ΣB under U(3) as well.
- **What would settle it.** One rerun with (i) IO in generation-label order and (ii) the permuted-order observation
  cases, reading out their minimizer angles. Then a verdict line scoped as "spectra-only and mass-ordered in every
  sector". Whether generation label or mass order is the physical input is a G-gap for Chazz.

## 8. C1 "dead (algebra)" rests on one embedding and on all contexts being finite cyclic

- **The embedding.** R1-derivation.md:232-233 embeds ℤ_{N₁} and ℤ_{N₂} into ℤ_lcm through the *mode* map
  n → n·L/N₁. Under that map every P_m is Fourier-diagonal and they commute: true, but it is the embedding that
  forces it.
  - The other natural embedding is *position* inclusion: ℤ_{N₁} sites as a sublattice or coarse-graining of ℤ_L.
    That gives a translation-invariant operator only for a subgroup of translations, so it need not commute with
    ℤ_{N₂}'s circulants.
  - Canon does not say which embedding composes contexts. Its gcd/LCM composition is stated on the allowed *sets*
    (CLAUDE.md, "composition by gcd/LCM"), not on operators.
- **Non-cyclic contexts.** The projector-context rule names a non-cyclic context, the quasicrystal's φ-orbit /
  ℤ[φ] units (CLAUDE.md, projector-context rule). ℤ[φ] has no lcm with ℤ_N. P̂_φ, which C2 also leaves open
  (R1-derivation.md:247, Q2), is the golden piece in A_geom (spectral-triple.md:26-30).
- **Cheaper path.** Relabel C1 "dead for cyclic contexts under the mode embedding". Add a Q for Chazz (which embedding
  composes contexts), plus P̂_φ's basis (already Q2). The proposed calculator run (R1-derivation.md:236) uses the
  mode embedding, so it would confirm the assumption, not test it.

## 9. C4 (and C3) mark "known" as "dead", but for this goal a known zero-parameter pattern that fits is the bar, not a corpse, and the external bar omits it

- **The goal.** Fewer parameters than any published model.
- **What the theorist concedes.** The residual-symmetry classification includes viable fully-fixed patterns: "a
  viable fit needs large Δ(6n²)" (R1-derivation.md:284-285).
- **From memory, UNVERIFIED.** Fully fixed residual Z_N × Z₂×Z₂ mixing patterns from Δ(6n²) give the three angles
  with **zero continuous parameters**, with a trimaximal column, and θ₁₃ set by n. Sources: King–Neder–Stuart 2013
  ("Lepton mixing predictions from Δ(6n²) family symmetry", arXiv 1305.3200); Fonseca–Grimus 1405.3678; and
  Δ(6n²) × CP variants (Hagedorn–Meroni–Molinaro 2014, which also fixes δ).
- **The bar's hole.** files/R1-survey-external.md has no Δ(6n²) residual-symmetry row: grep for 6n/residual/Fonseca
  finds only "TM1/TM2 sum rules … 1 (+δ)" at :75. R1-audit.md:5 says "no zero-parameter model survives".
  - If even one Δ(6n²) pattern is inside NuFIT 6.0 3σ, the zero-parameter bar is already *met* in the literature.
  - "Fewer than any published model" would then need negative parameters, so the goal reduces to "match zero with a
    canon-derived N".
- **What would settle it.** Literature opens 1305.3200 and 1405.3678 and reports each fully-fixed pattern's angles
  against NuFIT 6.0. The external §6 tiers are then revised, and C4 becomes "known, possibly viable: a canon route
  wins only by deriving N and the residual groups". Until then neither "dead" nor the bar stands.
- **C3.** TM2 is "strained" (+2.7σ, R1-survey-external.md:75), not excluded. "Dead (known)" there is likewise a
  novelty verdict, not a data verdict. Say which one is meant.

## 10. C7 under the free-Δ reading collapses to the democratic texture, so κ drops out and the "unpublished, κ-dependent direction" claim fails

- **The algebra (mine, by Lagrange, not run).**
  - Take symmetric H with entries x = Δ₁₂κ, y = Δ₁₃κ⁴, z = Δ₂₃κ³ (the canon det/trace forms, R1-derivation.md:340-341).
  - Extremise det H = 2xyz on Tr H² = 2(x² + y² + z²) = 1.
  - The stationarity conditions give x² = y² = z². So |H₁₂| = |H₁₃| = |H₂₃|.
  - That means H(u*) ∝ ±(J − 𝟙) up to sign-diagonal conjugation, **independent of κ**: the κ weights only rescale
    which Δ's achieve it.
- **What that leaves.** M_f = D_F + r(J − 𝟙). This is a democratic matrix plus a κ^{|n_i−n_j|} perturbation, the
  democratic-texture family (Harari–Haut–Weyers 1978; Fritzsch–Xing, mid-1990s; UNVERIFIED, from memory). Its eigenbasis
  is (1,1,1)/√3 plus a pair that D_F splits.
- **Where the κ-dependent direction survives.** Only under the 1-dim constrained reading Δ₁₃ = Δ₁₂ + Δ₂₃
  (R1-derivation.md:350). That reading needs Δ_ij = |a_i − a_j| with ordered a, because the literal (a_i − a_j) is
  antisymmetric, and then det ≡ 0 (the theorist's Q7).
- **Cheaper path.** C7 splits into C7a (free Δ → democratic, known, κ-free) and C7b (ordered-|a| constraint →
  κ-dependent, possibly new). Q7 must distinguish three readings, not two. The calculator gate should include
  "free-Δ extremum has |H_ij| equal" as ground truth.

## 11. C8's Koide κ is wrong: ≈0.87, not ≈1.2

- **The error.** Q = Tr D_F²/(Tr D_F)² = 1/3 + 2(κ² + κ⁶ + κ⁸)/9 (R1-derivation.md:388-389, exact for unit diagonal).
  Q = 2/3 needs κ² + κ⁶ + κ⁸ = 3/2. The theorist kept only the 2κ²/9 term, giving κ ≈ 1.22 (:390), but at that κ the
  κ⁶ and κ⁸ terms dominate.
- **My hand values.**
  - κ = 0.85 → 1.372; κ = 0.87 → 1.519. So κ_Koide ≈ 0.87.
  - At κ = 0.24, Q = 0.3462, which agrees with the theorist's 0.346.
- **Effect.** The verdict stands, since 0.87 ≠ 0.24. But the calculator's pre-registered ground truth "≈ 1.2"
  (:395-396) would fail on a correct code. Fix the prediction before the run.

## 12. C6's ranking rests on an unrun guess, and its interesting region is near κ → 1, not κ = 0.24

- **The κ → 1 limit.** At κ → 1, D_F → J (all ones). The 2-plane orthogonal to (1,1,1)/√3 is degenerate, and the
  κ < 1 corrections pick a basis inside it. That limit is TBM-like (a trimaximal column), which the theorist's
  "θ₁₂ near 45° … θ₂₃ and θ₁₃ small" (R1-derivation.md:321-322) does not cover. My algebra, not run.
- **The κ → 0 limit.** D_F − 𝟙 → κ·(1,2 swap), giving exactly 45°, consistent with the theorist.
- **Already in the record.** The scan is already the calculator question (:330-335). The objection is only to
  ranking and expectation: "low (θ₁₂ ≈ 45° expected)" is a guess that the κ → 1 end contradicts.
- **Prior art, UNVERIFIED.** The KMS form κ^{|i−j|} as a mass texture, i.e. Toeplitz "geometric" textures, may exist.
  Literature should search "Toeplitz mass matrix neutrino" before C6 is called unpublished.
- **Cheaper path.** Run the scan as specified. Drop the expectation from the ranking table.

## Blast radius

- **Part 1.** Corrections touch only calculations/flavor-emergence-baseline/README.md (frontmatter verdict + L4 + Key
  results), plus a new run capture if L1, L3 or L4 are re-run. Past captures are never edited (contract). No canon is
  touched, and there is no version change.
  - Who notices: the lead's R1 summary to Chazz. If it quotes "13 choices > 12 observables" or "10^15.5 trials" and
    Chazz checks the shift invariance (2 lines of code), the crew's ledger loses credibility on the next, canon-side
    count.
- **Part 2.**
  - Objection 9 moves the R1 benchmark itself (R1-survey-external.md §6, R1-audit.md:5). If Δ(6n²) fully-fixed
    patterns fit, every later "beats the bar" judgment changes, and so does the answer Chazz gets.
  - Objection 7 touches the canon disposition the triangle topic hands up (operator-system.md:102-106 qualifier). The
    qualifier should say "eigenbases or labellings differ".
  - Objections 10-11 change pre-registered ground truths, so they must land before the C7 and C8 runs, not after.

## Assumptions

- Part 1:
  - That the 9 scored charges are 9 independent choices. False: they are 6, by `:370` + `:462-465`.
  - That N_SOLAR and N_REACTOR were tuned. Unverified; inferred from names (README Interpretation).
  - That "selected against data" can be tested with the honest score. The author's objective was the code's chi2.
  - That the Gaussian pull sum is a meaningful scalar at 60-600 sigma. The record itself disclaims this.
  - That rescoring this pipeline advances "emergence from the spectral triple + alignment operator". The record
    itself says it does not.
- Part 2:
  - That every sector's spectrum enters in ascending order. Not stated as an assumption, and material (obj. 7).
  - That contexts compose by the mode embedding into ℤ_lcm. Not in canon (obj. 8).
  - That "known" implies "not a bar". For a fewer-parameters goal it is the bar (obj. 9).
  - That the cubic extremum depends on κ. Only under the constrained reading (obj. 10).
  - That my recalled cites are right. They are unverified, like the theorist's.

## What would change the verdict

- **Part 1.**
  - To proceed: the README verdict line carries the corrected tally (8-10, with the clause on objection 1
    answered), the trial factor is corrected or dropped, and the verdict leads with G7/B rather than the chi2
    magnitudes. Plus a scope sentence or joint scan for objection 5.
  - To stop: a run under the code's own chi2 showing the 6 charge differences are not near-optimal (i.e. not
    fitted). Then even the 8-count falls and the ledger section needs rewriting, not patching. I have no evidence
    for that outcome; it is the test that would show it.
  - Nothing found that reverses "fails every block". Objections 1-5 change how strongly it is stated, not its sign.
- **Part 2.**
  - To proceed: the lead answers 7-12, C1/C4/C7/C8 are relabelled as above, and literature verifies the Δ(6n²) cites
    before the bar is used again.
  - To stop the wave-2 plan: literature confirming a Δ(6n²) fully-fixed pattern inside NuFIT 6.0 3σ. Then the goal
    as worded (fewer than any published) is unreachable except by deriving that same pattern from canon, and the
    plan should be re-aimed at "derive N and the residual groups from a context", not at C6/C7.

# Part 3 — item #19: flavor-sector-modifications

Verdict (#19): proceed with changes

Scope: `calculations/flavor-sector-modifications/` README (:20-249: rulings, Method, Deviations, Key results),
run-2026-10-24.txt (:36-186), sector_modifications.py (:87-139 assignment/scoring, :208-232 eigen + seesaw helpers,
:335-345 1-D refine, :465-588 grids). NuFIT 6.0 3σ box as printed in
`calculations/flavor-triple-candidates/run-2026-10-24.txt:39-42`. Read by range; no runs. Objections 13-16 were
drafted by the previous adversary before #19 moved to adversary-2. I checked them against the record and kept them.
Objections 17-19 and the 0.843 bound are adversary-2's. All hand arithmetic below is unlogged and must not be quoted
until a capture holds it.

**Bottom line.**
- **The zero-parameter verdict (Z1-Z5 dead) is robust.** It holds under any relabelling (below; not an objection).
- **The one- and two-parameter verdicts are weaker than stated.** Choices the record made could be what kills them:
  - a coarse r grid, exactly where every optimum sits (13);
  - the labelling rule held fixed during optimisation (14);
  - the e-sector of M5 (15);
  - M5 restricted to M > 0, while its optima sit in an unphysical, indefinite region (18).
- **M3's IO branch is undefined.** κ_ν (kappa-nu, the neutrino sector's coupling) is set for NO only (16).
- **Headline numbers and scope.** The headline p-values are Gaussian extrapolations, and the "full" rows fit one mass
  ratio (17). "Exhausted" holds only under rulings A–F, and the E2 "seesaw" is not type-I (19).

**Checked, not an objection: the Z verdicts survive any row/column relabelling.** Two independent hand arguments
give this.

- **(a) The large-entry bound (adversary-2).** Inside the NuFIT 6.0 3σ box, the largest entry |U| can have is
  |U_e1| = c₁₂c₁₃ ≤ cos 31.63° · cos 8.19° = 0.8514 × 0.9898 = **0.843**.
  - Read aloud: "the absolute value of U sub e-one equals c-one-two (the cosine of θ₁₂, theta one-two, the solar
    angle) times c-one-three (the cosine of θ₁₃, theta one-three, the reactor angle). It is at most cos 31.63 degrees
    times cos 8.19 degrees, which is 0.843."
  - My loose bounds on the other entries, with δ (delta, the CP phase) free: |U_μ3| ≤ 0.765, |U_τ3| ≤ 0.744,
    |U_τ2| ≤ 0.72, and every other entry ≤ 0.59.
  - Relabelling permutes the entries of |U| but does not change their values. So any configuration with an entry
    above 0.843 is outside the box under all 36 assignments and under both orderings.
  - **Z2 and Z5** are near the identity (Z2 has c₁₂c₁₃ = 0.999).
  - **Z3** has |U_e3| = sin 76.50° = 0.972. **Z4** has c₁₂c₁₃ = 0.972.
  - **S3/S5 (Z3-Z5, P5a-c) fail for every θ** (theta, the S5 rotation angle). H_ν (H sub nu, the neutrino
    mass-squared matrix) is rank one, so its heavy eigenvector is the normalised column n of D_F (D sub F, the finite
    Dirac operator): (1, 0.24, 0.0033)/1.0284, (0.24, 1, 0.0138)/1.0285 and ≈ (0.0033, 0.0138, 1). Each holds an
    entry ≥ 0.972.
  - **Z1** is near-maximal (θ₁₃ = 44.9°), so the bound does not reach it. It is covered by calc-4's 36-assignment
    C6 scan (0 hits) and by argument (b).
- **(b) The small-entry argument (previous adversary).** NuFIT 6.0 |U| has exactly one entry below about 0.15, namely
  |U_e3| (U sub e-three, the sine of θ₁₃). Every Z row has at least two entries below 0.1 (from run :40-65, by hand).
  - **Z1:** |U_e2| ≈ 0.06 (I recomputed s₁₂c₁₃ = 0.081 × 0.708 = 0.057, where s₁₂ is the sine of θ₁₂) and
    |U_τ3| ≈ 0.05.
  - **Z2 and Z5** are near-identity.
  - **Z3 and Z4** each have an entry ≈ 0.003.
- **The disclosed deviations do not flip any Z.**
  - G5 is correctly widened to "signed permutation".
  - S3's other pair order (capture :58, :63, :68) changes only θ₁₂, and θ₁₃ and θ₂₃ already fail.
  - The unmarked m₁ scan (m sub one, the lightest neutrino mass) keeps θ₁₃ ≤ 0.6° at every m₁ (capture :48-53). So Z2
    fails at any Σm_ν bound (sigma m sub nu, the sum of neutrino masses).
- **For the record.** The calculator could add (a) as a free, labelling-free gate (max_ij |U_ij| > 0.843 ⇒ out of box,
  read "if the largest absolute entry of U over rows i and columns j exceeds 0.843, then the point is outside the
  box"). It closes ruling C's arbitrariness for Z1-Z5 at no cost.

## 13. The 2-parameter grids step r by 0.5, and every optimum sits at |r| ≤ 3.4, so "0/96641 inside 3σ" says little

- **The grid.**
  - README Method: "401 × 241 (r, log10 M) or 401 × 181 (r, φ)" on r ∈ [−100, 100] (`rg2`, sector_modifications.py:552;
    `phg`, :564). That is a step of 0.5 in r and of 2° in φ (phi, the invariant phase).
  - r is the real scale of the Higgs term in M = D_F + rH. Read: "M (the sector mass matrix) equals D sub F (the
    flavor Dirac operator) plus r times H (the Higgs fluctuation)."
  - The refinement is **one** Nelder–Mead start from the single grid-best cell (:542-544).
- **Where the optima are.**
  - The angles-only optima sit at r = −0.518 (P4a), −0.473 (P4b), 3.404 (P4c), 0.984 (P6) and 0.930 (P7) (run :138,
    :146, :154, :162, :170). The mass optima sit at r ≈ 2.61.
  - D_F's off-diagonals are κ = 0.24, κ³ = 0.0138 and κ⁴ = 0.0033 (κ, kappa, the KMS weight). H(u*) has entries
    0.408 (README :178). rH therefore competes with D_F's structure at |r| ≈ 0.01 to 1.
  - The window |r| < 1 holds only r ∈ {−0.5, 0, 0.5}, and r = 0 is the canon zero-mixing point.
- **The near misses.** These are against the IC24 box θ₁₂ ∈ [31.63, 35.95], θ₁₃ ∈ [8.19, 8.89], θ₂₃ ∈ [41.3, 49.9]:
  - P4c-ang: 33.64 / 8.63 / 0.35°, with θ₂₃ alone off.
  - P4a-ang: 29.55 / 8.56 / 31.55°, with θ₁₃ inside.
  - P6-ang: 26.91 / 9.04 / 36.58°.
  On a multimodal 2-D surface, a 0.5 step can step over the basin that holds the box.
- **The 1-parameter grids are fine.** r is stepped by 0.01 and log10 M by 0.001.
- **What would settle it.**
  - Rerun P4, P6 and P7 (angles-only) with r ∈ [−5, 5] at step ≤ 0.005, or log-spaced in |r|, plus φ at 1°.
  - Use a multistart of ≥ 50 starts in the full 2-D space.
  - Report the in-box fraction again, plus the minimum box distance max_k(excess_k/σ_k). Read: "the maximum over k
    (each scored observable) of excess sub k (how far it lies outside its 3σ range) over σ sub k (its 1-sigma error)."
  - If nothing enters, the verdict stands as stated.

## 14. The labelling rule (ruling C) is held fixed while the P configurations are optimised, so "dead" means "dead under ruling C"

- **The rule.** Charged leptons are labelled by ascending |eigenvalue| (`order_e` :88-90), and the ν pair by the
  smallest m² splitting (`order_nu` :93-103).
- **Why it matters here.** For M = D_F + rH, the eigenvalues cross as r moves. The labelling therefore jumps inside
  the scan, and the angles-only objective is discontinuous in r.
- **Symptoms in the record.**
  - Angles near 90° appear repeatedly at the best points: P1a/b θ₁₂ = 89.91° (run :78), P7 θ₁₂ = 89.91° (:167), and
    P3a-c θ₂₃ = 71-87° (:99-119). That is the same mechanism G5's deviation exposes (README :145-147).
  - Calc-4 needed all 36 assignments for C6. This topic scans none for P1-P7.
- **Partial check (adversary-2).** By bound (a), every *reported* best point is out of the box under every labelling:
  - P2: c₁₂c₁₃ = 0.898.
  - P6-ang: 0.881.
  - P4a-ang: 0.860.
  - P4b-ang: 0.883.
  - P7-ang: 0.851.
  - P1-ang: 0.983.
  - P3a/b/c-ang: s₂₃c₁₃ ≥ 0.926 (s₂₃, the sine of θ₂₃, theta two-three).
  - P4c-ang: c₂₃c₁₃ = 0.989 (c₂₃, the cosine of θ₂₃).
  But each point is the optimum *under ruling C*. Another labelling's optimum can sit at a different (r, M, φ), so
  this does not cover the families.
- **Pre-registering the rule was right.** It avoids a free 36-fold choice. But "no P config is near the data" is
  then a statement about ruling C, and the record's verdict line does not say so.
- **What would settle it.** For P-ang only, minimise over all 36 (row × column) labellings at each grid point, with a
  stated trial factor of ×36, using bound (a) as a free pre-filter. Or state the verdict as "under the pre-registered
  labelling".

## 15. M5's dead verdict is for one e-sector choice the record made (Deviation 3), and the other natural choice was not scored

- **The choice.** README Deviation 3: "M5's charged-lepton sector was not specified. Used e = m_D." Here m_D (the
  Dirac mass matrix) is D_F in P3 and D_F + rH in P4.
- **Why it may carry the θ₁₂ failure.**
  - With e = D_F, U_e = eigvecs(D_F), the C6 basis with its ≈45° pair (calc-4 pair-first 44.98 / 3.30 / 0.79°).
  - P3a/b's angles-only θ₁₂ = 46.2° and 44.4° (run :103, :111) fit that.
  - As 1/M → 0, H_ν → D_F², which shares U_e's eigenvectors (zero mixing). So all P3 mixing is U_e set against the
    rank-one term.
- **The alternative the record used elsewhere.** The point-diagonal charged-lepton sector (U_e = 𝟙: U sub e, the
  charged-lepton eigenvector matrix, equals the identity) is what Z1/M2 and S5/P5 use (README Configurations table).
  With U_e = 𝟙, U = U_ν (the PMNS matrix is the neutrino eigenvector matrix alone), so the angles change wholesale.
- **What was scored.** P3a-c and P4a-c were scored only with e = m_D (run :98-155).
- **What would settle it.** Score P3 and P4 with U_e = 𝟙 as well (3 + 3 configurations, T_P 14 → 20). Until then,
  M5's verdict is "dead with e = m_D".

## 16. M3 × C6 (Z2) and M3 × C7 (P2) are defined only for normal ordering with m1 = 0; the IO branch, and the regime it lands in, were never scored

- **The definition.** Ruling D defines κ_ν = √(m₂/m₃). Read: "kappa sub nu equals the square root of m sub two (the
  second neutrino mass) over m sub three (the third)." It holds for "NO, … lightest neutrino massless" (README
  :43-45). Under IO, m₃ is the lightest, so the formula gives κ_ν > 1 and no IO rule exists.
- **Where the trend points.** The record's sensitivity line shows κ_ν 0.42 → 0.95 moving θ₂₃ from 6.6° to 31.0° (run
  :48-53). κ_ν near 1 is the D_F → J regime (J, the all-ones matrix), whose eigenbasis has a trimaximal column (Part 2,
  obj. 12). An IO-defined κ_ν (e.g. from m₁/m₂ ≈ 0.99) lands there.
- **Why the NO verdict stands anyway.** θ₁₃ stays ≤ 0.6° through m₁ = 0.1 eV (:48-53), and bound (a) kills Z2 at the
  NO point under any labelling. This objection is about the untested branch only.
- **What would settle it.** The lead rules an IO κ_ν, and then Z2/P2 are scored for IO. Or the verdict says "NO only".
- **Also.** The m₁ scan has no Σm_ν bound marked (Deviation 6). That is harmless here, because θ₁₃ kills every point
  regardless.

## 17. The quoted χ² and log10 p (−1389, −317.3, −39.9) are Gaussian extrapolations of asymmetric 1σ errors, and the "full" rows fit one mass ratio, not the configuration

- **The χ² form.** `chi2_obs` (:121-139) sums ((x − b)/σ±)² per angle, with no correlations and no NuFIT Δχ² profile.
  Read: "x (the model's value) minus b (the NuFIT best fit), divided by σ± (sigma plus-or-minus, the 1-sigma error on
  the model's side), squared."
  - θ₂₃ has a two-octant Δχ² (delta chi-squared) profile, so a pull many σ out is not what NuFIT reports.
  - The family-wise log10 p values are therefore not NuFIT statements. This is Part 1 objection 4 recurring.
- **The full rows fit one mass ratio.**
  - Every full-χ² C7 row lands at the same r = 2.611178 (run :77, :85, :134, :142, :150; S2 rows 2.6066). The
    minimiser tracks log10(m_μ/m_τ) (the log of the muon-to-tau mass ratio) at σ = 1e-4 dex and ignores the angles.
    Deviation 2 says so.
  - So the pre-registered headline "best P2, 1466.6 at 2 dof" (README :209) compares a 3-observable row (P2 scores no
    masses) with 6-observable rows dominated by a 1e-4-dex error.
  - The model also has no stated scale (Part 1 caveat).
  - log10(m_e/m_τ) is in fact close: −3.559 against −3.554 (run :78).
- **Cheaper path.**
  - Lead the verdict with 3σ-box membership and the box distance (13). Move the family-wise log10 p to a footnote
    marked "Gaussian extrapolation".
  - For the mass-scored rows, report the mass-ratio miss separately: log10(m_μ/m_τ) −1.034 against −1.230, a factor of
    1.57. Or give the e ratios a stated theory σ rather than folding 1e-4 dex into one χ².

## 18. M5 tests only M > 0, and its reported optima sit where H_ν is indefinite (√|eig| silently taken)

- **The form.** `H_seesaw` (:229-232) is m_D m_D† − (1/M) m_D P_n m_D^T, which for real m_D equals
  m_D(𝟙 − P_n/M)m_D^T.
  - Read: "m sub D (the Dirac mass matrix) times m sub D dagger, minus one over M (the heavy scale) times m sub D,
    times P sub n (the projector on flavor point n), times m sub D transpose. That equals m sub D times (the identity
    minus P sub n over M) times m sub D transpose."
  - The middle factor has eigenvalues 1, 1 and 1 − 1/M.
- **M < 1 makes H_ν indefinite.** For M < 1, 1 − 1/M < 0, so H_ν has a negative eigenvalue. `eig_nu_sq` (:218-220)
  takes √|w| without flagging it.
  - All three P3 optima lie there: log10 M = −0.298, −0.301 and −1.526 (run :98, :106, :114), so M ≈ 0.50, 0.50 and
    0.03.
  - Reading one: M ≈ 0.50 gives 1 − 1/M ≈ −0.99.
  - Reading two: a negative mass-squared eigenvalue is tachyonic. It is not a neutrino mass.
- **M < 0 was never scanned.** Deviation 3 says "M > 0 only". For M < 0, 1 − 1/M = 1 + 1/|M| > 1, a distinct
  one-parameter half-family.
- **Effect.**
  - No verdict flips as found, since nothing passed.
  - But P3/P4's "dead" covers M ∈ (0, ∞) only, and its best points are in the unphysical part.
  - A future "pass" in M < 1 would be spurious.
- **Cheaper path.**
  - Scan the signed x = 1/M (e.g. x ∈ [−10³, 10³]).
  - Flag points where H_ν has a negative eigenvalue, and disqualify them or report them separately.
  - Scope the P3/P4 verdict to match.

## 19. "The zero-parameter set of Part 3 is exhausted with no survivor" (README :249) holds only under rulings A–F, and ruling E's E2 form is not a seesaw

- **Rulings A and E are lead choices, not canon.** A makes every C7 configuration 1-parameter in r, and E fixes E2.
  The record discloses both (README :35-37, :46-49, :237), but its verdict and canon-disposition lines do not carry the
  scope.
- **E2 is not type-I.**
  - Type-I is m_ν = −m_D M⁻¹ m_D^T, with H_ν = m_ν m_ν†. Read: "m sub nu (the light neutrino mass matrix) equals minus
    m sub D times M inverse times m sub D transpose, and H sub nu equals m sub nu times m sub nu dagger."
  - With M⁻¹ ∝ P_n (M inverse proportional to P sub n; rank one, "pinned"), type-I is exactly S5's rank-one H_ν, which
    bound (a) already kills.
  - E2 instead subtracts a rank-one piece from m_D m_D†, mixing mass² with mass³/M. So P3/P4 say nothing about a
    physical pinned seesaw beyond S5.
- **M4 and S6 are unrun.** They were excluded for lack of a rule (Q11; README :240-241).
- **Cheaper path.**
  - Scope the README :249 line and the R1 answer as "exhausted for the configurations with a rule, under rulings A–F;
    M5 as E2, not type-I".
  - Carry Q11 (M4) forward as open, not closed.

## Blast radius (Part 3)

- **Files.** Only calculations/flavor-sector-modifications/ is touched: README verdict scope and headline metric, plus
  one new capture if 13-18 are rerun. Old captures are untouched, and no canon or version changes. The README's canon
  disposition (the det-H direction is democratic under the general fluctuation) is unaffected.
- **Who notices.** The lead's R1 answer to Chazz.
  - "The zero-parameter set of Part 3 is exhausted with no survivor" stands, once scoped (19).
  - "No 1- or 2-parameter configuration comes near, family-wise 10^−39.9" would be read as covering every r, every
    labelling, both e-sector choices, both signs of 1/M and a real seesaw. It does not yet, and the p is an
    extrapolation (17).
  - If Chazz reads "seesaw" for M5, he gets a form that is not type-I (19).

## Assumptions (Part 3)

- That a 0.5 step in r resolves 2-D surfaces whose features are O(0.01-0.1) in r (obj. 13).
- That ruling C's labelling is physical rather than a bookkeeping convention (obj. 14).
- That M5's e-sector is m_D (obj. 15; the record's own choice).
- That ordering NO with m₁ = 0 is the only M3 branch (obj. 16).
- That Gaussian 1σ extrapolation gives meaningful p at 10σ and beyond (obj. 17).
- That √|eig| of an indefinite mass-squared matrix is a mass (obj. 18).
- That E2 represents a seesaw (obj. 19).
- The bound in (a), the small-entry argument in (b), and the per-point c₁₂c₁₃ values in 14 are hand arithmetic from
  printed angles, not a run. The calculator should put (a) on record as a gate.

## What would change the verdict (Part 3)

- **To proceed.** Either the rescans for 13-18 show nothing entering 3σ, or the verdict line is scoped: "2-param r
  grid step 0.5", "under ruling C", "e = m_D", "M > 0, indefinite H_ν not excluded", "NO only", "under rulings A–F,
  E2 not type-I". In addition, the headline moves from log10 p to box membership and distance (17).
- **To stop, i.e. reopen the 1-parameter tier.** A finer, relabelled, signed-1/M or U_e = 𝟙 scan puts some P config
  inside the 3σ box on all three angles, at a physical (positive semi-definite) point. That would be a 1- or
  2-parameter lepton-angle fit: worth Chazz's attention as a modification, though it would still miss the masses and
  need his rulings (Q5, Q7′, Q9, Q10).
  - I have no evidence this happens. Against IC24, P6-ang's θ₂₃ is 4.7° short (36.58° against 41.3°), and P4c-ang's
    is 41° short.
  - The only way to know is the scans in 13-15 and 18.
- **To reopen the Z verdict.** I found nothing. It would take a zero-parameter configuration whose largest |U| entry
  is ≤ 0.843 and which has only one entry below 0.15. None of Z1-Z5 qualifies.

# Part 4 — item #22: R1-derivation.md Part 4 synthesis (no-go, N1-N4, reduction lemma, doors)

Verdict (#22): proceed with changes

Scope: files/R1-derivation.md:589-790 (Part 4), checked against `calculations/flavor-sector-modifications/README.md`
(:57-65, :165, :172), `calculations/flavor-triple-candidates/README.md:15`, and files/R1-literature.md (:51, :73-75,
:120-129, :214, :224-226). Read by range; no runs. **Web is refused for this role.** Every citation I add is marked
UNVERIFIED (from memory); citations already OPENED in R1-literature.md are marked as such. The two counterexamples
(objections 21 and 22) are 2×2 hand algebra, small enough to check by eye, and are written out in full.

**Authorship.** Objections 20-27 were drafted by the previous adversary before #22 moved to adversary-2. I re-derived
both 2×2 counterexamples independently and got the same matrices, so I kept them. Objections 28-31 and the RG note
are adversary-2's. They also read R1-derivation.md:589-808, sector-modifications run :59-61 and README :15, and
R1-literature.md:44-133. One correction to 25(ii): R1-literature.md:120-122 marks Hagedorn–Meroni–Molinaro
"FETCH-summary of abs", not OPENED.

**Bottom line.**
- **The theorem is correct as stated, for Hermitian M_f.** It is the textbook fact (20), so it is not a result of the
  triple.
- **Two of its uses go beyond what it proves.**
  - N1 is not necessary for the objects the triple actually supplies. Commuting non-normal Yukawas can mix (21).
  - Claim 2 ("the degenerate angle is free") is false for Majorana neutrinos. A degenerate pair with opposite CP
    parity fixes a maximal angle (22).
- **N3 contradicts a committed record (23).**
- **N4 as worded is unsatisfiable (24).**
- **The reduction lemma covers Klein G_ν and finite groups only, which the text half-says (25).**
- **The doors list is missing at least four doors (26).**
- **Several Part 4 numbers are stale (27).**
- **Instance I4 is not an instance of the theorem, and it cites another configuration's χ² (28).**
- **The lemma's "non-group escape" is the known texture-zero / mass-relation class (29).**
- **The quark side has a known zero-parameter answer that the crew's own baseline reproduces (30).**
- **§4.5 absorbs Part 3's verdicts without their scope (31).**
- **None of this reopens a scored configuration.** Every one of Parts 1-3's dead verdicts stands. What changes is
  how much the no-go is allowed to claim, and what Chazz is told remains open.

**Checked, not an objection (adversary-2): RG running does not break the theorem for non-degenerate H_f.**
- **The reduction.** In the SM, right-handed rotations make each Y_f Hermitian, so Y_f = H_f^{1/2}. Read aloud: "Y sub
  f equals H sub f to the one-half (the matrix square root)."
- **What follows.** The one-loop β-functions are then polynomials in H_u and H_d, so [H_u, H_d] = 0 is preserved
  under running. This is from memory of the one-loop RGE form, UNVERIFIED.
- **The degenerate case.** There, running is a lifter, which is objection 23's S3 mechanism.

## 20. The commuting no-go is the textbook statement; the proposed canon row would present standard linear algebra as an Alignment result, against the fidelity rules

- **The fact itself.** "Commuting mass matrices ⇒ no mixing" is standard flavor physics. Its sharp form is the
  Jarlskog commutator. Read aloud: the determinant of the commutator of H_u and H_d (the up- and down-sector
  mass-squared matrices) is proportional to J (the Jarlskog invariant) times the product of the mass-squared
  differences, so [H_u, H_d] = 0 forces J = 0 and V = P·D (V, the mixing matrix, equals P, a permutation, times D,
  diagonal phases).
- **Citations, UNVERIFIED.**
  - Jarlskog, PRL 55 (1985) 1039.
  - Branco, Lavoura and Silva, *CP Violation* (OUP 1999), the chapter on weak-basis invariants.
- **What Part 4 itself says.** It calls the theorem "standard linear algebra (B4)" (R1-derivation.md:612, :749). It
  is consistent there, but it then proposes it as a new canon row with "home `flavor-alignment.md`, register
  rigorous · derived" (:767-769).
- **Why that conflicts with the fidelity rules.**
  - CLAUDE.md: "Framework files neither argue for the theory nor hedge against it. The single sanctioned
    mainstream-contact surface is the translation table in `vocabulary.md`".
  - A no-go that says the triple cannot predict mixing, placed in flavor-alignment.md, is a hedge in the core.
- **Cheaper path.**
  - Keep the theorem in the crew file and the lab notebook only, register "standard (mainstream), cited".
  - If Chazz wants it in canon, its natural home is the vocabulary translation row ("misalignment ↔ non-commuting
    mass matrices / Jarlskog"). That is Chazz's ruling, per "Don't invent theory".

## 21. N1 is necessary for the Hermitian M_f, not for the building blocks the triple supplies: commuting non-normal Yukawas give a fixed nonzero angle

- **What the theorem assumes.** It is stated on Hermitian M_f, by assumption B1 (:609). Physically, B1 is H_f = Y_fY_f†
  (H sub f equals Y sub f times Y sub f dagger, where Y sub f is the sector-f Yukawa matrix; `flavor-alignment.md:27`).
- **The gap.** Commuting Yukawas do not give commuting H_f when the Y's are not normal. A non-normal Y has
  YY† ≠ Y†Y (Y times Y-dagger differs from Y-dagger times Y).
- **Counterexample (2×2, by hand).**
  - Let N = [[0,1],[0,0]] (a nilpotent matrix). Take Y_f = 𝟙 + N and Y_g = 𝟙 + 2N.
  - Y_fY_g = Y_gY_f = [[1,3],[0,1]], so they commute.
  - Their Hermitian squares are H_f = [[2,1],[1,1]] and H_g = [[5,2],[2,1]].
  - These do not commute: H_fH_g = [[12,5],[7,3]], while H_gH_f = [[12,7],[5,3]].
  - Eigenbasis angles: tan 2θ_f = 2/1, so θ_f = 31.72°; tan 2θ_g = 4/4, so θ_g = 22.50°. Read aloud: the tangent of
    twice theta sub f is two, and the tangent of twice theta sub g is one.
  - Their relative mixing is **9.22°**, fixed, with zero continuous parameters.
- **Where the triple could produce this.** The general fluctuation a_k[D, b_k] (a sub k times the commutator of D and
  b sub k; `spectral-triple.md:87`) is not Hermitian term by term. Any reading where a sector's Yukawa is a
  non-Hermitian element of one commutative algebra (e.g. D_F plus a nilpotent or triangular piece) meets "commuting
  building blocks" and still mixes.
- **What survives.** The contrapositive is true of H_f. As a design rule ("the setup must supply two non-commuting
  operators", :668) it is too strong, because it forbids a class it does not cover.
- **Cheaper path.**
  - Restate N1 as "[H_f, H_g] ≠ 0 for the Hermitian squares", and add "non-normal Y_f" as a door (26).
  - Literature: is there a published non-normal / triangular-texture mixing mechanism? Triangular Yukawa textures
    are standard, UNVERIFIED; recalled only as a parametrisation, not as a mechanism.

## 22. Claim 2 ("degenerate ⇒ the angle is free") is false for Majorana neutrinos, and Majorana phases survive V = P·D

- **The Majorana form.** A Majorana mass matrix m_ν (m sub nu) is complex symmetric. It is diagonalised by the Takagi
  form Uᵀ m_ν U = diag (U-transpose times m-nu times U is diagonal), not by Hermitian conjugation.
- **The residual freedom inside a degenerate pair is O(2), not U(2).**
  - Take m_ν = m·[[0,1],[1,0]]. Its H_ν = m_ν m_ν† = m²𝟙 is fully degenerate (H sub nu, the Hermitian square, is m
    squared times the identity). The Hermitian theorem therefore calls the angle free.
  - Takagi: U = [[1, i],[1, −i]]/√2 gives Uᵀ m_ν U = m·𝟙. The remaining freedom is U → U·O with O real orthogonal.
  - Every |(UO)_ij| = 1/√2 for every O, by hand: column one becomes (cos θ + i sin θ)(1,1)/√2, and similarly for
    column two.
  - So **the mixing is fixed at 45°**, with zero parameters, inside an H-degenerate pair. This is the pseudo-Dirac
    pair with opposite CP parities.
  - The L_e − L_μ − L_τ texture gives θ₁₂ = 45° this way (UNVERIFIED, from memory). That value is excluded for θ₁₂,
    but the mechanism is real.
- **Majorana phases.** With V = P·D, the diagonal D carries Majorana phases that cannot be rephased away on the
  neutrino side. So claim 1's "no CP phase is defined" (:623-624) holds for Dirac neutrinos only. Literature already
  flags Majorana versus Dirac as a Chazz point (R1-literature.md:224).
- **Cheaper path.** Scope claims 1-2 to "Hermitian H_f (Dirac); for Majorana, the degenerate-block freedom is O(2),
  which can fix the angle". Add "Majorana Takagi structure of a degenerate pair" as a door (26). One check is to rerun
  S3/S5 (Theorem 1's degenerate plane) with a Majorana m_ν instead of H_ν.

## 23. N3 says canon's lifter "does not qualify", but a committed record shows it is parameter-free at exact degeneracy (and excluded)

- **What N3 says.** "Canon's own lifter, A = αH_e + βH_ν, costs β/α … so it does not qualify" (:673-675). Read aloud:
  A (the alignment operator) equals alpha times H sub e plus beta times H sub nu, and its cost is the ratio beta over
  alpha.
- **What the record found.** flavor-sector-modifications scored exactly this lifter on Theorem 1's degenerate plane.
  - S3 (README :62-65): with H_ν restricted to E (the degenerate eigenspace) equal to 0, β drops out, so S3 is
    0-parameter given H_e.
  - That was validated as G6: "eigenvectors independent of β, 1.1e-16" (:172).
  - S3 was then scored as Z3-Z5 and is excluded (bound (a), Part 3).
- **So N3 is wrong in its reason.** The lifter qualifies; it is parameter-free and excluded by data. Part 4's
  §4.5 table does not list S3 at all.
- **The same mechanism, from memory (UNVERIFIED).** SM renormalisation running driven by the charged-lepton Yukawa,
  the "radiative" lifting of a degenerate neutrino pair (e.g. Casas–Espinosa–Ibarra–Navarro, hep-ph/9905381), picks
  the basis inside the plane from H_e. It is the RG version of S3. It adds no parameter beyond the degeneracy itself,
  so it lands on S3's excluded answer. RG cannot generate mixing from exactly commuting non-degenerate H_f at one loop
  in the SM: zero mixing is an RG fixed point (UNVERIFIED, standard).
- **Cheaper path.** Rewrite N3 as "lifted by something parameter-free; canon's lifter at exact degeneracy is one (S3,
  β drops out) and is excluded". Add S3 (Z3-Z5) to the §4.5 table.

## 24. N4 as worded ("the readout must not depend on how generations are labelled") is unsatisfiable; the real defect is narrower

- **Why it is unsatisfiable.** PDG angles are defined *after* labelling by mass (ν₁, ν₂ by the solar convention;
  charged leptons by mass). Relabelling permutes |U| and changes the angles for every construction, including the
  measured matrix. As written, N4 rejects the standard definition of PMNS itself.
- **What triangle-frustration-spectra actually exposed.** The **functional value** min E_△ depends on per-sector
  labelling (run :44-46). The functional E_ij = ‖H_iR_j − R_iH_j‖² (operator-system.md:85; read aloud: E sub i-j is
  the squared size of H sub i times R sub j minus R sub i times H sub j) is therefore not well defined on unlabelled
  spectra. That is a defect of E_△, not a property every readout must have.
- **Cheaper path.** Split N4 into two:
  - (a) Labelling is fixed by a stated physical convention: mass order, or the solar-pair rule (ruling C).
  - (b) Any functional used to *select* bases must be invariant under relabelling each sector's eigenvectors
    together with its eigenvalues.
  Then E_△ fails (b), which is the G7 logged at :657-664.

## 25. The reduction lemma is complete only for finite G ⊂ U(3), Klein G_ν and full fixing; three exits are outside it, and §4.5 lists none of them

- **What the lemma covers.** It reduces "N2 met by symmetry" to Fonseca–Grimus (OPENED, R1-literature.md:51, :214),
  which assumes G_ν = Klein Z₂×Z₂, a finite G, and mixing *fully* fixed by the residual groups.
- **Exits outside it.**
  - **(i) Dirac neutrinos.** R1-literature.md:129 reports F–G's footnote 8 ("if G_ν is still Klein, the analysis …
    still applies"). For Dirac ν, G_ν need not be Klein: any abelian G_ν, e.g. Z_n, is allowed. Part 4 notes "a G_ν
    that is not Klein" (:697-698), but §4.5 has no row for it, and Chazz point 2 (Majorana/Dirac) decides whether it
    opens.
  - **(ii) Residual CP, G_ν = Z₂ × CP.** This fixes one column plus δ, with 1 continuous parameter (Hagedorn–Meroni–
    Molinaro, listed in R1-literature.md:120, OPENED there). It is 1-param, not 0. It belongs in the bar, at the
    1-parameter tier, and in §4.5 as "reduces to known, 1-param".
  - **(iii) Non-group fixing data.** The lemma itself concedes this escape, citing C6's κ-weights (:696-697). Since
    C6 is now excluded, the honest residue is "any *other* non-group lattice map". Part 4 should say whether canon
    supplies one (the φ-context; Part 2 obj. 8 is unanswered).
- **A stale point.** "Pending calculator confirmation" of the sum-rule exclusion (:692-694, :754) is already
  confirmed: flavor-sector-modifications G1, θ₂₃ = 39.1662° / 38.9192° at θ₁₃ = 8.18° / 8.52°, outside all four NuFIT
  6.0 3σ ranges (README :165). Read aloud: theta two-three is 39.17 or 38.92 degrees at theta one-three 8.18 or 8.52
  degrees.
- **Cheaper path.** Scope the lemma's bold sentence (:695-696) to "finite G, Klein G_ν, fully fixed". Add rows for
  (i) and (ii). Mark the sum rule confirmed.

## 26. The "two untested doors" list (:722-723) is missing at least four doors

| Missing door | Why it is open | Evidence | Cost |
|---|---|---|---|
| Non-normal / triangular Y_f in one commutative algebra | commuting Y's, non-commuting H_f (obj. 21) | 2×2 counterexample above | 0 params if the triangular piece is fixed by canon; needs Chazz on whether the fluctuation is Hermitised per sector (Q7′) |
| Majorana Takagi structure of a degenerate pair | fixes an angle inside an H-degenerate plane (obj. 22) | 2×2 example above; Theorem 1's 1⊕2 plane (`flavor-alignment.md:35-47`) is exactly such a plane | 0 params; needs the Majorana/Dirac ruling (R1-literature.md:224) |
| Quark sector / CKM | the goal is "Yukawa matrices", but Part 4 is lepton-only. The triple is a one-generation lepton triple (Part 3 §3.2), and no quark door is named | `spectral-triple.md` per Part 3 summary; the CKM bar is in R1-survey-external | must be stated as out of scope, or opened |
| Mass relations without mixing | the no-go constrains eigenbases only; spectra predictions (C7 masses, C8 Koide) are a separate axis, both scored dead, but the axis is not closed by the theorem | flavor-triple-candidates :15 (C7 5.29, C8 κ* 0.8676) | say so: closed by data, not by the theorem |

Also missing as rows (from obj. 25): Dirac non-Klein G_ν, and Z₂ × CP (1-param).

**Cheaper path.** Replace "two doors remain" with the full table. Each door carries a gate, i.e. the ruling it needs.
Chazz's answer then covers every open route, not two of them.

## 27. Stale or overstated numbers in Part 4

- **The C7 mass miss.** §4.5 :710 quotes "best relative deviations 5.09 / 5.29". The fix-forward (item #18) and the
  validator set the defensible figure at 5.292 / 5.292, minimax at r = ±1.33170 (flavor-triple-candidates
  README :15, :150). Read aloud: the relative deviation is 5.292 for both lepton ratios at r equal to plus-or-minus
  1.3317.
- **The C6 margin.**
  - I2 and §4.5 say "excluded: 0 joint-3σ hits" (:653, :709). The record adds that the closest approach is **0.370°
    outside the box**, at κ = 0.9527 with a permuted assignment, IC19 NO, θ₁₃ = 7.81° (README :15).
  - That is a 1-parameter point (κ fitted), close to the κ → 1 trimaximal regime (Part 2 obj. 12), and the exclusion
    there is thin.
  - Stating it flatly as "excluded" hides that a small shift in the NuFIT θ₁₃ range would decide it.
- **I3 claims "sector projectors of any contexts"** (:654). The run covered cyclic N ≤ 60 under the mode embedding
  only. Part 2 obj. 8 (position embedding, the φ-context) is still unanswered, so "any" should read "cyclic, N ≤ 60,
  mode embedding".
- **Cheaper path.** Three one-line corrections in Part 4. No rerun is needed.

## 28. Instance I4 is not an instance of the theorem, and its "best zero-parameter χ² 6409.6" belongs to a configuration that does not use the democratic direction

- **The number belongs to another configuration.** I4's result column (R1-derivation.md:655) cites "best
  zero-parameter χ² 6409.6 at 3 dof", sourced to flavor-sector-modifications "verdict line 15". That number is **Z4 =
  S3 on |2⟩**: the alignment operator on a rank-one H_ν, with no C7 anywhere (run :59-61; README :15 names Z4).
  - No zero-parameter configuration uses C7. Ruling A made every C7 configuration 1-parameter in r (README :35-37).
- **The C7 configurations do not commute (my algebra).** They use M_f = D_F + r(J − 𝟙), and [D_F, J] ≠ 0.
  - D_F J has row i constant at the row sum ρ_i (rho sub i). J D_F has column j constant at ρ_j, because D_F is
    symmetric. These are equal only if every ρ_i is equal.
  - At κ = 0.24 the row sums are ρ = 1.2433, 1.2538 and 1.0171.
  - So the P configurations mix (P6-ang 26.9 / 9.0 / 36.6°, run :163). They were excluded **by data**, not by the
    theorem.
  - The theorem's claim 2 about J − 𝟙's degenerate (2, −1, −1) plane applies to H alone, never to any scored M.
- **The one commuting C7 case on record** is the S1 gate G5. There M̄ = M ("M-bar", the complex conjugate, equals M),
  giving a signed permutation to 1.6e-15 (README :171).
- **I2 also mixes the kinds.** "Single D_F" is a theorem instance. C6 (A_F against D_F, non-commuting) is the
  theorem's escape route, excluded by data.
- **Cheaper path.** Split §4.3's table in two:
  - (i) theorem instances: I1, I3, single D_F, the G5 gate;
  - (ii) non-commuting constructions excluded by data: C6, Z1-Z5, P1-P7.
  Re-cite I4 as: "the det-H direction is democratic and κ-free; D_F + r(J − 𝟙) does not commute and is data-excluded
  (under Part 3's scope)." Drop the 6409.6 from that row.

## 29. The lemma's "escape by non-group data (as C6 does with κ-weights)" is not unclassified territory: it is the texture-zero / mass-relation class, which is populated and largely excluded

- **What the lemma says.** A canon route escapes "only by fixing the orientation with non-group data (as C6 does with
  κ-weights)" (:696-697).
- **What that class actually is.** A matrix whose entries are fixed by discrete data, with the measured masses
  supplying the eigenvalues, is what the texture literature studies. Examples:
  - Fritzsch textures;
  - Gatto–Sartori–Tonin-type relations, e.g. θ_C ≈ √(m_d/m_s) (read aloud: theta sub C, the Cabibbo angle, is
    approximately the square root of m sub d over m sub s, the down-to-strange mass ratio);
  - the systematic texture-zero scans.
- **This repo already records it as excluded.** R1-survey-external.md has Fritzsch and all 169 six-texture-zero cases
  excluded (1911.08835), and the crew's R1 survey summary says so.
- **C6 sits in this class.** A fixed κ^{|n_i−n_j|} texture, with masses as inputs (M3), is a member.
- **Objection 25(iii) only half-covers this.** It keeps "any *other* non-group lattice map" as open residue but does
  not name the class it belongs to.
- **Cheaper path.** Name the class in the lemma: "non-group fixed textures (Fritzsch / GST / texture zeros): known,
  six-zero cases excluded". The escape then reads "a new member of a known, largely excluded class", not
  "unclassified".

## 30. The quark side has a known zero-parameter residual-symmetry answer, Cabibbo-only, and the crew's own baseline reproduces it exactly

- **The known result.** Dihedral residual symmetry gives the Cabibbo angle at zero continuous parameters, with the
  other two angles zero: D₁₄ gives θ_C = π/14 and θ₁₃ = θ₂₃ = 0. Read aloud: "D sub 14 (the dihedral group of order 28
  in the usual counting) gives theta sub C equal to pi over 14, and theta one-three and theta two-three equal to
  zero."
  - The numbers: sin(π/14) = 0.2225, against |V_us| ≈ 0.225.
  - Cites: Lam; Holthausen–Lim 2013, "Quark and lepton mixing patterns from finite flavor symmetries". UNVERIFIED,
    from memory.
- **The crew's baseline is exactly this.** flavor-emergence-baseline's G7 found V_ckm = rot12(2π/28) identically,
  with θ₂₃ = θ₁₃ = 0. Since 2π/28 = π/14, the only CKM output the crew has produced is the known D₁₄ result. Nobody on
  record has said so.
- **28 is not in canon's founding context.** 28 does not divide 360 (360/28 = 12.86). So 2π/28 is not a ℤ₃₆₀ (Z
  three-sixty) mode either, and by the projector-context rule (CLAUDE.md) it would need its own declared context.
- **Objection 26's quark row** says "state out of scope, or open". This sharpens it: the zero-parameter CKM bar is
  Cabibbo-only from D₁₄, and the synthesis should say the triple has no CKM route at all.
- **Cheaper path.**
  - Add a CKM row to §4.5: "residual dihedral, θ_C = π/14 at 0 params, θ₁₃ = θ₂₃ = 0, known; the baseline reproduces
    it; no canon CKM route".
  - Have literature open Holthausen–Lim before it is quoted.

## 31. §4.5's bottom line counts M1–M5 as "excluded by data" and quotes "best 1–2-parameter χ² 1466.6", inheriting Part 3's verdicts without their scope

- **Evidence.**
  - §4.5 row 7 (:712) and the bottom line (:718) say M1–M5 are "excluded by data", with "best 1–2-parameter χ² 1466.6
    at 2 dof".
  - Part 3 objections 13-19 are open on exactly those rows: the 0.5 r-grid (13), fixed labelling (14), the M5
    e-sector (15), the M3 IO branch (16), Gaussian-extrapolated χ² (17), M > 0 with indefinite H_ν (18), and E2 not
    being type-I (19).
  - 1466.6 is P2's pre-registered 3-observable row, which objection 17 shows is not comparable to the 6-observable
    rows.
- **Cheaper path.** Until the Part 3 fix-forward lands, §4.5 should read: "M1–M5: none inside 3σ on the scanned grid,
  under ruling C, M > 0, e = m_D, E2 form (Part 3 scope)". Quote box membership, not χ² 1466.6.

## Blast radius (Part 4)

- **Files.** files/R1-derivation.md Part 4 (theorem scope, N1/N3/N4 text, lemma scope, §4.5 rows, §4.8 proposal).
  No calculation reruns are needed for 20 and 23-31. Objections 21 and 22 each suggest one small new run (a
  non-normal toy, and S3 with Majorana m_ν), not required for the verdict.
- **Canon.** None touched. Objection 20 asks that the proposed EQUATIONS/flavor-alignment row not go in as an
  Alignment result.
- **Who notices.** Chazz, via the lead's R1 answer.
  - "As canon stands, the triple cannot predict mixing" stays true for Hermitian, Dirac, normal sector operators.
  - "Two doors remain" understates the open routes by at least four. Chazz's rulings on Q5/Q7′/Majorana would be
    asked without the doors they open.
  - **(adversary-2) The I4 row.** If Chazz checks I4's 6409.6 against the sector-modifications capture, he finds a
    different configuration (28). The synthesis is the document most likely to be read whole.
  - **(adversary-2) The baseline's Cabibbo.** If the R1 answer presents the baseline's Cabibbo as an output, a reader
    who knows D₁₄ recognises π/14 (30).

## Assumptions (Part 4)

- That every sector operator is Hermitian or normal (B1). Not stated in canon for Yukawas; obj. 21.
- That neutrinos are Dirac, implicitly in claim 2 and the "no CP phase" line. Open per R1-literature.md:224; obj. 22.
- That canon's lifter costs a parameter. Refuted by the record's own G6; obj. 23.
- That angle readouts can be labelling-invariant. They cannot; obj. 24.
- That G_ν is Klein and G is finite. Only one branch; obj. 25.
- That the goal is lepton-only. The goal says "Yukawa matrices"; obj. 26 and obj. 30.
- That every row of the instance table is a commuting case. I4 is not; obj. 28.
- That non-group fixed data is unclassified. It is the texture class; obj. 29.
- That Part 3's P verdicts are final. Objections 13-19 are open; obj. 31.
- My added citations (Jarlskog; Branco–Lavoura–Silva; Casas et al.; L_e − L_μ − L_τ; Lam; Holthausen–Lim; GST) are
  UNVERIFIED, from memory.

## What would change the verdict (Part 4)

- **To proceed.** Part 4 is amended for 20-31:
  - the theorem is scoped (Hermitian, Dirac) and registered as standard;
  - N1, N3 and N4 are restated;
  - the lemma is scoped, the sum rule is marked confirmed, and the texture class is named;
  - §4.5 gains S3, the missing doors and a CKM/D₁₄ row, and carries Part 3's scope;
  - the instance table is split, with I4's 6409.6 removed;
  - the stale numbers are fixed.
- **To stop, i.e. reopen the mixing question beyond Chazz's rulings.** One of the new doors (non-normal Y, or
  Majorana Takagi on Theorem 1's plane) gives a canon-fixed angle inside NuFIT 6.0 3σ.
  - I have no evidence it does. The pseudo-Dirac door gives 45°, which is excluded for θ₁₂ and inside 3σ only for
    θ₂₃ (θ two-three, 41.0-50.6°). Note that last point is exactly where a Majorana Theorem-1 plane would sit if that
    plane is the μ–τ plane.
  - That is a cheap, decisive check and the one I would run next.

# Part 5 — item #27: the fix-forward survivor P4c-e1-T1

Verdict (#27): proceed with changes

Scope: `calculations/flavor-sector-modifications/` FIXFORWARD.md (:15-74 changes and definitions, :171-237 Addendum
A), run-2026-10-24-fixforward-check.txt (:1-105), README Fix-forward (#21) section (:410-477) and verdict line :15;
NuFIT 6.0 IC24 rows in `theta23-littlest-seesaw/data/nufit6/nufit6_ranges.csv`; files/R1-survey-external.md :18-29,
:64, :118-127. Read by range; no runs. All arithmetic below is mine, by hand, and unlogged; cites not in the repo are
UNVERIFIED (from memory; web refused for this role).

**Bottom line.** The record already labels the survivor honestly: "a fit of a modification, at 2 dof, inside a 72 × 14
look-elsewhere family", "fragile", and "not a prediction" (README :415-457). I agree. These objections are about what
must not be said next.
- **It does not beat any bar.** On an honest count it uses more continuous parameters than LS CSD(3) and makes fewer
  predictions (32).
- **The item's premise about its structure is wrong at the survivor point.** The pinned Dirac column is dominated by
  the democratic H, not by D_F's κ powers (33).
- **The type-I reading at that point does not match the motivation.** The "pinned heavy state" is the lightest RH
  state there, with negative mass (34).
- **The selection is post-hoc and the family-wise p is vacuous** (35).
- **The island is unmeasured, and its family is the one the validator did not reproduce** (36).
- **Two unscored outputs can kill it cheaply** (37).
- **Its e-row labelling and U_e = 𝟙 answer Q4/Q5 by assumption** (38).

Recommendation: do not report P4c-e1-T1 to Chazz as a result until 36 and 37 are run. If they pass, report it as "a
2-continuous-parameter + scale modification, strictly dominated by LS CSD(3) on parameter count".

## 32. Honest count: P4c-e1-T1 uses 3 continuous parameters (r, 1/M, scale) to LS CSD(3)'s 2, plus more discrete choices, and fails the neutrino-only tier

- **Continuous parameters.** The survivor has three:
  - r, the Higgs scale in m_D = D_F + rH;
  - y = 1/M, entering as M_R⁻¹ = 𝟙 − yP₅;
  - the overall ν mass scale. The masses are printed "arb. units" (capture :76), and R = Δm²21/|Δm²31| is a ratio, so
    fixing Δm²31 costs one more real number.
  - κ = 0.24 is a fourth if Q6 rules it fitted.
- **What those parameters fit.** Three angles + R + Δm²31, i.e. 5 numbers with 3 parameters, leaving 2 dof.
- **Its predictions.** δ ∈ {0, π} (J = 0, capture :76) and the mass ratio m1/m3 = 0.18849.
- **LS CSD(3) by contrast** (R1-survey-external.md :18-19, :64). It has 2 real inputs (m_a, m_b), scale included, with
  n = 3 and η = 2π/3 fixed by symmetry. It predicts 3 angles, δ, 2 Δm² and m1 = 0, i.e. 6+ observables (4 dof).
  NuFIT 6.0 NO χ² is 3–4 (REPO).
- **The tier.** The neutrino-only tier is "≤ 1 real input plus scale" (:123). The survivor has 2 + scale, so it
  misses by one. It is strictly dominated by LS on continuous parameters and on predictions: δ is discrete here and
  continuous there, and LS also gives m1 = 0.
- **Discrete choices** (README :444-445 lists five; I count at least eight):
  - the C7 democratic H direction (Q7′ unruled);
  - U_e = 𝟙, so the e sector is not built from D_F (Q5 answered by fiat);
  - the pin n = |5⟩ (1 of 3);
  - the type-I reading (1 of 2);
  - M_R⁻¹ diagonal in the point basis with a degenerate unit pair;
  - the e-row labelling (1 of 6);
  - ordering NO;
  - the configuration (1 of 14).
  LS's discrete inputs are n = 3, η and the two-RH structure.
- **Cheaper path.** The verdict line should carry this count and the explicit "dominated by LS CSD(3)". Do not
  describe the survivor as reaching any R1-survey-external §6 tier.

## 33. The item's premise "Dirac column of D_F ~ (κ⁴, κ³, 1)" is false at the survivor: the pinned column is dominated by the democratic H, which is κ-free

- **The algebra (by hand).**
  - At the survivor, r = 2.7217 (capture :75), and the Dirac column on the pinned point is m_D|5⟩ = D_F|5⟩ + r H|5⟩.
    Read aloud: "m sub D acting on ket five equals D sub F on ket five plus r times H on ket five."
  - D_F|5⟩ = (κ⁴, κ³, 1) = (0.0033, 0.0138, 1).
  - H has zero diagonal and |H_ij| = 0.40825 (README :178), so |r H₁₅| = |r H₂₅| = 2.7217 × 0.40825 = 1.111.
  - The column's magnitudes are ≈ (1.11, 1.11, 1) up to H's sign pattern. That is near-democratic. κ contributes ≤ 1.3%
    to its off-diagonal entries.
- **So the survivor is not a κ-hierarchy construction.** The κ-free democratic direction (Part 2 obj. 10, README :178)
  carries it.
- **Is it a published SD/CSD variant? I cannot say.**
  - A heavy-state column with near-equal magnitudes is the trimaximal / CSD(1)-type column of the sequential-dominance
    literature (King; UNVERIFIED, from memory).
  - But this model has three RH states, two of them degenerate, and not the two-RH, hierarchical CSD set-up.
  - Whether this exact matrix is published is unknown. Literature would need to search "democratic Dirac column
    degenerate right-handed pair" type-I models.
- **Cheaper path.**
  - The calculator prints m_D|5⟩ and the full m_ν at the survivor (one line, no rerun of the scan).
  - The record replaces any "κ-column" description with the printed column.
  - Literature checks the SD/CSD(1) class before anyone calls it new.

## 34. The type-I reading at the survivor makes the "pinned heavy state" the lightest RH state, with a negative mass, and fixes three unruled properties of M_R

- **The arithmetic (by hand).**
  - t = asinh(y) = 1.9409, so y = sinh 1.9409 = 3.41.
  - Then M_R⁻¹ = 𝟙 − yP₅ = diag(1, 1, −2.41) in the point basis, so M_R = diag(1, 1, −0.415). Read aloud: "M sub R
    inverse equals the identity minus y times P five, which is the diagonal matrix one, one, minus 2.41. So M sub R is
    one, one, minus 0.415."
- **What that means.**
  - The state on |5⟩ is the **lightest** right-handed neutrino, at |M| = 0.415 against 1 for the others, and it has
    the opposite CP parity.
  - The motivation the item cites is a "heavy state pinned to |5⟩" (flavor-alignment.md:35-37, the pinned seesaw).
    The survivor sits on the opposite side: the pinned state dominates because it is *light*, not because it is heavy.
- **The other unruled properties.** The reading also fixes three things no canon line or ruling supplies:
  - M_R is diagonal in the flavor-point basis;
  - two RH states are exactly degenerate;
  - their mass is unity in the units where D_F's diagonal is 1.
  The calculator says so: "my reading … not a ruling … if the lead rules a different M_R, the type-I rows are
  superseded" (FIXFORWARD :45-52).
- **The same point fails under E2.** The record notes it is "indefinite under E2" (README :429), since y > 1 ⇔ not
  PSD (FIXFORWARD :118). So the survivor exists only where the two readings of N(y) part company physically.
- **Natural or tuned.** Neither reading is ruled, and the island sits at a specific y = 3.41. On the evidence it is a
  tuned point of an invented heavy sector, not a natural one.
- **Cheaper path.**
  - Before scoring, rule (lead/Chazz) whether M_R ∝ (𝟙 − yP_n)⁻¹ is an admissible modification at all, and whether
    y > 1, which flips the pinned state from heavy to light, is inside it.
  - If y ≤ 1 is required, the survivor is gone.

## 35. The selection is post-hoc and the family-wise p is vacuous: χ²₄ 2.04/2 dof is what a 1008-way flexible family produces by chance

- **The evidence.**
  - Addendum A is "post-hoc, because the question was chosen after seeing the main run" (FIXFORWARD :176).
  - R was added as the fourth observable after seeing which labellings it would kill (:173-175).
  - The type-I reading was the calculator's own addition (FIXFORWARD :45).
  - The capture's family-wise bound is "≤ 2.55985" in log10 (capture :104), i.e. p_fw ≤ 10^2.56, which is vacuous.
- **The trial count is understated.** 72 × 14 = 1008 covers only Addendum A. The crew has also scanned the parent's
  Z/P sets, both readings, both e sectors, IO definitions, C6 at 36 assignments, C7 and C8.
- **How surprising is the survivor?** Not very. With 2 free continuous parameters per configuration, some member of a
  ~10³-member family landing in a 4-observable box is not evidence for the construction. log10 p_loc = −0.44
  (capture :75) is unremarkable even before the trial factor.
- **Cheaper path.** Call the survivor a hypothesis generated by a scan. Its only evidential value would come from a
  **pre-registered** test on observables it was not tuned to (37). Write that pre-registration before computing them.

## 36. The island is unmeasured and its family is the one the validator did not reproduce

- **Narrow.**
  - 0 of 150801 grid points are in the D₄ box (capture :72). The grid steps are 0.02 in r and about 0.05 in t (t ∈
    ±asinh 10³ over 301 points; my arithmetic).
  - The min-D₄ point and the min-χ²₄ point differ by Δr = 0.0009 and Δt = 0.0002 (capture :73, :75).
  - The record says "the island's size is not measured" and "neither is its persistence under IC19" (README :453).
- **Not reproduced.**
  - The validator's P4c-ang minimum (269.65) re-scores at 347.246 in this code, at the validator's 4-digit-rounded
    point. "Rounding is my guess and is not checked" (README :436-437; capture :13).
  - P4c is the survivor's family. So the one family whose surface moves χ² by 78 under 4-digit rounding is the family
    holding the claimed survivor, and nobody has reproduced the survivor independently.
- **Cheaper path.** A validator reproduction from the record only:
  - the survivor's angles and R at the printed (r, t);
  - the island's area, as the fraction of a local fine grid with D₄ = 0;
  - its persistence under κ perturbation, IC19, and NuFIT 6.1 / JUNO. The JUNO θ₁₂ is 0.3092 ± 0.0087 per
    R1-literature.md:110, and the survivor's sin²θ₁₂ = sin² 33.94° = 0.3115 passes that by hand.
  - the P4c 269.65 / 347.25 discrepancy resolved at full precision.

## 37. Two unscored outputs can kill it cheaply: Σm_ν ≈ 0.074 eV (hand) against cosmology, and which of δ = 0 or π it gives

- **Σm_ν (hand arithmetic, unlogged).**
  - Inputs: m1/m3 = 0.18849 (capture :76) and IC24 NO Δm²31 = 2.513e-3 eV² (csv).
  - That gives m3 = √(2.513e-3/(1 − 0.18849²)) = 0.0511 eV, m1 = 0.0096 eV and m2 = 0.0130 eV.
  - Check: m2² − m1² = 7.6e-5 eV², against Δm²21 7.49e-5. So Σm_ν ≈ **0.074 eV**.
  - Read aloud: "the sum of the three neutrino masses is about 0.074 electron-volts."
- **The cosmology bound I recall.** DESI 2024/2025 BAO + CMB gives Σm_ν < ~0.064-0.07 eV (95%, ΛCDM). UNVERIFIED,
  from memory, and not committed in the repo (README Deviation 6 says no Σm bound is committed).
  - If that bound holds, the survivor is at or past the cosmological limit, a cheap and decisive check.
  - This needs literature to open the DESI result, and a calculator line to log Σm_ν.
- **δ (delta, the CP phase).** J = 0, so δ ∈ {0, π}, but the record does not say which.
  - IC24 NO has δ = 212 (+26, −41)° with 3σ 124-364° (csv).
  - δ = 180° is 0.8σ from the best fit, by (212 − 180)/41.
  - δ = 0° (= 360°) sits about 5.7σ out on the Gaussian side, (360 − 212)/26, though just inside the printed 364° edge.
  - Which one it is matters for any future DUNE / T2HK comparison.
- **m_ββ** (the effective Majorana mass) is computable too. All phases are 0 or π, so it is a fixed number.
- **Cheaper path.** Pre-register, then compute and log at the survivor: Σm_ν (with the scale set by IC24 Δm²31), δ, and
  m_ββ, against a committed cosmology bound and the NuFIT δ profile. If Σm_ν exceeds the committed bound, the
  survivor is excluded with no rescan.

## 38. The survivor's charged-lepton labelling and U_e = 𝟙 answer Chazz's open questions Q4 and Q5 by assumption

- **The labelling.** The survivor uses "e, μ, τ on points |5⟩, |1⟩, |2⟩" (README :422), one of 6 free e-row choices
  (README :432).
  - So the electron sits on the pinned point |5⟩, and the order is not the natural point order.
  - Q4 (generation labels ↔ points {1, 2, 5}) is open (R1-derivation.md §4.9 item 8). If Chazz rules the natural
    assignment e ↔ |1⟩, μ ↔ |2⟩, τ ↔ |5⟩, this labelling is excluded. The capture does not show whether any
    other labelling survives (:73-75 print only the best).
- **U_e = 𝟙.** The charged leptons are point-diagonal while the neutrino Dirac matrix is D_F + rH. That is a sector
  difference the record introduced (Part 3 obj. 15). It is exactly the unruled Q5 ("how do sectors differ"),
  answered by choice. It also means the survivor predicts no charged-lepton masses (README :454).
- **Cheaper path.**
  - Report the survivor's dependence on these two answers explicitly ("requires e on |5⟩ and point-diagonal e").
  - Re-score with the e-row fixed to the identity assignment. If D₄ > 0 there, say "survives only under a
    non-natural e labelling".

## Blast radius (Part 5)

- **Files.** calculations/flavor-sector-modifications/README.md, a scope sentence in the verdict line :15 (the count in
  32, the dependence in 34 and 38). One small new capture if 33, 36, 37 or 38 are run; all are point evaluations or a
  local fine grid, cheap. No canon and no version change.
- **Who notices.** Chazz, via the lead's R1 answer.
  - "One configuration survives at χ² 2.04 for 2 dof" is the most quotable line the crew has produced.
  - Read without 32 and 35, it sounds like the theory fitting the leptons. It is a 3-parameter fit of an invented
    heavy sector, chosen post-hoc from ~10³ variants, dominated by a published 2-parameter model, and possibly
    excluded by cosmology (37).
  - If he quotes it and someone checks Σm_ν or the LS count, the crew loses credibility on everything else it hands up.

## Assumptions (Part 5)

- That "survivor" means evidence. Under the 1008-way post-hoc selection it does not (35).
- That the parameter count is 2. It is 2 + scale, plus κ if fitted (32).
- That the pinned column carries D_F's κ structure. It carries H's democratic structure (33).
- That the pinned state is heavy. At y = 3.41 it is the lightest RH state (34).
- That the island is real and reproducible. It is unmeasured and unvalidated (36).
- That δ and Σm_ν are safe. Neither is scored (37).
- That the e labelling and U_e = 𝟙 are innocuous. They answer Q4/Q5 by assumption (38).
- My hand numbers (column 1.11/1.11/1, y = 3.41, M_R = diag(1, 1, −0.415), Σm_ν 0.074 eV, the δ pulls) and the DESI
  bound are unlogged or unverified.

## What would change the verdict (Part 5)

- **To proceed.** The verdict line carries the honest count and "dominated by LS CSD(3)" (32), the structural facts
  (33, 34, 38) and the post-hoc status (35). Before anything reaches Chazz, a validator reproduces the survivor, the
  island's size is measured (36), and Σm_ν/δ/m_ββ are pre-registered and logged (37).
- **To stop, i.e. drop the survivor from the R1 answer.** Any one of these:
  - Σm_ν exceeds a committed cosmology bound;
  - the island vanishes under IC19, NuFIT 6.1 or a small κ shift;
  - the validator cannot reproduce it;
  - the lead rules y ≤ 1, or the natural e labelling, and D₄ > 0 there.
- **To upgrade it, i.e. "worth Chazz's attention as more than a fit".** It survives all of 36-38 and a pre-registered
  δ/Σm_ν/m_ββ prediction later lands. Even then it stays a modification with more parameters than LS CSD(3), so it
  meets no R1 tier.
