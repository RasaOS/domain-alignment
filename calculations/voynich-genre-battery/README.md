---
topic: voynich-genre-battery
title: "Is the machine signature a genre effect (procedural writing) or a system effect?"
question: "Recipes and instruction manuals are formulaic, repetitive, imperative — maybe the Voynich's machine signature is just what PROCEDURAL text looks like. One six-axis battery, identical machinery, on three size-matched corpora: the Voynich, narrative Latin (Vulgate), and procedural Latin (Apicius' De Re Coquinaria + Cato's De Agri Cultura). Score: λ per axis = how far procedure moves from narrative toward the Voynich."
date: 2026-08-09
logged: 2026-08-09
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction — 'analyze other procedural manuscripts'), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [genre_battery.py, derive_procedural_excerpt.py]
runs: [run-2026-08-09c.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "handoff machinery: planted synthetic z=+1829 fires / true-iid twin z=+0.6 quiet (an earlier non-iid twin was caught and fixed pre-unblinding)", "space machinery: sealed code absorbed=0.993 / ambiguous=−0.009", "all three corpora stride-sampled to 22,073±2% tokens", "procedural excerpt from cltk/lat_text_latin_library @ 76229ac, derivation script committed"]
verdict: "SYSTEM EFFECT, EMPHATICALLY — MEDIAN λ = +0.03. Procedural Latin is statistically almost indistinguishable from narrative Latin on every axis (λ: A +0.06, B +0.13, C +0.07, D −0.01, E +0.00, F −0.03) while the Voynich sits far outside both: spacing 75.0% symbol-absorbed vs 37/40%; top-6 closer share 0.942 vs 0.78/0.80; handoff excess MI 0.178 bits vs 0.029/0.039 (4.6×); edge typing 0.090 bits vs 0.012/0.011 (8×); over-cut R−P +0.126 vs +0.054/+0.054; adjacent echo 10.0/1000 vs 0.53/0.20 (19–50×). Genre does NOT produce the signature: a Roman cookbook — short formulaic imperative recipes, the closest natural genre to the hypothesized content — writes like ordinary Latin on every measured axis. The machine signature belongs to the SYSTEM (the script/generator), not to what kind of text is being written. This kills the last easy naturalization ('it reads weird because it's a recipe book'): if the Voynich encodes procedures, the encoding itself — not the procedural genre — is what makes it measure like a machine."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Genre effect or system effect?

## Question

The last easy naturalization of 34 topics of machine signature:
formulaic genre. Procedural text (recipes, step instructions) is
repetitive and templated — does it drift toward the Voynich? Corpora:
Voynich paragraph lines; Vulgate Latin (narrative); Apicius + Cato
(procedural — an actual Roman recipe book and a farm-instruction
manual, imperative clause after imperative clause). All
stride-sampled to 22,073 tokens; identical machinery per axis.

## The six axes

| Axis | Narrative | Procedural | Voynich | λ |
|---|---|---|---|---|
| A space absorbed by 2-glyph window | 0.373 | 0.397 | **0.750** | +0.06 |
| B top-6 closer share | 0.784 | 0.803 | **0.942** | +0.13 |
| C handoff excess MI (bits) | 0.029 | 0.039 | **0.178** | +0.07 |
| D edge-typing excess MI (bits) | 0.012 | 0.011 | **0.090** | −0.01 |
| E over-cut R−P | +0.054 | +0.054 | **+0.126** | +0.00 |
| F echo per 1,000 pairs | 0.53 | 0.20 | **10.04** | −0.03 |

**median λ = +0.03** → SYSTEM EFFECT (pre-registered bar: ≤0.25;
genre effect would have needed ≥0.5).

## Interpretation

**Genre explains nothing.** A Roman cookbook — the closest natural
genre to what the Voynich is often imagined to contain — writes like
ordinary Latin on every one of the six axes: its spacing is no more
symbol-determined, its word-endings no more concentrated, its
word-to-word handoff no stronger, its lines no more field-typed, and
it repeats adjacent words *less* than narrative does. Meanwhile the
Voynich sits 2× to 19× outside both Latins on every axis
simultaneously. Two conclusions. First, the falsifiable one: the
machine signature measured across this program is a property of the
*system* that generated the text, not of any procedural subject
matter it might encode — "it's just a recipe book, that's why it
reads oddly" is now a measured dead end. Second, the constructive
one: interesting Latin structure did surface (both Latins show real
handoff MI ~0.03 bits — inflectional concord and -que/et syntax —
and real edge typing ~0.012), so the battery itself is calibrated
and portable: any future comparison corpus (shorthand systems,
Lullian combinatorics, musical notation transcripts) can be dropped
into the same six axes as-is.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-genre-battery/genre_battery.py
```
