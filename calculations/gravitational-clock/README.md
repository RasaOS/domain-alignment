---
topic: gravitational-clock
title: "How '1 hour = 10 years' near a black hole works, and the twin/spaceship numbers"
question: "If sitting near a black hole gives 1 hour per 10 outside years, how deep is that — and can you fly out quickly without waiting the 10 years?"
date: 2026-07-24
logged: 2026-07-24
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.18.0 (run) — no canon bump"
scripts: [gravitational_clock.py]
runs: [run-2026-07-24.txt]
requires: [python3]
ground-truth: ["weak-field Schwarzschild dilation vs Earth-surface value ~6.95e-10", "gamma(0.99995 c) ~ 100"]
verdict: "'1 hr = 10 yr' is a dilation ratio 87,660, i.e. sitting 1.3e-10 of the horizon radius above it — 1.65 m above Sagittarius A*'s horizon. You CAN fly out 'quickly': at 0.99995c a 10-ly trip costs 5.22 weeks of YOUR life, but the destination calendar still reads 10 yr (can't beat D/c). You skip the years, you don't wait them — proper time is path-length. Standard GR/SR."
canon: ["conversational thread 2026-07-24 (black-hole / stretched-space turn)"]
register: rigorous (numerical validation)
---

# How '1 hour = 10 years' near a black hole works

## Question

The thread's confusion: near a black hole, 1 hour local = 10 years
outside. How deep is that, and could you fly a ship out to a distant
planet "quickly" instead of enduring the 10 years?

## Method

Schwarzschild static-clock dilation dτ/dt = √(1 − r_s/r),
r_s = 2GM/c². Solve the "1 hr = 10 yr" ratio for height above the
horizon; make it physical for three black-hole masses. Then the
special-relativistic twin: fly D = 10 ly at speed β, compare
destination-frame time D/(βc) to traveler proper time (D/(βc))/γ.

## Ground truth & validation

- **Weak field:** Earth-surface gravitational dilation
  1 − √(1−r_s/R) = 6.9613e-10, matching GM/(Rc²) and the known ~6.95e-10.
  PASS.
- **γ(0.99995 c) = 100.001** (expected ~100). PASS.

## Key results

**How deep is "1 hr = 10 yr"?** Dilation ratio 87,660 → 1 − r_s/r =
1.30e-10 → height above horizon = 1.30e-10 · r_s:

| black hole | r_s | height above horizon |
|---|---|---|
| stellar (10 M☉) | 2.95e4 m | 3.84e-6 m (~4 μm) |
| Sagittarius A* (4.3e6 M☉) | 1.27e10 m | **1.65 m** |
| M87* (6.5e9 M☉) | 1.92e13 m | 2498 m |

**Fly out "quickly" (D = 10 ly):**

| v | destination clock | YOUR clock |
|---|---|---|
| 0.90c | 11.1 yr | 253 weeks |
| 0.99c | 10.1 yr | 74 weeks |
| 0.99995c | 10.0 yr | **5.22 weeks** |

Floor: destination time ≥ D/c = 10 yr (can't outrun light).

## Interpretation

"1 hr = 10 yr" is a **rate between two parked clocks**, not a toll you
pay to travel — and the depth is startling (a metre and a half above Sag
A*'s horizon). Flying out, you experience your own short **proper time**
(weeks), while the destination's calendar still advances years: you
**skip** the years rather than wait them. Proper time is path-length;
the traveler simply takes a shorter worldline than the parked clock.

**What this does NOT show.** Standard GR + SR; nothing Alignment-specific.
It confirms the in-session explanation and puts numbers on it.
Consistency-ledger entry.

## Canon disposition

No `content/` change. Numerically backs the "refresh slows under load"
(gravitational time dilation) reading discussed in-session.

## Reproduce

```
python3 calculations/gravitational-clock/gravitational_clock.py
```
