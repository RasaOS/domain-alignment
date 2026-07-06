---
title: "Universal Harmonic Table — frequency ↔ base-60 ↔ geometry ↔ color/sound"
element: rasa.domain.alignment
layer: core/tables
sources: [universal-harmonic-table-2026-07-06, hz-base60-chart-2026-07-06]
---

# Universal Harmonic Table

*The cross-domain mapping the A360 outline's Appendix B anticipated:
frequency → base-60 ticks → geometry → color/sound band. Combines the
Hz→Base-60 conversion chart with the Universal Harmonic Table.*

## The method

```
Base60_ticks/sec = Hz × 60           (one second = 60 base-60 ticks)
Geom_degrees      = (Hz × 60) mod 360  (the ticks folded onto the 360-cycle)
Shape_resonance   = the polygon whose characteristic angle = Geom_degrees
Alignment (D60)   = "Aligned" iff Hz × 60 is a whole tick count;
                    fractional ticks read as "Off-Key"
```

The chain is the numeric face of the **five harmonic pillars** (EM ↔
acoustic ↔ optical), one row spanning brainwave → audio → light by the
same base-60 rule.

## The table

| Frequency | Hz | Base-60 ticks/s | D60 | Geom° | Shape | Band |
|---|---|---|---|---|---|---|
| Delta | 1 | 60 | Aligned | 60° | Hexagon (~60°) | Infrasound/brainwave |
| Theta | 4 | 240 | Aligned | 240° | Line / 2-gon (~180°) | Infrasound/brainwave |
| Alpha | 10 | 600 | Aligned | 240° | Line / 2-gon | Infrasound/brainwave |
| SMR / Alpha-high | 12 | 720 | Aligned | 0° (360) | 60-gon (~6°) | Infrasound/brainwave |
| Low Beta | 15 | 900 | Aligned | 180° | Line / 2-gon | Infrasound/brainwave |
| Beta | 20 | 1 200 | Aligned | 120° | Triangle (~120°) | Audible |
| High Beta / Low Gamma | 30 | 1 800 | Aligned | 0° | 60-gon | Audible |
| **Schumann** | 7.83 | 469.8 | **Off-Key** | 109.8° | Triangle (~120°) | Infrasound/brainwave |
| Solfeggio | 528 | 31 680 | Aligned | 0° | 60-gon | Audible |
| Concert A4 | 440 | 26 400 | Aligned | 120° | Triangle | Audible |
| Cosmic Pitch A | 432 | 25 920 | Aligned | 0° | 60-gon | Audible |
| **Middle C** | 261.63 | 15 697.8 | **Off-Key** | 217.8° | Line / 2-gon | Audible |
| Red light | 4.0×10¹⁴ | 2.4×10¹⁶ | — | 240° | Line / 2-gon | Infrared |
| Green light | 5.4×10¹⁴ | 3.24×10¹⁶ | — | 0° | 60-gon | Green |
| Blue light | 6.5×10¹⁴ | 3.9×10¹⁶ | — | 120° | Triangle | Violet |

## Notes

- **The two "Off-Key" rows are the honest tell.** Schumann (7.83 Hz) and
  Middle C (261.63 Hz) are non-integer, so Hz×60 is fractional — they
  don't land on a whole base-60 tick and the chart marks them off-key.
  Worth flagging that **Schumann is treated as a coherence *anchor***
  elsewhere in the corpus ([living-substrate.md](../framework/living-substrate.md)
  §2.2, the Earth-lock channel): by the strict integer-tick rule it is
  off-grid, i.e. a special environmental lock rather than a divisor
  harmonic — the two readings are consistent but worth naming.
- **Geom° = (Hz×60) mod 360** folds the frequency onto the cycle; the
  shape is read from that angle (the geometry↔frequency dial of
  [../framework/harmonic-array.md](../framework/harmonic-array.md) §2 and
  [../framework/resonance-physics.md](../framework/resonance-physics.md)
  §3, here made numeric).
- Companion tables: the divisor enumeration
  [base-60-harmonic-table.md](base-60-harmonic-table.md); the constants
  [resonance-constants.md](resonance-constants.md); the engineering index
  [energy-variable-index.md](energy-variable-index.md). The brainwave
  rows are the D₆₀ menu of [../framework/living-substrate.md](../framework/living-substrate.md) §2.
