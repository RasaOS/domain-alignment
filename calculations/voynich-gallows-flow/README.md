---
topic: voynich-gallows-flow
title: "Are the gallows flow control — legs as scope, loops as a true/false flag?"
question: "CKR's reading: the one-loop double-pillar gallows (k) vs the double-loop (t) look like a boolean; the single-pillar family does the ornate multi-loop acrobatics; the double-pillar family stays at 1–2 loops and lives in word bodies. Under the standard EVA 2×2 decomposition (legs: k,t=2 / p,f=1; loops: k,f=1 / t,p=2) — do legs set the SCOPE a gallows acts at, and does the loop count act as a binary FLAG conditioning the word, the next word, or the whole block?"
date: 2026-08-09
logged: 2026-08-09
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (hypothesis + observations), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [gallows_flow.py]
runs: [run-2026-08-09.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "G2 planted loop-flag detector: loop=+2.88, p=0.003 fires / independence twin quiet (p=0.84)", "G4 planted block-conditional detector: diff=+0.150, p=0.003 fires / twin quiet (p=0.35) — validated before unblinding", "paragraphs recovered from IVTFF <$> end-markers (772 paragraphs)"]
verdict: "HALF CONFIRMED, SHARPLY: LEGS = SCOPE (spectacular), LOOPS ≠ FLAG (null at every scale). G1: the leg axis splits the machine's structure at OR=20.5 (bar 3) — single-pillar gallows are paragraph-header furniture (p: 84.3% of tokens in paragraph line 1; f: 80.1%; base 20.3%) while double-pillar are body machinery (k 17.1%, t 24.1% ≈ base), and CKR's word-body observation holds: k/t sit word-medial 87%/81% vs p/f word-initial 41%/31%. G2: the loop count does NOT set the register — E-shares 0.58–0.63 across all four glyphs, loop effect −0.07 log-odds p=0.33, interaction n.s. The apparent p-inversion from g-choice (p(E)=0.16) is reconciled by the marker-class diagnostic: pure-G one-pillar words are almost purely I (p E=0.057, f E=0.089 — the paiin family) while benched-adjacent they flip E (0.797/0.765) — register rides the MARKER CLASS, not the loops. G3: a thin real handoff survives the header-stratum control (glyph z=+10.8; leg and loop factors ≈ equal at z≈+10) — the glyph choice echoes into the next word but at 1/8 the closer-handoff strength. G4 (the flow-control test proper): a paragraph's header glyph does NOT condition its body — P-header vs plain-header body E-share diff −0.057, p=0.10; F vs plain p=0.60; all null at the 0.01 bar. Synthesis: the gallows are BLOCK-STRUCTURE MARKERS — flow control in the sense of scope/section marking (one-pillar = block opener, two-pillar = in-block operator), not conditional branching: no measurable true/false semantics attaches to the loop count text-side. The ornate 6+-loop variants are not encoded in EVA — an image-side door."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Are the gallows flow control?

## Question

CKR's observations: k vs t look like a one-loop/two-loop boolean; the
single-pillar family does the ornate multi-loop displays; the
double-pillar family keeps to 1–2 loops inside word bodies. The
standard EVA decomposition makes this a clean 2×2 (legs × loops), and
paragraphs are real in the transliteration (IVTFF `<$>` end-markers,
772 recovered) — so scope and flag become four pre-registered probes.

## The 2×2 and where each glyph lives

| glyph | legs | loops | n | P(para-line-1) | P(word-medial) |
|---|---|---|---|---|---|
| k | 2 | 1 | 9,174 | 0.171 | **0.871** |
| t | 2 | 2 | 5,161 | 0.241 | **0.808** |
| p | 1 | 2 | 1,292 | **0.843** | 0.570 |
| f | 1 | 1 | 367 | **0.801** | 0.651 |

corpus base P(para-line-1) = 0.203 · leg-class OR = **20.5** (bar 3)

## Key results

| Probe | Result |
|---|---|
| G1 legs = scope | **CONFIRMED, OR=20.5** — one-pillar = paragraph-header furniture, two-pillar = body machinery; k/t word-medial 87%/81% (CKR's observation quantified) |
| G2 loops = register flag | **NULL** — E-shares 0.58–0.63 all four; loop effect −0.07 log-odds, p=0.33. Diagnostic: register rides marker class (pure-G p/f are I-machines at E=0.06/0.09; benched-adjacent flip to E≈0.78) |
| G3 handoff | thin but real: glyph z=+10.8 with paragraph-header stratum controlled — ~1/8 the closer-handoff strength |
| G4 block conditional | **NULL** — header glyph does not set body statistics (best p=0.10 vs the 0.01 bar) |

Detectors (loop-flag and block-conditional, planted + independence
twins) validated before unblinding.

## Interpretation

**The gallows are flow control in the structural sense only.** The
leg count is a scope marker of textbook strength: a single-pillar
gallows says "a block opens here" (84% of p and 80% of f live in
paragraph first lines, and they push toward word-initial position),
while the double-pillar pair works inside the body, buried mid-word,
exactly as CKR observed. But the loop count carries no measurable
true/false semantics: it doesn't choose the word's register (the
g-choice p-inversion dissolves into marker class once B+G words are
split out), it doesn't condition the paragraph it opens, and its
echo into the next word is thin. So: **scope yes, boolean no** — the
gallows mark where you are in the block structure (opener vs
in-block), not which branch you're on. What remains genuinely open is
CKR's multi-loop observation itself: the 6+-loop ornate variants are
collapsed to plain p/f in EVA, so if loop *count above two* carries
information, only the images can show it — the same door as the f57v
unknowns and the figure attributes.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-gallows-flow/gallows_flow.py
```
