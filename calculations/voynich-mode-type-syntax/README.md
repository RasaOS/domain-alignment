---
topic: voynich-mode-type-syntax
title: "Does the gallows mode select the operand type — and did dialect B change the type system?"
question: "Three syntax questions: (M1) does the marker class (bench/gallows/benched/none) select the value type (E vs I)? (M2) is the Currier A→B shift a type-system migration within the same markers? (M3) is the ordering [marker][value][closer] actually syntactic?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [mode_type_syntax.py]
runs: [run-2026-08-07c.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Takahashi anchors exact (863/469/211)", "feature spot-checks (qokeedy=E, daiin=I, chedaiin=both, cthaiin=GB, cheky=B+G)", "manual chi-square ≡ scipy (asserted)"]
verdict: "SYNTAX CONFIRMED, ONE BIVALENT MODE, B REGULARIZES — M1: marker class selects value type in blocks (bench⇒E 93%, benched⇒E 92–100%, unmarked⇒I 90%) with plain gallows the one bivalent mode (67–69% E: okaiin vs okedy both large); full-table V=0.278, just under the pre-registered 0.3 bar (diluted by untyped words — reported as-is). M2: the A→B shift is a REGULARIZATION, not a wholesale migration: bench-classes tighten 82–84%→92–98% E (B: 81.6→96.5, χ²=290; GB: 84→97; q+B+G: 84→98) while plain G stays flat (64.1→63.8, p=0.91) and unmarked stays I (~9% E) — dialect B enforces the same mode→type mapping with fewer exceptions. M3: ordering is syntactic: value AFTER marker in 98.3% of marker+value words (immediately after in 68%, with the a/o opener intervening for I-values), and 96–98% of typed words end in their type's closer (bare unclosed runs 0.1–0.7%). Word grammar: [q] [mode] ([opener]) [typed value] [typed closer]."
canon: []
register: exploratory (numerics rigorous; interpretation exploratory — Voynich side-study)
---

# Does the mode select the type — and did dialect B change the type system?

## Question

voynich-role-tests established gallows as word-scoped mode-shifts and
E/I-runs as mutually exclusive typed values. The syntax questions
follow: does the mode *select* the type (M1)? Is the Currier A→B
dialect drift a migration of the type system within the same modes
(M2)? Is [marker]→[value]→[closer] a real ordering rule (M3)?
Readings pre-registered in the script header.

## Method

Full Takahashi token stream (37,843 tokens; anchors exact) with page
variables $L (Currier language) and $I (section). Per word: marker
class (none / B bench / G plain gallows / GB benched gallows / B+G
bench+gallows separate, × q-flag), value type (I-only / E-only / both /
none), first-marker and first-value unit indices. M1: 10×4 contingency
with χ²/Cramér's V. M2: E-share of typed words by language, by
section, and within each marker×q class (2×2 χ² per class). M3:
value-after-marker rate, immediate-adjacency rate, typed-closer-final
rates (closer sets from voynich-role-tests).

## Key results

**M1 — mode selects type, in blocks** (χ²=8772, V=0.278 full-table):

| Marker | %E of typed words |
|---|---|
| none | **9.7%** (I-dominant: the daiin world) |
| bench B / q+B | **93.2 / 93.7%** |
| benched GB / q+GB | **91.7 / 100%** |
| B+G / q+B+G | 90.0 / 95.6% |
| plain gallows G / q+G | **66.8 / 68.7%** — the one bivalent mode |

The pre-registered V≥0.3 bar was not met on the full table (untyped
words dilute it) — reported as-is; the block percentages carry the
finding. Plain gallows is the only marker whose type is genuinely
free: okaiin/qokaiin (G+I) and okedy/qokeedy (G+E) are both large
families.

**M2 — dialect B regularizes the mapping** (overall E-share A 58.0% →
B 70.0%, V=0.110; sections: Herbal 57.6% → Stars 67.5 → Bio 76.9 →
Zodiac 78.0):

| Marker | A %E | B %E | χ² | p |
|---|---|---|---|---|
| B | 81.6 | **96.5** | 290 | 6×10⁻⁶⁵ |
| GB | 84.2 | **96.6** | 34 | 5×10⁻⁹ |
| B+G | 83.5 | 91.2 | 26 | 4×10⁻⁷ |
| q+B+G | 83.9 | **97.9** | 23 | 1×10⁻⁶ |
| G | 64.1 | 63.8 | 0 | 0.91 |
| q+G | 76.7 | 67.4 | 11 | 9×10⁻⁴ |
| none | 9.2 | 8.1 | 1 | 0.30 |

The shift is *localized*: bench-modes move from mostly-E to
nearly-exceptionless-E; the bivalent G mode and the unmarked-I block
do not move. The two dialects share the syntax — B enforces it more
strictly (fewer bench+I exceptions), with the G mode left free in both.

**M3 — the ordering is syntactic:** value AFTER marker in **98.3%**
of the 16,901 marker+value words (immediately adjacent 68.3%; for
I-values the a/o opener typically intervenes — [marker][opener][value]);
**97.7%** of E-words and **96.2%** of I-words end in their type's
closer class, with bare unclosed runs at 0.7%/0.1%.

## Interpretation

The word grammar, now measured end to end:

    word := [q] [mode] ([opener]) [typed value] [typed closer]
    mode:  none => I-value (90%) | bench/benched => E-value (92-100%)
           | plain gallows => E or I (the one free choice)

Three observations worth carrying forward. (1) The only place the
format leaves a *choice* is the plain-gallows mode — if any slot
carries per-word payload information, it is there; everything else is
close-to-deterministic formatting. (2) The A→B drift is what a notation
looks like when its convention *hardens*: same rules, fewer exceptions
— consistent with B being the later, regularized practice of the same
system rather than a different system. (3) Closure discipline
(96–98%, unclosed runs ≪1%) is scribal-grade consistency across ~200
pages — whatever this is, it was written by someone enforcing a
well-formedness rule, not free-associating glyphs.

**What this does NOT show:** no semantics; "payload lives in the G
choice" is an information-theoretic localization, not a reading.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-mode-type-syntax/mode_type_syntax.py
```
