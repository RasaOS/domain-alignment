---
topic: fourier-module-selection
title: "Resolution (c): does 'divide the cycle' reincarnate on the quasicrystal's Fourier module, or is it superseded?"
question: "The 6-D-embedding fork left open whether the framework's core law ('only harmonics that divide the cycle persist') is the wrong operationalization for a quasicrystal substrate. Test it where the law would live — the diffraction/Fourier module: do the persistent (bright) harmonics = the divisors of the cycle, or a different (φ-self-similar) set?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
version-context: "v0.24.0 (run) — resolution (c) from six-d-embedding; adversarially verified (wf_fbceab8d-647 / task wcz7aof5e, 5 lenses incl. independent from-scratch recompute + reincarnation-steelman); candidate canon input flagged (not applied)"
status: complete
scripts: [fourier_module_selection.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth: ["model-set diffraction theorem (Hof 1995 / Schlottmann): I(k)=dens²·|Ŵ(k⊥)|², Ŵ=window FT, k⊥=Galois-conjugate star map; |Ŵ(0)|=vol(W) max, Riemann–Lebesgue decay ⇒ 'bright ⟺ small conjugate' is rigorous", "bright peaks (m,n) ↔ ℤ[φ] UNITS: norm m²−mn−n²=±1 (consecutive Fibonacci); verified top-6 brightest all ±1", "φ-self-similarity: GL(2,ℤ) map (m,n)→(m+n,m) scales k∥×φ, k⊥×1/φ (verified to 1e-6); icosahedral inflation ×φ³ integer on ℤ⁶", "1-D result independently reproduced by a 9709-atom real-position FFT (different method)"]
verdict: "SUPERSEDED (substrate-conditional), adversarially over-determined. On a quasicrystal the harmonic-persistence law is well-defined and is a THEOREM (model-set diffraction): a harmonic persists (bright Bragg peak) iff its Galois-conjugate k⊥ is small ⟺ its ℤ[φ] ring element is a UNIT (norm ±1). It is SELF-SIMILAR under the substrate's quadratic irrational (φ / ×φ³-integer for icosahedral; 1+√2 octagonal, √3 dodecagonal in general) — 'divide the cycle' is the crystalline/rational degenerate limit. Tested directly against divisors on periodic golden-word approximants: bright∩divisor overlap = 0 at every modulus including divisor-rich N=60/120/240 and the framework's OWN N=360 (0/24, brightest peak at ⌊N/φ⌋=222); corr(is-divisor, intensity) ≈ −0.04 to −0.10. FOUR reincarnation readings tested, all fail; the strongest (ℤ[φ]-divisibility) INVERTS — bright = units = divisibility-trivial, the antithesis of D₃₆₀. What transfers: only the near-content-free skeleton 'persistence = closure under the substrate's symmetry', and there as a MULTIPLICATIVE ×φ unit-orbit, not the gcd/LCM divisor lattice. TWO LEVELS kept separate: pointwise on a fixed cycle the rules are UNCORRELATED (corr ≈ −0.1, not anti-correlation) and structurally DISJOINT; at the substrate/regime level they are OPPOSED (φ most-irrational / Fibonacci-coprime / units vs divisor-rich 360). Deliverable = a substrate DICHOTOMY (ℤ/N-divisor vs ℤ[φ]-φ), not a refutation of the divisor law on its crystalline home."
canon: ["calculations/six-d-embedding-icosahedral (posed resolution c)", "calculations/crystallographic-restriction-quasicrystal (bridge i)", "calculations/icosahedral-235-selection", "memory commensurate-vs-incommensurate-tension", "framework core law: only harmonics that divide the cycle persist (D₃₆₀)", "framework emergence pivot v0.17.0 (contextual cycle, gcd/LCM composition)", "adversarial verification wf_fbceab8d-647 / task wcz7aof5e"]
register: rigorous (model-set diffraction theorem + verified DFT/ℤ[φ] arithmetic; 1-D independently recomputed by real-position FFT); adversarially verified (5 lenses incl. reincarnation-steelman + N=360 stress test) — CKR-canon-relevant
---

# Resolution (c): superseded, or reincarnated?

## Question

The `six-d-embedding-icosahedral` calc left a fork: if the substrate is the
icosahedral φ-quasicrystal, is the framework's core law ("only harmonics that
**divide the cycle** persist") simply the *wrong operationalization* — replaced,
on a quasicrystal, by a φ-self-similar harmonic-selection? Test it in the law's
real arena: the **diffraction / Fourier module** (which harmonics "persist" =
which Bragg peaks are bright).

## Method

1-D Fibonacci cut-and-project module (clean, analytically transparent) + the 6-D
icosahedral module (the real substrate). Bragg intensity I(k) ∝ |Ŵ(k⊥)|² (window
FT at the Galois-conjugate/internal component). **The crux:** on periodic
golden-word approximants — genuine finite cycles ℤ/N where "divide the cycle" =
divisors(N) is unambiguous — compare the bright harmonics to the divisor set,
including a stress test at divisor-rich N (60/120/240/**360**). Then test four
candidate "reincarnation" readings (ℤ[φ]-divisibility, Fibonacci-subscript
divisibility, the inflation cycle, the approximant inverse limit).

## Ground truth & validation

All gates pass; the 1-D result was **independently reproduced from scratch by a
9709-atom real-position FFT** (a genuinely different method than the analytic
module). §1's "bright ⟺ small conjugate" is not merely a −0.74 correlation — it
is a **theorem** (model-set diffraction, Hof/Schlottmann): I(k)=dens²·|Ŵ(k⊥)|²,
|Ŵ(0)|=vol(W) max + Riemann–Lebesgue decay. The bright peaks are exactly the
**ℤ[φ] units** (norm m²−mn−n²=±1; verified).

## Key results

- **The quasicrystal's persistence law is φ-self-similar, small-conjugate — a
  ℤ[φ]-unit condition.** Bright ⟺ small Galois-conjugate ⟺ the ring element is a
  unit (norm ±1). Self-similar under ×φ (1-D) / ×φ³ integer inflation (6-D).
- **Divisors don't light up — even at N=360.** Bright∩divisor overlap = 0 at
  every tested modulus, including divisor-rich 60/120/240 and the framework's
  own **360** (0/24, brightest peak at ⌊360/φ⌋=222); corr(is-divisor, I) ≈ −0.1.
  So the 0% is not a Fibonacci-modulus artifact — the divisor law fails on its
  own turf once the substrate is a φ-quasicrystal.
- **No reincarnation survives; the strongest inverts.** ℤ[φ]-divisibility →
  bright = units = *divisibility-trivial* (antithesis of D₃₆₀'s 24 divisors);
  Fibonacci-subscript divisibility → lands on the *dim* peaks; the inflation is
  Pisot/Anosov with *no finite cycle* (a unit-orbit, not a divisor set); gcd/LCM
  composition → the module is closed under *addition*, no divisor lattice.

## Interpretation

**Superseded — as a substrate-conditional, and the deliverable is a dichotomy,
not a refutation.** *If* the substrate is the icosahedral φ-quasicrystal, *then*
"divide the cycle" is replaced by "small Galois-conjugate / φ-self-similar." This
says nothing about the divisor law on a divisor-rich **crystalline** cycle (its
home, untouched). The honest split:

- **What transfers:** only the near-content-free skeleton "persistence = closure
  under the substrate's natural symmetry" — and here as a *multiplicative* ×φ
  unit-orbit, **not** the framework's gcd/LCM divisor lattice. Not a rescue.
- **What does not:** the concrete law (persistent = divisors) + gcd/LCM
  composition. It does not transfer; the strongest algebraic reading inverts it.

Two levels, kept separate (this is the calibration the verifiers insisted on):
**pointwise** on a fixed cycle the two rules are **uncorrelated** (corr ≈ −0.1,
*not* anti-correlation) and structurally **disjoint**; at the **substrate/regime**
level they are **opposed** — φ is the most-irrational number, its Fibonacci
convergents are the divisor-poorest/coprime integers, and bright = ℤ[φ] units
(anti-divisor), the opposite pole from divisor-rich 360 on the one axis both laws
care about (rational approximability). "Opposed" is that structural statement, not
the −0.1 correlation.

The general law is "small **algebraic**-conjugate", self-similar under the
substrate's quadratic irrationality (φ 5-fold, 1+√2 8-fold, √3 12-fold) — with
"divide the cycle" as the **rational/crystalline degenerate limit**. So the fork
from `six-d-embedding` is confirmed and sharpened: **the framework cannot carry
the ℤ/N-divisor law and the ℤ[φ]-φ law on one object — it must choose its
substrate.**

### Honest limits / scope (verifier-sourced)

- The exact "0%" is a *disjointness* statement, not "divisors are absent as Bragg
  peaks": on a periodic approximant every j is Bragg-allowed, and the built
  object's true reciprocal is ℤ (not ℤ/N — centrosymmetry is broken by the
  irrational period, max|I(j)−I(N−j)|≈0.15). The robust statistic is the
  correlation + structural disjointness, which is why §2b reports both.
- The −0.74 correlation in §1 is method-dependent (−0.47 to −0.74); the *sign*
  and "brightest = smallest conjugate" (and the underlying theorem) are robust.
- The ball window is a stand-in for the true rhombic-triacontahedron; "bright ⟺
  small conjugate" holds for *any* bounded window, so the shape is immaterial to
  the verdict (extinctions can only dim more peaks, never manufacture divisors).
- Scope: "divisor-poor" is a property of the **golden** (5-fold) substrate; a
  different metallic-ratio quasicrystal would be √2- or √3-self-similar. The
  finding is "the φ-substrate is divisor-poor", not "all quasicrystals are."

## Canon disposition — candidate input (author ruling; not applied)

For `commensurate-vs-incommensurate-tension` and the two-bridges program:
resolution (c) is confirmed — on a quasicrystal substrate the divisor law is
**superseded** by a ℤ[φ]-unit / φ-self-similar persistence law; the two are a
**substrate dichotomy**, not two views of one law. The framework's choice —
commensurate ℤ/N-divisor substrate (D₃₆₀, "divide the cycle") **or**
incommensurate ℤ[φ]-φ quasicrystal substrate — is CKR's to make. If the latter,
"divide the cycle" is an effective/crystalline-limit description, and the
fundamental persistence law is the small-conjugate one. Routes through the
ingestion protocol for CKR's ruling; no canon changes applied here.

## Reproduce

```
python3 calculations/fourier-module-selection/fourier_module_selection.py
```
