---
topic: voynich-suffix-radius
title: "Stratified test of the radial suffix lead — does it survive per-page controls?"
question: "voynich-ring-geometry's R5 lead (inner rings r/m-rich, outer y-rich, pooled ~2–2.7σ) tested properly: within-page median-radius strata, per-suffix permutation z, cross-page direction consistency, continuous dose-response, and the E/I-type version of the same question."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [suffix_radius.py]
runs: [run-2026-08-07m.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "detectors: planted radial synthetic scores d(y)=+1.00/d(r)=−1.00, iid stays dark", "5,000-fold within-page shuffle nulls"]
verdict: "THE LEAD DIES — both pre-registered criteria fail: S1 pooled L1 p_perm=0.214 (needed <0.01), with every per-suffix z under ±1.6 (y +1.3, m −1.5, l −1.4); S2 the y-effect direction is a coin flip across pages (outer-richer on 6/12, binomial p=0.61); S3 dose-response mild and sub-threshold (y z=+1.6). The pooled 'inner r/m vs outer y' pattern of ring-geometry R5 was a page-composition artifact — pages with different suffix mixes contributing unevenly to pooled bands. Faint residual: the E/I-type version (S4) shows E-values trending outer (+0.093, z=+2.1) — logged as a residual, not a result. Net for the zodiac thread: the suffix morphology shows NO spatial correlate that survives controls — neither angular nor radial; the suffix-attribute hypothesis now rests entirely on figure iconography, and non-referential morphology gains ground."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study; corrects the R5 lead of voynich-ring-geometry)
---

# Does the radial suffix lead survive stratification?

## Question

ring-geometry's R5 was descriptive pooling across pages — vulnerable
to composition artifacts (a y-rich page contributing mostly outer-band
labels fakes a radial effect with zero within-page structure). The
proper test stratifies within pages. Pre-registered: the lead is REAL
only if the pooled statistic clears p<0.01 AND the direction is
majority-consistent across pages.

## Method

362 matched zodiac labels (12 pages) with within-page radius
percentiles (rank-based, from the committed voynichese coordinates).
S1: within-page median split → pooled suffix×half shares, L1
statistic and per-suffix (outer−inner) diffs vs 5,000 within-page
suffix shuffles. S2: per-page sign of the y-effect, binomial. S3:
mean radius percentile per suffix vs shuffles (no binning). S4: same
machinery on value type (E / I / none; bare a/o+n/r/m groups counted
I). Detectors validated on a planted radial synthetic and an iid one.

## Key results

| Test | Result |
|---|---|
| S1 pooled | L1 obs 0.220 vs null 0.174±0.060 — **p_perm=0.214** (bar: <0.01) |
| S1 per-suffix | y +0.067 (z=+1.3) · m −0.046 (z=−1.5) · l −0.055 (z=−1.4) · r −0.001 (z=0.0) — none near threshold |
| S2 consistency | outer-y-richer on **6/12 pages** (p=0.61) — a coin flip; per-page effects span −0.33 to +0.36 |
| S3 dose-response | y mean pct 0.525 (z=+1.6) · m 0.436 (z=−1.3) · l 0.448 (z=−1.3) |
| S4 type version | **E outer +0.093 (z=+2.1)** · I inner −0.054 (z=−1.2) — the strongest residual, sub-threshold |

## Interpretation

**The R5 lead was a pooling artifact and is withdrawn** (correction
pointer added to voynich-ring-geometry). Under honest stratification
the suffix system shows no radial organization: the apparent inner-r/m
vs outer-y split does not exist within pages, and its direction flips
page to page. With the angular nulls already strong, the zodiac
label morphology now has **no spatial correlate at all** in this
data. The S4 residual (E-typed names trending outer at z=+2.1) is
recorded for completeness — it is exactly the kind of signal that
died at the next level of controls once already this session, and is
treated accordingly.

Standing of the semantics hunt after fourteen Voynich topics: the
suffix-attribute hypothesis survives only in its iconographic form
(suffix vs the drawn figure's features — requires image annotation),
and the rival — the suffixes as non-referential morphology of the
naming system — is strengthened by every spatial null. The honest
prior now leans toward the naming system inflecting for its own
internal reasons, exactly as the body text does.

## Canon disposition

None — Voynich lab data; no canon change, no version bump. Corrects
`voynich-ring-geometry` R5 (pointer added there).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-suffix-radius/suffix_radius.py
```
