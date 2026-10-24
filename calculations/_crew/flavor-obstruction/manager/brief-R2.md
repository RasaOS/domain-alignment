# R2 — Open mandate (Chazz, 2026-10-23): "forget alignment, nothing has to be used; what can you come up with?"

Goal: find what fixes the orientation of the near-degenerate nu2-nu3 pair (theta23), by any route.
The no-go (R1) showed nothing built from (H_e, H_nu), nor extra flavor dimensions, supplies it. R2 tests
sources of orientation that are OTHER DATA or INPUT-FREE, plus the hypothesis that there is nothing to explain.
Same lab contract: gate (reproduce the known result) -> pre-registered question with null and refutation ->
validator -> adversary. Criteria (a)-(e) as in R1-plan, but (b) now reads "oriented by data other than theta23
OR by no continuous input at all".

Fact to state first (paper crew, one paragraph with the NuFIT 6.0 table): the two NuFIT variants disagree on the
octant (IC19 48.5 +0.7/-0.9; IC24 43.3 +1.0/-0.8). CORRECTED 2026-10-23: every published 3-sigma window contains
45 deg, so no sigma-exclusion of 45 may be quoted; the established fact is 'near-maximal' (best fits within 3.6 deg of 45,
3-sigma inside [41.0, 50.6]), and near-maximal is the Haar base rate (~17%), not a discriminator. The octant is variant-
and ordering-dependent and has no pass/fail until the per-variant octant Delta chi^2 is in a capture (R2-adversary.md). Every candidate is scored on
both: does it give near-maximal, and which octant does it pick.

## D7 Residual-symmetry sum rules (lab, first - closed form)
Gate: reproduce the TM1, TM2 and mu-tau-reflection sum rules from the literature (e.g. TM1: sin^2 theta12 =
(1 - 3 sin^2 theta13)/(3 cos^2 theta13); cos delta = -(1 - 5 sin^2 theta13) cot 2theta23 / (2 sqrt2 sin theta13
sqrt(1 - 3 sin^2 theta13)); TM2 analogues; also the general "theta23 - 45 ~ theta13 cos delta" first-order rules)
against their source papers (Albright-Rodejohann 2008; King's reviews; Petcov-type sum rules) - the paper crew
fetches the exact forms with URLs. Question: with theta13 and delta at NuFIT 6.0 (central + 3-sigma delta ranges,
all four variants), what theta23 does each rule give, which octant, and is it inside the theta23 3-sigma window?
Null: the theta23 window is ~10 deg wide at 3-sigma; a rule that lands anywhere near 45 lands inside - so score
the joint prediction (theta12 too, where the rule fixes it; TM1 gives sin^2 theta12 ~ 0.318 vs data 0.307) and
the delta-octant correlation sign. (b) passes by construction; the test is (e): is the prediction sharp and right.

## D8 Quark-lepton complementarity (lab, second - closed form)
Gate: reproduce Minakata-Smirnov 2004 / Raidal 2004: U_PMNS = U_bimax V_CKM^dagger (and the other order),
theta12 + theta_C ~ 45, theta23 + theta23^CKM ~ 45; CKM inputs from PDG (paper crew fetches, with URLs).
Question: exact theta23 (and theta12, theta13, delta) from each composition order and each phase convention,
vs NuFIT; which octant each order picks; whether any order gets theta13 right (the known QLC weakness).
Null: random SO(3)/U(3) "correction" matrices with the CKM's angle sizes - what fraction lands in the window.

## D9 Haar typicality / anarchy (lab, third - statistics)
Gate: reproduce de Gouvea-Murayama (hep-ph/0301050; arXiv:1204.1249) - the Haar measure on U(3) induces
flat distributions in sin^2 theta12, cos^4 theta13, sin^2 theta23 and delta; their KS p-value for the data.
Question: with NuFIT 6.0, the p-value of the measured (theta12, theta13, theta23, delta) under Haar, and a
Bayes factor Haar vs a mu-tau-reflection-centred prior (width from the D2 breaking size). If Haar is not
disfavoured, the verdict is "no orientation mechanism is required by the data" - say it plainly.

## D10 Modular symmetry at fixed points (lab, fourth - heavier)
Gate: reproduce one published A4 modular model's best fit (Feruglio 2017 arXiv:1706.08749 example; or
Novichkov-Penedo-Petcov-Titov 2019) - the level-3 weight-2 forms Y_i(tau) in terms of eta functions, the mass
matrices, the fitted angles at the published tau. Question: at the three fixed points tau = i, omega, i*infinity
(residual Z2, Z3, Z3^T; NO continuous input) what angles the model gives; does any give near-maximal theta23 and
right theta12, theta13; which octant. Null: the angle distribution over random tau in the fundamental domain.

## D11 Extremum principle (paper theorist + lab, cheap)
Statement: J = s12 c12 s13 c13^2 s23 c23 sin delta is extremal in theta23 at exactly 45 and in delta at +-90, so
"maximal CP violation" yields the mu-tau-reflection pattern without a symmetry. Question: second-order - with
theta12, theta13 at data, what deviation of theta23 from 45 does a maximal-J principle allow once delta is at its
data value rather than -90 (none at first order: show it), and whether any other natural invariant (the two
Jarlskog-type invariants, Tr-based CP-even ones) is extremal at the data point. Score against the null of random
points.

Order: D7, D8 (closed form, hours), D9, D11, then D10. T3b finishes; T4 PART A only (exact), then stop R1's
remaining D5/D6 unless something above points at them. Paper crew: fetch the exact sum-rule forms, CKM inputs,
and the modular-model references with URLs first (one literature item), then draft R2's section as results land.
Everything numbers-first; no narrative. Report up per verdict.

## D12 Littlest Seesaw / CSD(n) family (added 2026-10-23 after Chazz's literature ask)
The sharpest known theta23 prediction class: two right-handed neutrinos with constrained sequential dominance
(CSD(n)); predictions sin^2 theta23 ~ 0.451-0.544 by variant, TM1 sum rules built in (sin^2 theta12 ~ 0.318),
delta correlated. Gate: reproduce the published best fit (2307.13895; 1906.11414) from the two input vectors.
Question: which variants land in all four NuFIT 6.0 windows jointly (theta12, theta13, theta23, delta, Dm^2 ratio);
free parameters vs observables counted; octant per variant; null = the same mass-matrix form with random vectors.
