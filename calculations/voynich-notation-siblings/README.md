---
topic: voynich-notation-siblings
title: "Which notation family does the Voynich sit near — period music, the Lullian wheel, or homophonic cipher?"
question: "The genre battery proved no natural-language genre produces the machine signature. So what does? Three period candidates dropped into the same calibrated six-axis battery: Josquin-era music notation (**kern, real corpus), a mechanically reconstructed Llull-style volvelle stream, and a Tranchedino-style homophonic cipher of the Vulgate (with nulls, round-trip asserted). Scored per axis as λ = distance covered from narrative Latin toward the Voynich."
date: 2026-08-09
logged: 2026-08-09
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [notation_battery.py, derive_music_excerpt.py]
runs: [run-2026-08-09d.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "C machinery planted z=+1915.7 / iid z=−0.4; A machinery sealed 0.992 / ambiguous 0.004 — validated before unblinding", "cipher deciphers back to plaintext exactly (100 lines asserted)", "Llull generator deterministic (double-build identical)", "all five corpora sampled to 34,485±2% tokens", "music from josquin-research-project/jrp-scores @ 7bca1f0 (Josquin des Prez ~1450–1521, the manuscript's era), derivation committed"]
verdict: "ALL THREE FOREIGN BY MEDIAN — AND THE PROFILES ARE THE FINDING: THE VOYNICH IS A HYBRID NO SINGLE CANDIDATE MATCHES. MUSIC (median λ +0.27, the nearest): OVERSHOOTS the Voynich on its two strangest axes — token self-delimitation (space absorbed 0.995 vs Voynich 0.754 vs Latin 0.38; λ=+1.65) and adjacent-token echo (43.0/1000 vs 9.6 vs 0.4; λ=+4.63), with partial edge typing (λ=+0.46) — but flat on closer concentration and handoff: notation-format yes, sequence-grammar no. LLULL (median −0.38): pure determinism — handoff MI 0.349, DOUBLE the Voynich's (λ=+2.17) — but anti-Voynich everywhere else (uniform letters make boundaries unlearnable, A=−0.12; no echo; no edge typing): a bare wheel is far too rigid. CIPHER (median −0.11): moves AWAY from the Voynich on precisely the diagnostic axes — top-6 closer share collapses to 0.268 (λ=−3.25) and over-cut inverts (λ=−4.33): homophonic masking DESTROYS ending-concentration and compositional structure, the two things the Voynich has in extreme — a measured kill, at battery level, of the homophonic-cipher reading (consistent with the earlier split-half attack). Synthesis: the Voynich = music-like token discipline and repetition + a handoff grammar in the direction of the wheel + a closer concentration all its own. Its nearest measured neighbour among period systems is NOTATION (music), not language and not cipher — but it remains a system of its own kind: an instruction-format notation with sequential state, which is exactly what 35 topics of internal evidence built."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study; Llull stream is a labelled mechanical reconstruction, not a historical corpus)
---

# Which notation family is the Voynich near?

## Question

Genre didn't produce the signature; maybe a notation *system* does.
Candidates, all period-appropriate: real Josquin scores in **kern
(each token = [duration][dots][pitch][accidental] — an actual
instruction format, ~1450–1521); a Llull-style three-ring volvelle
stream enumerated mechanically (distinct-letter readings, 9 per
line — labelled reconstruction); and a homophonic substitution of
the Vulgate excerpt with 56 frequency-allocated symbols + 8% nulls,
Tranchedino-style, decipherability asserted.

## The battery (34,485 tokens each)

| Axis | Latin | Music | Llull | Cipher | **Voynich** |
|---|---|---|---|---|---|
| A space absorbed | 0.381 | **0.995** | −0.119 | 0.351 | 0.754 |
| B top-6 closer share | 0.784 | 0.772 | 0.669 | **0.268** | 0.943 |
| C handoff excess MI | 0.030 | 0.041 | **0.349** | 0.009 | 0.177 |
| D edge typing | 0.011 | 0.048 | 0.010 | 0.007 | 0.092 |
| E over-cut R−P | +0.058 | +0.002 | 0.000 | **−0.143** | +0.104 |
| F echo /1000 | 0.37 | **42.99** | 0.00 | 0.00 | 9.58 |

λ medians: music **+0.27**, Llull **−0.38**, cipher **−0.11** — all
FOREIGN under the pre-registered bars (≥0.7 sibling, 0.3–0.7
partial).

## Interpretation

**No single period system writes like the Voynich — but the pieces
are all on the table.** Music notation *overshoots* the manuscript on
exactly the two axes where language fails hardest: kern tokens are
almost perfectly self-delimiting (0.995) and repeat adjacently 4.5×
more than the Voynich does — so the Voynich's "impossible" repetition
and sealed tokens are *normal for notation systems*, mildly
understated even. What music lacks is the closer concentration and
the handoff grammar. The bare wheel has the opposite shape: its
handoff is *double* the Voynich's (deterministic rotation) but it has
no format, no echo, no edges — a volvelle transcript alone is too
rigid; the Voynich behaves like a wheel *read through a format*, not
a wheel dumped raw. And the cipher is the clean negative: homophonic
masking pushes Latin *away* from the Voynich on the diagnostic axes
(closer share −3.2λ, over-cut −4.3λ), because spreading letters over
homophones flattens exactly the ending-order the Voynich exhibits in
extreme — the battery-level confirmation of the split-half
homophone kill. Where does that leave the manuscript? Precisely
where the internal program put it: an **instruction-format notation
(music-like) driven by sequential state (wheel-like) with a typed
closure system stronger than any comparison we can find** — a
system of its own kind, whose nearest measured relatives are
notations, not languages and not ciphers.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-notation-siblings/notation_battery.py
```
