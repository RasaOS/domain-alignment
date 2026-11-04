---
topic: voynich-page-interpreter
title: "Compile the measured grammar into a disassembler + VM; run f1r"
question: "Can the grammar measured across the nine sibling topics be compiled into a working parser, what fraction of the real corpus does it accept, and what does a page look like executed under one hypothesized (interpretive-register) semantics?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [page_interpreter.py]
runs: [run-2026-08-07g.txt]
requires: [python3, numpy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "8 parser spot-checks (daiin→[op:d][I:3][close:n], qokeedy→[link:q][op:o][mode:k][E:2][close:y], …)", "shuffled-unit null coverage 58.1% — far below real"]
verdict: "IT PARSES — the compiled grammar [prefix][q][mode][opener][typed value][trailer][closer] accepts 88.5% of all 37,843 tokens fully-conformant (shuffled-unit null 58.1%); the residue is itself REGULAR: the top nonconformant families (cheky/choky/choty, chodaiin/chedaiin — a bench and gallows split by a vowel, and E+I compounds) are systematic grammar extensions, not noise. f1r disassembles at 178/205 words conformant (87%) into a readable instruction listing. PART B (interpretive register, hypothesized semantics only): executing f1r on a two-direction dial VM (I: +5°/pillar, E: −5°/step, mode = ring, q = link) yields a +515° net rotation (+1.43 turns) with small positive per-line increments — a re-expression of the text, emitted as trace-f1r.svg, NOT evidence."
canon: []
register: "PART A rigorous (measured grammar, validated); PART B interpretive (one hypothesized semantics, marked)"
---

# Compile the measured grammar; run one page

## Question

After nine topics of measurement (typed operands, mode-shifts, edge
formatting, syntax, the free-slot state), the natural engineering
question: does the grammar actually *compile* — can a parser built
strictly from the measured rules read the manuscript, and what does a
page look like when executed? Three levels were distinguished up
front: disassembler (grounded), VM under hypothesized semantics
(interpretive), decompiler to meaning (not possible — no semantic
anchor exists; explicitly out of scope).

## Method

**Part A — disassembler (rigorous register).** Slot parser compiled
from the measured grammar: `[prefix crust] [q] [mode:
bench|gallows|benched(+second marker)] [opener a/o] [typed value:
e-run XOR i-run, I-counts including the flourished closer stroke, bare
a/o+n/r/m as count-1] [trailer] [typed closer]`. A word conforms iff
all units fill the slots in order with type-consistent closer.
Coverage over all tokens; residue itemized; shuffled-unit null as
control (same unit multisets, order destroyed).

**Part B — VM (interpretive register, clearly marked).** One
hypothesized semantics chosen for consistency with the measurements,
not derived: a dial reset to 0 at page start; I-value n advances
+5°×n, E-value n advances −5°×n (the two types as two directions;
5° = the f57v ring graduation from voynich-base60-f57v, an
illustrative tie); mode selects the ring; q links a word to its
predecessor. Executing a page = the trace of dial positions, emitted
as SVG (`trace-f1r.svg`).

## Ground truth & validation

Anchors exact; 8 parser spot-checks pass (including the prefix/opener
boundary and the aiin=3 counting convention); the shuffled-unit null
collapses coverage from 88.5% → 58.1% (short words shuffle into
conformance easily — the 30-point gap, not the null's absolute level,
is the signal).

## Key results

| Quantity | Value |
|---|---|
| Corpus coverage (fully conformant tokens) | **33,483 / 37,843 = 88.5%** (null 58.1%) |
| Top residue families | `cheky/checkhy/choky/choty/sheky` (bench+vowel+gallows — a *split mode*), `chodaiin/chedaiin` (E-word + daiin compounds) — systematic, not noise |
| f1r | 28 lines, 205 words, **178 conformant (87%)** |
| f1r first word | `fachys` → `[mode:f] [open:a] [tr:chy] [close:s]` |
| VM run of f1r | 205 steps, net **+515° (+1.43 turns CW)** — I-dominant, as expected for Herbal-A; per-line increments mostly +5..+65° |

## Interpretation

**The grammar compiles and reads the book.** Nine-tenths of the
manuscript parses as well-formed instructions under rules derived
entirely from statistics — and the residue is not junk but two
*regular* families the v1 grammar doesn't yet license (a mode split
around a vowel `ch·o·k`, and E+I compound words), i.e. exactly what a
version-2 grammar would add. For a natural language, an 88.5%
fully-slot-conformant rate under an 8-slot template would be
unthinkable; for a notation, it is expected.

**The VM run is a demonstration, not a discovery.** The +515° walk of
f1r re-expresses the page's I-dominance under one chosen semantics;
its value is that the pipeline text→instructions→execution now exists
end-to-end, so *any* candidate semantics (dial steps, table lookups,
bead moves) can be swapped in and its predictions tested against the
measured state behaviour. The falsifiable next step: a semantics is
*good* if its execution statistics reproduce the measured per-page
state drift, echo rates, and page-turn resets — that turns "what do
the instructions do?" from speculation into model selection.

**What this does NOT show:** any meaning; PART B's trace is a
re-expression under an assumed semantics and would look different
under a different assumption.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-page-interpreter/page_interpreter.py
```
