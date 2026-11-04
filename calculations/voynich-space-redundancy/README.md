---
topic: voynich-space-redundancy
title: "Are the spaces redundant given the symbols — is the format self-delimiting like an instruction encoding?"
question: "CKR's compiler claim made testable: 'they could use spacing and mix up the words because a compiler wouldn't care — it uses the symbols to know everything it needs.' If the word format is self-delimiting, stripping the spaces should leave the boundaries recoverable from the glyph stream alone. Comparative: identical machinery on the Voynich corpus and a size-matched Vulgate Latin excerpt (34,505 vs 34,485 tokens)."
date: 2026-08-09
logged: 2026-08-09
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (hypothesis), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [space_redundancy.py, derive_latin_excerpt.py]
runs: [run-2026-08-09b.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "planted self-delimiting code (terminator discipline): residual 0.003 b/gap, F1=1.000; planted non-delimiting code: residual 0.667 b/gap, F1=0.842 — the machinery separates the two poles cleanly, validated before unblinding", "Latin excerpt derived from the sha256-stamped bible-corpus Vulgate (5bba9f75c068…3df31), derivation script committed"]
verdict: "MIXED PER PRE-REGISTRATION — AND THE MIX IS THE FINDING: THE BOUNDARIES ARE LOCALLY SYMBOL-DETERMINED (COMPILER-STYLE), THE LEXICON IS OPEN. S1 (the tokenizer's level — can a 2-glyph window predict the spaces?): Voynich residual 0.167 b/gap with 75.4% of all spacing information absorbed by the local glyph pair alone, vs Latin 0.423 b/gap and 37.5% — the Voynich boundary is TWICE as locally determined as Latin's; 0.83 bits/word of spacing information vs Latin's 2.22. It misses the 0.15 pre-registered bar by 0.017 bits. S2 (lexicon Viterbi re-segmentation): Latin wins (F1 0.911 vs 0.852) — but the failure mode is diagnostic: Voynich recall is HIGH (0.907) and precision low (0.803) — the segmenter over-cuts, splitting long words into smaller LEGAL words, exactly what a compositional open lexicon (forward-simulation) predicts; Latin's closed Zipfian vocabulary lets a word-list win even with ambiguous letters. S3: the one-rule tokenizer (cut after y/n/m/s, before q — two glyph classes) already reaches F1 0.684. Synthesis: at the level a compiler tokenizer actually works — local symbol context — the Voynich stream IS near-self-delimiting: the closer alphabet seals tokens so well that spaces carry ~0.17 b/gap, 2.5× less than Latin. CKR's intuition holds where it matters for a compiler; what the corpus does NOT have is a small closed vocabulary. Caveat: EVA spaces are themselves partly transcriber judgment (uncertain spaces), which can only inflate the Voynich residual — the measured 0.167 is an upper bound."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Are the spaces redundant given the symbols?

## Question

If the format is a sealed instruction encoding, the spaces are a
courtesy, not information — a compiler could tokenize the bare glyph
stream. Historically grounded: *scriptio continua* (space-free
writing) was standard practice for centuries; word spacing is itself
a medieval innovation. Test comparatively against real Latin at
matched size, with both poles planted and validated first.

## Key results

| Probe | Voynich | Latin (Vulgate) |
|---|---|---|
| S1 local boundary info: residual b/gap | **0.167** (75.4% absorbed by glyph pair) | 0.423 (37.5%) |
| S1 spacing info per word | **0.83 bits** | 2.22 bits |
| S2 lexicon Viterbi F1 | 0.852 (P=0.803, **R=0.907**) | 0.911 (P=0.886, R=0.938) |
| S3 one-rule tokenizer | F1=0.684 (cut after y/n/m/s, before q) | — |

Planted poles: sealed code → residual 0.003, F1=1.000; ambiguous
code → residual 0.667, F1=0.842. Pre-registered verdict: **MIXED**
(the redundant reading needed residual ≤0.15 AND F1 ≥0.90 AND a
double win over Latin; the language-like reading needed parity with
Latin — the corpus is neither).

## Interpretation

**Locally, CKR is right; lexically, the vocabulary is open.** At the
level a compiler front-end actually operates — a sliding window over
symbols — the Voynich stream is close to self-delimiting: two glyphs
of context recover three quarters of all spacing information (Latin:
barely a third), because the closer alphabet {n,r,m,y,l,s} seals
almost every token and q flags almost every fresh one. The spaces
carry ~0.83 bits/word against Latin's 2.22 — most of the layout is
decoration over a symbol-determined structure, and the true number
is even lower than measured (EVA's uncertain spaces count against
the Voynich here). What the corpus lacks is a small closed word
list: the Viterbi segmenter loses to Latin not because boundaries
are ambiguous but because the lexicon is *compositional* — it
over-cuts long words into smaller legal words (recall 0.907,
precision 0.803), the signature of words built from parts rather
than drawn from a dictionary. For the compiler project this is the
green light for the front end: a tokenizer that trusts the closers,
not the spaces, is viable — and word identity must be parsed from
structure, not looked up.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-space-redundancy/space_redundancy.py
```
