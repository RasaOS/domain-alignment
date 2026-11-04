---
topic: voynich-emission-syntax
title: "Do the emission closers select the continuation — or only close the key?"
question: "The emissions are typed closers (n=value-close, r=shared, m=line-closer, y=E-seal). Do they merely close, or does the closer choice condition the NEXT word beyond position and register — i.e., are ar-keys and aiin-keys selecting different continuations? Decisive control: minimal pairs (dain/dair/daim) holding the entire word constant except the closer letter."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [emission_syntax.py]
runs: [run-2026-08-07y.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "E1 planted-syntax detector z=+809.5 fires / independence twin z=−0.6 quiet", "E2 minimal-pair detector z=+59.4 fires / independence twin z=−1.1 quiet — all validated before unblinding"]
verdict: "EMISSION SYNTAX — the closer choice conditions the next word at every level of control. E1 (position-stratified, all four closers): MI(closer; next-first-unit)=0.170 bits, z=+294 — but this pools register adjacency. E1b (register controlled — I-family prevs only, labels n/r/m): MI=0.044 bits vs null 0.007, z=+38.7 on the primary feature; marker z=+29.0, register z=+10.5, q-start z=+6.0 — n-closes and r-closes are followed by measurably different words even with position fixed and the E-register removed. E2 (minimal pairs — 15 families like dain/dair/daim, 3,228 pairs, family×position stratified): z=+2.3, p_perm=0.011 — passes its pre-registered ≥2 bar: the closer LETTER itself, with the whole rest of the word held constant, still shifts the continuation (marginal, honestly reported). E3 direction: after an n-close the machine goes E (chedy/ol/chey follow); after an r-close it stays I (aiin/ar/ol follow); after a y-close the q-link fires (P(q-next)=0.285 vs 0.083/0.063) and y echoes y (0.468). The emissions are not punctuation — they are HANDOFFS: the closer type of word t is a state signal that biases the register and linkage of word t+1. The grammar is not just within-word; it reaches across the space."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Do the emissions select the continuation?

## Question

The emission synthesis established WHAT the closers are (typed,
nested closures: n/r/m/y with distinct count peaks, fixities, layout
duties). The open question it left: do they only *close* the key, or
does the emission choice *select what comes next*? Three confounds
pre-handled: position (stratified everywhere), register clustering
(E1b removes the E-register entirely), and the-word-not-the-closer
(E2 minimal pairs — families identical except the final letter).

## Key results

| Probe | Result |
|---|---|
| E1 all closers | MI(closer; next-first-unit)=0.170 bits, **z=+294** (pools register adjacency) |
| E1b register-controlled | MI=0.044 vs null 0.007 — **z=+38.7**; marker +29.0, register +10.5, q-start +6.0 |
| E2 minimal pairs | 15 families, 3,228 pairs: **z=+2.3, p_perm=0.011** — passes the ≥2 bar (marginal) |
| E3 direction | after **n** → E-words (chedy, ol, chey); after **r** → I-words (aiin, ar, ol); after **y** → q-link 0.285 vs 0.08/0.06, y-echo 0.468 |

Pre-registered readings: EMISSION SYNTAX if E1b ≥3 AND E2 ≥2 —
**met**. All four detectors validated before unblinding.

## Interpretation

**The emissions are handoffs, not punctuation.** With position fixed
and the E-register removed, an n-closed word and an r-closed word are
followed by measurably different material (z=+38.7); and in the
hardest test — dain vs dair vs daim, the same word to the last letter
— the closer alone still shifts what follows (z=+2.3, p=0.011,
reported as the marginal result it is). The direction is coherent
with everything measured before: **n closes a value and hands off to
the E-register** (bench words follow); **r keeps the machine in the
I-register** (more keys follow); **y seals an E-word and calls the
q-link** (P(q-next) jumps 4×) or chains another E-word (echo 0.468).
Combined with the register typing and count co-selection, this
settles the synthesis question: the emission choice is part of the
*sequence* grammar, not just the word grammar — ar-keys and aiin-keys
are different functional objects that steer the machine differently.
Note the asymmetry of evidential weight: the E1b effect is large and
unambiguous; the E2 minimal-pair effect is real but small, meaning
most of the conditioning rides on the whole key (word), with the
closer letter contributing a genuine but thin slice of its own.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-emission-syntax/emission_syntax.py
```
