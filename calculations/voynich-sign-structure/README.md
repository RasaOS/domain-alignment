---
topic: voynich-sign-structure
title: "Do the zodiac rings carry positional astrological substructure (decans, planetary 7-cycle, terms)?"
question: "Sign-based astrology predicts internal ring structure: decan blocks (3×10°), planetary rulers cycling with period 7, and ~5 unequal term blocks per sign. Does the label-suffix sequence around each ring show any of the three fingerprints?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [sign_structure.py]
runs: [run-2026-08-07k.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "detector validation: planted 7-cycle ring scores lag-7 agreement 1.00 / lag-6 0.00; planted 3-block ring scores ZS1 +1.00; iid rings stay dark (ZS1 −0.009, lag-7 0.138)", "shuffle nulls throughout (500–2,000-fold)"]
verdict: "ALL THREE NULL (weak evidence, detectors validated) — ZS1 decan blocks: same-third vs cross-third suffix agreement z=+0.0; ZS2 planetary cycle: no lag peak anywhere (pre-registered lag-7 z=+0.6; only lag-1 mildly positive z=+1.7, matching the earlier weak adjacency signal); ZS3 terms: total constant-suffix runs z=−1.7 (blockier than chance but under threshold) — with the blockiness concentrated in three rings (f72v1/f72v3 longest runs 9, f73r 13 runs over 29 labels, longest 7, vs 2–4 elsewhere), suggestive of sign-specific block patterns but not significant in aggregate. Suffix inventory: y 158 · l 48 · r 47 · n 32 · m 27 · s 25 · d 11 (seven main suffixes, but frequencies far from cyclic-uniform). The suffix morphology is NOT positional within rings on this transliteration's ordering — the caveat is load-bearing: transcription order proxies ring order and multi-ring pages are concatenated, which blurs real positional structure, so these nulls are weak; the positional-astrology hypotheses need an image-verified ring order to be retired definitively."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Do the zodiac rings carry positional astrological substructure?

## Question

After the calendar-cycle kill and the generative-morphology finding
(voynich-zodiac-roster), CKR's refinement: the organization should be
zodiacal, not civil-calendar. The degree-personification tradition
(monomoiriai / Astrolabium Planum) predicts *sign-internal* structure:
decans (3×10°), planetary degree-rulers cycling in Chaldean order
(period 7), and Egyptian terms (~5 unequal planet-ruled blocks with
sign-specific lengths). Each leaves a distinct fingerprint in the
suffix sequence around a ring. Readings pre-registered; the suffix set
{l,m,r,s,y,d(,n)} is planet-sized, which motivated ZS2 specifically.

## Method

The 12 zodiac rings (364 labels; suffix = final glyph-unit). ZS1:
P(suffix agreement | same third) − P(agreement | cross third) vs
within-ring shuffles. ZS2: P(suffix_i = suffix_{i+lag}) for lags 1–10
vs per-lag shuffle bands (lag 7 pre-registered). ZS3: total maximal
constant-suffix runs vs shuffles (fewer = blockier), with per-ring
run detail. Detector validation: planted 7-cycle, planted 3-block,
and iid synthetic rings must score 1.00 / +1.00 / dark respectively —
they do.

## Key results

| Test | Result |
|---|---|
| ZS1 decans | obs −0.0002 vs null −0.0006±0.0105 — **z=+0.0** |
| ZS2 lag scan | lag-7 z=+0.6 (pre-registered): **no peak**; no lag beyond ±1.7; lag-1 +1.7 echoes the earlier weak adjacency |
| ZS3 terms | 262 runs vs 272.6±6.3 — **z=−1.7**, under threshold; blockiness concentrated in f72v1 (longest run 9), f72v3 (9), f73r (7; 13 runs/29 labels) vs 2–4 elsewhere |
| Suffix inventory | y 158 · l 48 · r 47 · n 32 · m 27 · s 25 · d 11 — seven suffixes, non-uniform |

## Interpretation

The three positional-astrology fingerprints all fail on this
transliteration: suffixes do not organize by ring third, do not cycle
with period 7, and form only marginally-blocky runs. With validated
detectors these are honest nulls — but they are **weak** nulls, and
the record says so: transcription order stands in for ring order, and
multi-ring pages are concatenated outer→inner, both of which smear
exactly the structure being sought. The suggestive residue — three
rings carrying most of the run-blockiness with runs of 7–9 — is the
right shape for sign-specific term blocks and the wrong sample size to
claim them.

Net for the semantics hunt: within what this data can see, the
zodiac suffix morphology is **not positional**. The surviving
hypotheses are (a) suffix encodes an *attribute of the drawn figure*
(the nymphs' known iconographic variables — posture, dress, star) and
(b) suffix is non-referential morphology of the naming system. Both
require the images (figure-level annotations + true ring order from
the scans) — the first tests in this program that cannot be run from
the transliteration alone.

## Update (2026-08-07, later same day)

`voynich-ring-geometry` obtained true per-word coordinates and re-ran
these tests in actual angular order. The order audit found
transcription order tracked the rings at mean |ρ|=0.945 — the caveat
above was real but small — and all three nulls REPRODUCE in true
geometry. **These nulls are hereby upgraded from weak to strong.** See
`../voynich-ring-geometry/`.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-sign-structure/sign_structure.py
```
