---
topic: voynich-gchoice-bitstream
title: "Is the format's one free choice — the E/I type in plain-gallows words — a signal?"
question: "Extract the E/I value-type choice of every plain-gallows word as a bitstream in reading order: is it random-like (generated artifact), grammar-determined (context closes the slot), or patterned (a channel)?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [gchoice_bitstream.py]
runs: [run-2026-08-07d.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "entropy identities (fair coin = 1 bit)", "iid synthetic: runs z=−2.47, lag-1 phi=+0.018 — inside bands", "permutation nulls throughout"]
verdict: "PATTERNED, LONG-MEMORY — the 6,783-bit stream (p(E)=0.656, H=0.928 bits) is emphatically not iid: runs z=−23.5, lag-1 phi=+0.285 decaying only to +0.174 at lag 15, per-page overdispersion z=+76 (pages range p(E)=0.29→1.00). It is also NOT grammar-determined: legitimate local features (gallows letter, q, previous word type, line position) absorb just 6% of the entropy (residual 94%); the closer-unit feature (MI 0.747) is reported but excluded as circular — the closer IS the type tag. Page identity absorbs 0.173 bits and clustering persists after page-centering (lag-1 phi +0.101). The choice behaves like a slowly drifting STATE variable — page-level settings plus within-page persistence — with ~0.76 bits/word residual entropy. Side observation: gallows p inverts the preference (p(E)=0.16 vs k/t ≈0.67), confounded with its paragraph-initial habitat."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Is the format's one free choice a signal?

## Question

voynich-mode-type-syntax showed every slot of the word grammar is
close-to-deterministic except one: plain-gallows words choose their
value type freely (~67% E / 33% I). If the system carries per-word
payload, it must live in that choice. Three pre-registered outcomes:
random-like (generated artifact), grammar-determined (the slot closes
under context), patterned (a channel).

## Method

All plain-gallows typed words (marker G, no bench, E-only or I-only)
from paragraph loci in reading order: 6,783 bits (E=1). Tests: B1
entropy and H(bit|prev) vs shuffle null; B2 Wald–Wolfowitz runs; B3
autocorrelation lags 1–15 vs 95% permutation band, plus within-line
pairs; B4 per-page overdispersion (χ² across 76 pages with ≥20 bits)
and per-language split; B5 mutual information with local features and
conditional entropy under the legitimate-feature combo, with the
circular feature (closer unit = the type tag itself) flagged and
excluded from the verdict; lag-1 recomputed after per-page
mean-centering to separate within-page clustering from page bias.

## Ground truth & validation

Anchors exact; entropy identities; a 20,000-bit iid synthetic stream
scores inside all bands (runs z=−2.47, lag-1 +0.018); every MI quoted
against its permutation null (the page feature's null bias, 0.0235
bits from 220+ categories, is stated and netted).

## Key results

| Test | Result |
|---|---|
| Stream | n=6,783 · p(E)=0.6563 · H=0.9283 bits |
| B1 serial info | H(bit|prev)=0.8705 — prev bit carries 0.058 bits (null 0.0001) |
| B2 runs | 2,188 observed vs 3,061 expected — **z=−23.5** |
| B3 autocorr | lag 1 **+0.285** · lag 3 +0.220 · lag 8 +0.191 · lag 15 **+0.174** (band ±0.025) — slow decay; within-line pairs +0.309 |
| B4 pages | overdispersion **z=+76.3**; extremes: f95r1/f105v p(E)≈0.30 vs f41r/f102r2 p(E)=1.00; A 0.676 vs B 0.651 |
| B5 local features | gallows letter 0.022 · prev type 0.020 · position 0.003 · q 0.002 bits — combo residual **94%** of H(bit) |
| B5 circular flag | closer unit MI=0.747 — excluded (the closer *is* the type tag) |
| B5 page + residual | H(bit|page)=0.755; after page-centering, lag-1 phi **+0.101** |
| Side | gallows **p**: p(E)=0.163 (n=159) vs k 0.675 / t 0.661 — confounded with paragraph-initial position |

## Interpretation

**Not random, not grammar — patterned, with long memory.** The iid
reading is dead (runs z=−23.5; every lag outside the band), and the
grammar-determination reading is dead too: everything a scribe's local
context provides absorbs 6% of the choice's entropy. What remains is
structure at two scales — a strong page-level bias (whole pages run
nearly pure-E, others two-thirds-I) and genuine within-page
persistence beyond that bias (phi +0.101). The choice behaves like a
**slowly drifting state variable**: a dial set per page and nudged
within the page, carrying ~0.76 bits/word of residual entropy (order
5×10³ bits across the stream *if* it were a message channel).

Three generators are compatible with a drifting state and cannot be
separated here: content that drifts (topics), a mechanical parameter
that drifts (a wheel setting carried between words and reset by page),
or copy-propagation (echoing recent words propagates their type). What
would separate them: change-point structure against codicological
boundaries (quires, sections, paragraph starts) and whether the state
sequence repeats across pages — the natural next topic.

**What this does NOT show:** no decoding, no proof of message content
— capacity is not communication.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-gchoice-bitstream/gchoice_bitstream.py
```
