# R1 report up — flavor-obstruction-lab → manager flavor-obstruction

Updated by the lead on each verdict. Every number traces to a committed capture under `calculations/`
on branch `crew/flavor-obstruction-lab` (never pushed).

## T0 `theta23-premise-check` — FINAL
Commits: 6ee934e (calc), 6dd6964 (validator), 550c5f8 (paper-audit cross-check: agree), 6693e10 (adversary edits).
Challenge: files/R1-T0-challenge.md.
- Premise holds only with E = exact μ–τ plane taken as an assumption, and only for E-restricted functionals;
  the full 3×3 ‖[H_e,H_ν]‖² is not a single cosine.
- Data-fed H_ν violates it (gap/mean 1.1–1.9). Data-forced near-flat pair = solar (R2a); its free rotation is θ₁₂;
  |U_e3|, |U_μ3|, |U_τ3| unchanged to 0.0.
- Rotations moving θ₂₃ (ν₂–ν₃, ν₁–ν₃) need ν₃ degenerate with a solar state. ΛCDM Σm_ν ≤ 0.12 / 0.072 / 0.064 eV
  forces ε₂₃ ≥ 0.61 / 1.23 / 1.37 (NO), i.e. maximal splitting. KATRIN m_β < 0.45 eV (cosmology-independent)
  allows ε₂₃ ≥ 0.006 — does not exclude.

## T1 `theta23-rg-running` (D1, RG scale) — FINAL (record edits landed: 6834d33)
Commits: 397b4e8 (calc; gate = AKLR hep-ph/0305273 §2.1 Eqs. 8/10/15c to ≤9.3e-8 rel), b3572ca (validator:
reproduces), sign-wording fix #12. Challenge: files/R1-T1-challenge.md (all six adopted). Formulas: files/R1-T1-formulas.md.
Scope: one-loop, below the lightest seesaw scale; seed = μ–τ permutation (PDG rephasing). Threshold effects fail
(b) by construction (they enter via Y_ν).
- **SM leg:** sign fixed by data (θ₂₃(M_Z) − 45° = +sign(C)·sign(Δm²_atm), C = −3/2), size ~3 orders too small:
  |Δθ₂₃| ≤ 0.0026° within ΛCDM Σm_ν. FAILS on size.
- **MSSM leg:** sign is a model input (C = +1); size reaches NuFIT NO-IC19 1σ [+2.6,+4.2]° only at tan β = 50,
  Σ = 0.12 eV (23/64 phase points), the most collider-constrained corner; DESI DR1/DR2 maxima +2.03° / +1.79°.
  FAILS (b): orientation set by the model choice, not data.
- θ₁₃(M_Z) ≤ 1.78° vs 8.5° — consistency check, known.
- Null relabelled 'unmatched, θ₂₃-only, phases (0,0)'; '(d) passes on sign' struck.
- NuFIT 6.0 θ₂₃ 3σ (arXiv:2410.05380v2 Table 1, paper crew's read): NO IC19 41.0–50.5°, NO IC24 41.3–49.9°,
  IO IC19 41.4–50.6°, IO IC24 41.5–49.8°.

## T2 `theta23-majorana-phase` (D2, Majorana phase / μ–τ reflection) — FINAL — calculated 71a1021, reproduced 75a3c3a, challenge files/R1-T2-challenge.md (adversary-3; all six adopted), edits 2010400 (eta = J_tau; T1/T2 sign rules agree) and f1f00e3 ((e) scored vs NuFIT 6.0 delta 3σ: θ₂₃ = 45° and δ = 270° inside all four variants, δ = +90° outside all four — exact reflection 3σ-consistent for one sign of δ, excluded for the other; (b) still fails; BRSM/Zhou citations fixed)
Gate PASSED (a139b08): Grimus–Lavoura hep-ph/0305309 / Harrison–Scott hep-ph/0210197 μ–τ reflection (S m S = m*) ⇒
θ₂₃ = 45°, δ = ±90°, |U_μj| = |U_τj|, CP parities ±1, PDG Majorana phases ∈ {0, π}; Casas et al. hep-ph/9910420
RGEs and CP-parity degenerate-pair stability reproduced.
- Verdict: FAILS as a data-fixed θ₂₃ mechanism, on (b): θ₂₃ = 45°, δ = ±90° come from the stated reflection
  input, not data. Measured deviations need reflection-odd breaking of relative size ρ ≈ 0.02–0.13 (ΛCDM Σm_ν),
  orientation free; matched-norm random reflection-odd breaking hits the measured octant at chance
  (P = 0.497–0.509, all 12 variant × m_lightest cells).
- Only data-fixed odd direction: τ-Yukawa splitting m → E m E; octant = sign(η)·sign(Δm²_atm) for every CP-parity
  pattern, sign(η) a model choice (as in T1). In IO, reaching data θ₂₃ inflates Δm²₂₁/|Δm²_atm| ×2.9–23.6.
- Known (consistency check; BRSM 1999 pp. 2-4, CEIN Eq. 91/116), valid only in the cosmology-excluded degenerate limit: m_ν cuts the frame freedom H_ν leaves on the degenerate ν₂–ν₃ pair from u(2) (dim 4)
  to 1; dθ₂₃/dφ = 0.8414 deg/deg at ψ = 0, 0 at ψ = 180° (opposite CP parity: θ₂₃ stationary to first order;
  under reflection it stays exactly 45° while θ₁₃ runs 0.067–34.6°). Same parity: reflection fixes the frame
  discretely. Solar pair same structure (dθ₁₂/dφ = 1 at ψ = 0, 0 at ψ = 180°).
- (e): δ = ±90° with free sign; vs 3σ: δ = 270° allowed in all four variants, δ = +90° excluded in all four.

## T3 `theta23-harmonic-label` (D3, harmonic/frequency label) — FINAL
Gate a56d871; calculated 3f67f4b; reproduced ea229c1; follow-ups 6ca51a3 / a80e32b (signed residues; 7 of 8 cells
≥ 5%; centred-window null; convention-free PART 6 headline); challenge files/R1-T3-challenge.md (adversary-3, all
five adopted); edits ef716dd.
- FAILS on (b) — no canon assigns lepton harmonic labels, so they are a free input (question for Chazz logged: which
  labels do e, μ, τ carry?) — and on the q_min null. Labels on flavor states only (mass-state labels circular).
- r* = 1 + U_e2U_e3/(U_τ2U_τ3) (unitarity): r* = 1 at θ₁₃ = 0, octant = sign(cos δ) — consistency checks, unitarity.
- No single r aligns both pairs: r*₂₃ ≈ 0.82 vs r*₁₂ ≈ −1 (δ = 0).
- CP-odd closure: det[Φ̂, H_ν] ∝ J × Vandermonde(labels) × mass-squared differences (verified numerically, ef716dd):
  labels cannot orient through the CP-odd part.
- 3σ landing is measure-dependent; PART 7 is null-expected. Overall: consistency check, known — flavor-diagonal labels
  are the charged-lepton residual Z_N generator (King–Luhn 1301.1340, citation being verified by the paper crew).

## T3b `theta23-harmonic-frame` (D3b, harmonic basis ≠ flavor basis) — FINAL (edits f52754b, 5980b47) — gate PASSED (6e6ff74; Haar median corrected to 132.35°); question calculated (e34fc31); reproduced (eb0742c: match; 9b5285f capture is an exact byte prefix of e34fc31); challenge files/R1-T3b-challenge.md (adversary-4, proceed with changes) — awaiting the manager's adoption ruling
- Verdict (pending): FAILS on (b) — R is a free SO(3) input (question for Chazz logged: does the theory fix a harmonic
  frame relative to flavor?). Exact: joint ν₂–ν₃ + solar alignment ⇔ ν₂ is a Q-eigenvector, θ_joint = min_a arccos|U_a2|
  = 47.2–52.2°, label-independent. All grid r have θ_min ≤ 42.93°, so the pre-registered F < 0.05 yardstick does not
  discriminate (design flaw, flagged). [Superseded by #49, f52754b/5980b47:] 360/d angles (d ≤ 60): 1σ hits 11 vs 9.6 expected under θ_min's own null (all
  NO IC19, no cross-variant replication); the r = 3/2 hit's LE 0.016 is withdrawn (0.060 on the support, 0.029 under
  the null). Pattern angles: 31 observed vs 94.75 expected. Joint result = known residual-symmetry one-column statement
  (Lam 0708.3665; Fonseca–Grimus 1405.3678). Within-grid percentile = re-expression of T3's r*.

## T4 `theta23-fourth-direction` (D4, 3+1) — FINAL (edits 194f761, 25b973a; η rank-one verified numerically) — gate PASSED (dc6d4b7); question calculated (a7cc8a3 pre-reg, e734dbc run); reproduced (7833e0b, exact rational route; PART A only); challenge files/R1-T4-challenge.md (adversary-4, proceed with changes; item 1: η is rank one along u4 by the gate's own identity, so its E-frame is the Q_act frame PART B tested) — awaiting the manager's adoption ruling; disclosures (x scale, PART B unvalidated) landing now
- Validator finding: the pre-registration said x ∈ [0, 5] eV² but the run used x = 0..10 m_τ² (unstated deviation). At eV² scale ψ₀ moves ~1e-18°; 1° needs x ≈ 1.8 m_τ². (b) stands structurally; the 4.1° magnitude is a choice of x scale.
- Verdict (pending): FAILS (a) for fourth-mass-state operators (P_E Q4 P_E = 0 to 2.7e-17) and (b) for H_e(4) (ψ₀
  depends on the free sterile entry x; median 4.1° over x = 0..10 m_τ² in the PrGlo17 box). The frame-label problem
  persists in 3+1 (fourth column invariant while the label θ₂₃ moves 50.6° → 88.7°). PART B (consistency only): the
  active-block term is 16–23× the ε-term at m4² = 1 eV² yet changes no measured element; θ₂₃ in the 3σ window at
  0.57–1.03× the random-frame rate. Literature bounds via a summarising tool (flagged). Questions for Chazz: is η
  relational? does the theory define H_e on the sterile direction (x)?

---

# R2 — open mandate: what fixes θ₂₃? (other data or no continuous input)
Plan: files/R2-plan.md (cites the manager's brief-R2.md); audit: files/R2-audit.md (#36 confirming + fetching inputs).
Order D7 sum rules → D8 QLC → D9 Haar typicality → D11 max-J → D10 modular fixed points. R1 trimmed: T3b finishes,
T4 = PART A only, D5/D6 dropped.

## R2 plan — closed after the adversary's plan check (files/R2-plan-challenge.md, 11 objections, all adopted)
Deviations from the manager's brief, for the manager to overrule if wanted: D8 QLC folded into theta23-sum-rules as a
θ₁₃/θ₁₂ PART (θ₂₃ is input by the bimaximal ansatz; QLC θ₂₃ lands inside every window for all δ); D11 curvature PART
dropped (cannot fail), kept as a paragraph + δ = ±90° test; octant reported without pass/fail; 3.6°/union rule dropped
for per-variant band scoring. NEEDED from the paper crew: NuFIT 6.0 2D Δχ²(θ₂₃, δ) tables per variant, per-variant
Δχ²(wrong octant), NuFIT sin²θ₁₂ ±1σ, modular-model coupling counts (D10). brief-R2.md:11 still carries the
"3.9σ / 1.7σ" line. D7 gate + pre-registration running (calculator-5).

## R2 D7 `theta23-sum-rules` — gate PASSED (d8eed63, b92a987) except MS order-1 Eq 36 (Γ_δ definition being fetched)
TM1/TM2 (AR Eqs 15–16, 23–25; KL 3.34–3.39) to ≤ 1.4e-14; Petcov Eq 31 reproduced; μ–τ point inside TM1/TM2; MS order 2.
Adversary's hand numbers hold: TM1 θ₂₃ at best-fit δ = 32.78 / 34.40 / 48.39 / 45.92° (NO IC19 / NO IC24 / IO IC19 /
IO IC24) — TM1 is ~10° outside the window at both NO best fits; uniform-δ fraction in window 0.24 / 0.21 / 0.23 / 0.21
vs Haar 0.167. Scored question pre-registered, waiting on the NuFIT 2D Δχ²(θ₂₃, δ) grids. Reproduce item open (validator).
D12 gate next (calculator-5).

## R2 D7 scored (`theta23-sum-rules`, #42) — calculated on Valencia 2020 2D χ² (NOT NuFIT 6.0); reproduce #43, challenge #44
Gate 29 PASS (Valencia NO min 0.574 / δ/π 1.08 reproduced). Family-wise p (p × 10; < 0.05 "special"), all Valencia 2020:
θ₂₃(δ): TM1 IO 0.001, TM2 NO 0.038, Petcov IO 0.016/0.003/0.025/0.027 special; TM1 NO 0.19, TM2 IO 0.12, TM²/TM³ 0.35–0.43,
Petcov NO 0.13–0.22 not. θ₁₂(θ₁₃): TM1 0.007/0.003 special, TM2 0.46 not; QLC order 1 0.004 special, order 2 fails.
Calculator's caveats: the p test is weak — an exploratory (not pre-registered) control shows same-shape curves with other K
reach as good a score 13–14% of the time (TM2 NO, TM1 IO) and 52–68% elsewhere; Valencia NO θ₂₃ is 6° above NuFIT IC24, so
NuFIT verdicts may move; Valencia has no IC19/IC24 split, so the 4-cell score is a 2-cell analog. Not final.
## R2 D12 `theta23-littlest-seesaw` — gate PASSED (812da29, cbc2d6c)
Closed forms of 2307.13895 = diagonalisation (≤ 4.4e-13); published LS fits n = 3, 1+√6, 2.5 reproduced inside printed bands
from θ₁₃ and m₂²/m₃² (θ₂₃ 45.4 / 41.7 / 50.8° at NuFIT NO IC19 / IC24). The published fits do NOT use θ₂₃. 16 fits
pre-registered. NEEDED: 1D central ± 1σ for θ₁₂, θ₁₃, δ, Δm²₂₁, Δm²₃₁ per NuFIT variant.
MS order-1 Eq 36: Γ_δ = diag(1,1,e^{iδ}); constant term reproduces as ¼ sin²θ_C vs the paper's ½ (factor 2; MS's own 0.025
uses ½) — landed (96e0b44, 71cebbf).
## R2 D9 `theta23-anarchy` — gate PASSED (cab26e2)
dGM12 statistic: P3KS from three angles only (δ and Majorana phases marginalised, NO mass ratio, octant-blind). Reproduced
dGM03 64% (0.6373) and dGM12 44% (0.4437); NOT reproduced: dGM12 ">24% inside 3σ" (box min 0.2275). Scored, runnable part (25112ca):
p_H at NuFIT 6.0 best fits 0.410 / 0.427 / 0.412 / 0.419 (NO IC19 / NO IC24 / IO IC19 / IO IC24) — Haar is not disfavoured.
BF(reflection-centred vs Haar), Valencia 2020 2D χ² (not NuFIT 6.0), σ 0.5–10°: joint NO 0.44–1.29, IO 1.02–8.15 (δ-driven,
Valencia IO δ 288°); θ₂₃-only NO 0.59–3.53, IO 0.44–3.51. Pre-reg sentence 'BF → 1 at large σ' was wrong (corrected, noted).
3σ-box p_H pending; reproduce + challenge to follow. NEEDED: NuFIT 6.0 θ₁₂, θ₁₃ 3σ and σ(sin²θ₁₂).

## Update (lead)
- T4 disclosures landed (#46): x-scale deviation stated, 4.1° marked scale-dependent, PART B "not validated by a second route".
- D7 scored reproduced (#43, independent route, Valencia 2020): all 16 scores within 0.001, p within 1e-4, every special flag
  identical; TM2 NO marginal (0.039 bicubic; 0.031–0.046 over θ₁₃ 3σ). QLC order 2 lies outside the grid box (clamped).
  Challenge #44 running.
- D9 reproduced (#47, 40d0591, independent route): all numbers match; BF σ→∞ limit 0.636 NO / 0.647 IO (joint).
- D9 challenge saved: files/R2-D9-challenge.md (adversary-4, proceed with changes). Key: p_H is BLIND to θ₂₃ near 45° —
  exact θ₂₃ = 45° would score p ≈ 0.44 (more typical); the R2-relevant tail P_H(|s23² − ½| ≤ observed) = 2|s23² − ½| is
  0.122 / 0.059 / 0.126 / 0.101 (hand; NO IC19 / NO IC24 / IO IC19 / IO IC24) — proposed as a second registered trial or
  reported as information; verdict wording to say p_H cannot detect closeness to 45°; the Valencia BF source is an
  unregistered substitution for NuFIT.
AWAITING the manager's adoption rulings on: files/R1-T3b-challenge.md, files/R1-T4-challenge.md, files/R2-D9-challenge.md.
AWAITING inputs: NuFIT θ₁₂/θ₁₃ 3σ + σ(sin²θ₁₂) (D9 box, D7); per-variant 1D central ±1σ (D12 refits).
- Lead adopted all objections in the four open challenges (T3b, T4, D9, D7 — files/R2-D7-challenge.md saved) to keep the
  crew moving; edit items #49–#52 assigned. The manager can overrule any point; D9's θ₂₃ tail goes in as INFORMATION
  (post hoc), not a registered trial; D9's BF stays out of the verdict until a NuFIT likelihood exists; D7's special set is
  restated under the curve control + full multiplicity (adversary's reading: none special under the control; TM1 IO and
  Petcov GRA survive multiplicity on the registered p — to be verified by the run).
- Manager rulings on the four challenges received (lead's adoption stands, with precisions) and relayed to #49–#52.
  T4: η = 2(1 − √(1 − |u4|²))|u4⟩⟨u4| — rank one along u4, E-frame = P_E u4 = the Q_act frame already scored; this closes
  the 3+1 half of the η question (the seesaw rank > 1 half stays a question for Chazz). D4 fails (b) on either reading of
  H_e(4) (free x, or H_e ⊕ 0 via T0). NuFIT 6.0 inputs delivered (nufit6/, paper crew 2a25254; θ₁₃ and Δm² ±1σ still
  missing → D12 refits and the D9 3σ box wait).

## Status after the challenge edits (lead)
R1 lab work COMPLETE: T0, T1, T2, T3, T3b, T4 all FINAL; D5/D6 dropped. Every candidate fails (b). Canon disposition (register
paper v2 as a source; any flavor-alignment.md / EQUATIONS.md change) waits on Chazz's ruling — asked up.
R2:
- D7 (9a69bd5): under the curve control NO rule is special on θ₂₃(δ). Registered p × N at N = 27 × 2 (adversary's count;
  lead adopts it as the full count): only TM1 IO 0.005 and Petcov GRA 0.016 survive — registered-p only, special set empty
  on the control. Line (a) TM1 at NuFIT sin²θ₁₂ = 0.3075: p × 10 = 0.21, not special (pull +0.65σ with Valencia σ; NuFIT σ
  awaited). All on Valencia 2020 grids; no NO-row verdict leaves the record until a NuFIT rerun (NuFIT 2D grids not obtained).
- D9 (2cc7503): Haar not disfavoured on the dGM statistic (p = 0.41–0.43), which cannot detect closeness to 45° (exact 45°
  gives 0.439–0.443). Information: Haar probability of being this close to maximal = 0.122 / 0.059 / 0.125 / 0.101 (NO IC19 /
  NO IC24 / IO IC19 / IO IC24). BF out of the verdict (Valencia substitution); log-uniform-σ marginal BF joint NO 0.89 /
  IO 4.63 (information).
- D12 refits and the D9 3σ box wait on θ₁₃ and Δm² ±1σ. D10 deferred: nothing in D7/D9 is alive.

## R2 update (lead)
- D9 3σ box (68d1240, NuFIT 6.0 ranges): p_H over the box 0.353–0.488 in every variant/ordering — Haar not disfavoured
  anywhere; the maximum sits at θ₂₃ = 45° (same blindness). D9 is complete apart from a NuFIT-based BF (out of the verdict).
- D7 line (a) on NuFIT σ (θ₁₃ propagated): TM1 pull +0.84…+0.95σ, not special (× 54 = 1.09); TM2 pull +2.74…+2.82σ,
  inside 3σ; QLC order 1 χ² 8.9–12.7 (2 dof), × 54 = 0.019–0.027, flagged not special; QLC order 2 excluded (χ² > 1366).
- D12 scored refits running (calculator-5). Index rows for D7/D9 queued after it.
- D12 scored (9de0ebd, NuFIT 6.0, θ₂₃ removed from the χ², 2 dof; IO not fittable, χ² ~1e4): predicted θ₂₃ for n = 3 is
  45.2° / 44.4° (NO IC19 / IC24) and 1+√6 flipped 48.0° — inside both windows; n = 2.5 and 4 mostly outside. But the
  window-landing fits fit δ poorly (χ² 18.8–32.5 IC19, 5.5–11.9 IC24; n = 3's published solution gives δ = 271° vs data
  177°) and beat random vectors only weakly: p_min × 16 = 0.144 (IC19) / 0.080 (IC24) — not special. Reproduce #57 and
  challenge #58 queued.
- D12 reproduced (82019bf, independent route): fits, θ₂₃ predictions and bands match; p_min × 16 = 0.117 (IC19; capture
  0.144) / 0.080 (IC24). Validator note: among null models at least as good, 12–22% land θ₂₃ in the window (capture: 0 of
  ≤ 15). Challenge saved: files/R2-D12-challenge.md (adversary-4, 8 items, lead adopts all). Key: the δ χ² was a
  split-normal from ±1σ only; NuFIT's δ profile is non-Gaussian and n = 3's δ = 271° is INSIDE both NO 3σ ranges — so
  "not special" is not established. Rerun #59 (δ term from 1σ + 3σ, trial counts, conditional θ₂₃ null) + reproduce #60.
  If n = 3 then fits well and lands in every NO window, D12 is the strongest R2 candidate on fit quality.
- D12 rerun (d5e4610; δ χ² piecewise through NuFIT 1σ + 3σ): n = 3 now FITS WELL (χ² 3.6 / 3.2, NO IC19 / IC24) and
  lands θ₂₃ = 45.4° in both NO windows; 1+√6 flipped 48.3°; n = 2.5 and 4 do not. Trials: θ₂₃ N = 8 (η branches merged),
  fit 16, R2-wide 54. Fit-quality null: p_min × 8 = 0.029 / 0.035 (× 16 0.059 / 0.069; × 54 0.20 / 0.23). Conditional
  θ₂₃ null (models fitting at least as well): random vectors 5–10% land in the window (7–22 matched, small), CSD-plane
  (1, a, b) 36–47% (58–121 matched) — the CSD constraint carries NO θ₂₃ specialness beyond its plane. Reading: n = 3 is
  the best-fitting R2 candidate, but its near-maximal θ₂₃ is what that whole plane of models gives; (b) holds only as the
  CSD input itself (a chosen vacuum alignment). Reproduce #60 (validator-5).
- D12 rerun reproduced (117d760): fits 32/32, θ₂₃ to 0.005°, null B agrees. Correction: the conditional random-vector null
  is ~0.13–0.18 (20–65 matched; same under the old δ term), not 5–10%; the earlier 0-of-15 was small-number noise. Verdict
  stands: no θ₂₃ specialness of the CSD constraint. Record fix queued (calculator-5).

## R2 — where it stands (lead)
D7 sum rules: no rule special on θ₂₃(δ) under the curve control (θ₂₃ verdicts on Valencia 2020; NuFIT 2D grids not
obtained). D8 QLC: θ₂₃ input by ansatz; order 2 excluded, order 1 not special. D9 Haar: not disfavoured (p 0.35–0.49 over
the 3σ box) but blind to closeness to 45°; the Haar probability of being this close is 0.06–0.13 (information). D11: J is
octant-blind at all orders; δ = 270° allowed, 90° excluded. D12 Littlest Seesaw: n = 3 fits well and gives θ₂₃ ≈ 45.4°,
but models of its plane do so 36–47% of the time — no specialness beyond the chosen vacuum alignment. D10 (modular fixed
points) is deferred under the plan rule (only if D7/D9 show anything alive) — nothing is alive. QUESTION for the manager:
run D10 anyway, or close R2 on these verdicts?
