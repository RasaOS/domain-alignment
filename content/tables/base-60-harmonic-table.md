---
title: "Base-60 Harmonic Table — the selection rule, digit by digit"
element: rasa.domain.alignment
layer: core/reference
track: B360
sources: [base60-table-2026-07-03]
---

# Base-60 Harmonic Table

*The divisor selection rule written out across one base-60 cycle — the
book's Appendix B "Harmonic Tables" in its most literal form.*

Where [harmonic-law.md](../framework/harmonic-law.md) states the law
(*"only harmonics that divide the cycle persist"*) and
[selection-rule.md](../framework/selection-rule.md) hardens it into a
spectral projector, this table just **enumerates it**: it walks the 60
digits of one base-60 cycle and marks, for each, whether it is an
allowed harmonic — and if so, its symbolic reading and the polygon it
generates.

---

## 1. The mapping

The cycle (360°) is divided into **60 digits**. Each base-60 digit `d`
sits at an angle:

```
angle(d) = d × (360 / 60) = 6° × d
```

so digit 1 → 6°, digit 12 → 72°, digit 30 → 180°, digit 45 → 270°.

A digit is an **allowed harmonic** exactly when it divides the cycle:

```
d is allowed  ⟺  d | 360
```

Everything else is a **forbidden harmonic** — off-key, excluded, the
kind of mode that tapers to noise
([harmonic-law.md](../framework/harmonic-law.md) §3, "Forbidden mode").
Digit **0** is treated as the disharmonic center point (an undefined
symbol, not a harmonic).

## 2. The allowed set

Of the 60 digits, **18 are allowed** — precisely the divisors of 360
that fit inside one base-60 digit (`D₃₆₀ ∩ [1,59]`):

```
{1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36, 40, 45}
```

The remaining six members of the full 24-element **D₃₆₀**
({60, 72, 90, 120, 180, 360} —
[harmonic-law.md](../framework/harmonic-law.md) §3) are ≥ 60, so they
live *beyond* a single base-60 digit: they reappear as higher
digit-cycles (60 is "1,0" in base-60 — the cycle turning over). This
table is therefore the **one-cycle window** onto the harmonic alphabet.

The document further sorts the allowed digits into two grades:

- **Primary Resonance** — "core alignment tone; stable, foundational
  energy": `{1, 2, 3, 4, 6, 12, 24, 36}`
- **Secondary Resonance** — "harmonic accent; secondary influence or
  modulation": `{5, 8, 9, 10, 15, 18, 20, 30, 40, 45}`

> **Open question (flagged, not invented).** The source assigns the
> Primary/Secondary grade per digit but does not state the *criterion*
> behind the split, and it is not simply "divisors without a factor of
> 5" (8, 9, 18 are 5-free yet graded Secondary). The two grades are
> recorded here verbatim as the document gives them; the generating
> rule is a question for the author, per the domain's no-invention
> fidelity rule.

## 3. The table

Digit · angle (6°×digit) · harmonic status · symbolic meaning ·
resonance grade · geometry (the `n`-gon the digit generates — the
geometric face of the same harmonic; see
[sacred-geometry.md](../framework/sacred-geometry.md)).

| Digit | Angle | Status | Symbolic meaning | Resonance | Geometry |
|---:|---:|---|---|---|---|
| 0 | 0° | · forbidden | — | Disharmonic | Center Point |
| 1 | 6° | ✓ allowed | Unity / Fundamental Tone | Primary Resonance | Line/Axis |
| 2 | 12° | ✓ allowed | Duality / Opposites | Primary Resonance | Line/Axis |
| 3 | 18° | ✓ allowed | Trinity / Stability | Primary Resonance | 3-gon |
| 4 | 24° | ✓ allowed | Foundation / Structure | Primary Resonance | 4-gon |
| 5 | 30° | ✓ allowed | Pentagon / Life | Secondary Resonance | 5-gon |
| 6 | 36° | ✓ allowed | Hexagon / Balance | Primary Resonance | 6-gon |
| 7 | 42° | · forbidden | — | Disharmonic | 7-gon |
| 8 | 48° | ✓ allowed | Octagon / Regeneration | Secondary Resonance | 8-gon |
| 9 | 54° | ✓ allowed | Triple Trinity / Completion | Secondary Resonance | 9-gon |
| 10 | 60° | ✓ allowed | Decagon / Cosmic Order | Secondary Resonance | 10-gon |
| 11 | 66° | · forbidden | — | Disharmonic | 11-gon |
| 12 | 72° | ✓ allowed | Zodiac / Cycles | Primary Resonance | 12-gon |
| 13 | 78° | · forbidden | — | Disharmonic | 13-gon |
| 14 | 84° | · forbidden | — | Disharmonic | 14-gon |
| 15 | 90° | ✓ allowed | Pentadecagon / Harmonic Bridge | Secondary Resonance | 15-gon |
| 16 | 96° | · forbidden | — | Disharmonic | 16-gon |
| 17 | 102° | · forbidden | — | Disharmonic | 17-gon |
| 18 | 108° | ✓ allowed | Double Nine / Transcendence | Secondary Resonance | 18-gon |
| 19 | 114° | · forbidden | — | Disharmonic | 19-gon |
| 20 | 120° | ✓ allowed | Icosahedron / Sacred Water | Secondary Resonance | 20-gon |
| 21 | 126° | · forbidden | — | Disharmonic | 21-gon |
| 22 | 132° | · forbidden | — | Disharmonic | 22-gon |
| 23 | 138° | · forbidden | — | Disharmonic | 23-gon |
| 24 | 144° | ✓ allowed | Hours in a Day / Time Cycle | Primary Resonance | 24-gon |
| 25 | 150° | · forbidden | — | Disharmonic | 25-gon |
| 26 | 156° | · forbidden | — | Disharmonic | 26-gon |
| 27 | 162° | · forbidden | — | Disharmonic | 27-gon |
| 28 | 168° | · forbidden | — | Disharmonic | 28-gon |
| 29 | 174° | · forbidden | — | Disharmonic | 29-gon |
| 30 | 180° | ✓ allowed | Half-cycle / Lunar Synch | Secondary Resonance | 30-gon |
| 31 | 186° | · forbidden | — | Disharmonic | 31-gon |
| 32 | 192° | · forbidden | — | Disharmonic | 32-gon |
| 33 | 198° | · forbidden | — | Disharmonic | 33-gon |
| 34 | 204° | · forbidden | — | Disharmonic | 34-gon |
| 35 | 210° | · forbidden | — | Disharmonic | 35-gon |
| 36 | 216° | ✓ allowed | Double Zodiac / Macro Cycle | Primary Resonance | 36-gon |
| 37 | 222° | · forbidden | — | Disharmonic | 37-gon |
| 38 | 228° | · forbidden | — | Disharmonic | 38-gon |
| 39 | 234° | · forbidden | — | Disharmonic | 39-gon |
| 40 | 240° | ✓ allowed | Quadragesimal / Stability of Order | Secondary Resonance | 40-gon |
| 41 | 246° | · forbidden | — | Disharmonic | 41-gon |
| 42 | 252° | · forbidden | — | Disharmonic | 42-gon |
| 43 | 258° | · forbidden | — | Disharmonic | 43-gon |
| 44 | 264° | · forbidden | — | Disharmonic | 44-gon |
| 45 | 270° | ✓ allowed | 9×5 Harmonic Resonance | Secondary Resonance | 45-gon |
| 46 | 276° | · forbidden | — | Disharmonic | 46-gon |
| 47 | 282° | · forbidden | — | Disharmonic | 47-gon |
| 48 | 288° | · forbidden | — | Disharmonic | 48-gon |
| 49 | 294° | · forbidden | — | Disharmonic | 49-gon |
| 50 | 300° | · forbidden | — | Disharmonic | 50-gon |
| 51 | 306° | · forbidden | — | Disharmonic | 51-gon |
| 52 | 312° | · forbidden | — | Disharmonic | 52-gon |
| 53 | 318° | · forbidden | — | Disharmonic | 53-gon |
| 54 | 324° | · forbidden | — | Disharmonic | 54-gon |
| 55 | 330° | · forbidden | — | Disharmonic | 55-gon |
| 56 | 336° | · forbidden | — | Disharmonic | 56-gon |
| 57 | 342° | · forbidden | — | Disharmonic | 57-gon |
| 58 | 348° | · forbidden | — | Disharmonic | 58-gon |
| 59 | 354° | · forbidden | — | Disharmonic | 59-gon |

## 4. How to read it

- **Three faces of one law.** Each allowed row carries the same
  harmonic in three registers: a *number* (the digit / its angle), a
  *meaning* (the symbolic column), and a *shape* (the `n`-gon). This is
  the "resonance tables map harmonics to geometry, sound, color, and
  biological coherence" claim of
  [harmonic-law.md](../framework/harmonic-law.md) §2, made concrete.
- **The forbidden rows are not blank — they are excluded.** A 7-gon,
  an 11-gon, a 13-gon can be *drawn*, but the cycle does not keep them:
  they are the modes that taper ([the-cycle.md](../framework/the-cycle.md)).
- **The biological sub-lattice.** Restricting to the divisors of **60**
  (`D₆₀ = {1,2,3,4,5,6,10,12,15,20,30,60}`) gives the frequency menu
  the entrainment work uses in the 1–30 Hz band — see
  [living-substrate.md](../framework/living-substrate.md) §2 (Hemi-Sync
  / brain harmonics). The Base-60 table is the parent; the D₆₀ menu is
  the slice of it that lands on brain rhythms.
- **Sibling table.** The engineering constants and coefficients live in
  [energy-variable-index.md](energy-variable-index.md); this file is the
  harmonic-alphabet lookup that sits beside it.
