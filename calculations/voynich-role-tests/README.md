---
topic: voynich-role-tests
title: "Do the four open format roles find their symbols? (shift, null, typed operands, header)"
question: "Which glyphs fill the remaining universal opcode-format roles: mode-shift/scope (gallows?), null/padding (y/o/e?), typed operand fields (e-runs vs i-runs?), and page config-header (line 1)?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [role_tests.py]
runs: [run-2026-08-07b.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "JSD identities (0 for identical, 1 for disjoint)", "Levenshtein + segmentation unit tests", "manual chi-square ≡ scipy (asserted)"]
verdict: "THREE ROLES FILLED, ONE NEGATIVE — R1: gallows ARE mode-shifts, word-scoped: downstream class divergence JSD 0.267/0.140/0.100 at offsets 1/2/3 (10–20× the k‖t and ch‖sh floors ≈0.01–0.02) but DYING at the word boundary (next-word 0.015 < floor 0.028); which gallows barely matters (k‖t 0.02) — the mode flag matters. R3: E-runs and I-runs are two mutually exclusive TYPED value fields (odds ratio 0.109, both=567 vs 2,655 expected, V=0.293) with near-disjoint typed terminators (e-words close y 71%, i-words close n 84%, overlap 0.141; r shared); the rare BOTH-words are e-word+daiin compounds. R4: page line 1 is a metadata-like block header, not a vocabulary seed (similarity to own page depressed, z=−2.7; p/f rate 28% vs 4%). R2 NEGATIVE: no classic nulls — the lowest-contextual-information glyphs (i 0.12 bits, h 0.30, n 0.32) are sub-symbol strokes of compounds, and the deletion metric proved confounded (control 'd' out-scored the candidates), so the null reading fails while the multigraph symbol inventory is independently confirmed."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Do the four open format roles find their symbols?

## Question

The role-inventory approach (reverse-engineering an unknown format by
the roles any encoding must fill) left four roles open after
voynich-line-format: mode-shift/scope, null/padding, typed operands,
and config header. One pre-registered test each (script header carries
the readings, fixed before the run).

## Method

Same corpus and loader as siblings (LSI 1.6e6, transcriber H; anchors
validated on the full corpus). Unit segmentation as before; for these
tests the class map keeps vowels and d/s/l/r/n/m distinct (finer than
the battery's — inventory sizes are internally consistent here but not
comparable across topics).

- **R1**: JS divergence between unit-class distributions downstream of
  gallows (k/t/p/f) vs benches (ch/sh) at offsets 1–3 within the word,
  and between next-word first-class distributions; noise floors = the
  within-family divergences (k‖t, ch‖sh).
- **R2**: mean contextual information per glyph −log₂P(c|prev,next)
  (trigram, add-0.5); deletion probe: remove a glyph corpus-wide,
  remeasure 90%-shape-inventory and top-100-word concentration, with
  'd' as a non-null control.
- **R3**: word-level 2×2 co-occurrence of e-runs and i-runs (odds
  ratio, χ²), final-unit distributions of e-only vs i-only words,
  overlap coefficient.
- **R4**: per-page normalized similarity (max-of-3, as calibrated in
  voynich-line-format) of line ℓ's words to the rest of the page,
  ℓ=1..6, 196 pages, with a line-label permutation null; line-1 p/f
  form-atypicality.

## Ground truth & validation

Anchors exact; JSD identities and Levenshtein/segmentation unit tests
pass; manual χ² ≡ scipy asserted in-line.

## Key results

| Test | Result |
|---|---|
| R1 downstream JSD (gallows‖bench) | offset 1: **0.267** · offset 2: **0.140** · offset 3: **0.100** — floors k‖t 0.013–0.021, ch‖sh 0.010–0.013 (10–20×) |
| R1 across word boundary | next-word JSD 0.015 **below** the ch‖sh floor 0.028 — the shift dies at the space |
| R2 lowest-info glyphs | i **0.122 bits**, h 0.295, n 0.321 (q 0.54, y 0.63, a 0.67, e 0.84; type-mean 2.65) |
| R2 deletion probe | delete i: inventory 1733→1579, conc. .424→.452; delete h: inventory **grows** →1911; control d: 1733→**1022**, conc.→.486 — control out-scores candidates ⇒ metric confounded |
| R3 co-occurrence | neither 17,095 · i-only 6,471 · e-only 13,710 · **both 567** (expected 2,655) — OR **0.109**, χ²=3240, V=0.293 |
| R3 typed closers | e-only words end **y 71%** / l 9 / r 7 / s 5; i-only end **n 84%** / r 9 — overlap **0.141**; BOTH-words are che(o)d+aiin compounds (chedaiin 32×) |
| R4 line-1 similarity | **−0.0137±0.0051** (z=−2.7), lines 2–6 ≈ 0/+, permutation null ≈ 0; line-1 p/f rate **28.2% vs 4.3%** |

## Interpretation

- **R1 — the gallows are mode-shifts, and the word is their scope.**
  Downstream-of-gallows statistics diverge from downstream-of-bench by
  an order of magnitude over the noise floors, decay slowly across the
  word, and vanish at the word boundary. Which gallows (k vs t) barely
  changes the downstream flow — presence of the mode is what matters.
  This is Alberti-disk behaviour (an in-band "read what follows
  differently" flag) with word-sized scope — CKR's bridge/scope
  intuition lands at the word level, which matches the visual fact that
  extended gallows crossbars span within words. (True crossbar-span
  statistics remain untestable in this transliteration.)
- **R3 — two typed operand systems confirmed.** E-values and I-values
  exclude each other 9-fold within a word and carry their own
  terminators (y-family for E, n-family for I; r serves both — the one
  shared closer). The rare exceptions are transparent compounds
  (e-word + daiin). Combined with the pillar-count results: the format
  has *two value types with typed ends* — the strongest structural
  parallel yet to numeral-vs-ordinal (or int-vs-float) fields.
- **R4 — line 1 is a block header of the metadata kind.** It is
  form-atypical (p/f 6.6×) and *less* lexically like its page than any
  other line (z=−2.7): a differently-formatted opening line, not the
  page's vocabulary seed. Wherever the page's "settings" live (each
  page does run its own word-stock, per voynich-line-format), they are
  not spelled out in line 1's words.
- **R2 — the null reading fails, informatively.** No glyph behaves
  like a removable nomenclator null. The lowest-information glyphs are
  *strokes inside compounds* (i within pillar groups, h within benches,
  n after i-runs) — near-deterministic given context, which
  independently confirms that the true symbol inventory is the
  multigraph units, not single letters. The deletion metric is
  reported as confounded (any high-frequency glyph's removal collapses
  the lexicon — the control proved it) and is not used for the verdict.

**Updated role table** (with the three edge roles from
voynich-line-format): record end = m-flourish · record start =
gallows-initial · block start = p/f, and block header = line 1
(metadata-like) · opcode field = prefix classes · operands = TWO typed
value systems (E/I) with typed terminators · mode-shift = gallows,
word-scoped · nulls = none found · escape = rare glyphs (plausible,
line-final). **What this does NOT show:** no meanings, no decipherment
— a parts list of the format, not its semantics.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-role-tests/role_tests.py
```
