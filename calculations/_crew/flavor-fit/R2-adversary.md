Verdict: proceed with changes

# R2 plan check (item #31, adversary-3): Q-R2 / item #30 `calculations/ls-ratio-from-triple/`

Read: files/R2-audit.md, files/R2-survey.md, requests.md R2, board.jsonl item 30 (seq 376),
`calculations/theta23-littlest-seesaw/` README + `run-2026-10-24-scored2.txt` + `data/nufit6/nufit6_ranges.csv`,
`content/framework/spectral-triple.md:38-227`, `calculations/yukawa-hierarchy/README.md:4,16`.
WebSearch and python are refused for this role, so every number below not taken from a capture is **hand
arithmetic** and says so. Nothing here is a new run.

Notation used throughout:
- **r = m_b/m_a**: r (the LS ratio) equals m-b (the solar mass parameter) over m-a (the atmospheric mass parameter).
- **κ = 0.24**: κ (kappa, the canon coupling in (D_F)_ab = κ^{|a−b|}, D-F the finite Dirac operator, whose a-b
  entry is kappa to the power of the absolute value of a minus b).
- **H\* = (J − 𝟙)/√6**: H-star (the democratic Higgs direction) equals J (the all-ones matrix) minus 𝟙 (the
  identity), over the square root of 6; its off-diagonal entry is 1/√6 (one over root six) ≈ 0.408248.

## 1. The blind pre-registration is already broken: the fitted ratio is in a committed capture

Item 30 says "pre-register ... BEFORE looking at the ratio". The ratio has been public in the repo since
2026-10-24: `calculations/theta23-littlest-seesaw/run-2026-10-24-scored2.txt:27-28` prints, for n = 3 normal η⁺,
**r 0.0988 η 2.113** (IC19) and **r 0.0993 η 2.114** (IC24), and lines 19-50 give r for every variant
(n = 2.5: 0.145; n = 1+√6: 0.0725; n = 4: 0.052). The lead wrote the candidate set (board seq 376) with that topic
in the crew's working set, and calculator-9 ran the LS topic's world. "Blind" cannot be certified by anyone on
this crew; calculator-6's note (seq 390) that they have not read it is the only clean claim, and it is unverifiable.

Cheaper/safer path: state in the record that the ratio was known (capture line cited) when the set was written,
and drop the word "blind". Then the only evidential content left is the null (obj 3) — which must therefore be
built to the same grammar as the candidate set, or the step says nothing.

## 2. The candidate set as written already contains a hit, and its "products" clause makes hits near-certain

Hand arithmetic: κ × (1/√6) = 0.24 × 0.408248 = **0.09798**. With κ = √(m_μ/m_τ) instead (item 30's other κ;
m_μ/m_τ ≈ 0.0595, κ ≈ 0.2439), κ/√6 ≈ **0.0996**. Both sit next to r = 0.0988 / 0.0993.

1σ width of r (hand estimate, not a profile): at fixed n and η, r tracks the solar/atmospheric mass ratio,
r ∝ √(Δm²₂₁/Δm²₃₁) to leading order (King 1512.07531 Table 1: m_b/m_a = 2.684/26.57 = 0.101 with m₂/m₃ =
8.59/49.8 = 0.172). NuFIT 6.0 (`nufit6_ranges.csv:13,15`): Δm²₂₁ = 7.49 ± 0.19 (2.5%), Δm²₃ℓ = 2.534 +0.025/−0.023
(0.95%). So σ_r/r ≈ ½√(2.5² + 0.95²)% ≈ 1.35%, σ_r ≈ 0.0013. Then κ/√6 = 0.09798 is 0.0008 below 0.0988 ≈ **0.6σ** —
a "hit" before the calculator starts. (Read aloud: σ sub r over r, sigma-r the 1σ width of r relative to r, is about
one half times the square root of 2.5 squared plus 0.95 squared, in percent.)

That "hit" is exactly the dressing pattern the domain has already ruled coincidental: `spectral-triple.md:142` lists
κ ≈ 0.24 next to g ≈ 0.204 and λ_C ≈ 0.224, and v0.20.3 / `coupling-coincidence/` downgraded that cluster to
coincidence. "κ^k for k in {1,3,4} and products" has no stated closure bound: exponent sums of {1,3,4} reach every
integer k ≥ 3 plus 1, 2 (1+1), and products with the eigenvalue ratios and the democratic constants (1/√6, 2/6^{1.5}
≈ 0.1361) multiply the set. A window of ±1.35% is 0.027 in ln r; over a log range like [10⁻⁴, 1] (9.2 in ln) one
random number hits with p ≈ 0.003. 10 base numbers with pairwise products ≈ 55 candidates → P(≥1 hit) ≈ 15%; with
triple products ≈ 220 → ≈ 50% (hand, independence approximation).

Safer path: (a) fix a finite set with an explicit closure rule (e.g. single factors only, or at most one product of
two), write its size N_c into the record; (b) count κ = 0.24 and κ = √(m_μ/m_τ) as two candidates, not one;
(c) say in advance that κ/√6 is in the set and is the expected hit, so a hit is not reported as discovery.

## 3. The null in item 30 is the wrong null

"Same-size sets of random numbers on the same log range" draws N independent uniform-log numbers. The real set is
a product-closed grammar over a few seeds, which is denser in some decades and correlated (κ, κ², κ³ ...). A null
that matches only the count under- or over-states the hit rate depending on where r lands. The domain's own LS
topic already learnt this: its θ₂₃ verdict flipped from "special" to "generic" only when the null was moved from
random vectors to the matched-structure CSD-plane null B (`theta23-littlest-seesaw/README.md:15,201,215`: 0.15 vs
0.35-0.47 window fraction).

Safer path: null = the same grammar with the seeds replaced (random κ′ on the canon's stated range, random
"democratic" constant 1/√k for k in a pre-stated set, etc.), same closure rule, scored against the same targets.
And the targets must include the look-elsewhere of obj 4.

## 4. Look-elsewhere over LS variants and data tables is not counted

The capture has 16 (n, orientation, η-branch) fits × 2 NuFIT tables (`run-2026-10-24-scored2.txt:19-50`) with r
ranging 0.052-0.145, and R2-survey §3.3 adds New LS (x = −1/2) and modular LS (n = 1 ± √6) in a different vector
convention. Item 30 names "LS CSD(3)" only, which is fine if it is fixed in advance; but if a miss on n = 3 is then
retried on 1+√6 or New LS, the trial factor is ≥ 4 variants × 2 tables. Safer path: pre-register CSD(3) normal η⁺
IC19 as the single target (it is the King benchmark), any other variant reported as an exploration with its
trial factor.

## 5. m_b/m_a is convention-dependent by a factor 5.5, so "hit" depends on a normalisation choice

In King eq. (23) (R2-survey:114-118) the vectors are unnormalised: |(0,1,1)|² = 2, |(1,3,1)|² = 11. The ratio of
normalised couplings is r × 11/2 = 0.0988 × 5.5 ≈ **0.543** (hand). 1906.11414 and 2211.00654 use (0,1,−1) with
(1, n, 2−n) and m_s (R2-survey:167-176), and in the seesaw origin r = (|a|²/|e|²)(M_atm/M_sol)
(R2-survey:114), a product of a Yukawa ratio and a heavy-mass ratio. The canon has no heavy Majorana sector
(R2-survey §6.1; spectral-triple.md §5), so there is no derivation saying which of r, 5.5 r, or |a|/|e| a κ-power
should equal. Safer path: pre-register the convention (unnormalised King eq. 23) and state that a hit there is
not a hit in the normalised convention unless both are in the candidate set (then N_c doubles).

RG (checked by order of magnitude, not run): in the SM the one-loop running is an overall factor times
diag(1,1,1+ε_τ) on each side, ε_τ ~ y_τ²/(32π²) ln(Λ/M_Z) ~ 10⁻⁵ for y_τ ≈ 0.01, far below σ_r/r ≈ 1.35%, so r is
scale-stable in the SM and this is **not** an objection there. It becomes one in the MSSM at large tan β (y_τ ~ 0.5
gives ε_τ ~ 10⁻²), where the CSD form itself is not RG-invariant; 1808.01005 fits LS at the high scale (abstract
only, R2-survey:161). Safer path: one line in the record, "low-scale, SM running, ε_τ negligible".

## 6. "1 parameter + scale" would still borrow η = 2π/3 and n = 3 from S₄ × Z₃ × Z₃′, not from the triple

The repo fit profiles η: n = 3 normal gives η = 2.113 rad (IC19) vs 2π/3 = 2.094 (`run-2026-10-24-scored2.txt:27`).
With r fixed and η free the model has m_a and η: **2 parameters, equal to the LS benchmark, not below it**
(R2-audit line 3). Only with η = 2π/3 imposed is it 1 (scale). But n = 3 and η = 2π/3 come from King's
S₄ × Z₃ × Z₃′ plus chosen vacuum alignments (R2-survey:180-190), not from anything in canon; the survivors have no
complex phase at all (R2-survey:100, J = 0). So the honest count is "LS's discrete inputs + one κ-relation", and
the κ-relation itself uses κ, which canon calls "a mass-ratio fit" (`spectral-triple.md:145`: κ ≈ √(m_μ/m_τ)) —
a parameter relocated from the charged-lepton sector, not removed. A κ hit would be a relation
r ≈ √(m_μ/m_τ)/√6, i.e. a numerical link between the solar/atmospheric ratio and m_μ/m_τ. That is a falsifiable
claim worth one line, but it is Koide-class numerology, and the record must call it that.

Safer path: step (4) refits two models, η free (2 params) and η = 2π/3 (1 param), and labels both as
"LS (S₄ inputs) + modification (κ-relation), not canon".

## 7. Prior art not checked: has anyone fixed m_b/m_a?

The four opened LS variants all leave the ratio free: 1512.07531 "two inputs m_a and m_b" (R2-survey:135),
2211.00654 "two real parameters ... one phase β" (R2-survey:156), 1906.11414 "2: m_a, m_s" (R2-survey:158). That is
evidence that *these four* do not fix it, not that nobody has. I could not search (WebSearch refused for this role).
Unread candidates in the survey's own list: golden LS 1705.05307 (abstract only), modular SU(5) LS 2309.15901,
Δ(96) modular LS 2607.07865 (search only), where modular forms do fix coupling ratios at the stabiliser. Safer
path: a literature item opens those three and answers "does any LS variant fix m_b/m_a (or m₂/m₃) by symmetry"
before step (4) is written up as new.

## 8. The plan narrows Chazz's question to numerology; the cheap answer to his question is mostly in hand

Chazz asked (requests.md R2): "take what we've done with our 3 parameters and what they did with their 2 ... what
pattern might emerge?" The survey already answers most of it structurally (R2-survey:93-103): different heavy-state
count (3 vs 2), no texture zero, m₁ ≠ 0 vs m₁ = 0, J = 0 vs one phase η, different mechanism (E2 is quasi-degenerate
splitting). One open structural check is a one-liner: is the T1 survivor TM1? TM1 needs
**cos θ₁₂ = √(2/3)/cos θ₁₃** (cosine of theta one-two, the solar angle, equals root two-thirds over cosine of theta
one-three, the reactor angle). Hand: at θ₁₃ = 8.60°, cos θ₁₃ = 0.98876, √(2/3)/0.98876 = 0.82578 → θ₁₂ = 34.33°;
T1 has 33.94° (SURVIVOR.md via R2-survey:31, 105). So T1 is 0.39° off the TM1 line: near, not on. A calculator
should capture that, plus the survivors' m_ν in LS form (item 30's last sentence), and project each survivor's
m_ν onto the CSD form (best (0,1,1)/(1,n,n−2) decomposition residual). That *is* "the pattern" question.

Safer path: reorder item 30 so the LS-form capture + TM1 test + CSD-projection residual come first and are
reported on their own; the κ-ratio scan becomes a labelled side test under obj 2-6, or is dropped.

## Blast radius

- Calculations only; no canon file is touched by item 30 as written. If a κ "hit" is reported without obj 2-6,
  it will read as "the triple fixes the LS ratio" and propagate to Chazz's summary and any lead report; the
  domain has already reversed three such claims (v0.20.3 overclaim sweep; `yukawa-hierarchy/`, `coupling-coincidence/`).
- `calculations/README.md` index gets a row; parallel holders have collided on it before (R1 items 12, 14
  could not add rows).
- The survivors are cosmology-tensioned (T1 vs DESI ΛCDM, E2 excluded by DESI ΛCDM and Planck; board #21
  note), so any "pattern" built on them inherits that; the record should say so.

## Assumptions

- That the fitted ratio is unseen (false: obj 1).
- That the candidate set is finite (not stated: obj 2).
- That r is convention-free (false: obj 5) and scale-free (true in the SM, obj 5).
- That fixing r reaches "≤ 1 param + scale" (only with η = 2π/3 borrowed from S₄ × Z₃ × Z₃′: obj 6).
- That κ is a canon-fixed number (canon calls it a mass-ratio fit, spectral-triple.md:145).
- That no published LS variant fixes the ratio (four opened ones do not; three unread: obj 7).

## What would change the verdict

- To **proceed** as written: a finite, size-stated candidate set with a closure rule, a grammar-matched null, one
  pre-registered target (CSD(3) normal η⁺ IC19, King's convention), both η-free and η = 2π/3 refits, and the
  record disclosing that r = 0.0988 was in a capture when the set was written and that κ/√6 = 0.09798 is in the set.
- To **stop** the κ-scan: a literature check finding a published model that already fixes m_b/m_a or m₂/m₃ by
  symmetry, or Chazz ruling that κ, being a mass-ratio fit, may not be reused as a second-sector input.

---

# Part 2 (item #33, review stage): what #30 built, and the #32 post-hoc pre-statement

Read: `calculations/ls-ratio-from-triple/README.md` (481ee71 record; 0453428 WIP adds the #32 post-hoc section,
README:176-210 in that version), `run-2026-10-25.txt` (all 133 lines), commit times of 32e156c (pre-reg, 15:34:47)
and this file's Part 1 (written 15:34:56). Part 1 reached the board **9 s after** the pre-registration was committed,
so #30's set C could not have answered it; #32 is the response. Hand arithmetic is marked; no runs.

## Part 1 objections against the build

| Obj | Answered? | Where |
|---|---|---|
| 1 blind broken | **yes** | README:28-31 disclosure; :174 "not blind, only rule-built" |
| 2 finite set, size, both κ | **yes** for (a) and (b): \|C\| = 16 (run:42-58), κ = 0.24 as sensitivity (run:62-76). (c) answered by #32 | README post-hoc §, first paragraph |
| 3 grammar-matched null | **no in #30** (count-matched log-uniform, README:59-61); **pre-stated in #32 (1b)/(1c)** | — |
| 4 single target | **yes** (normal η⁺ primary, README:42-44; #32 names IC19 alone) | — |
| 5 convention / RG | **yes in #32 text** (unnormalised King eq. 23; SM running) | — |
| 6 borrowed n, η | **yes in #32 text** (labelled borrowed; (2a) η fixed vs (2b) η free) | — |
| 7 prior art | **no**. No literature item opened 1705.05307, 2309.15901, 2607.07865 | open |
| 8 pattern first | **yes**: survivors in LS form, rank 3, det N ≠ 0, TM1 distance 0.125 / 0.103 (run:82-129); #32 (3) adds the TM1 sum-rule test and the CSD projection | — |

#30's own result is sound as recorded: 0 of 16 members inside any 1σ interval, nearest det H* +36-38%
(run:62-76), the null's analytic check (G6) passes, and the gates reproduce King Table 1 and #59. Nothing in #30
reopens. Objection 7 reopens nothing in the build; it stays open against any write-up that calls the κ-relation new.

## 9. 1/√6 is a normalisation convention of H*, not a physical constant — κ_def/√6 is the strongest sign this is numerology

H* is the det-H extremum **on the unit sphere Tr(H²) = 1** (read aloud: the trace of H squared equals one):
`flavor-sector-modifications/validate_modifications.py:10` ("H* = (J − 1)/sqrt6 and C/Q^1.5 = 2/6^1.5", C = det H,
Q = Tr H²) and `:133` (J1 = (ones − eye)/√6). ‖J − 𝟙‖_F = √6 (the Frobenius norm, the square root of the sum of
squared entries: six off-diagonal ones), so 1/√6 is just the unit-norm choice. In every model that uses H* it enters
as **r·H\***, r (the fluctuation strength) free, so the √6 is absorbed into a fitted number. The same holds for
det H* = 2/6^{3/2} and 2/√6 in C-dem. These are not "triple-fixed numbers" in the sense the question needs: rescale
the convention (Tr H² = 2, or unit entries) and the constant changes while the physics does not.

So κ_def/√6 = √(m_μ/m_τ)/√6 pairs a fitted charged-lepton ratio with a normalisation constant, in a neutrino ratio
that is itself convention-dependent by 11/2 (obj 5). There is no mechanism: canon has no heavy Majorana sector, and
r = (|a|²/|e|²)(M_atm/M_sol) (R2-survey:114) has no H* in it. **Answer to #33's question: numerology, not
physically meaningful as it stands.** This does not need the run; the run can only say whether it is also chance.

Safer path: the #32 record says this in its Interpretation, whatever (1) returns, and C-dem's three constants are
flagged "normalisation-dependent" in the #30 record.

## 10. The grammar-matched null will very likely not clear chance; a pre-run prediction so the result cannot be over-read

Primary interval [0.09705, 0.10068] (run:62): width w = log₁₀(0.10068/0.09705) ≈ 0.0159 decades; range L = 4.920
(run:59); w/L ≈ 0.00324, which is what the run's own analytic null uses (0.05067 = 1 − (1 − w/L)^16).
|G(C)| under #32's rule (16 + products incl. squares + ratios, folded and de-duplicated) is of order 150-250
(hand: 16 + 136 + 120 before de-duplication; κ-power collisions remove some). Then the probability that a random
r_best has ≥ 1 member of G(C) inside is about 1 − (1 − 0.00324)^{200} ≈ **0.4-0.6** (hand, independence
approximation; G(C) is clustered, so the true value can differ, which is why (1b) is the right test).
Read aloud: one minus (one minus w over L) to the power |G(C)|, w the interval width in decades and L the null range.

**Prediction: (1b) ≫ 0.05, i.e. a hit of the κ_def/√6 kind is what this grammar gives anywhere on the range.**
If (1b) comes back below 0.05, I am wrong and the record should say so; if above, the post-hoc hit is reported
as chance. Either way the hand-scan that found it (lead and Part 1 obj 2) also tried κ = 0.24 and pole-mass κ —
all three land inside: κ/√6 = 0.09798, κ_def/√6 = 0.24263817 × 0.40824829 = **0.09906** (hand), pole
√(105.658/1776.86)/√6 ≈ 0.0996 (hand) — so the sensitivity set G(C ∪ C at 0.24) should be reported, not hidden.

## 11. The (2a) "1-parameter fit" is not independent evidence: it is the hit restated

κ_def/√6 = 0.09906 sits 0.2% above r_best 0.09884 (IC19), far inside the 1σ interval. By construction Δχ² at that r
is < 1, so (2a)/(2b) will show a good fit; that follows from the hit and adds no information. Its dof also overstate
the model: r was selected by looking at the fitted value, so (2a)'s "1 parameter, 5 dof" is really "1 continuous +
one data-selected discrete choice". Safer path: report (2a)/(2b) as consistency checks, quote their p only next to
(1b), and do not call the 1-parameter count a result unless (1b) clears 0.05.

## 12. Σm and m_ββ in (2) do not test the κ-relation

With m₁ = 0 (det m_ν = 0 in LS, R2-survey:121), Σm = m₂ + m₃ ≈ √Δm²₂₁ + √Δm²₃₁ ≈ 8.7 + 50.3 ≈ 59 meV (hand) for
**any** fit to NuFIT's splittings, below DESI DR2 ΛCDM 64.2 meV (README:66). So "passes DESI" is shared by every
m₁ = 0 normal-ordering model and is fixed by the data, not by r. m_ββ = m_b (the #32 gate) is the published LS
benchmark prediction (King Table 1, m_ee = m_b = 2.684 meV, R2-survey:134), not a κ consequence. Safer path: label
both "LS-generic, not a test of r = κ_def/√6".

## Blast radius (Part 2)

- If the #32 section is read without obj 9-12, the headline becomes "triple fixes the LS ratio to 0.2%, 1 parameter",
  which reverses #30's own verdict on a post-hoc product of a fitted ratio and a normalisation constant. That line
  would reach Chazz through the lead's R2 report.
- #30's verdict line (README:15) says "refuted" while the post-hoc section reports a 0.2% match; until (1) runs, the
  frontmatter `status: ongoing` (0453428) is the right state, and the verdict should point to the post-hoc section.

## Assumptions (Part 2)

- That 1/√6 is a canon constant (false: it is the Tr H² = 1 normalisation, obj 9).
- That a good fixed-r refit is evidence (false once the r was picked from the fit, obj 11).
- That Σm and m_ββ discriminate (false for m₁ = 0 LS, obj 12).

## What would change the verdict (Part 2)

- (1b) primary below 0.05 **and** the hit survives a convention change (normalised couplings, or H* at another
  normalisation) would make obj 9-10 wrong and the relation worth a canon question to Chazz.
- A literature check (obj 7) finding the ratio already fixed by a symmetry would close the line regardless.

## Part 2 review check: obj 9-12 against the #32 run (8cb4a42, `run-2026-10-25-posthoc.txt`, README:214-272)

| Obj | Answered? | Evidence |
|---|---|---|
| 9 1/√6 is the Tr(H²) = 1 normalisation | **no**. The interpretation calls the relation Koide-class numerology via obj 6 (κ relocated). It never says 1/√6 is a convention constant absorbed into r·H*, and it does not flag C-dem as normalisation-dependent. **Reopens #32 (obj 9)**: one sentence in the post-hoc interpretation plus a flag on C-dem in #30's Step 2 text. No rerun needed. | README:265-272; validate_modifications.py:10,133 |
| 10 the grammar null gives chance | **yes, and the prediction held**: (1b) 0.458 on the pre-registered range and 0.255 on the G(C) range; (1c) 0.544, any interval 0.653. \|G(C)\| = 199 (hand estimate 150-250, P 0.4-0.6). Sensitivity reported: 2-3 members with κ = 0.24. | run-posthoc:28-64 |
| 11 the fixed-r refit is the hit restated | **yes in substance**. The README frames the cost of fixing r as row (2a) minus row (2c): 14.868 − 13.818 = 1.05 at IC19 (hand subtraction). It does not claim the 1-parameter count as a result. **Correction to my obj 11:** "good fit by construction" holds only for Δχ² against the r-free fit. In absolute terms (2a) is poor at IC19: χ² 14.87/5, p 0.011, of which θ₂₃ contributes 10.30 (model 45.6° vs NuFIT 48.5°). The baseline (2c) is just as poor (13.82/4, p 0.008). So the θ₂₃ tension belongs to LS CSD(3) with η = 2π/3 on IC19, not to the κ-relation. | run-posthoc:67-86 |
| 12 Σm, m_ββ are LS-generic | **mostly**: "These are the LS benchmark's predictions with one more number pinned" (README:248-249). README:268, "Σm ≈ 0.059 eV passes every bound here", still reads as a pass for the relation. Σm is 0.05898-0.05899 eV in (2a), (2b) and (2c) alike (run-posthoc:67-83), so the splittings fix it. Wording only; not reopened. | — |
| 7 prior art | still open (README:272 says so). Nothing in the build to reopen. | — |

Survivor result (3) stands and answers Part 1 obj 8 in full. The angles are θ₁₂ − θ₁₂^TM1 (theta one-two minus its TM1 value): T1 −0.393°, matching the Part 1 hand estimate of −0.39°, and E2 −0.675°. The CSD residuals are 0.276 and 0.490. E2's residual sits at its rank-2 bound (0.485), so E2 fails because it is full rank and quasi-degenerate, not because of its vector directions.

**Net for R2:**
- κ_def/√6 lies inside every 1σ interval, but that is chance (P ≈ 0.25-0.54).
- It is a fitted charged-lepton ratio times a normalisation constant.
- LS CSD(3) with that r has 1 parameter only by borrowing King's n = 3 and η = 2π/3. It fits IC19 at p 0.011 and IC24 at p 0.063.
- Of #30 and #32, only #32's interpretation sentence reopens, on obj 9.
