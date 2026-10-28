Verdict: proceed with changes

Item #17 (review stage). I attacked the A4 result in calculations/axiom-a4-emergent-n/ (README.md,
a4_families.py, run-2026-10-27b.txt, run-2026-10-27-analyze-b.txt) and files/R3-derivation.md, against the source
text Flavor/research-development/flavor/v2/360-axioms.txt:1-119. Tags: [data] is read off a capture or file,
[derived] is my own arithmetic. Nothing was run.

## Per-claim verdicts

| claim | verdict | why |
|---|---|---|
| (1) D0/D+/Dℤ_N change 0 of 144 families, so divisor closure never fixes N | **stands, for all N** | It is a theorem (L5), not just a scan to 400. L5's stated reason is wrong, but its conclusion holds (objection 5). The coordinate solver decides with exact integer and polynomial arithmetic, so there is no precision risk here. |
| (2) N is fixed by site count, parity and A6; 360 is never minimal or singled out except by DivGap | **qualified** | True for the readings computed. "Under every Fourier reading" (README:159) overclaims: the reading set omits A2's PSD condition (which the source's own Proposition includes) and the complex-k̃ Dv reading (objection 1). DivGap stands as non-text, and it is weaker than presented (objection 6). |
| (3) Dv acts as a degrees-of-freedom threshold m(N) ≥ t and raises minima | **qualified** | "Raises minima" stands as data. "Threshold, exact in 37/48" is inflated: 24 of the 48 readings have families ⊆ {9}, where any t fits. Among the 24 non-trivial readings the law is exact in 13 and has exceptions in 11, with t refitted per reading (objection 3). Dv infeasibility also rests on an unproved 1e-40 threshold (objection 2). |
| (4) All 37 predicted readings match at every N ≤ 400 | **qualified** | The count is correct (analyze-b:105). But 24 of the 37 are one-point checks at N = 9 (analyze-b:57-72, 89-96), so only 13 test a family across N. The vacuous-label issue is **not** contained: R3-derivation.md:216 still cites the vacuous label from the superseded run (objection 4). |

## 1. The reading set omits two readings the source text supports; one of them can bite exactly where Dv pins κ

Evidence [data]:
- 360-axioms.txt:119 says the Proposition is "N = 360, d⋆ = 7 under A1–A4 + A6", so **A2 is part of the claim**.
- A2 (l.40-43) requires K ⪰ 0 (K positive semidefinite). README:173 and R3 G8 (R3-derivation.md:248) say PSD was
  "not imposed or checked".

Where PSD can bite [derived]:
- In the no-rule families κ (kappa) is free, so A2 only trims the κ range. The path kernel κ^{|i−j|} (the
  Kac–Murdock–Szegő matrix) is positive definite for all κ in (0, 1), so small κ always survives.
- In Dv, mp_roots_consistent (a4_families.py:496-522) can return a **finite set of κ roots**. A κ pinned to a root can
  fail PSD, and then that N leaves the family.
- So A2 can change Dv families: the rule with teeth, and the rule that carries claim 3.

The second omission:
- The text has k̃ : {0, …, N−1} → ℂ, complex-valued (l.57).
- The spectral solver is real: cos plus sin with real α, β (README:80).
- With real k̃, the support must be symmetric under n ↦ N − n. That is why Dv is defined as {0} ∪ ±Div(N): plus or
  minus the divisors, with the mirror added.
- The literal complex reading, "support ⊆ {0} ∪ Div(N)" with no mirror, is a different constraint set. It is
  neither a subset nor a superset of the computed one, and it was not computed.
- The A3 permutation group G is unspecified in the text, so I do not count it.

Fix (cheap):
- Add A2 as a post-filter on every Dv-feasible (N, d*, κ-root) entry: an eigenvalue check on the 9×9 restricted K.
- Run the complex no-mirror Dv variant for N ≤ 400, or state both as open in the README's "do not show" list.
- Change README:159 "every Fourier reading" to "every computed reading".

## 2. The 80-digit / 1e-40 decision is not proved enough, and G-j is not precision-independent

Evidence [data]:
- The margin claim "genuine small quantities stay above ~1e-26" appears only as a code comment
  (a4_families.py:481-482). No capture logs the smallest genuine nonzero or the largest noise per decision. I grepped
  run-2026-10-27b.txt and found no such line.
- G-j's "independent" reference mp_full_decide (a4_families.py:641-683) uses the **same** MP_ZERO = 1e-40 at the
  **same** 80 digits. It is algorithmically independent but shares the threshold, so it cannot catch a threshold
  misclassification.
- The witnesses (run:74) certify only *feasible* cases. An infeasible verdict ("forced zero detected") has no
  certificate.
- The forced quantities live in ℚ(ζ_N), the cyclotomic field (rationals adjoined with an N-th root of unity), of
  degree φ(N) up to about 400. No general lower bound on a nonzero value at that degree is anywhere near 1e-40.
- Stale doc: a4_families.py:470 says "40-digit mpmath", while MP_DPS = 80 (line 474).

Runs 1-2 were precision failures, as described:
- Run 1 had a 1e-9 singular-value regime in double precision.
- Run 2 lost 12 digits normalising a residual of about 3e-12 against a 1e-38 threshold at 50 digits.
- Both are consistent with the code. But "run 3 is enough" is an inductive argument, not a proof. Run 2 passed G-i
  and G-j and still failed, which shows those gates are blind to this failure mode. Only G-k caught it, and G-k
  covers E/Zf readings only.

Fix (cheap): re-run the Dv scan at 120 digits with threshold 1e-60 and diff the JSON against
families-2026-10-27b.json. Zero changed decisions makes the precision claim empirical-strong. Also log, per (N,
reading), the smallest |quantity| that was called nonzero and the largest that was called zero; the gap between them
is the margin.

## 3. The "threshold law exact in 37/48" counts 24 vacuous fits

Evidence [data]:
- analyze-b:7-22 and 39-46: I, M and R4 (24 readings) have families ⊆ {9}. Their "best t" is 1, 4 or 6 with 0
  exceptions; with one member, any t ≤ m(9) fits.
- The 24 non-trivial readings (P9-ind, P9-iso, S) give exact fits in 13. The other 11 have 1-4 exceptions:
  225; 12; 10, 15; 162, 306, 342; 153, 171, 243, 333 (analyze-b:23-54).
- t is refitted per reading (1 to 10), so the law has one free parameter per reading.

Fix: report "exact in 13 of 24 non-trivial readings, t fitted per reading". Keep README:174's "empirical fit" label.
The exceptions are unexplained. Example: 225 = 3²·5² is excluded under P9 E Zh A6 despite m(225) ≥ t, so something
other than the count of degrees of freedom is acting there.

## 4. The vacuous "pred MATCH" label is not contained; R3's register row cites it

Evidence [data]:
- R3-derivation.md:216: "Div = none rows matched exhaustively for N ≤ 400 in run-2026-10-27.txt ("pred MATCH all
  N")".
- That is run 2, whose Dv families are invalid in 16 entries (README:186-189), and the exact label README:112-113
  says "is not evidence".
- The main capture still prints the label 48 times (grep -c 'pred MATCH' run-2026-10-27b.txt → 48), with no inline
  caveat.
- Also, 24 of the "37 matching" are single-N checks at N = 9 (analyze-b:57-72, 89-96).

Fix:
- Change R3-derivation.md:216 to cite run-2026-10-27-analyze-b.txt:105, with "13 multi-N + 24 single-N (N = 9)".
- The README caution (l.112) stays, and captures are never edited.

## 5. L5's proof gives the wrong reason; the conclusion survives

Evidence [data]: R3-derivation.md:119-120 says "k̂(n) … has a nonzero coefficient 1 at d = 0, so it is not a multiple
of the evaluation at d*". But k̃(0) = 1 is **fixed** (l.118), so the d = 0 coefficient contributes a constant, not a
direction in the affine space.

The correct reason [derived]:
- k̂(n) has coefficient e^{−2πind/N} on every *free* coordinate d.
  Read aloud: e to the minus two pi i n d over N.
- Under E the free pair (d, N − d) carries 2cos(2πnd/N). That vanishes only when 4nd ≡ N (mod 2N), which cannot hold
  for every free d at once.
- So k̂(n) is non-constant on the feasible set, and its zero set is a proper affine hyperplane. Its complement is
  non-empty.

The parenthetical at l.122-123 gestures at this. The claim stands for all N, with the proof sentence corrected.

## 6. DivGap: the only M grounded in the code gives 120, not 360

Evidence:
- [data] G-c and README:152-154: M = 8 → (120, 7) minimal; M = 9, 10 → (360, 7); M = 11, 12 → none ≤ 400 (2520).
- [derived] M = 7 → (60, 7). Excluding 7 needs lcm(1..6) = 60; excluding 5 gives 84; excluding 4 gives 210;
  excluding 6 is impossible. This case is not in G-c.
- The realized distances of the 9-site path the code uses run 1..8 (R3:192). So the code-grounded choice is M = 8,
  which gives 120. The 9-cycle's distances 1..4 give a tiny N.
- M = 9 or 10 has no derivation from A4. 9 is the site count, not a distance.

So d* = 7 is stable for M = 7..10, while N runs 60 → 120 → 360 → 360 with M. That is the arithmetic fact
360 = lcm(1..9)/7 restated, not an emergence. R3 already labels DivGap interpretive. The README should add that
M = 8, the code's own distance range, gives 120.

Smuggling check: 360 appears in a4_families.py only in the source-path comment (l.4), the comparison-row printer
(l.1106) and the lcm gate G-c (l.867-869). No search, threshold or range targets it. **Not smuggled.**

## 7. The literal reading should headline: it gives N = 9 with an invisible forbidden distance

Evidence [data]: the text fixes these choices:
- the embedding: induced subgraph ≅ C₉ (l.61), so I;
- zero range: 1..N−1 (l.77-79), so Zf;
- no parity stated, and k̃ is defined on 0..N−1 (l.57), so O;
- A6: κ^d (l.111).

README row "I/M/R4, O, Zf, A6" gives **(9, {5..8})**. By L7 (R3:130-132), d* ∈ 5..8 never enters K̃. The literal
axiom is therefore consistent only at N = 9, with a forbidden distance that does nothing. This is the most direct
refutation of the line-119 Proposition, and it is buried in a table row.

## Blast radius

- calculations/axiom-a4-emergent-n/README.md: verdict/interpretation wording (l.15, 159, 141-145). Records are not
  re-run unless objection 1 or 2 is done.
- files/R3-derivation.md: l.216 citation, L5 proof sentence (l.119-121), DivGap note.
- No canon is touched (EQUATIONS.md has no A4 row). Chazz notices only if a "360 never emerges under any reading"
  sentence reaches him without the A2 and complex-Dv caveats.

## Assumptions

- That A2 is irrelevant to which N survive. It is untested, and it can bite at κ-pinned Dv roots (objection 1).
- That real k̃ is WLOG. The text says ℂ (objection 1).
- That an 80-digit agreement between two solvers sharing one threshold certifies infeasibility (objection 2).
- That a per-reading fitted t is a "law" (objection 3).

## What would change the verdict

- To **proceed** as is: a 120-digit / 1e-60 Dv rerun with zero diffs, plus an A2 post-filter that removes nothing.
- To **stop**: either check removing or adding an N, especially if 360 or d* = 7 moves. Then claims 2-3 must be
  re-run before anything reaches Chazz.
