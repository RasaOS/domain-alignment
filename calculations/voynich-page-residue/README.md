---
topic: voynich-page-residue
title: "The last discriminator: is the page residue copying, or a page-level source?"
question: "The forward simulation left one substantive residue — the page-vocabulary effect. Three probes: (R1) do within-page repeats cluster at short line distances (copying)? (R2) does the effect survive deleting repeated tokens (type-choice vs repetition)? (R3) does distinctive vocabulary bleed onto adjacent pages?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [page_residue.py]
runs: [run-2026-08-07u.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "detectors on planted synthetics: copying-page z=−2.7 (bar <−2), configuration-page z=−1.2 (within ±2) — PASS (after correcting a first detector build whose base vocabulary swamped the planted signal; fixed before unblinding)"]
verdict: "BOTH SIGNATURES ARE REAL, AND THE RESIDUE IS NOW FULLY CHARACTERIZED — R1: within-page repeats cluster at short line-distances (Stouffer z=−10.1 across 177 pages; 130/177 negative): local re-use exists. R3: distinctive vocabulary bleeds across page turns (adjacent same-language pages share distinctive types at 2.3× the far rate, Jaccard 0.065 vs 0.028, z=+6.8): the source is local and drifting, not page-locked. BUT R2: deleting every repeated token barely dents the page-vocabulary effect (+0.0681 → +0.0647 vs mechanical ~0.02) — the residue is NOT token repetition; it is a drifting PREFERENCE over word types (stems/addresses) that persists even with each type counted once. Synthesis: above the measured grammar sits a slowly-drifting generative preference — which stems are 'hot' — smooth across lines and adjacent pages, with light verbatim re-use on top. This is simultaneously the precise signature of self-citation-style composition AND of a multi-dimensional wheel configuration drifting through the book AND of slowly-varying content; at text level these are near-observationally equivalent, and the program records that honestly: the text side ends here. External anchors (the images; the staged figure-attribute test; the guarded homophone merge) are the remaining doors."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study; closes the 24-topic text-side program)
---

# The last discriminator: copying, or a page-level source?

## Question

voynich-forward-simulation reduced everything the machine cannot
explain to the page-vocabulary effect (+0.061 real vs ~0.02
mechanical). Two readings survived: local copying (the scribe re-uses
nearby material) vs a page-level source (configuration or content
fixed when the page begins). Stated up front: configuration and
content cannot be separated by this test — what it separates is
LOCAL COPYING from ANY page-level source, and R2 additionally splits
token-repetition from type-choice.

## Method

R1: per page (≥6 lines), mean pairwise line-distance between
occurrences of repeated types (top-20 corpus-global words excluded)
vs 300 within-page token shuffles preserving line lengths; per-page z
pooled by Stouffer across 177 pages. Detectors: a planted
adjacent-repeat page must score z<−2, a same-counts uniform-placement
page must sit within ±2 (first detector build had a
repeat-saturated base vocabulary that swamped the planted signal —
rebuilt with singleton base before unblinding; both pass). R2: the
forward-simulation page-vocab metric recomputed after deleting every
repeated token beyond first occurrence per page. R3: Jaccard overlap
of distinctive types (≥2 occurrences, ≥5× corpus rate) between
same-language page pairs at foliation distance 1 vs ≥5, against
1,000 page-order permutations.

## Key results

| Probe | Result |
|---|---|
| R1 repeat distance | Stouffer **z=−10.1** (177 pages; 130 negative; mean weighted z −1.21) — repeats sit closer than chance |
| R2 dedup collapse | full **+0.0681** → dedup **+0.0647** (mechanical ~+0.02) — **type-choice survives**; the effect is not repetition |
| R3 bleed | adjacent-minus-far overlap +0.0369 vs null −0.0001±0.0054 — **z=+6.8**; adjacent Jaccard 0.065 = 2.3× far 0.028 |

## Interpretation

**The residue is a drifting preference, with light re-use on top.**
All three probes speak with one voice once combined: yes, scribes
re-used nearby material (R1 — modest per page, overwhelming in
aggregate); yes, the material drifts across page turns rather than
resetting (R3); but no, the page-vocabulary effect is not made of
repetition — delete every repeated token and 95% of the effect
remains (R2). What clusters on a page is *which word-types exist
there at all*: a slowly-moving preference over stems and addresses,
riding above the grammar the forward simulation validated.

**Where this leaves the two doors — the honest terminal statement of
the text-side program.** A drifting stem-preference is exactly what
three different worlds produce: self-citation composition (Timm's
family), a wheel configuration richer than one dial drifting as the
operator works, or slowly-varying *content*. At the level of
transliterated text these are near-observationally equivalent — 24
topics of measurement have compressed the entire question of meaning
into this one drifting field and cannot compress it further. The
remaining discriminators are external: the staged figure-attribute
test (images), the four unread f57v key cells (images), and the
guarded split-half homophone merge (the one text attack left, with
its overfitting hazard pre-registered).

## Canon disposition

None — Voynich lab data; no canon change, no version bump. This
record closes the session's text-side program (24 Voynich topics).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-page-residue/page_residue.py
```
