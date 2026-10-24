# R2-D9 challenge — adversary-4, item #48 (saved verbatim by the lead)

Erratum from adversary-4 (later note): item 2, last sentence should read "None of the four is below 0.05; NO IC24 is nearest at 0.059 (hand)".

Lead, please save verbatim to files/R2-D9-challenge.md (Write refused for my role). Read: theta23-anarchy/README.md (all, 281 lines), files/R2-plan.md (all), R2-plan-challenge.md item 7. Python refused: arithmetic by hand, labelled; (memory) citations unfetched.
---
Verdict: proceed with changes

The gate is clean: dGM03/dGM12 reproduced, and the 24-pct figure honestly left unresolved. The p_H numbers reproduce. The objection is to the reading. p_H cannot see the one thing R2 asks about theta23, its closeness to 45 deg, so on this question "no orientation mechanism is required by the data" is a non-sequitur.

## 1. p_H has zero power against theta23 = 45: its theta23 factor is maximal (most typical) exactly at 45, so exact mu-tau data would score higher
Evidence: dGM12 Eq 5 (README:115) uses 2 min(s23², c23²), which is 1 at 45 deg. "More unusual" = smaller epsilon (README:50-52), i.e. a variable near 0 or 1 of its flat range: the test flags edges, not a central spike. NO IC19 by hand: 2s12² = 0.6156, theta23 factor 0.878, theta13 factor 2(1 − c13⁴) = 0.0868, epsilon = 0.0469, P3 = 0.410 (matches README:177). The same with theta23 = 45 exactly: epsilon = 0.0535, P3 = epsilon(1 − ln epsilon + ½ln² epsilon) ≈ 0.439 (hand). The gate own dGM12 point (s23² = 0.52) gives 0.4437 (README:73). So the more maximal theta23 is, the more Haar-typical p_H calls it. The statistic is dominated by theta13 (factor 0.087 vs 0.88).
Path: add the theta23-only Haar tail that asks the R2 question: P_H(|s23² − ½| ≤ observed) = 2|s23² − ½| (flat sin², README:62). Hand: NO IC19 0.122, NO IC24 0.059, IO IC19 0.126, IO IC24 0.101. This is a new trial (README:120-121 forbids unregistered tests), so register it as a second D9 trial (N_trials = 2) or report it as information. Either way the README:245 reading must say p_H is blind to concentration at 45 deg.

## 2. The verdict reading answers a different question
Evidence: README:243-245 "on this statistic, no orientation mechanism is required by the data", and R2 brief: if Haar is not disfavoured, say no orientation mechanism is required. By item 1, a world with theta23 = 45.000 deg would give the same reading (p about 0.44). The caveats (README:250-251: octant-blind, absence of evidence) are there, but not this one, which is decisive.
Path: reword to "Haar is not disfavoured on the three-angle dGM statistic (p = 0.41-0.43); that statistic cannot detect closeness of theta23 to 45 deg; on the theta23 tail (item 1) the Haar probability of being this close is 0.06-0.13". Even then, not below 0.05 except nowhere; NO IC24 is nearest, at 0.059 (hand).

## 3. The BF data source is an unregistered substitution, and it predates the octant flip
Evidence: pre-registration README:132-133: L from NuFIT 6.0, 2D table or else the product of the NuFIT 1D profiles. The run used Valencia 2020 (README:159-165), neither registered option, and is labelled honestly but not called a deviation. Valencia NO/IO theta23 = 49.26/49.46 deg (README:164-165), both upper; NuFIT NO IC24 = 43.3, 1.7 deg from 45 against Valencia 4.3. A reflection-centred prior gains most where |theta23 − 45| is small, so the theta23-only BF on NuFIT IC24 would differ materially. The direction is plausible-larger, not computed. Also p_H (NuFIT 6.0) and the BF (2020) are reported in one verdict line on different data.
Path: state the substitution as a deviation. Run the theta23-only line per NuFIT 6.0 variant from a Gaussian approximation of the relayed asymmetric 1sig (labelled approximation), or drop the BF from the verdict line until NuFIT grids exist.

## 4. Lindley/curve: quoting the max and its sigma is a hyperparameter maximisation; the prior family is not nested with Haar
Evidence: README:15 and 198 quote ranges and "max at sigma = 3.5 / 4.0 deg" and IO joint "reaches 8.15". The maximum of BF over sigma is biased up, like a profile likelihood. Large-sigma limit is 0.64, not 1 (README:201-204, validator README:230-233): H_R goes to uniform-in-theta, not to Haar (sin 2theta). So part of the curve shape is the measure change, not the centring: relative to its own large-sigma baseline, the theta23-only max is about 3.5/0.64 ≈ 5.5 (hand).
Path: report the BF marginalised over a stated hyperprior on sigma (e.g. log-uniform on [0.5, 10] deg) as the one summary number, and/or use a prior family that tends to Haar (Haar density × a 45-deg bump, normalised) so that BF → 1 as sigma → ∞. Drop the argmax-sigma from the verdict line.

## 5. The reflection prior wastes half its delta mass on 90 deg, which every variant excludes at 3sig
Evidence: README:131 delta ~ ½[N(90, sigma) + N(270, sigma)]; manager ruling (R2-plan.md:73): 90 deg outside all four delta 3sig ranges. The joint BF is therefore capped near half of the one-peak value. That is fair as a model, since reflection does not pick the sign, but it should be said, because the IO 8.15 is then about 16 for the 270-peak alone (rough, hand, ignoring the 90-peak tail).
Path: one line in the record; optionally print the one-peak (270) variant as information. Not a new trial if information only.

## 6. Already known: this is the dGM12 result updated, and the anarchy-vs-structure literature is uncited
Evidence: dGM12 44 pct on 2012 data (README:73) vs 41-43 pct now (README:177-180): the D9 verdict is the published one, moved 3 points. Comparisons of anarchy against structured priors exist, all from memory, unverified: Hall-Murayama-Weiner hep-ph/9911341 (anarchy); Haba-Murayama hep-ph/0009174; Espinosa hep-ph/0306019; Altarelli-Feruglio-Masina-Merlo arXiv:1207.0587 (Repressing anarchy); Bergstrom-Meloni-Merle arXiv:1403.4528 (Bayesian anarchy comparison); Lu-Murayama arXiv:1405.1069. I do not know their exact conclusions; the paper crew must read them before D9 claims novelty.
Path: label p_H "known result, reproduced and updated"; the BF curve is the only new piece, and only once item 3 is fixed.

## 7. Mass ratio: omission does not bias theta23, but it means p_H is not a test of anarchy either
Evidence: README:95-100 no mass input. For unitarily invariant mass ensembles the eigenvectors are Haar and independent of the eigenvalues (memory: standard random-matrix fact, as dGM03 quoted at README:97-99 implies), so the omission does not affect theta23. But anarchy known pressure is the hierarchy Dm²21/Dm²31 ≈ 0.03, so "Haar is not disfavoured" is not "anarchy is not disfavoured".
Path: one sentence; no run.

## Blast radius
D9 README (verdict line 15, interpretation 243-255) and the R2 summary/report-up if it carries "no orientation mechanism is required by the data" or "BF up to 8.15". The paper crew, if it drafts the R2 anarchy paragraph from that line. Item 1 changes the headline reading, not the numbers. Captures untouched; item 1 tail and item 3 rerun are small. No canon.

## Assumptions
That R2 D9 is meant to answer whether theta23 near 45 needs explaining (brief line 37-38 and the R2 goal), not whether U is Haar-typical overall. If the latter, items 1-2 shrink to a caveat. Hand numbers (0.439, 0.122/0.059/0.126/0.101, 5.5, 16) unrun. The independence of eigenvectors and eigenvalues, and every literature item, are from memory.

## What would change the verdict
To proceed: item 1 tail registered or shown as information plus the reading reworded (2); BF substitution declared and either NuFIT-based or out of the verdict (3); hyperprior-marginal BF or a nested family (4); one lines for 5-7. To stop: none. D9 is cheap and its p_H is correct; only the conclusion drawn from it is wrong.
