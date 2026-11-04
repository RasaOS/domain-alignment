---
topic: voynich-semantic-candidates
title: "Testing semantic candidates against the drawn context (labels, rings, sections)"
question: "Four contextual-semantics candidates, each with a pre-registered fingerprint against the manuscript's own drawn ground truth: labels as designators (and q as link), zodiac ring words as positional/base-60 degrees, values as section-dependent quantities, star/plant labels as distinct names."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [semantic_candidates.py]
runs: [run-2026-08-07h.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "parser/feature spot-checks", "Spearman identity on synthetic monotone = 1.0", "TTR subsampler on synthetic 50-type corpus: 0.050 vs 0.050 expected"]
verdict: "TWO CONFIRMED, ONE ALIVE, ONE DEAD — SC1: labels are q-STARVED 14-fold (q-rate 0.011 vs 0.155 in text, z=−12.8) and run a reduced grammar (gallows-initial 0.038 vs 0.103; untyped 64% vs 45%) — the q=LINK reading made a prediction about DRAWINGS and it held at 13σ; labels behave as designators. SC4: labels are name-like — TTR 0.730 vs 0.572 at matched n (ratio 1.28), 634/748 label types occur exactly once. SC3: I-count distributions shift by section BEYOND dialect (within-A p=1.2e-07, within-B p=1.3e-24, V≈0.11) — contextual content stays alive, quantities unproven. SC2 DEAD: zodiac/astro ring words do NOT encode ring position — mean Spearman ρ=−0.057 (no positive progression), around-ring autocorrelation at shuffle level, ring I-count distribution ≈ text's 3-peak (not the flat histogram degree-indices would give): the base-60/degree reading of ring labels is killed for this transliteration."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Testing semantic candidates against the drawn context

## Question

"Could we create and test semantic candidates?" — yes, because the
manuscript supplies ground-truth context: sections ($I), and locus
types separating running text (P*) from LABELS attached to drawn
objects (L*, 1,024 tokens) and RING/CIRCLE texts (R*/C*, 213 loci,
2,334 words) — data the previous ten topics never used. Four
candidates, fingerprints pre-registered in the script header.

## Method

Locus-type-aware reload of the LSI corpus; the compiled grammar from
voynich-page-interpreter supplies per-word features (q, marker class,
value type/count, gallows-initial, length). SC1: format profile of
label tokens vs text tokens; q-rate binomial z. SC2: for each Z/A/C
ring locus with ≥8 words, Spearman ρ(position, value) and around-ring
lag-1 autocorrelation vs shuffle; ring vs text I-count histograms.
SC3: I-count × section contingency *within each Currier language*
(removing the known dialect shift), sections with n≥100. SC4:
type-token ratio of labels vs text at matched n=1,024 (200
subsamples), singleton counts.

## Key results

| Candidate | Fingerprint | Result |
|---|---|---|
| SC1 designator / **q = link** | labels q-starved, reduced grammar | **CONFIRMED**: q 0.011 vs 0.155 (**z=−12.8**); gallows-initial 0.038 vs 0.103; untyped 64% vs 45%; length ≈ equal |
| SC2 degree / base-60 rings | value ~ ring position | **DEAD**: mean ρ=−0.057 (z=−2.1, wrong sign); autocorr −0.031 vs shuffled −0.066; ring I-counts 0.06/0.29/**0.63**/0.01 ≈ text 0.02/0.34/**0.61**/0.02 — 3-peaked, not flat |
| SC3 quantity / contextual values | section-dependent counts beyond dialect | **ALIVE**: within-A χ²=42.9 (p=1.2×10⁻⁷), within-B χ²=134.6 (p=1.3×10⁻²⁴), V≈0.11 — e.g. B-section 53% count-2 vs Herbal-B 68% count-3 |
| SC4 name-like labels | high TTR | **CONFIRMED**: TTR 0.730 vs 0.572 (ratio 1.28); **634/748 label types unique**; top repeats are single glyphs (o/y/s — likely stray marks) |

## Interpretation

- **The q=link confirmation is the gem** — and it is *cross-modal*: a
  role assigned to q from pure text statistics (a connective) made a
  falsifiable prediction about the *drawings* (words attached to
  isolated objects should almost never carry q), and it held at 13σ.
  This is the strongest evidence yet that the format roles are real
  functional categories, not statistical shadows.
- **Labels are designators**: reduced grammar (fewer modes, fewer
  values, no links), name-like uniqueness (85% singletons). Whatever
  labels denote, they behave like *names of the drawn things*.
- **The base-60/degree reading of ring labels dies honestly**: the one
  place the manuscript draws an ordered angular scale, the words on it
  ignore their position. If base-60 structure lives in the manuscript
  (cf. the f57v 5° graduation, voynich-base60-f57v), it is in the
  *diagram geometry*, not in the ring-word values. The two results are
  compatible: a graduated instrument whose ring TEXT is names, not
  degree indices.
- **Sections shape values beyond dialect** — necessary for any
  contextual semantics, not sufficient for quantities specifically.

**What this does NOT show:** what any label names; SC3's shifts could
be sub-register drift rather than content.

## Canon disposition

None — Voynich lab data; no canon change, no version bump. (The SC2
kill is worth carrying into any future D360/f57v discussion: graduation
in the drawing, not in the words.)

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-semantic-candidates/semantic_candidates.py
```
