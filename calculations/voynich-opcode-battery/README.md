---
topic: voynich-opcode-battery
title: "Does Voynichese behave like an instruction format (opcode + operand + terminator)?"
question: "Four pre-registered fingerprints of an instruction/bytecode scheme: (T1) small template inventory, (T2) counter-like operand stepping, (T3) trace-like line dependence, (T4) a slot-grammar model beating a character-Markov model on held-out text."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [opcode_battery.py]
runs: [run-2026-08-07.txt]
requires: [python3, numpy]
ground-truth: ["Levenshtein + segmentation unit tests", "Takahashi anchors daiin=863/aiin=469/dain=211 exact", "bigram model on synthetic uniform text: 3.133 b/ch vs analytic 3.129 — PASS"]
verdict: "MACHINE-LIKE YES, NAIVE OPCODE NO — T1: real 90%-template inventory 443 vs 2031 shuffled-null (4.6x compression; last-slot entropy 1.62 vs first 2.41 = terminator discipline), but too fat for a tiny ISA. T2: counters ECHO, don't increment (repeat z=+13.0, step z=-10.9 — kills sequential counting). T3: vertical similarity +0.183 does NOT decay at distance 4 (+0.173) while horizontal is +0.017 → positional/columnar field structure (line = formatted record), not previous-line copying. T4: slot-grammar ties the glyph bigram on real text (-0.007 b/ch) and only wins on shuffled (+0.401) → a glyph-level finite-state process suffices; held-out 2.14 b/ch (far below natural language). Revised model: fixed-format records from a low-order state machine, fields set by line position, operands repeated not counted."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study, sibling of voynich-minim-contingency)
---

# Does Voynichese behave like an instruction format?

## Question

Following voynich-minim-contingency (prefix×count dependence,
grammar-like), CKR's working hypothesis sharpened to "bytecode you
create an interpreter for": word = instruction (opcode class + operand
+ terminator), gallows as counters. Four fingerprints were fixed before
the run, each with its instruction-format prediction (script header).

## Method

Same corpus as the sibling topic (LSI 1.6e6 interlinear, transcriber H
= Takahashi; 37,843 tokens, 5,193 lines; anchors exact). Words are
greedily segmented into glyph units (benched gallows ckh/cth/cph/cfh >
benches ch/sh > e/i-runs > singles), units mapped to classes
(Q,V,G,GB,B,E,I,T; d/s/l/r positional M/F), a word's "shape" = its
class sequence.

- **T1**: shapes for 50/90/95% token coverage vs a within-word
  unit-shuffle null (identical unit multisets); positional class entropy.
- **T2**: consecutive n-family pillar groups within a line: P(Δcount=0)
  and P(|Δ|=1) vs a 1,000-fold permutation null (marginals preserved).
- **T3**: mean similarity (1 − normalized Levenshtein) of each
  paragraph word to the word(s) directly above (previous line, ordinal
  j±1), to the same position 4 lines up (positional control), to its
  left neighbour, and to 20,000 random same-page pairs.
- **T4**: held-out bits/char (80/20 split by page hash) of a character
  bigram model vs a slot-grammar model P(word)=P(shape)·∏P(unit|class),
  on the real corpus and on a unit-shuffled null corpus.

## Ground truth & validation

Levenshtein and segmentation unit tests pass; word anchors exact
(863/469/211); the bigram scorer reproduces the analytic value on
synthetic uniform text (3.133 vs 3.129 b/ch).

## Key results

| Test | Result | Reading |
|---|---|---|
| T1 inventory | 29 shapes = 50%, **443 = 90%** vs null **2,031** (ratio 0.22); last-slot entropy 1.62 vs first 2.41 | Strong ordered-field structure + terminator discipline; but 443 ≫ a clean ISA's format count |
| T2 stepping | P(Δ=0)=0.628 vs null 0.524 (**z=+13.0**); P(|Δ|=1)=0.342 vs 0.434 (**z=−10.9**); 7.7% of pairs fully identical | Operands **echo**, they do not increment — sequential-counter reading killed; refrain/repeat behaviour confirmed |
| T3 dependence | above +0.183 · **4-lines-up +0.173** · left +0.017 (baseline 0.219) | Vertical similarity is **positional, not adjacent-copy**: word form is set by line-position page-wide → line behaves like a fixed-format record ("columns") |
| T4 bake-off | real: slot −0.007 b/ch vs bigram (tie, 4× params, OOV 4.2%); shuffled: slot +0.401; bigram held-out **2.140 b/ch** | Word-templates add nothing beyond a glyph-level Markov chain; the emitting process is low-order and glyph-local; 2.14 b/ch is far below natural language |

## Interpretation

The battery upgrades "machine-like" from vibe to measurement, and it
*revises* the opcode picture rather than confirming or killing it:

- **For the format reading**: 4.6× template compression against an
  identical-multiset null; hard terminator discipline; and the T3
  surprise — the similarity field is *columnar* (position in the line
  predicts word form at any line distance, horizontal neighbours barely
  matter). Fixed-width records with position-typed fields look exactly
  like this. This also refines Currier's "line as a functional unit."
- **Against the naive opcode+counter reading**: counts repeat rather
  than step (T2 — CKR's incrementing-counter intuition is directly
  falsified in the n-family), and no small fixed instruction set exists
  (T1's 443-shape 90% inventory; T4's tie between slot-dictionary and
  plain bigram). The generating process needs no word-level template
  memory: a glyph-level finite-state chain reproduces the statistics.
- **Net revised model**: not "program with incrementing counters" but
  **table/log emission from a low-order state machine — fixed-format
  records whose fields are governed by line position, with operands
  echoed in refrains**. The "interpreter" intuition survives at the
  glyph level (state machine), not at the instruction level (no ISA).

Caveats, marked: adjacent- vs distant-vertical similarity being flat is
consistent with positional fields AND with long-memory copying
(self-citation from anywhere on the page); a similarity-vs-line-distance
curve (1..12, within/across paragraphs) would separate them. Shape
counts depend on the unit inventory chosen (the shuffle-null controls
the multiset, so the *ratio* is meaningful, the absolute 443 less so).
External language controls (Latin/abbacus through the same pipeline)
not yet run — blocked-host corpus access; literature values (~3.5+
b/ch for comparable character models on Latin) quoted from memory, not
computed here.

## Correction (2026-08-07)

`voynich-line-format` re-ran T3 with fair controls (the vertical
statistic takes a max over 3 candidates; the baseline here was a single
pair) and **overturns the "columnar field structure" reading**: the
d=1 similarity decomposes into a 0.339 global word-grammar floor +
0.069 *page-vocabulary* effect + only **+0.015 true column alignment**,
and the cross-page same-position excess is +0.001. T3's *observations*
(flat curve, horizontal ≈ baseline) stand; the columnar *mechanism*
claimed for them does not — the effect is page-local vocabulary, and
the line's real positional structure is at its **edges** (glyph-class
level). See `../voynich-line-format/`. Run capture untouched.

## Canon disposition

None — Voynich lab data; no canon files touched, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-opcode-battery/opcode_battery.py
```
