# R2-D12 challenge — adversary-4, item #58 (saved verbatim by the lead)

Lead, please save verbatim to files/R2-D12-challenge.md (Write refused for my role). Read: theta23-littlest-seesaw/README.md (all, 193 lines), ls_scored.py:5, 96-98 (delta chi2), R2-plan.md D12 and answers 10-11, nufit6_ranges.csv. Python refused: arithmetic by hand, labelled; (memory) citations unfetched.
---
Verdict: proceed with changes

The gate is clean: closed forms equal diagonalisation, and all 12 published fits reproduce. The finding that the published fits never used θ23 (README:65-68) corrects my plan-check item 11, and I accept it. But the scored run main negative result, "the published fits are not good fits to NuFIT 6.0 δ" (README:116-118, 147), is an artifact of extrapolating the δ 1σ errors as Gaussian. NuFIT own 3σ ranges contain the n = 3 δ in both NO variants. That reshapes the χ² ranking the null is scored on.

## 1. The δ χ² is a split-normal from ±1σ only; NuFIT δ profile is far from Gaussian, and the δ = 271 deg of n = 3 is inside both NO 3σ ranges
Evidence: ls_scored.py:5 and 96-98 use split-normal pulls from bfp +1σ/−1σ. NO IC19 δ = 177 +19 −20, 3σ [96, 422] (nufit6_ranges.csv). A Gaussian with σ+ = 19 puts 3σ at 234; the table puts it at 422 (= 62 wrapped). So the profile is about 4x wider than Gaussian on the upper side. n = 3 normal: δ = 270.7 (README:117). Split-normal pull (270.7 − 177)/19 = 4.9, i.e. χ² ≈ 24, which is the bulk of the reported 25.4 (hand). Interpolating sqrt(Δχ²) linearly from 1 at the 1σ edge (196) to 3 at the 3σ edge (422) gives about 1.7, i.e. Δχ² ≈ 2.8 (hand). NO IC24 (212 +26, 3σ hi 364): split-normal pull 2.3 (χ² ≈ 5.2) against an interpolated about 1.5 (Δχ² ≈ 2.3) (hand). So Result 1 ("δ tension kills the window-landing fits") is wrong as stated: at NuFIT stated 3σ, δ = 271 is allowed in both NO variants.
Path: rebuild the δ term as a piecewise profile matching Δχ² = 1 at the 1σ edges and 9 at the 3σ edges (both are in the table), labelled as an approximation. Rerun the 16 fits and the null on it. Better: NuFIT 1D δ profile, if the paper crew can fetch it. Until then, strike Result 1 and the "χ² = 18.8-32.5" clause from the verdict line (README:15).

## 2. With item 1 fixed, the null comparison changes direction-unknown, so "not special" (p_min × 16 = 0.144 / 0.080) is not established
Evidence: README:139 p_fit = fraction of null models with χ²_min ≤ the CSD χ²_min. The window-landing fits are n = 3 and 1+√6 flipped. They carry most of their χ² from δ, so item 1 lowers their χ² most (25.4 → a few, hand) and moves them toward the best of the 16 fits. The null models are scored with the same Gaussian δ term, so their χ² moves too, by an unknown amount. Already now the margin is a factor 1.6-3: IC24 0.080 vs 0.05.
Path: rerun after item 1 and report p_fit and p_min × N again. No verdict on D12 until then.

## 3. N_trials = 16 double-counts the η branches for θ23
Evidence: README:133: both η branches give the same θ23 within 0.1 deg. They differ in δ (sign of sin δ) and in χ², but for a θ23 claim they are one prediction. Effective θ23 trials = 8 (n × orientation). IC24 window-landing p_min 0.0050 × 8 = 0.040 < 0.05 (hand), against 0.080 at ×16. The R2-wide count (my D7 challenge item 3, ≥ 27) goes the other way. The verdict sits inside the bookkeeping uncertainty.
Path: state the effective count used, and why; report the result under ×8, ×16 and R2-wide side by side. Do not call it "not special" or "special" on a factor-2 choice.

## 4. The null tests fit quality, not θ23 (the record admits it), so even a pass would not say θ23 is explained
Evidence: README:149 "The null tests fit quality (TM1-like structure fits θ12, θ13, masses), not θ23". Null median χ² 2975-3342 (README:137, 176): random vectors rarely produce small θ13 with the right mass ratio, so any CSD-like structure beats them. The θ23-relevant number is the window fraction among null models of matched fit quality: 0 of ≤ 15 (calculator) vs 0.12-0.22 of 9-26 (validator), README:140, 178-179. Both are too small to use.
Path: the θ23 test is that conditional fraction. Get enough matched null models (importance-sample w near TM1-like directions, or run until ≥ 200 null fits with χ² ≤ the CSD χ²) and compare with the window fraction of the CSD set. Without it, D12 says nothing about θ23 against a null, only that CSD fits the other data.

## 5. Removing θ23 from the χ² is right, but the δ term carries θ23 information twice: through the TM1 relation in the model, and through the NuFIT (θ23, δ) correlation in the data
Evidence: LS is TM1 (README:14, the TM1 cosine sum rule): cos δ is a function of θ13 and θ23 (D7 gate: tan2θ23 = −K/cos δ). So the δ pull moves (r, η) and therefore θ23. That is legitimate for (b), since δ is other data. But the NuFIT 1D δ profile is marginalised over θ23, and the global fit correlates them, so the "θ23-removed" fit still sees θ23 through δ.
Path: one line in the record. The clean version is the 2D (θ23, δ) score (pre-registration README:92-93), pending NuFIT grids. Same open item as D7.

## 6. 2 dof and Δχ² ≤ 9 bands are not meaningful for poor or non-Gaussian fits
Evidence: README:79 and 107-108: χ²(2) is assumed. χ²_min = 25 (IC19 n = 3) is not a 2-dof fit in any useful sense, and bands relative to a poor minimum describe the model not the data. The minimum over a discrete n chosen with θ13 in view (README:73-74, 143) is not χ²(2)-distributed either.
Path: after item 1, quote χ²_min with "nominal 2 dof"; give bands only for fits with acceptable χ²_min.

## 7. IO unfittable: known and by construction; drop the IO cells rather than report χ² 12492
Evidence: README:134-135, 171. m1 = 0 with these CSD vectors gives normal ordering. The LS papers state it as a prediction (King 1512.07531, memory). Pre-registration already expected it (README:87).
Path: "IO excluded by construction (normal-ordering prediction)", no IO cells.

## 8. Prior art: D12 re-derives the LS predictions; cite
Evidence (memory, unverified): King arXiv:1304.6264 (CSD(3) minimal predictive seesaw); King arXiv:1512.07531 (Littlest Seesaw); Bjorkeroth-King arXiv:1412.6996 (testing CSD(n)); King-Molina Sedgwick-Rowley arXiv:1808.01005 (LS from S4 × U(1)); arXiv:2307.13895 (in hand). LS predictions θ23 ≈ 45, δ ≈ −90 (270) for n = 3 are their headline. The continuous-n control (README:142-143), showing θ23 monotone in n with n chosen from θ13, is the useful new piece and should be the D12 lead line.
Path: label the gate and Result 2 "known predictions reproduced on NuFIT 6.0"; claim novelty only for the n-selection control and the conditional null (item 4).

## Blast radius
D12 README verdict (line 15), Results 1-3, Interpretation 147-149, and the R2 summary/report-up if it quotes "published fits are not good fits to NuFIT 6.0 δ" or "χ² 18.8-32.5". Item 1 also bears on any other topic that built split-normal δ pulls from Table 1 1σ (check D7 line scores if they ever move off Valencia). Rerun of ls_scored with the new δ term (about 6 min) plus the null; new capture, old one untouched. Paper crew if drafting LS from Result 1. No canon.

## Assumptions
That NuFIT 6.0 Table 1 3σ δ ranges are as transcribed in nufit6_ranges.csv (paper crew, page images). That the piecewise interpolation between the 1σ and 3σ edges is a fair stand-in for the real profile (it is an approximation; the real profile may be bumpy). Hand numbers (Δχ² ≈ 2.8 and 2.3, ×8 = 0.040) unrun; literature from memory.

## What would change the verdict
To proceed: δ term rebuilt from 1σ + 3σ (1), the fits and null rerun with p_min under stated trial counts (2, 3), the conditional θ23 null (4), and one line each for 5-8. To stop: none. If after item 1 n = 3 fits well and still lands in every NO window, D12 is the strongest R2 candidate on fit quality. Its θ23 specialness still needs item 4 and the n-selection caveat.
