---
topic: voynich-homophone-merge
title: "The guarded homophone merge: are the 78 addresses homophones of a language's letters?"
question: "The one text attack the program left standing, run under the discipline pre-registered in voynich-address-frequencies: fit a 78→21 context-clustering merge on half the corpus, validate blind on the other half, with a planted-cipher power control that must pass before any verdict counts."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [homophone_merge.py]
runs: [run-2026-08-07v.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "MI identities (independent→0, deterministic→H1)", "POWER CONTROL PASSED: a planted homophonic cipher of Latin-chain text on the real line scaffold, masked through 78 frequency-allocated homophones, comes back detected by the identical pipeline — validated MI 0.425 bits vs shuffled 0.023 (power 0.402, bar 0.20; Latin's own letter MI is 0.469 — 91% of the language structure recovered through the mask at this corpus size)"]
verdict: "NOT SUPPORTED, WITH VALIDATED POWER — the real address stream yields 0.004 bits of validated class-bigram MI, a gain of −0.000 over its own shuffled floor, against a pipeline that recovers 0.402 bits from planted homophonic Latin of identical length on the identical scaffold. All four pre-registered criteria fail (C1 gain −0.000 vs ≥0.20; C2 Hcond 0.272 vs [3.0,4.0]; C3 TV 0.846 vs ≤0.10; C4 repeat 0.946 vs ≤0.10). Mechanism, reported honestly: on the real data the context-clustering search DEGENERATES — real addresses do not form the context-equivalence classes that genuine homophones of letters form (the planted run produces 21 healthy balanced classes; the real run chains addresses into a dominant blob). Model class killed: one word = one letter-homophone of a bigram-structured language. Explicitly NOT covered: multi-word-per-letter verbose ciphers, transposition, word→word codebooks — those remain untested, and the procedural (no-payload) reading remains fully consistent."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# The guarded homophone merge

## Question

voynich-address-frequencies found the homophonic failure-signature
and froze the discipline for the attack before it was attempted:
split-half fitting, blind validation, and — decisive for
interpretability — a planted-cipher power control. This topic runs
that attack exactly as pre-registered.

## Method

Pages hash-split into fit-half A / validation-half B. Search (A
only): greedy agglomeration of the 78 addresses into 21 classes by
Jensen–Shannon similarity of their left+right class-context profiles
— the search never sees half B and never touches the validation
metric. Validation (B, once): class-bigram mutual information,
conditional entropy, sorted-unigram TV vs Latin letters, repeat rate.
Controls: (POWER) a Latin bigram-chain text generated on the real
line scaffold (chain from the committed latin-bigrams.json, Vulgate,
sha256-stamped), masked through 78 frequency-allocated homophone
symbols, run through the identical pipeline — must recover ≥0.20 bits
validated MI for any verdict to count; (FLOOR) the corpus with words
shuffled within lines through the identical pipeline.

## Key results

| Pipeline | validated MI (bits) | Hcond | repeat | classes |
|---|---|---|---|---|
| planted homophonic Latin | **0.425** | 3.064 | 0.061 | 21 balanced |
| planted, shuffled floor | 0.023 | — | — | — |
| **real corpus** | **0.004** | 0.272 | 0.946 | degenerate blob |
| real, shuffled floor | 0.005 | — | — | — |

Latin's own letter MI: 0.469 bits. Power = 0.402 (PASS). Real gain
over shuffle: **−0.000**. Criteria C1–C4: all FAIL.

## Interpretation

**The strongest surviving cipher reading is dead, and the null has
teeth.** The power control is the point: through an identical
78-symbol homophonic mask, on the identical page scaffold, at the
identical corpus size, the pipeline recovers 91% of real Latin's
bigram structure. Run on the manuscript, it recovers *nothing* —
0.004 bits, indistinguishable from the corpus's own shuffled floor.
The mechanism of failure is itself diagnostic: genuine homophones of
letters form context-equivalence classes (the planted run clusters
them back into 21 balanced classes); the real addresses form a
context *gradient* that greedy clustering chains into a blob — there
are no letter-classes to find.

**Scope, stated precisely.** What died: one word = one homophone of
one letter of a bigram-structured language (the model the
homophonic signature pointed at). What this does not test: verbose
ciphers (several words per letter), transposition above the word
level, word→word codebooks/nomenclators, or any scheme whose letter
structure is invisible to class bigrams. And the procedural
no-payload reading — which the forward simulation and page-residue
topics already favour — is fully consistent with this null: a
mechanism with no letter stream underneath produces exactly what we
measured.

With this, every text-side cipher model simple enough to test
honestly at this corpus size has been tested. The scale now tips
visibly toward the machine-without-message reading — with the
page-residue drifting preference as the one place content could
still hide, and the image-side experiments as the remaining doors.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-homophone-merge/homophone_merge.py
```
