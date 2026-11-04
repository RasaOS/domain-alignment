---
topic: voynich-line-format
title: "Is the Voynichese line a fixed-format record — distance curve + column map"
question: "Does the vertical word-similarity found in voynich-opcode-battery decay with line distance (copy memory) or persist (positional typing) — and what position × glyph-class structure does the line actually have?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [line_format.py]
runs: [run-2026-08-07.txt]
requires: [python3, numpy, scipy]
ground-truth: ["full-corpus Takahashi anchors exact (863/469/211) before paragraph filtering", "Levenshtein unit tests", "manual chi-square ≡ scipy (asserted in every table)", "within-line shuffle null: column V collapses 0.131→0.024"]
verdict: "PAGE, NOT COLUMN — the flat similarity curve (slope −0.0008/line over d=1..12) decomposes into a 0.339 global word-grammar floor + 0.069 page-vocabulary effect + only +0.015 true column alignment, and cross-page same-position excess is +0.001 (no manuscript-wide positional word-typing) → CORRECTS opcode-battery T3's 'columnar' reading, which was mostly max-of-3 inflation + page-local vocabulary. The line's real format is EDGE fields at glyph-class level (first-class × position V=0.131 vs 0.024 shuffle-null): gallows-first words 2.8× at line start, m-family 5.8× at line end, long words 1.5–2× line-initial, rare glyphs 5.8× line-final, p/f words 6.4× in unit-initial lines; a unit-boundary dip at d=1 (0.353 vs 0.403) recovers by d≈3."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study; corrects voynich-opcode-battery T3)
---

# Is the Voynichese line a fixed-format record?

## Question

voynich-opcode-battery T3 found vertical word-similarity (+0.183 over a
single-pair baseline) that did not decay from line-distance 1 to 4, and
read it as "columnar field structure." Two follow-ups were commissioned
to decide what the line actually is: the full similarity-vs-distance
curve with proper controls (S1), and the position × glyph-class column
map (S2).

## Method

Same corpus as siblings (LSI 1.6e6, transcriber H; anchors validated on
the FULL corpus before filtering). Paragraph loci only: 34,485 tokens,
4,117 lines. S1: mean max-similarity (1 − normalized Levenshtein, max
over ordinal positions j−1..j+1) of each word to the line d above, d =
1..12, split within/across transcription units (@-loci; coarse — several
codicological paragraphs can share a unit) and interior-only (excluding
line-first/last). Controls: **max-of-3** baselines cross-page and
same-page (the vertical statistic takes a max over 3 candidates, so
single-pair baselines overstate the excess — this is what corrects T3),
cross-page same-ordinal-position sampling, and a within-line shuffle
null on the identical line stock. S2: obs/exp enrichment tables with
chi-square/Cramér's V for first-glyph class × position-from-start,
last-glyph class × position-from-end, pillar-family × both, word length
× position; within-line shuffle null; p/f rate in unit-initial lines.

## Ground truth & validation

Full-corpus anchors exact (863/469/211); Levenshtein unit tests pass;
manual χ² ≡ scipy asserted inside every table call; the shuffle null
kills the column signal (V 0.131 → 0.024) and the S1 decomposition is
computed on identical line stock.

## Key results

**S1 — the curve is flat, and the excess decomposes away from columns:**

| Component of the d=1 similarity (0.4024) | Value |
|---|---|
| Global floor (cross-page, max-of-3) | 0.3389 |
| + page vocabulary (same-page max-of-3) | **+0.0692** |
| + line-neighbourhood clustering | −0.0205 (≈0; candidates within one line are correlated) |
| + true column alignment (real vs within-line shuffle) | **+0.0148** |

Slope −0.00077/line across d = 1..12; cross-page same-position excess
**+0.0013** (i.e. no manuscript-wide positional word-typing); crossing a
unit boundary dips d=1 similarity to 0.353 (vs 0.403), recovering by
d≈3 — unit-initial lines are genuinely different (the p/f effect below).

**S2 — the real format is at the edges, glyph-class level:**

| Effect | Size |
|---|---|
| first-class × position | V=0.131 (shuffle-null 0.024) |
| Gallows-first words at line start | 2.83× |
| d/s/l/r-first at line start | 1.60× |
| Bench-first at start | 0.32× (depleted; enriched 1.56× at position 1) |
| m-family at line-final word | **5.84×** (depleted everywhere else) |
| r-family at line start | 1.40× (depleted 0.54× at line end) |
| Rare glyphs (X) at line end | 5.79× |
| Word length 8–9 at line start | 1.5–2.1× |
| p/f-containing words in unit-initial lines | **26.2% vs 4.1%** (6.4×) |

## Interpretation

The two tests **correct the sibling topic**: T3's "columnar field
structure" was an artifact of comparing a max-of-3 statistic against a
single-pair baseline, plus page-local vocabulary. With fair controls,
true word-level column alignment is small (+0.015) and manuscript-wide
positional typing is absent (+0.001). What is real and large:

1. **The page is the unit.** Words on a page resemble each other far
   beyond cross-page similarity (+0.069 under identical statistics) —
   each page runs on its own word-stock, flat across all 12 line
   distances. In wheel terms: one configuration per page; in
   generation terms: page-local source material.
2. **The line has header/footer formatting, not interior columns.**
   Line-starts favor gallows-initial, long words; line-ends take the
   m-closer and the rare glyphs; unit-initial lines are p/f-rich
   (Grove, 6.4×). A record with typed edge fields and a free middle.
3. The global floor itself (0.339 for random cross-page words) is
   remarkably high — the word grammar is so tight that any two words
   look alike; this, not layout, carries most of the "self-similarity"
   impression.

**What this does NOT show:** nothing here recovers meaning; "page-local
vocabulary" does not distinguish self-citation *within* the page from
per-page generator settings — that discrimination needs a within-page
locality test at fixed statistics (future topic).

## Canon disposition

None (no version bump). **Corrects** `voynich-opcode-battery/README.md`
T3 interpretation — correction note added there, pointing here; its run
capture is untouched per contract.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-line-format/line_format.py
```
