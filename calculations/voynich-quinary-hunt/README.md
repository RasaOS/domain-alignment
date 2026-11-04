---
topic: voynich-quinary-hunt
title: "Does the notation have a 'five'? — the tier-glyph hunt"
question: "Medieval numerals require a tier symbol (v, x) and compounds to write 5–9. If some Voynich glyph X secretly plays v, reading X+strokes as 5+k should make the combined 1–9 value distribution decline like natural number usage. Does any glyph clear the bar a planted synthetic 'v' sets?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [quinary_hunt.py]
runs: [run-2026-08-07o.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "detector validated on a synthetic medieval corpus drawn from a 1/n usage law: planted v ranks first at ρ=−1.00 with 0 inversions; a planted independent-prefix control scores ρ=−0.93 but 1 junction inversion — which forced a criterion calibration (ρ≤−0.9 AND 0 inversions) BEFORE the real corpus was unblinded (the failing assert halted execution, so no real-data results were seen pre-calibration)"]
verdict: "NO TIER — the bounded-index reading is CONFIRMED. Best real candidate ('k') scores ρ=−0.37 with 4 inversions against a detector regime of ρ=−1.00/0; every candidate's combined curve is grossly non-monotone, with the signature violation everywhere: X+3 'eight' dwarfing bare 'four' (d: 882 vs 51 — an 8 seventeen times commoner than a 4 is not number usage). The E-register hunt fails identically (best cth ρ=−0.60, 2 inversions). Moreover the BASE distribution alone (1:8, 2:94, 3:503, 4:51) already contradicts natural quantity usage. The numeral-system determination is complete: medieval numeral FORM without numeral ARITHMETIC — two bounded registers (strokes ≤4, e-runs ≤3), no tier symbol, no compounds, no promotion; values behave as ADDRESSES into small fixed sets (the 3-slot dominant), not amounts."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Does the notation have a "five"?

## Question

The stroke system wears the medieval minim stratum exactly (additive,
cap 4, terminal flourish) but shows no compounds and no promotion.
Real medieval numerals cannot write 5–9 without a tier symbol and
compounds (v, vj … viiij). One loophole remained: a glyph we had been
treating as a "prefix" could be the unrecognized tier symbol. This
topic hunts it, with the bar set by a synthetic corpus where the
answer is known.

## Method

n-family stroke groups from the full corpus: base = unprefixed
(aiin family, values 1–4); tier hypothesis per candidate X = words
prefixed by exactly the single unit X (daiin family for X=d), read as
5+k (values 6–9; value 5 is unobservable since the closer needs a
stroke, and is skipped symmetrically in the synthetic). Score:
Spearman ρ(value, freq) over the 8 points plus adjacent-inversion
count. Detector: a 30,000-draw synthetic medieval corpus with numbers
from a 1/n law written additively, plus an independent-prefix control
— the planted v scores ρ=−1.00/0 inversions; the control exposes that
ρ alone cannot discriminate (an independent prefix inherits the
monotone base) and the 4→6 **junction** carries the discrimination,
fixing the criterion at ρ≤−0.9 AND 0 inversions before unblinding.
Secondary: the same hunt for an E-register tier (X + e-run = 4+k).

## Key results

| Candidate | tier-n | ρ | inversions | The junction |
|---|---|---|---|---|
| synthetic **v** (target) | 5,744 | **−1.00** | **0** | 1761 → 1712 (continues decline) |
| k (best real) | 124 | −0.37 | 4 | — |
| r | 106 | −0.33 | 4 | — |
| ch | 89 | −0.31 | 4 | — |
| s | 247 | −0.17 | 4 | — |
| **d** | 1,136 | +0.25 | 4 | 51 → … → **882 at "eight"** |

Candidates clearing the calibrated bar: **NONE**. E-register: best
cth ρ=−0.60/2 — also nowhere near. Base distribution alone: 1:8,
2:94, 3:503, 4:51 — already non-natural for quantities.

## Interpretation

**The system has no five.** Under every candidate reading, "large
values" would be many times more common than small ones — d+3 as
"eight" would outnumber bare "four" seventeen to one, which no usage
of numbers-as-quantities produces in any corpus, medieval or modern.
Combined with the earlier determinations (no compounds: E/I mutual
exclusion OR=0.109; no promotion: global cap 4; echo not increment),
the characterization of the numeral system closes:

> **Medieval numeral form without numeral arithmetic.** Two bounded
> registers — strokes to four, e-runs to three — with typed
> terminators, no tier symbols, no composition, and a usage profile
> (3-dominant, echoing) of *addresses into small fixed sets*, not
> amounts. The notation borrows the minim stratum of period numerals
> as its value-writing convention and stops exactly where an
> instrument's positions stop — it is index notation in numeral
> clothing.

This is the strongest single characterization the text side has
produced: it explains simultaneously why the strokes look like
numerals (they are, formally), why they cap at 4 (register size, not
Roman rule), why 3 dominates (a favored slot, not a favored quantity),
and why no arithmetic structure has ever been found in them (there is
none to find).

**What this does NOT show:** what the indexed sets are; that nothing
anywhere in the manuscript is a quantity — only that the stroke/e
system is not general-purpose numerals.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-quinary-hunt/quinary_hunt.py
```
