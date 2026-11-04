---
topic: voynich-wheel-cells
title: "Reverse-engineering the wheel's working cell count; a/o as global machinery"
question: "CKR's hypotheses, offered with his own grain-of-salt flag: (W1) the f57v quadrant's working set may exclude its last cells (15×4=60?); (W2) is the ring sequence organized by the machine's own glyph classes?; (W3) are a and o 'global variables' — fixed machinery rather than content — with i as the indexer?; (W4) does any candidate cell count match a text-side inventory?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [wheel_cells.py]
runs: [run-2026-08-07s.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "ring parse asserts 4 quadrants (17/17/17/18)", "blocked-arrangement detector for the runs test scores z=−5.8 (bar <−2) — PASS", "one pre-registered W1 score declared before scanning (overhang = mismatch)"]
verdict: "MIXED, WITH ONE NEW FINDING — W1: dropping the quadrant tail is directionally right (k=17 scores 0.850, worst of the scan; the 17th cell is a variant position) but 15-vs-16 is undecidable (0.889 vs 0.896, far under the pre-registered 0.05 bar): the ring alone cannot settle CKR's exact count. W2 NEW: the key ring IS organized by the machine's own categories — 11 class-runs vs null 14.3±1.4 (z=−2.3, P=0.032): designator-o leads, then a closer block (l·d·r), the rare pair (v·x), a gallows block (k·k·f…t), closers again, bench — the legend is sorted by function. W3: 'o' QUALIFIES as global machinery (info 1.05 bits < median 1.72, fixity 0.60) — CKR's o-intuition confirmed; 'a' is low-information (0.70) but role-split (fixity 0.44 < 0.5 bar) — partial; 'i' is the lowest-information glyph in the entire alphabet (0.14 bits) — the pure-indexer reading reinforced. W4: NO exact matches between any cell-count hypothesis {13,15,16,17,52,60,68} and any text-side inventory {3,4,7,26,49,78}; honest line: nothing text-side produces 60 — the base-60 4×15 reading finds no independent echo in the text statistics."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Reverse-engineering the working cell count

## Question

CKR flagged his own wheel readings as uncertain ("take anything I say
with a grain of salt") and asked for a text-side check: does the
quadrant's working set exclude its tail (15×4=60), do a/o behave as
global machinery, and does any cell count match what the text
measures? All four probes pre-registered, including the single W1
score (declared before scanning, overhang-as-mismatch) so the
segmentation question could not be goalpost-shopped.

## Key results

| Probe | Result |
|---|---|
| W1 scan | k=13: 0.872 · k=14: 0.881 · **k=15: 0.889** · **k=16: 0.896** · k=17: 0.850. Variant positions: 8, 9, 13, **17** |
| W2 class runs | observed **11** vs null 14.3±1.4 — **z=−2.3, P=0.032** (detector: blocked arrangement z=−5.8) |
| W3 'o' | 25,369 tokens · 1.05 bits (median 1.72) · fixity 0.60 → **GLOBAL-MACHINERY** |
| W3 'a' | 14,253 tokens · 0.70 bits · fixity 0.44 → **mixed role** (low-info but not single-slotted) |
| W3 'i' | **0.14 bits — the lowest-information glyph in the alphabet** |
| W4 | exact matches: **NONE**; no text-side inventory equals 60 |

## Interpretation

**W1 — the tail-exclusion instinct is directionally right; the exact
count is not settleable here.** The full-quadrant reading (17) scores
worst because the 17th cell is one of the four variant positions — so
the working set very likely ends before the quadrant does. But 15 vs
16 differ by 0.007 against a 0.05 meaningfulness bar: the transliterated
ring alone cannot adjudicate CKR's exact figure. (The scans could —
the excluded cells' glyph identity is an image question.)

**W2 — the new finding: the key ring is sorted by the machine's own
categories.** The sequence is not a jumble: designator-o opens, then
closers cluster (l·d·r), the rare pair sits together (v·x), the
gallows cluster (k·k·f, later t), closers return, the bench closes.
Eleven class-runs where chance gives 14.3 (P=0.032, detector
validated). A legend organized by function is exactly what a working
key looks like — and it independently corroborates the class split
that the text measurements produced.

**W3 — 'o' is global machinery; 'a' half is; 'i' is the purest
machinery in the book.** CKR's o-intuition passes both pre-registered
criteria: enormous frequency, below-median information, role-fixed.
'a' carries little information but spreads across two slots under this
taxonomy — partial support, honestly reported. And 'i' at 0.14 bits is
the least informative glyph in the entire alphabet — near-deterministic
given context — which is precisely what pure index-strokes should look
like. The "vowels as fixed variables, i as the indexer" picture is
two-thirds confirmed, one-third refined.

**W4 — the grain of salt was warranted where he aimed it.** No cell
count matches a text-side inventory, and specifically nothing in
twenty-two topics of text statistics produces a 60. If the wheel's
working set is 4×15, the text does not know it; the base-60 reading
of f57v remains a geometry-side observation (the 5° graduation) with
no textual echo.

**What this does NOT show:** the true working cell count (an image
question); that 'o' is *semantically* a variable — only that it
behaves as fixed machinery statistically.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-wheel-cells/wheel_cells.py
```
