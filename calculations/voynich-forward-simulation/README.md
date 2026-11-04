---
topic: voynich-forward-simulation
title: "The machine writes: forward simulation from the measured specs"
question: "Build a simulacrum from the measured parts only (compositional word grammar, mode-gated addresses, per-page dial, echo), let it write a full synthetic manuscript on the real page/line scaffold, and score both books with one battery. Which statistics of the real book RESIST mechanical generation?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [forward_simulation.py]
runs: [run-2026-08-07t.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "renderer round-trip: 2,262/2,262 real words re-render exactly from their decomposition (100%)", "battery self-check on the REAL corpus reproduces the notebook's published numbers before any synthetic value is read (top-100 0.437≈0.424, b/ch 2.115≈2.14, address-repeat 0.072≈0.0698)"]
verdict: "THE MACHINE EXPLAINS THE BODY; THREE THINGS RESIST — Grammar-only composition (M0), with NO word memory and NO sequence structure, already reproduces the manuscript's signature statistics: bits/char 2.139 vs real 2.115, top-100 word share 0.426 vs 0.437, TTR 0.496 vs 0.485 — the famous low entropy and the lexicon's concentration are compositional, not memorized. What RESISTS all three generators: (1) LAYOUT — m-final line-end enrichment (real 5.9×, synthetic ~1.0×) and gallows-initial line-start (2.2× vs ~1.0×): deliberate formatting rules, known and unmodelled by design; (2) a small TOP-LEXICON excess — the single most common word carries 0.024 of the corpus vs 0.018 compositional (daiin is ~30% more frequent than grammar predicts: a favored token beyond composition); (3) THE PAGE-VOCABULARY EFFECT — real +0.061, synthetic 0.016–0.026 even with the dial: pages developing their own word-stock is structure beyond the measured mechanism. The residue is now localized: meaning, memory, or copying — if any of the three lives anywhere, it lives in the page-local word choices and the favoritism at the top of the lexicon; everything else is the machine."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study; capstone of the 23-topic sequence)
---

# The machine writes: what resists?

## Question

Twenty-two topics produced a parts list. The strongest validation of
a mechanism is to run it forward: build the simulacrum from the
measured specifications, let it write the whole book, and see which
real statistics it reproduces for free and which resist. What resists
localizes everything the mechanism is *not* — formatting, memory, or
meaning.

## Method

Three nested generators on the real page/line scaffold (layout counts
copied; content generated): **M0 grammar** — each word drawn as
(marker,q) → register → slot from the measured conditionals, surface
rendered compositionally (crust | marker,q,reg; opener | reg; closer
| reg,slot — every field independent given the address; renderer
validated by 100% round-trip on real words). **M1 + dial** — the free
G-mode choice follows a per-page AR(1) with the measured four numbers
(mean .656, page-sd .185, adjacent-r .349, within-page drift
.71→.63). **M2 + echo** — verbatim word repetition at the measured
consecutive-identical rate (0.0096). Battery run identically on real
and synthetic (2 replicates): bits/char (char-bigram, 80/20 page
split), top-100 share, top-word share, TTR@2000, n-family count
distribution, address repeat rate, page-vocabulary effect (max-of-3
same minus cross page), m-final and gallows-initial line enrichments.
Reproduction bar: within 15% relative (5 points absolute for the
count vector).

## Key results

| Statistic | Real | M0 grammar | M1 +dial | M2 +echo | Status |
|---|---|---|---|---|---|
| bits/char | 2.115 | 2.139 | 2.099 | 2.111 | **REPRODUCED** |
| top-100 share | 0.437 | 0.426 | 0.444 | 0.443 | **REPRODUCED** |
| TTR@2000 | 0.485 | 0.496 | 0.480 | 0.480 | **REPRODUCED** |
| count dist (1–4) | .02/.29/.66/.02 | ≈ same | ≈ same | ≈ same | fitted (slots) |
| address repeat | 0.072 | 0.048 | 0.054 | 0.061 | fitted (M2), still short — near-word echoes exceed verbatim echoes |
| top-word share | 0.024 | 0.019 | 0.018 | 0.018 | **RESISTS** (+30% over composition) |
| page-vocab effect | **0.061** | 0.019 | 0.026 | 0.016 | **RESISTS** |
| m-final enrich | **5.91×** | 0.97× | 0.94× | 1.04× | **RESISTS** (formatting, unmodelled by design) |
| gallows-initial | **2.21×** | 1.04× | 0.96× | 1.02× | **RESISTS** (formatting) |

## Interpretation

**The body of the book is the machine.** A generator with *no word
memory whatsoever* — words assembled field-by-field from independent
measured conditionals — reproduces the manuscript's most cited
mysteries: the abnormally low character entropy, the concentrated
lexicon, the type-token profile. The "vocabulary" of Voynichese is,
to first order, not a vocabulary at all: it is what the grammar's
parts multiply out to. Decades of argument about the strange lexicon
are answered by composition.

**Three residues, each now precisely bounded:**
1. **Line formatting** (m-final 5.9×, gallows-initial 2.2×): known,
   deliberate, rule-like — the scribe formats lines; the machine we
   built doesn't. Adding two layout rules would close this.
2. **Top-lexicon favoritism**: the most common word (daiin) is ~30%
   over its compositional expectation. Small, real: the operator had
   favorite full words, not just favorite parts — the first trace of
   *word-level memory*.
3. **The page-vocabulary effect** — the substantive one. Real pages
   develop their own word-stock (+0.061); the simulacrum's pages,
   even with their own dial settings, do not (+0.02). Whatever makes
   a page's words cluster — within-page copying, per-page wheel
   configurations richer than one dial, or *content* — it is not in
   the measured mechanism. **If meaning lives anywhere in this book,
   the forward test says it lives here**, in which words a page
   chooses — and the same residue is equally the signature of
   self-citation copying, so the discriminating question is now
   exactly one: does page-vocabulary clustering decay with in-page
   distance (copying) or hold flat (configuration/content)?

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-forward-simulation/forward_simulation.py
```
