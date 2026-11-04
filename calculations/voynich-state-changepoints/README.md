---
topic: voynich-state-changepoints
title: "Where does the drifting E/I state switch — physical, content, or recency boundaries?"
question: "The free-slot bitstream behaves as a drifting state. Do its switches align with physical structure (pages/quires — mechanism), content structure (sections — meaning), or nothing but recency (copying)?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [state_changepoints.py]
runs: [run-2026-08-07e.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "change-point detector validated: planted 0.9→0.3 switch found exactly at 1500/1500, iid noise → 0 change-points", "all alignment stats vs 500–1000-fold permutation nulls"]
verdict: "PHYSICAL, NOT SEMANTIC — state jumps concentrate at page turns (z=+6.6) and quire breaks (z=+2.8, largest raw jump 0.248), while SECTION/CONTENT changes add nothing (z=−0.3); 16/29 unsupervised change-points sit within 5 bits of a page turn (distance z=−3.2). Page states form ≥3 levels (mixture BIC K=3 6591 < K=2 6703 < K=1 7385; components ≈0.43/0.71/0.89), are smooth in foliation order (adjacent-page r=+0.349, null ±0.24; +0.439 within-section), section explains 29% of variance (η²=0.291, p<0.001 — but sections are contiguous page-runs, so this partly restates the smoothness), and the dial RELAXES within each page (p(E) by line-quintile 0.710→0.632, despite I-preferring p-gallows sitting in Q1). Mechanism + drift supported; meaning-driven switching unsupported."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Where does the drifting E/I state switch?

## Question

voynich-gchoice-bitstream left three generators standing for the
drifting free-slot state: mechanism (settings tied to physical
structure), meaning (content-driven), copying (recency only). They
predict different switch geometry — tested here on the same 6,783-bit
stream with its codicological metadata (page, quire $Q, section $I,
paragraph-unit starts).

## Method

C1: local jump |p_before − p_after| (25-bit windows) at each boundary
type (line, unit start, page, quire, section change) vs the same
statistic at random positions (500 permutations). C2: unsupervised
binary segmentation (Bernoulli likelihood, 2·ln(n) gain threshold,
min segment 15; detector validated on a planted switch and on iid
noise), then distance from detected change-points to nearest
page/section/unit boundary vs random placement. C3: page-state
structure — K=1/2/3 binomial-mixture BIC over the 76 pages with ≥20
bits; η² of page-state by section with permutation null; adjacent-page
correlation in foliation order (and within-section only); within-page
drift by line quintile.

## Key results

| Test | Result |
|---|---|
| C1 jumps | page **z=+6.6** (0.213 vs 0.153) · quire z=+2.8 (raw 0.248, 15 boundaries) · line z=+7.2 · unit z=+2.7 · **section z=−0.3** |
| C2 change-points | 29 detected; **16/29 within 5 bits of a page turn**; distance to page z=−3.2, to unit z=−3.0 (collinear with page starts), to section z=−0.3 |
| C3 mixture | BIC: K=1 7385 → K=2 6703 → **K=3 6591** (components ≈0.43 / 0.71 / 0.89) — multiple levels, not binary, not single |
| C3 section | η²=0.291 (null 0.067±0.039, p<0.001) — with the collinearity caveat: sections are contiguous page-runs |
| C3 adjacency | foliation-order r=+0.349 (null 95% ±0.24); within-section adjacent pages r=+0.439 — carry beyond section membership |
| C3 within-page | p(E) by line quintile: **0.710 → 0.659 → 0.646 → 0.650 → 0.632** — monotone-ish relaxation (understated: I-preferring p-gallows live in Q1) |

## Interpretation

The switch geometry is **physical**. The state resets where the *codex*
breaks — page turns and quire boundaries — and content changes add no
switching of their own (the section jump is exactly at chance, and the
unsupervised change-points ignore section boundaries that don't
coincide with page turns). Around the resets the state field is smooth:
neighboring pages carry similar settings (even within a section), the
per-page levels cluster around ≥3 values rather than two poles or a
single mean, and within each page the dial relaxes gently downward.

Against the three readings: **mechanism + drift is the surviving
combination** — a setting associated with the physical act of writing
(re-established at each page, carried loosely from the previous one,
decaying through the page), not a code that switches with subject
matter. Meaning-driven switching is unsupported: the η²=0.291 section
effect is real but ambiguous (sections occupy contiguous page-runs, so
a smooth codicological field produces section-level differences for
free — and per-section *conventions* would too). Pure recency-copying
alone under-predicts the sharp page-turn jumps.

For the wheel model specifically: this is precisely the signature of
**a per-page configuration** — set when a page is begun (near the
previous page's setting, or the section's habit), drifting as the page
fills. It is equally the signature of a scribe's habit parameter
(ductus/fatigue). What it is NOT the signature of: a message whose
content changes mid-page, or a topic-code.

**What this does NOT show:** which physical parameter the state is
(wheel setting, exemplar, scribe, day of work); scribe-hand metadata
(Davis's five hands) is not in this transliteration — cross-checking
state levels against hand assignments is the natural sequel.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-state-changepoints/state_changepoints.py
```
