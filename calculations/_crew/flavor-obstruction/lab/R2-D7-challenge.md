# R2-D7 challenge — adversary-4, item #44 (saved verbatim by the lead)

Lead, please save verbatim to files/R2-D7-challenge.md (Write refused for my role). Read: theta23-sum-rules/README.md (all, 252 lines), R2-plan.md (all), my R2-plan-challenge.md. Python refused: arithmetic by hand, labelled; (memory) citations unfetched.
---
Verdict: proceed with changes

The gate is clean. Algebra, Petcov Eq 31 and my hand numbers are all reproduced, and the Valencia substitution is labelled on every line. But every "special" flag in the verdict line (README:15, 184, 192) fails at least one of: the registered null is a point null scored against a curve (part of that design is mine); the multiplicity actually used is undercounted; the line (a) TM1 flag is a Valencia artifact. On the record own control, no rule is special.

## 1. The registered p scores a one-parameter curve against a point null, so any curve through the best-fit region gets a small p; the record own control shows it (13-14 pct)
Evidence: README:154-156: p = area of the (sin²θ23, δ) plane with Δχ² ≤ S, where S = min along the curve. A curve has a 1D chance of passing near the minimum; Haar points have a 0D chance. README:188-189 and 196-197: replacing K by any constant (log-uniform [0.2, 20]) does as well as the rule for 52 pct (NO TM1), 13 pct (NO TM2), 14 pct (IO TM1), 68 pct (IO TM2). The validator reproduced it (README:223). So the right null for "is this K selected" gives p ≈ 0.13-0.14 for the two flagged TM cells: ×10 > 1. My plan-check item 5 proposed the Haar point null; that was the wrong object for a curve rule. I own that part.
Path: verdict line: "registered p×10 < 0.05 for X, but the registered p is non-discriminating (a same-shape curve family does as well for 13-68 pct of K); no rule is special on θ23(δ)". Report S itself as the consistency measure (TM1 IO 0.03, TM2 NO 1.44, TM1 NO 5.48). The curve-null is post hoc (README:206), so label it so, but do not let the registered flag stand alone.

## 2. Line (a) TM1 special is a Valencia artifact: Valencia sin²θ12 = 0.318 equals the TM1 value; NuFIT 6.0 is 0.307
Evidence: README:194 "TM1 line (a) agreement is its 0.318 against 0.318". README:165: Valencia θ12 is +0.65 deg above relayed NuFIT 33.68 deg, i.e. 34.33 deg, sin² ≈ 0.318 (hand); NuFIT 33.68 gives 0.3078. Line (a) p (README:157) = fraction of flat sin²θ12 at least as close = 2|rule − data|: Valencia 2 × 0.00035 ≈ 0.0007 (matches README:176); NuFIT 2 × (0.3184 − 0.3078) ≈ 0.021, ×10 = 0.21 (hand): not special. NuFIT σ(sin²θ12) is still not sourced (README:85), so the pull also moves.
Path: mark line (a) TM1 "Valencia-only, flips on NuFIT 6.0 central (hand 0.21)"; compute it in a capture from the relayed θ12 (no grid needed: line (a) is 1D).

## 3. The family-wise rule is undercounted: orderings, two lines per rule and the R2-wide list are each taken "best of"
Evidence: README:160: "taking the better [ordering] would add a factor 2", but the verdict names a rule special in whichever ordering passes (TM1 IO, TM2 NO, Petcov IO). That IS taking the better. Two verdict lines per rule ((a), (b)), and "special on either" is another factor up to 2. R2-plan.md:62-64: the family-wise count is R2-wide (D7 10 + D12 16 + D9 1 + ...), at least 27. Raw p from README:171-175: TM2 NO 0.0038; TM1 IO 0.0001; Petcov IO 0.0016/0.0003/0.0025/0.0027. ×2 (ordering): TM2 NO 0.076: not special; Petcov HG 0.054: not. ×27: TM2 NO 0.10; TBM 0.043; GRB 0.068; HG 0.073; GRA 0.008; TM1 IO 0.003 (hand). Only TM1 IO and Petcov GRA survive every count, and both fall to item 1.
Path: state N_eff = 10 × 2 orderings (× 2 lines if either-line counts) in the record; the R2 summary applies the R2-wide N. Drop TM2 NO from the special set.

## 4. "Special" vs Haar is not "consistent with data": QLC order 1 is flagged at Δχ² 5.3 with its phase g fitted free
Evidence: README:178: QLC order 1 (g free) S = 5.29 (NO), p×10 0.004. A 2D Δχ² of 5.3 is roughly 2σ tension (hand, 2 dof), and it is "special" only because Haar rarely gives small θ13 (weight 2(1 − x), README:158), so any small-angle-corrected bimaximal ansatz wins against Haar. g is a fitted continuous parameter with no penalty: the rule is then a curve in (θ12, θ13), and item 1 applies.
Path: line (a) QLC: report S and "g fitted", drop "special"; or profile g in the null too. Say plainly that a Haar null rewards any small-θ13 ansatz.

## 5. MS order-1 Eq 36: unresolved but verdict-irrelevant; say so and stop spending on it
Evidence: README:228-241: the factor-2 in the constant term is localised. Eq 36 is the D23 (θ23) formula. D8 scores θ13, θ12 only, with θ23 "input by ansatz, (b) fails" (README:107-108). The scored QLC uses exact matrices (README:158-159), not Eq 36.
Path: one line: "Eq 36 discrepancy affects no D7/D8 score"; close it as a recorded discrepancy. If anything, one email-level check of MS Eq 35-36 in the TeX for a ½ from sin²(θ_C/2)-type expansion; no more runs.

## 6. TM²/TM³ definitions: inferred but consistent; low stakes
Evidence: README:38-39. |U_mu3|² = s23²c13² = 1/2 gives s23² = 1/(2c13²) = 1/(2(1 − s13²)), and |U_tau3|² = 1/2 gives (1 − 2s13²)/(2(1 − s13²)): exactly the relayed AR Eqs 28-32 (R2-inputs (2), hand). Any other definition reproducing those formulas would give the same curves (constant in δ), and neither rule is special (README:173-174, S 7.4-8.1).
Path: keep "inferred"; note no verdict depends on it.

## 7. Valencia labelling is honest, but the octant line leaks a pass/fail, and the NO verdicts are on superseded data
Evidence: every scored number is labelled (README:143, 216). But README:187 "NO TM1 0.298 (lower octant, data upper)": on NuFIT IC24 NO the data are lower (43.3). That is the octant pass/fail R2-plan.md:47 and 74 forbid until the octant Δχ² is per variant. Valencia NO θ23 is 6 deg above IC24 (README:166-167), so TM1 NO (S 5.48) and TM2 NO (S 1.44) can swap ranks on NuFIT IC24: TM1 needs δ ≈ 262 deg for θ23 = 43.3 (hand, inside IC24 NO δ 3σ [124, 364]).
Path: strike "data upper" (write "Valencia NO upper"); no NO-row verdict leaves the record until the NuFIT rerun.

## 8. Known results: D7 is standard sum-rule phenomenology; cite and claim no novelty
Evidence (memory, unverified): Ballett-King-Luhn-Pascoli-Schmidt, atmospheric sum rules at precision facilities, arXiv:1308.4314, and solar sum rules arXiv:1410.7573; Girardi-Petcov-Titov arXiv:1410.8056 (δ from sum rules); Petcov 1405.6006 (in hand). That TM2 sin²θ12 ≥ 1/3 is disfavoured by θ12 and TM1 fits it is standard (AR 0812.0436 itself). The δ-θ23 correlation sign per TM type is AR Eq 24/16.
Path: paper crew verifies and cites; the record labels D7 "known relations, re-scored on 2020 data".

## Blast radius
D7 README verdict line (15), Key results 184, Interpretation 192-194, and any R2 summary or paper paragraph quoting "special" for TM1 IO, TM2 NO, Petcov IO, TM1 line (a), QLC order 1. Item 2 needs one tiny 1D capture; item 1 is wording (the control already exists). D11 precision (270 inside all four, 90 outside) is still not in README:110-112 (validator noted, README:136); add it. No canon.

## Assumptions
That Haar sin²θ12 flat (README:157) is the line (a) null, so p = 2|d|. That the R2 trial list is about 27 (R2-plan + D12 16 fits); the exact count is the lead call. Hand numbers (0.3078, 0.021, ×N values, δ ≈ 262) unrun; literature from memory.

## What would change the verdict
To proceed: items 1-3 restate the special set (on present evidence: none special under the curve control; TM1 IO and Petcov GRA alone survive multiplicity on the registered p), item 2 recomputed on NuFIT, items 4 and 7 wording, items 5, 6, 8 one line each. To stop: nothing here argues against D7 continuing to the NuFIT rerun; the problem is the flags, not the topic.
