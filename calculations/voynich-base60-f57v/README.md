---
topic: voynich-base60-f57v
title: "Is the f57v cipher wheel a base-60 graduated dial (5° / 72), and do its rings encode an astronomical constant?"
question: "Applying base-60 math to the Voynich f57v rota: (A) do the repeating-ring marks sit on a 5°/72 sexagesimal graduation, and (B) do the four ring radii stand in a ratio fixed by an astronomical constant?"
date: 2026-08-06
logged: 2026-08-06
session: claude/voyage-cipher-wheel-9j46zh
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.20.5 (run) → no canon change (Voynich lab data, kept separate from Alignment canon)"
scripts: [ring_graduation.py, ring_radii.py]
runs: [run-2026-08-06.txt]
requires: [python3, numpy, pillow]
ground-truth: ["360 = 6×60 divisibility (72×5°=360 exact; 68→5.29°, 70→5.14°, neither integer)", "published f57v structure: one ~17-glyph sequence repeated 4× in the 3rd ring from centre (Pelling/Zandbergen); Pelling's 4×18=72 marks at 5° nocturnal/astrolabe reading", "Monte-Carlo null: expected coincidental ratio-hits under random rings, same test"]
verdict: "ANGULAR: POSITIVE (weak). The repeating ring's median glyph spacing is 5.00°, and among candidate tooth-counts the ink prefers exactly the base-60 divisors 36 (decans) and 72 (quinaries); non-divisors (71, 73) fit worst — consistent with a 5°/72 graduated dial. RADIAL: NEGATIVE/inconclusive. 11 ratio-hits vs a chance expectation of 6.8±2.8 (z=+1.5, p=0.10) — no reliable astronomical constant in the ring radii. The four-fold 90° repeat does NOT survive pixel autocorrelation (hand-drawn eccentricity) and rests on the transcription, not this measurement. Net: the wheel reads as one 90°-symmetric base-60 dial (four identically-graduated sectors), which is evidence AGAINST the 'four different ciphers' reading and FOR an instrument/graduation — not proof of a specific astronomical function."
canon: ["none — Voynich data; deliberately NOT wired into content/. See CLAUDE.md 'don't drift the domain'. A D₃₆₀ bridge (360°/four-fold/5° divisor grid) is noted as a resonance only, not a claim."]
register: exploratory (measurement off a single public scan; validated where ground truth exists, honest null where it does not)
---

# Base-60 on the f57v cipher wheel

## Question

The conversation started from the f57v "cipher wheel" (a Voynich rota:
four concentric text rings, four figures around a central rosette). The
third ring from centre carries one ~17-glyph sequence written four times
— the manuscript's most-studied feature. The question: **can base-60
(sexagesimal) math be applied to it as a measuring instrument** —
specifically (A) are the marks a 5° / 72-tooth graduation (72 = 6×12 =
2×36 decans, 72×5° = 360°), and (B) do the ring *radii* encode an
astronomical constant (as an astrolabe/volvelle would)?

This is Voynich lab work, kept out of Alignment canon; the only bridge
to the domain is that a 360°, four-fold, 5°-divisor grid is *structurally*
the D₃₆₀ shape — flagged as resonance, not evidence.

## Method

One public scan of f57v (Beinecke MS 408, public domain), grayscale,
1100 px wide, committed as `f57v-source.png`. A circle centre was fitted
once by minimising the ring's vertical wobble in a polar unwrap and is
stored as image fractions (0.4108 W, 0.4105 H) so the scripts are
resolution-independent.

- **`ring_graduation.py`** unrolls the isolated-glyph ring into an
  angular ink profile P(θ) (0.25° resolution). It (1) measures the
  median spacing between glyph peaks, (2) comb-fits every candidate
  tooth-count N (best phase; score = mean ink under the comb), (3)
  reports the circular autocorrelation (the 90° four-fold check).
- **`ring_radii.py`** builds the radial ink profile, detects ring radii
  as peaks, tests every pairwise ratio against a **fixed, pre-declared**
  list of constants (obliquity 23.5° and its tropic ratio, √2, √3, φ,
  simple fractions), and — crucially — runs a **Monte-Carlo null**
  (4000 trials of random rings, same test) so a positive can be judged
  against chance rather than merely counted.

## Ground truth & validation

- **Divisibility anchor** (exact arithmetic): 72×5° = 360° exactly;
  68→5.294°, 70→5.143° divide nothing cleanly. This is *why* base-60
  prefers 72 over the literal 68-mark count.
- **Published structure**: the 4× repeat and the "really 4×18 = 72 at 5°"
  nocturnal/astrolabe reading are Pelling's; this topic tests the 5°
  claim against the pixels rather than asserting it.
- **Chance baseline**: the radial test is validated *against its own
  null* — the anti-overfitting requirement of the `/calc` contract.

## Key results

| Test | Result | Reading |
|---|---|---|
| median glyph-mark spacing | **5.00°** (mean 6.41°, 53 marks detected) | 5° grid = 72 marks; mean inflated by missed faint marks |
| comb-fit: best tooth-counts | **N=36 (top), N=72 (2nd)**; 71, 73 worst | ink prefers the base-60 divisors (decans / quinaries) |
| divisibility | 72→5.000° exact; 68→5.294°; 70→5.143° | base-60 selects 72, not the literal 68 |
| autocorrelation at 90° | **−0.10** (weak/negative) | 4-fold repeat NOT recovered at pixel level (eccentric hand drawing) |
| ring-radii ratio hits | **11** vs chance **6.8 ± 2.8** (z=+1.5, **p=0.10**) | not significant — no reliable astronomical constant |

## Interpretation

Base-60 has **real, measured purchase on the angular scale**: the ring's
typical mark-to-mark step is 5.00°, and of all the tooth-counts tried the
ink most prefers the two canonical sexagesimal graduations, 36 decans
(10°) and 72 quinaries (5°), while the non-divisor counts fit worst.
Combined with exact divisibility (only 72 gives an integer 5°), the
repeating ring is **consistent with a 5°/72 graduated dial** — Pelling's
nocturnal/astrolabe reading, now with a pixel-level median to back it.

The payoff for the wheel's identity: a *measuring* dial repeats the same
0°–90° scale in each quadrant, whereas a *polyalphabetic cipher* would
need four **different** alphabets. The four identical repeats therefore
read as **four identically-graduated 90° sectors of one dial** — evidence
**against** "four different ciphers, point at one" and **for** an
instrument graduation. That closes the thread the investigation opened on.

**What this does NOT show (honest caveats):**
- The **radial** test is a **null**: 11 hits against 6.8±2.8 expected is
  z=+1.5 (p=0.10) — indistinguishable from chance across 231
  comparisons. The ring radii do **not** reliably encode obliquity or any
  tested constant. A real claim would need one pre-registered constant
  clearing p<0.01, which this does not.
- The **90° four-fold** structure does **not** survive autocorrelation of
  this scan (the ring is hand-drawn and eccentric); it rests on the
  published transcription, not on this measurement.
- One JPEG, one fitted centre. The angular result is suggestive, not
  proof; the manuscript remains undeciphered.
- "Base-60 fits" ≠ "the page is base-60 math." Sexagesimal has many
  divisors; the guard against reading structure into noise is the
  pre-declared mapping + the chance baseline used here.

## Canon disposition

**No change to `content/`.** This is Voynich data, kept deliberately
separate from the Alignment corpus (CLAUDE.md: don't drift the domain).
The D₃₆₀ resonance (a 360°/four-fold/5°-divisor grid) is recorded here as
an observation only; promoting it to a framework note would require an
independent, in-domain reason, not a Voynich coincidence.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/voynich-base60-f57v/ring_graduation.py
python3 calculations/voynich-base60-f57v/ring_radii.py
```
