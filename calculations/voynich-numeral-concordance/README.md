---
topic: voynich-numeral-concordance
title: "Numeral concordance: pre-1500 digit forms × CKR's computus wheel × the Voynich inventory"
question: "CKR found a period computus wheel using the bow-tie glyph as the numeral 4 and a g-shape as 9, visually identical to Voynich glyphs. Concordance: which of the ten pre-1500 digit forms have Voynich shape-cousins, what do those glyphs measurably DO in the Voynich, and what does the wheel itself demonstrate about multi-role glyphs?"
date: 2026-08-07
logged: 2026-08-07
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction + wheel readings), Claude (concordance + in-session image readings)]
status: "ongoing — documentary concordance complete; crop-verified digit forms await the wheel image file (currently in-session chat only, not committed)"
version-context: "v0.24.0 → no bump (Voynich lab data; no canon change)"
scripts: [concordance.py]
runs: [run-2026-08-07x.txt]
requires: [python3]
ground-truth: ["documentary topic — the ground truth is the cited sources: Hill 1915 (The Development of Arabic Numerals in Europe, 64 dated tables — the standard reference), Smith & Karpinski 1911, the Tranchedino (c.1450–70) and Albertoni (1444–80) cipher-ledger attestations of '4o' et al., and this notebook's own measured glyph roles; annotator readings of the wheel are labelled by annotator and resolution"]
verdict: "FIVE OF TEN DIGITS HAVE STRONG VOYNICH SHAPE-COUSINS (0→o, 1→i, 4→q, 8→d, 9→y) — AND EVERY ONE HAS ITS VALUE-ROLE REASSIGNED TO A MACHINE-ROLE. CKR's identifications hold: his bow-tie is the standard pre-1500 looped four (sequence-anchored on his wheel: follows 3 repeatedly), his g-shape the period nine. The clinching in-image observation: the wheel's own months panel writes 'Embolism⁹' — the SAME 9-shape serving as the -us abbreviation in words and as the digit 9 in the rings, on one page — the era's multi-role glyph culture demonstrated live. The Voynich extends exactly that culture one step further: it borrows the digit SHAPES (0,1,4,8,9 — plus speculative 7→v) and assigns them a third kind of role, machine roles (o=designator, i=index stroke, q=link, d=crust, y=E-closer), none of which carries the digit's value — consistent with 27 topics of numeric nulls. The computus wheel is also the perfect CONTROL object: a real period wheel whose numbers do numeric work shows ordered runs, month names, and cycles — every signature the Voynich rings measurably lack. Same furniture, different machine."
canon: []
register: documentary (sourced concordance; annotator readings labelled; interpretation exploratory)
---

# Numeral concordance: digits × computus wheel × Voynich

## Question

CKR, examining an unrelated period wheel, identified the bow-tie
glyph as the numeral 4 (it follows 3 in counting runs, repeatedly)
and a g-shape as 9 — visually identical to Voynich glyphs. The
concordance formalizes the three-way comparison. The wheel is a
**computus wheel** (calendar/Easter-reckoning instrument): months
panel Martius…Februarius with feast entries, closing "Embolismus";
rings of day-numbers/golden numbers/epacts; liturgical margins
("…Dei, & porta cœli").

## The concordance (full table in the run capture)

| Digit | Pre-1500 form [Hill] | Wheel [W] | Voynich cousin | Measured Voynich role | Verdict |
|---|---|---|---|---|---|
| 0 | circle | visible | **o** | designator/opener machinery | shape match, role reassigned |
| 1 | single stroke | visible | **i** | the index stroke (0.14 bits) | shape match, role reassigned |
| 2 | z-like | visible | — | — | no match |
| 3 | ʒ-like | visible | — | — | no match |
| 4 | **looped, bottom-crossed (bow-tie)** | **CKR: follows 3 repeatedly** | **q** ("4o" in Tranchedino/Albertoni keys) | the LINK operator (z=−12.8) | shape match, role reassigned |
| 5 | h-like/hooked | unresolved | — | — | undetermined |
| 6 | near-modern | weak | — | — | weak |
| 7 | caret/hook | unresolved | v? | rare/escape class | speculative |
| 8 | double loop | clear | **d** | crust machinery (Currier wrote it as '8') | shape match, role reassigned |
| 9 | near-modern/g-tail | **CKR: g=9; AND 'Embolism⁹' in the months panel** | **y** (rare g) | the E-closer (fixity 0.86) | shape match — **triple-role glyph** |

## Interpretation

**CKR's identifications stand** — sequence-anchored digit paleography
done from a primary source. **The clinching detail is on his own
page**: the months panel writes *Embolism⁹* with the identical
9-shape that counts in the rings — one glyph, two roles (digit and
*-us* abbreviation), on one leaf. That is the period's glyph culture
in a single image, and it is precisely the culture the Voynich
extends: five digit shapes borrowed (0, 1, 4, 8, 9), every one
assigned a **third** role — machine roles, measured across this
notebook, none carrying the digit's value.

**And the wheel doubles as the perfect control object.** A genuine
period wheel whose symbols carry numeric values looks exactly like
this: numerals in ordered runs, cyclical ring structure, month names
in plain language. The Voynich's rings were tested for every one of
those signatures and produced nulls across the board. Side by side:
same furniture, different machine.

**Next step (awaiting material):** commit the wheel image (and any
sibling pages) → crop-verified digit forms per ring → resolve digits
5/7, date the hand from the forms (the looped 4 alone brackets
pre-1500), and chase the manuscript's identity if CKR knows the
source.

## Canon disposition

None — Voynich lab data; no canon change, no version bump.

## Reproduce

```
python3 calculations/voynich-numeral-concordance/concordance.py
```
