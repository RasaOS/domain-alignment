---
topic: voynich-label-lexicon
title: "The label lexicon, extracted against its drawn-object classes"
question: "Extract every label word with its parsed format and the class of drawn object it attaches to; profile classes, find cross-class shared labels, test whether page text mentions its own labels, and check zodiac naming discipline."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [label_lexicon.py]
runs: [run-2026-08-07i.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "parse spot-checks", "1,000-fold permutation nulls (L3)", "subtype × section mapping printed for audit"]
verdict: "LEXICON EXTRACTED (748 types / 1,024 tokens → label-lexicon.tsv) with three findings — (1) the o-designator: labels are o-initial at 0.49–0.69 across every object class (zodiac 0.66, tubes 0.69, stars 0.59, jars 0.49) vs 0.21 in running text — 'o' behaves as a name-marker/article on designators, generalizing the old star-label lore to ALL drawn objects; with q≈0 and gallows-rich cores, label grammar = [o][mode][name-core]. (2) SELF-REFERENCE IS NULL: P(label word occurs in its own page's text)=0.109 vs 0.098 random-page (z=+1.2) and 0.104 same-section (z=+0.6) — the text does NOT name its drawings; the naive descriptive-herbal reading fails, favoring register-split or non-referential text. (3) Zodiac naming discipline: 4.1% duplicates within a sign's ~30 figures, but 40 label types recur across signs (otal on 5 signs) — distinct names within a ring, recurring name-stock across rings. Cross-class shared labels: 89/748, mostly stray single glyphs plus a small generic set (otal, daiin, am, dy) spanning 3–5 classes."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# The label lexicon, extracted against its drawn objects

## Question

voynich-semantic-candidates showed labels are name-like designators.
This topic extracts the lexicon itself — every label word, parsed,
mapped to its drawn-object class — as the closest thing to a Rosetta
surface the manuscript offers, and runs four pre-registered tests.
The drawings are not inspected: object classes come from the
transliteration's locus subtypes (Lf flask, Ls star, Ln nymph, Lz
zodiac figure, Lt tube, Lc container, L0 generic) × page section,
with the subtype×section survey printed for audit.

## Method

Locus-type-aware reload; 1,024 label tokens / 748 types. L1 per-class
format profiles (≥40 tokens). L2 cross-class shared types. L3
self-reference: P(label word ∈ own page's paragraph text) vs two
1,000-fold permutation nulls (random text-page; random same-section
page). L4 zodiac within-page duplicate rate and cross-page repeats.
Deliverable `label-lexicon.tsv`: word, n, compact parse (q|mode|type|
closer — approximate for bare count-1 forms), object classes, pages.

## Key results

| Finding | Numbers |
|---|---|
| **The o-designator** | o-initial: zodiac 0.66 · tube 0.69 · star 0.59 · nymph 0.54 · jar 0.49 vs **text 0.21**; q ≤ 0.03 everywhere; gallows-rich (0.55–0.67) |
| **Self-reference null** | own-page 0.109 vs random 0.098±0.010 (z=+1.2), same-section 0.104±0.009 (z=+0.6) — **no effect** |
| Zodiac discipline | 12 pages, 364 tokens; within-page duplicates **4.1%**; 40 types recur across signs (otal ×5, am/oky/ar ×4) |
| Cross-class labels | 89/748; real words spanning 3–5 classes: **otal** (10), **daiin** (7), am (8), dy (7); rest mostly stray single glyphs |
| Class exception | text:item labels (key-like sequences on text-only pages) look like *text*, not labels: o-init 0.11, q 0.085 — the designator profile is specific to drawn objects |

## Interpretation

- **Label grammar is a name-form**: `[o][mode][core]`, q-starved,
  o-fronted across every drawn-object class. The old lore that star
  names begin with o generalizes manuscript-wide — 'o' on a label
  behaves like a designator marker (an article, a "№", a *nomen*
  sign). Under the format reading: labels use the same instruction
  inventory in a restricted register — names are instructions with
  the linkage stripped.
- **The self-reference null is the sharpest semantic constraint yet**:
  a genuine descriptive herbal names its plant in the text. This text
  does not name its drawings — label vocabulary and body vocabulary
  are disjoint at chance level even within the same page. Surviving
  readings: (a) labels and text encode referents in different
  registers (a name-code vs a text-code); (b) the body text is not
  *about* the drawn objects at all — consistent with the
  system/generated picture of the previous topics. Killed: the naive
  "text discusses the labeled thing by name" model.
- **Zodiac naming is disciplined**: ~30 distinct names per sign, with
  a recurring name-stock across signs — the structure of a repeating
  roster (days? stations? a cycle of figures), not of one-off
  captions.

**What this does NOT show:** referents. The lexicon is now a committed,
queryable surface for any future mapping attempt (e.g., aligning
recurring zodiac names against calendrical rosters, or jar labels
against pharma-section ingredient lists).

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-label-lexicon/label_lexicon.py
```
