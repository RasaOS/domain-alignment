---
topic: voynich-index-structure
title: "Register invariance, the ordinality fork, and the address map"
question: "Three structural predictions of the index reading: (X1) register sizes are invariant across every partition of the book; (X2) are the four I-slots an ORDERED scale (dial) or four arbitrary keys?; (X3) reconstruct the full mode × register/slot address map."
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [index_structure.py]
runs: [run-2026-08-07p.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "JSD identities", "detectors validated: Robinson +0.93 on planted ordered contexts / −0.01 averaged on random category contexts; dial-walk P(|Δ|=1)=1.00 vs categorical 0.51"]
verdict: "X1 INVARIANT IN SUBSTANCE (letter of the bar breached by one cell): overflow (I≥5 / E≥4) is ≤0.34% in every partition cell except hand-4's E register at 0.557% — two eeee tokens in a 359-token cell, singleton-scale like the corpus's lone oiiiin; no cell shows systematic resizing, but the pre-registered 0.5% bar was technically exceeded there and is reported as such. X2 UNORDERED per the pre-registered reading — both probes null: movement P(|Δ|=1)=0.920 vs conditioned null 0.909 (z=+1.8), context Robinson +0.772 vs an already-inflated null +0.602 (z=+1.2), with the pairwise JSDs violating ordering (value 1 is closer to 3 than to 2; 2–3 are near-twins at 0.023) — the four slots behave as ARBITRARY KEYS, not dial positions, so the stroke-count is orthography (the 4th key is drawn with four strokes), not ordinality; power caveats stated (value-4 scarcity inflates the Robinson null; the concentrated marginal weakens the move test). X3: the memory map — 65% of ALL tokens carry an address; 49 addresses see ≥10 tokens and just 26 carry 95% of traffic; registers are mode-gated (bench/benched→E, bare→I, gallows both), slots I4/E3 are near-empty everywhere, q+GB×I is a structural hole. An address inventory of ~26–49 mode-gated keys is the size of an alphabet — noted as an observation, not a claim."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Register invariance, the ordinality fork, and the address map

## Question

voynich-quinary-hunt determined the value system is index notation.
Three predictions followed, pre-registered: hardware doesn't resize
(X1); an index set is either an ordered scale or a set of arbitrary
keys, and usage fingerprints distinguish them (X2); and the full
address inventory can simply be reconstructed (X3).

## Method

X1: overflow rate (I≥5 strokes / e-runs≥4) per cell across five
partitions (section, language, hand, locus kind, folio half), bar
pre-set at ≤0.5% per cell with n≥100. X2(a): among consecutive
in-line I-groups that change value, P(|Δ|=1) vs a shuffle null
conditioned on movement (dial-walk detector 1.00, categorical 0.51).
X2(b): context signatures per value (left-neighbour class, right-
neighbour class, own prefix class) → pairwise JSD → Robinson score
(Spearman of |i−j| vs distance) against a label-shuffle null
(detectors: +0.93 ordered, −0.01 unordered). X3: every token parsed
to (mode, q, register, slot); traffic table; holes.

## Key results

| Test | Result |
|---|---|
| X1 | worst cell 0.557% (hand 4, E, = **2 tokens**/359); every other cell ≤0.34%; both caps hold at the ~0.1% singleton-tail level in all 5 partitions |
| X2(a) | P(\|Δ\|=1)=0.920 vs null 0.909 — **z=+1.8** (bar 3) |
| X2(b) | Robinson +0.772 vs null +0.602±0.146 — **z=+1.2**; JSD ordering violated: 1–3 (0.057) < 1–2 (0.064); **2–3 near-twins (0.023)**; 1–4 largest (0.124) |
| X3 | 24,570/37,843 tokens (65%) carry an address; **49 addresses ≥10 tokens, 26 cover 95%**; bench-modes gate to E, bare to I, gallows to both; I4/E3 near-empty; q+GB×I a hole |

## Interpretation

**X1 — the registers are fixed equipment.** No section, dialect,
hand, register context, or half of the book resizes them. The letter
of the pre-registered bar was breached by exactly one cell, on two
tokens — reported as such; the substance (overflow everywhere at the
level of the corpus's known singleton tail) supports invariance.

**X2 — the fork resolves: keys, not a dial.** Neither probe reaches
its bar, and the context geometry actively disagrees with ordering
(1 sits closer to 3 than to 2; 2 and 3 are nearly indistinguishable
in context). Per the pre-registration: the four I-slots behave as
**four arbitrary keys**. The stroke-count is *orthography* — the
fourth key happens to be written with four strokes, presumably
because strokes are the easiest thing to multiply with a pen — not a
position on an ordered scale. Power caveats are real (value 4 is
rare; the concentrated marginal blunts the move test) so this is "no
evidence of order + active counter-signal", not an impossibility
proof. Note the irony: the notation is numeral-*shaped* twice over
(medieval minim form, and now shown to use stroke-multiplicity as
mere key-labelling) while carrying no numeric structure at any level
tested.

**X3 — the machine has about two dozen working addresses.** The
memory map is small, mode-gated, and hole-punched: ~26 addresses
carry 95% of all addressed traffic (49 see real use at all), with
bench-modes hard-wired to the E register, bare words to I, and
plain gallows alone reaching both. An inventory of 26–49 gated keys
is the size of an alphabet or a compact symbol set — an observation
with an obvious next question (do address frequencies profile like a
period language's letter frequencies?), recorded here strictly as a
direction, not a finding.

**What this does NOT show:** what the keys select; the alphabet-size
observation is numerological until the frequency-profile comparison
is actually run.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-index-structure/index_structure.py
```
