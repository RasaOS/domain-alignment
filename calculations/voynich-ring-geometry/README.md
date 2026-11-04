---
topic: voynich-ring-geometry
title: "The zodiac tests re-run in true angular order (word coordinates)"
question: "With per-token word coordinates replacing the transcription-order proxy: was the old ordering faithful (R1), and do decan clustering (R2), the planetary 7-cycle (R3), or cross-ring angle alignment (R4) appear in true ring geometry? Plus suffix × radius band (R5), invisible to sequence data."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [ring_geometry.py]
runs: [run-2026-08-07l.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "coords type-index mapping spot-checked per page", "angle identities", "cyclic-lag detector on planted 28-length 7-cycle: 1.00/0.00 PASS", "label match rate LSI↔voynichese 362/364 = 99%"]
verdict: "NULLS CONFIRMED IN TRUE GEOMETRY; PRIOR CAVEAT RETIRED — R1: transcription order tracked the actual rings at mean best-rotation |ρ|=0.945 (min 0.539), so voynich-sign-structure's nulls were already near-true-order and now stand as STRONG nulls. In real angular order: R2 same-suffix clustering z=+1.3 (wrong side — no decan/term blocks); R3 no lag peak (pre-registered lag-7 z=−0.6; scattered ±2.5 elsewhere); R4 cross-ring absolute-angle alignment z=−1.4 (mildly aligned side, not significant; orientation caveat). NEW LEAD R5: suffix composition differs by RADIUS band — inner rings r 18%/m 10% vs outer y 48% (descriptive ~2–2.7σ) — the first suffix signal tied to any spatial variable. Data: voynichese per-token coordinates (Apache-2.0) via YaleDHLab/voynich @ c4d36f4, committed under coords/; 21 ring bands recovered by radius-gap clustering."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study; supersedes the ordering caveat of voynich-sign-structure)
---

# The zodiac tests in true angular order

## Question

voynich-sign-structure's nulls carried a load-bearing caveat:
transcription order proxied ring order. Per-token word coordinates
(the voynichese project's spatial bindings, found bundled in
YaleDHLab/voynich and committed here under coords/) give every zodiac
label a true (angle, radius) about its page's ring system — removing
the caveat, adding the radius dimension, and enabling the absolute-
angle roster test.

## Method

Coordinates: `coords/<page>.json` = [types, tokens], token =
[type_idx, x, y, w, h]; page center = token centroid; label matching
against the LSI label multisets by word identity (362/364 = 99%);
ring bands by radius-gap clustering (gap > 15% of range, ≥8 members)
→ 21 bands. R1: per band, best cyclic-rotation/direction Spearman
between LSI sequence rank and angular rank. R2: mean circular
distance same-suffix vs different-suffix pairs (rotation-invariant)
vs suffix shuffles. R3: cyclic lag agreement, lags 1–10 (lag 7
pre-registered), detector validated on a planted 28-length 7-cycle.
R4: mean angular distance between cross-page occurrences of recurring
names vs a resampling null (uniform expectation π/2). R5: suffix
inventory per radius band.

## Key results

| Test | Result |
|---|---|
| R1 order audit | best-rotation \|ρ\| mean **0.945** (min 0.539, max 1.000) over 19 bands — Stolfi transcribed the rings nearly in order; **prior nulls upgrade from weak to strong** |
| R2 decan/term clustering | obs +0.048 rad vs null +0.009±0.031 — **z=+1.3, wrong side** (same-suffix pairs are not closer) |
| R3 lag scan | lag-7 **z=−0.6** (pre-registered); extremes lag-2 −2.5, lag-6 +2.4, lag-9 +2.2 — scattered, no cycle |
| R4 absolute-angle roster | 75 cross-page pairs, mean 1.429 rad vs 1.571±0.102 — **z=−1.4**, aligned side but not significant (page-orientation caveat) |
| R5 suffix × radius | inner band: y 36% · **r 18%** · l 13% · **m 10%** — outer band: **y 48%** · l 13% · r 8% (descriptive; ~2–2.7σ on the y and r contrasts) |

## Interpretation

**The positional-astrology question is now closed with strong nulls.**
The order audit shows the earlier sequence-based tests were already
operating at ρ≈0.95 to true ring order, and the re-runs in genuine
angular geometry reproduce every null: no decan blocks, no terms
runs, no planetary 7-cycle. The suffix system of the zodiac names is
not positional — in sequence or in space. The mildly-aligned R4
(z=−1.4) is logged as-is: with only 75 pairs and an orientation
assumption, it neither claims nor excludes a weak absolute-angle
convention.

**The one new opening is radial, not angular**: inner rings prefer
the r/m suffixes, outer rings the y suffix. Inner vs outer ring is an
iconographic variable (the VM zodiac's inner figures differ from
outer ones in dress and posture on several signs), so this is the
first suffix signal tied to any spatial — and plausibly attributive —
variable. It is descriptive here (~2–2.7σ, bands pooled coarsely);
a proper test (suffix × band with per-page stratification, and
ultimately suffix × figure attributes from the scans) is the
follow-on.

**What this does NOT show:** meanings; R5 is a lead, not a result.

## Correction (2026-08-07, later same day)

`voynich-suffix-radius` ran the R5 lead through per-page
stratification and **it did not survive** (pooled p=0.21; direction a
coin flip across pages, 6/12). The inner-r/m vs outer-y pattern was a
page-composition artifact of pooling. R5 is withdrawn as a lead; the
angular nulls of this topic stand unaffected. See
`../voynich-suffix-radius/`.

## Canon disposition

None — Voynich lab data; no canon change, no version bump. Supersedes
the ordering caveat in `voynich-sign-structure` (pointer added there).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-ring-geometry/ring_geometry.py
```
