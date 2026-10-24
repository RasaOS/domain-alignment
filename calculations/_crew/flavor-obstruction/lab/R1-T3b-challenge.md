# R1-T3b challenge — adversary-4, item #30 (saved verbatim by the lead)

Write refused for my role this time: lead, please save verbatim to files/R1-T3b-challenge.md. Read: theta23-harmonic-frame/README.md (all), run-2026-10-23-t3b.txt:138-177, R1-plan.md:137-152, R1-T3-challenge.md. Python refused: arithmetic is by hand and labelled; (memory) citations unfetched.
---
Verdict: proceed with changes

Headline stands: D3b fails as a data-fixed theta23 mechanism on (b), stated before the run (README:99-103). The objections concern the numbers quoted after the verdict.

## 1. Look-elsewhere uses a uniform measure on [0,180] deg where theta_min never goes; LE 0.016 is understated about 4x to 18x
Evidence: README:135-136 defines LE as the fraction of [0,180] covered. Capture t3b.txt:145: r=3/2, NO IC19 d180, 1sig [7.795,7.844] (width 0.049), LE 0.016 = 59 x 0.049/180 (hand). theta_min lives in [0,43] (grid max 41.3-42.9, t3b.txt:162-176), and 360/d is dense there: spacing at d=46 is 0.174 / 0.166 deg (hand). Restricted to the support (d=9..60, 52 angles over 43 deg): about 52 x 0.049/43 = 0.059 > 0.05 (hand). Local rate at 7.8 deg about 0.049/0.17 = 0.29. The same r 3sig interval [7.102,7.846] (t3b.txt:143) contains 360/46, 360/47 and 360/48 together.
Path: recompute LE under theta_min own null distribution, or drop it; remove LE 0.016 from the verdict (README:15) and the R1 summary. The verdict direction is unchanged (stronger not-special).

## 2. The expected count of about 1.5 sums LE over the 11 hits only; the expected count sums over all 52 tests
Evidence: README:237-238 (sum 1.52 over the 11 hits) and README:256-257 (expected count about 1.5). Under the null the expected hits = sum of LE over all tests, hit or not; the capture prints LE only for hits (t3b.txt:141-146), so it cannot be read back. Taken literally, 11 observed vs 1.5 expected is a large excess, the opposite of the reading. It is an artifact of item 1, unstated. Also, one variant out of 52 misleads: every 1sig test is NO IC19, so no cross-variant replication is possible.
Path: print LE for every test, report the sum over all tests under the item-1 measure, rewrite README:256-258.

## 3. theta_min vs Haar F is the wrong null (admitted); the replacement, the within-grid percentile, re-reports T3 r*
Evidence: README:249-254 concedes F<0.05 for 100 pct. The percentile ranks r against other r on the same data, so it is not a data null. Order follows distance from r* (0.82 d0 / 1.22 d180, README:270): NO IC19 d0 (t3b.txt:139) 2/3 about 7, 1/2 about 15, 1/3 about 21, 3/2 about 22, 2 about 29, 3 about 34 deg, roughly monotone in |log(r/r*)| (hand; not exact). Percentile 0.083 for 2/3, 3/2 = nearness to r*, a unitarity identity per R1-T3-challenge item 1. The percentile also depends on counting measure over 1111 symmetric-residue r (same as T3-challenge item 4).
Path: a real null fixes r and draws the data frame from Haar; else label PART 3 as re-expressing r* (consistency check) and replace no label is special with no small-r label is below the 8th grid percentile under counting measure.

## 4. The rigorous joint result is the known residual-symmetry-fixes-one-column statement, uncited; the T3-challenge blast-radius ask was not met
Evidence: README:265-268 (M12=M23=0 iff nu2 is a Q-eigenvector, theta_joint = min arccos|U_a2|). Hermitian Q with nu2 as an eigenvector = generator of a residual Z2 fixing column 2 (King-Luhn 1301.1340 sec 3, memory). theta_joint = arccos(1/sqrt3) = 54.74 for every alpha iff TM2, which R2 D7 now tests (R2-inputs (2), AR Eq 10/14). R1-T3-challenge.md:30 asked T3b to state what direct models give (TBM, theta13=0 failure, generalized CP) before running; the record has only README:280-290, King-Luhn not cited.
Path: one paragraph naming it the residual-Z2 column statement plus the TM2 diagnostic; cross-link R2/D7. No rerun.

## 5. Pattern-angle rate 31/208 (0.149) has no null; generalized CP missing; real-delta scope repeats T3 item 3
Evidence: README:283-287. Targets 19.47, 31.72, 35.26, 45, 54.74 in [19,55]; negative-r 3sig intervals are 4-8.7 deg wide inside [31,43] (t3b.txt:139-157), so 31.72/35.26 land by width alone. No chance rate is computed, so 0.149 means nothing either way. Generalized CP / mu-tau reflection (delta=+-90, theta23=45; Feruglio-Hagedorn-Ziegler 2013, memory) is not mentioned and is unreachable in the real case (README:26-27, 274). IO (data delta 285/274) and NO IC24 (212) are scored at delta in {0,180}, 32-95 deg from data.
Path: compute the chance rate or drop 31/208; one line pointing generalized CP to T2 (theta23-majorana-phase); flag IO and NO IC24 rows as delta in {0,180} only.

## 6. Divisor angle names any 360/d with d<=60, not divisors of 360, and no context fixes the set
Evidence: hits at 360/46, /49, /50, /23, /13, /17, /25, /7 (t3b.txt:139-157), none divides 360. README:275 admits d is a choice. Under the projector-context rule (CLAUDE.md; calculations/README.md Projectors declare their context) the set has no theory content, and divisor will be read as D360 in a summary.
Path: rename to 360/d angle (d<=60) in the verdict and the R1 summary; if a theory set is wanted, declare N and use d|N.

## (b) honesty: no objection
Stated before the run (README:99-103), repeated (246-248); a canon R is scored once (273); the F flaw is self-reported (250-252).

## Blast radius
T3b README wording (line 15, 249-262, 280-290) and files/R1-report-up.md if it quotes LE 0.016, expected 1.5, no label is special, or 31/208. Captures untouched (items 1-2 need a new small run only if numbers are to be quoted). The paper crew if it drafts from the R1 summary. No canon.

## Assumptions
LE is meant as P(coincidence | null); if it is a crude coverage index, say so and do not compare it to 5 pct. The 52 1sig tests = 13 r x 2 delta x {theta_min, theta_joint}, NO IC19: inferred, not stated. Hand numbers unrun; memory citations unfetched.

## What would change the verdict
To proceed: items 1-6 addressed as above (wording plus at most one small LE rerun). To stop (D3b alive): only an answer from Chazz fixing R, scored once at data delta, inside all four windows; nothing here revives D3b.
