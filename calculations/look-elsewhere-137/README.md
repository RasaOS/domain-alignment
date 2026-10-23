---
topic: look-elsewhere-137
title: "The numerology null — a 'formula for the fine-structure constant' is expected by chance (137 sits in the bulk); deriving an absolute dimensionless constant carries zero information"
question: "Could we reverse-engineer deriving alpha (the coupling strength) from its measured value — i.e. does finding a simple closed-form expression that outputs alpha^-1 = 137.036 mean anything? Quantify the look-elsewhere: how many simple formulas hit 137 by chance, and is 137 special?"
date: 2026-07-28
logged: 2026-07-28
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (question — can we reverse-engineer the coupling values?), Claude (implementation)]
status: complete
version-context: "v0.26.0. The meta-null behind the coupling-constant thread: motivated by the derive-couplings-reality workflow (wf_4250c8c0-f70), which verified alpha is a measured input that RUNS, and that the numerology graveyard (Eddington, Wyler) fails. This is the self-contained, committed reproduction of the look-elsewhere quantification."
scripts: [look_elsewhere_137.py]
runs: [run-2026-07-28.txt]
requires: [python3, numpy]
ground-truth:
  - "alpha^-1 = 137.035999084 (CODATA-2018), a MEASURED input, not derived; and it RUNS (~1/137 at low energy -> ~1/128 at M_Z), so '137' is a scale-dependent endpoint, not a fundamental constant"
  - "enumerate distinct values of simple expressions from basis {pi,e,phi}+ints 1..12, ops {sqrt,+,-,*,/,^ bounded}, token-cost <= 6 (deterministic)"
  - "historical 'derivations': Eddington integer 137 (rel err 2.6e-4), Wyler 1969 (6e-7), 4pi^3+pi^2+pi (2.2e-6)"
verdict: "NEGATIVE — the numerology carries ~zero evidential weight; 137 is NOT special. Enumerating simple closed forms to cost<=6 gives 220,535 distinct values; 22 land within 0.1% of alpha^-1=137.036, 2 within 0.01%. The single closest, 12+sqrt(5^6+9) = 137.0359948, matches CODATA to 8 significant figures (rel err 3.1e-8) with NO transcendental constants at all — and means nothing. NULL (decisive): over 4000 random targets uniform in [120,155], 137's hit-counts sit at the 71st/71st/86th percentile (0.1/0.01/0.001%) — squarely in the BULK, not the tail. The count is fully explained by local formula-density (~65 distinct values/unit near 137 -> expected ~18 within 0.1%, actual 22); the digits 137.036 play NO role. All famous 'derivations' (Eddington 2.6e-4, Wyler 6e-7, 4pi^3+pi^2+pi 2.2e-6) are OUTCLASSED by the anonymous champion (3.1e-8), the clearest proof that closeness-to-137 selects nothing physical. Consistent with the higher-budget cost<=8 run (17.5M values: 1483 within 0.1%, 137 at the 50-61st percentile, dead-center) — widening basis/cost only INCREASES hits, strengthening the verdict. CONCLUSION: deriving an ABSOLUTE dimensionless constant from pure math is a guaranteed coincidence (no information) — and worse, alpha RUNS, so '137' is a scale-dependent accident, a category error before it is even numerology. The ONLY informative move is STRUCTURE that RELATES parameters and reduces their count (GUT gauge-coupling unification 3->1+scale; Koide 2/3; b-tau) — falsifiable precisely because it is not free. This is the meta-null behind every numerology temptation in the corpus."
canon: ["derive-couplings-reality workflow wf_4250c8c0-f70 (alpha is a measured input, it runs, the numerology graveyard, and the legitimate reduction = GUT/Koide)", "memory framework-predicts-only-dimensionless (dimensionful values are inputs; only dimensionless RATIOS/RELATIONS are reachable)", "memory lean-generous-on-interpretive-claims (the look-elsewhere / numerology trap, null-tested)", "calculations/growth-ratio-search + multiplicity-amplitude (the SAME look-elsewhere null applied to divisor near-hits)"]
register: "rigorous. The family enumeration, the hit counts, the named-formula errors, the 4000-target null percentile, and the density prediction are all exact + deterministic (seeded). The verdict is a NEGATIVE established by the null — the strongest form of the look-elsewhere discipline used throughout the session. Cost<=6 chosen for a fast self-contained run; the cross-referenced cost<=8 run confirms the conclusion is robust to (and strengthened by) a larger family."
---

# The numerology null

## Question

CKR asked whether, since we *know* the coupling strength (α⁻¹ = 137.036, measured
to ~10 digits), we could **reverse-engineer deriving it** — find a formula that
outputs it. This quantifies the look-elsewhere: how many simple formulas hit 137
*by chance*, and is 137 in any way *special*?

## Key results

- **Family**: 220,535 distinct values from {π,e,φ}+1..12 with {√,+,−,×,÷,^}, cost≤6.
- **Hits near 137.036**: 22 within 0.1%, 2 within 0.01%.
- **Champion**: `12 + √(5⁶+9) = 137.0359948` — matches α⁻¹ to **8 significant
  figures** (rel err 3.1×10⁻⁸), with **no π, e, or φ at all.** It beats Wyler's
  famous 1969 formula (6×10⁻⁷) by ~20× and `4π³+π²+π` (2.2×10⁻⁶) by ~70×.
- **Null (decisive)**: over 4000 random targets in [120,155], 137's hit-counts sit
  at the **71st–86th percentile** — in the **bulk**, not the tail. The count is
  pure density (~65 values/unit near 137 → expected ~18 within 0.1%, actual 22);
  the digits play no role.

## Interpretation

**A simple formula that gives 137 is guaranteed by chance, so it carries ~zero
information.** 137 is a dead-average target. The famous "derivations" are all
outclassed by an anonymous integer expression — the clearest possible proof that
closeness-to-137 selects nothing physical. And it's worse than numerology: **α
runs** (1/137 low-energy → 1/128 at M_Z), so "137" is a scale-dependent endpoint,
not a constant to derive — a category error before the numerology even starts.

The only informative, non-circular move is the opposite: use measured values to
find **structure that relates parameters and reduces their count** — GUT
gauge-coupling unification (3 couplings → 1 + a scale), Koide's 2/3, b-τ Yukawa
unification. Those are falsifiable *because they aren't free.* Deriving an absolute
constant from pure math never is. This is the meta-null behind every numerology
temptation in the corpus, and the same look-elsewhere discipline the lab notebook
applied to the divisor near-hits.

## Reproduce

```
python3 calculations/look-elsewhere-137/look_elsewhere_137.py
```

Deterministic (seeded), numpy only. Family enumeration, hit counts, named-formula
errors, the 4000-target null, and the density prediction are all exact.
Cross-reference: the cost≤8 run (17.5M values) gives 1483 within 0.1% and 137 at
the 50–61st percentile — same conclusion, strengthened.
