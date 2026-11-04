---
topic: voynich-lateral-closers
title: "Is {y,l,s,r} a second, parallel typed-closure system?"
question: "Beyond the emission trio n/r/m, the corpus has a second word-final set — l and s (plus the shared r and the y-seal), the same letters the zodiac name paradigms inflect on (otal/otam/otar). Are the lateral finals a parallel closure system — typed, count-co-selecting, layout-dutied, continuation-selecting — or mere trailing letters?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [lateral_closers.py]
runs: [run-2026-08-07z.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "L4 planted-handoff detector z=+250.8 fires / independence twin z=−0.6 quiet", "L5 minimal-pair detector z=+44.5 fires / twin z=−1.0 quiet — validated before unblinding"]
verdict: "A SECOND CLOSURE SYSTEM, WITH LETTER-LEVEL SYNTAX FAR STRONGER THAN THE EMISSION TRIO'S. The lateral finals close 74.6% of the corpus. L1 typing: V=0.650 — each final owns a register mix: y=E-seal (0.639 E, fixity 0.93), r=I-closer (0.805 I), l=the VALUELESS closer (0.778 none — ol/chol/dal, the un-typed words' own ending), s=mixed (0.42 E / 0.54 none). L2 count co-selection real (V=0.128, z=+24.1): s favours long e-runs (e3 0.11 vs y 0.03), l/r favour e1 — the E-side parallel of n@3/r@1. L3 layout duty softer than m: r line-initial 1.4×, l avoids line-final (0.7×), y neutral. L4 handoff: MI(prev final; next-first-unit | position×register)=0.097 bits, z=+101 (marker +55, q-start +104). L5 THE DECISIVE ONE — minimal pairs (71 families, 8,256 pairs: ol/or, chol/chor, dal/dar, qokal/qokar…): z=+21.7, p_perm=0.001 — same word to the last letter, and the lateral final ALONE steers the continuation, an order of magnitude stronger than the emission trio's marginal z=+2.3. Reading met: PARALLEL SYSTEM WITH LETTER-LEVEL SYNTAX. The word-final position is where the sequence grammar lives: every Voynich word ends in a typed handoff token, and l vs r vs s vs y are different instructions about what comes next."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Is {y,l,s,r} a second closure system?

## Question

The emission trio n/r/m is a typed closure system with handoff
syntax. But most words don't end in n/r/m/y-as-E-seal alone: l and s
close thousands (ol, chol, dal; s, chos), r straddles both systems,
and the zodiac name paradigms inflect stems on exactly {l,m,r,s,y,d}.
Same battery as the emission topic, plus typing/count/layout profiles.

## Key results

| Probe | Result |
|---|---|
| L1 typing | 25,715 tokens (74.6% of corpus), **V=0.650**: y→E (0.639, fixity 0.93) · r→I (0.805) · **l→valueless (0.778)** · s mixed |
| L2 count co-selection | V=0.128, **z=+24.1**: s takes long e-runs (e3 0.11), l/r take e1 — the E-side parallel of n@3/r@1 |
| L3 layout | r line-initial 1.4×; l line-final 0.7× (avoids); y neutral |
| L4 handoff | MI(final; next-first-unit \| position×register)=0.097 bits, **z=+101**; q-start z=+104 |
| L5 minimal pairs | 71 families, 8,256 pairs (ol/or, chol/chor, dal/dar…): **z=+21.7, p_perm=0.001** |

Pre-registered reading met: **PARALLEL SYSTEM + LETTER-LEVEL SYNTAX**
(L1 ≥0.15, L4 ≥3, L5 ≥2 — all exceeded by an order of magnitude).
All four detectors validated before unblinding.

## Interpretation

**Every Voynich word ends in a typed handoff token.** The lateral
finals aren't decoration: each owns a register (y seals E, r closes
I, l is the closer for the *valueless* machine words, s sits between
with a taste for long e-runs), each carries a layout duty, and — the
decisive result — with the entire word held constant except the last
letter, ol and or draw measurably different continuations at 21σ.
That is an order of magnitude beyond the emission trio's thin
letter-level effect (z=+2.3): the l/r/s/y choice is where the
sequence grammar concentrates. Combined with the emission topic, the
picture completes: the word grammar hands the machine a key, and the
key's final glyph — from a unified closer alphabet {n,r,m,y,l,s} —
tells the machine what kind of word comes next. The closers are the
text's connective tissue; the earlier readings of them as mere
punctuation are dead.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-lateral-closers/lateral_closers.py
```
