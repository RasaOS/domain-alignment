---
topic: voynich-state-scribes
title: "Is the drifting E/I state the scribe — or the system?"
question: "Cross-check the per-page free-slot state against scribal hands: does hand membership absorb the state variance (state = writer's habit), or does a single hand reproduce the full state range (state = system parameter)?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [state_scribes.py]
runs: [run-2026-08-07f.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "eta^2 machinery validated on synthetic random values (0.119 vs null 0.127±0.057, p=0.48)", "within-hand spread compared against parametric binomial simulation at the hand's own mean"]
verdict: "STATE = SYSTEM, NOT SCRIBE — Currier hand 2 alone (32 of the 48 assessable pages) spans p(E) 0.32→1.00 with sd 0.185 against a binomial-noise expectation of 0.066 (z=+12.4, massively overdispersed): one writer set the dial across essentially the manuscript's full state range, page by page, smoothly (within-hand adjacent-page carry r=+0.335), with page-turn jumps fully present inside a single hand (z=+5.1 same-hand page turns vs z=+5.2 hand changes). η²(hand)=0.204 is not significant (p=0.11) and loses to section (0.255, p=0.017) on the same pages; language explains nothing (0.021). The pre-registered STATE=SCRIBE reading — within-hand spread ≈ binomial noise — is decisively violated. Limitations: Currier hands (LSI 1998 $H), not Davis's 2020 five-scribe refinement (unreachable under this session's egress policy); 28 of 76 pages lack $H; all hands except 2 have ≤6 assessable pages."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study; closes the state-identity question begun in voynich-gchoice-bitstream)
---

# Is the drifting E/I state the scribe — or the system?

## Question

voynich-state-changepoints established the free-slot state as a
per-page setting switching at physical boundaries, leaving two
identities: the writer's habit, or a parameter of the system being
executed. Discriminator: if the state is the scribe, hands should
absorb the variance and a single hand should show only binomial
scatter around its own level; if the state is the system, one hand
should reproduce the multi-level range.

## Method

Hand assignments: Currier's classification from the committed LSI
archive's page headers ($H = 1,2,3,4,5,X,Y; 160 pages). Stated
limitation: Davis's 2020 five-scribe refinement is not in this
transliteration and is not reachable under the session egress policy;
Currier hands map onto it only approximately. Of the 76 pages with
≥20 stream bits, 48 carry $H (hand 2: 32 pages; X: 6; 3: 4; 5,Y: 2;
1,4: 1). Sub-tests: S1 η²(page-state|hand) with permutation null and
per-hand levels; S2 competing η² for hand/section/language on the
same pages + the hand×section collinearity map; S3 bitstream jumps at
hand-change vs same-hand page-turn boundaries, and within-hand
adjacent-page carry; S4 per-hand spread of page states vs 1,000-fold
parametric binomial simulation at the hand's own pooled mean.

## Key results

| Test | Result |
|---|---|
| S1 | η²(hand)=0.204, null 0.128±0.059, **p=0.11** — not significant; hand 2 mean 0.723 but range **[0.32, 1.00]** |
| S2 | Same 48 pages: η² section 0.255 (p=0.017) > hand 0.204 (p=0.13) > language **0.021** (p=0.37); hand 2 spans two sections (12 H + 20 B pages) |
| S3 | jump at hand changes z=+5.2 (0.273); jump at **same-hand page turns z=+5.1** (0.201) — the page-turn reset operates fully within one writer; within-hand adjacent-page carry r=+0.335 |
| S4 | **hand 2: sd(p)=0.185 vs binomial-noise 0.066±0.010 — z=+12.4, overdispersed** (the only hand with ≥8 pages) |

## Interpretation

**The state is a property of the system, not the writer.** The
pre-registered scribe reading required a single hand's pages to
scatter only by sampling noise around that scribe's habitual level.
Instead, Currier's hand 2 — one writer, 32 assessable pages — runs the
dial from 0.32 to essentially 1.00, nearly the manuscript's whole
range, at 2.8× the binomial spread (z=+12.4). The page-turn reset and
the smooth page-to-page carry both live *inside* this single hand, so
the mechanism identified in voynich-state-changepoints (per-page
configuration, set near the previous page's value, relaxing down the
page) is something the scribe *operated*, not something the scribe
*was*. In wheel terms: one person turning a setting page by page.

Confounds, honestly: the design is lopsided (hand 2 is 2/3 of
assessable pages; every other hand has ≤6), Currier hands are not
Davis's scribes, and hand changes are collinear with section changes —
so a *contribution* of writer identity to the state cannot be excluded
(η²=0.204 is nonzero, just not separable from section here). What is
excluded is the strong reading: hand identity as the state's source.
Re-running S4 with Davis's page-to-scribe table, when accessible,
would upgrade the classification; the conclusion is robust to it
unless her Scribe 2 splits Currier hand 2's 32 pages into
state-homogeneous sub-scribes.

**What this does NOT show:** what the per-page setting *is* — only
that its operator ran it across the full range within a single hand.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-state-scribes/state_scribes.py
```
