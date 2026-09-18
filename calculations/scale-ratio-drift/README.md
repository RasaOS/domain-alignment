---
topic: scale-ratio-drift
title: "The rate of change of the ratio between the largest and smallest scales"
question: "Is there a rate of change in the ratio between the astro (cosmic) scale and the quantum (atomic) scale, and what is it?"
date: 2026-09-18
logged: 2026-09-18
session: claude/gravity-4d-magnetism-wlhkos
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 (run) — no canon bump; pins absolute-relativity.md §1/§4 (expansion and contraction as turns of one spiral) to a measured rate"
scripts: [scale_ratio_drift.py]
runs: [run-2026-09-18.txt]
requires: [python3]
ground-truth: ["Hubble-time conversion 1/(1 km/s/Mpc) = 977.8 Gyr (reproduced to 8e-6)", "Planck 2018 age of the universe 13.797 ± 0.023 Gyr from the flat ΛCDM closed form (reproduced to 2.7e-4, radiation neglected)", "CODATA-2018 classical electron radius 2.8179403262e-15 m from e, ε₀, m_e, c (reproduced to 1.7e-12)"]
verdict: "Yes. The only observable is the dimensionless ratio R = L_cosmic / ℓ_atomic, and its logarithmic drift d ln R/dt is the Hubble parameter H(t): today 1 part in ~1.4×10¹⁰ per year (H₀ = 67.4 Planck / 73.0 SH0ES, an 8.4 % dispute). The rate is frame-independent — 'the big expands' and 'the small shrinks' give identical d ln R/dt and identical redshifts to floating point. H is not constant: it has fallen from ~2×10⁴ H₀ at recombination and is settling toward a de Sitter floor of √Ω_Λ ≈ 0.83 H₀. The Dirac large-number coincidence recomputes to N₁ ≈ 2.3×10³⁹ vs N₂ ≈ 4.9×10⁴⁰ (agree to ~1.3 decades, not order unity); its varying-G mechanism is excluded by lunar laser ranging by a factor ~970. Standard cosmology assembled; it does NOT confirm any Alignment-specific claim."
canon: ["content/framework/absolute-relativity.md §1 (anything too big cycles back to the small), §4 (expansion and contraction are turns in the same spiral)", "content/PHILOSOPHY.md (domain VI: time is a spiral of cycles; scale is forever relative)", "content/framework/the-cycle.md (time as spiral of cycles — H⁻¹ as a candidate cosmic turn length, NOT written in)", "calculations/refresh-rate-ladder/ (the Planck ceiling — the small end of the same ratio)"]
register: rigorous (numerical validation)
---

# The rate of change of the ratio between the largest and smallest scales

## Question

The conversational thread on this branch (2026-09-17/18) went: gravity
as a higher-dimensional face of magnetism → dimensionality as layers of
interaction → *"if the largest is expanding, could the smallest be
shrinking?"* → **"so there's a rate of change in the ratio between the
astro and quantum?"** This topic answers the last question with numbers,
and pins the previous one (expanding-big ≡ shrinking-small) to an
explicit numerical equivalence rather than an aphorism.

The corpus already asserts the qualitative content:
[absolute-relativity.md](../../content/framework/absolute-relativity.md)
§1 *"anything too big cycles back to the small"* and §4 *"expansion and
contraction are not opposites — they are turns in the same spiral."*
What was missing was the **rate**, its **history**, and the demonstration
that the two narrations are one observable.

## Method

Stdlib Python (no numpy/scipy). Constants: CODATA 2018; cosmology: flat
ΛCDM with Planck 2018 TT,TE,EE+lowE+lensing (H₀ = 67.36, Ω_m = 0.3153)
and SH0ES 2022 (H₀ = 73.04) for the second measured value.

1. **Ground truth** (Part 0): three known anchors reproduced before any
   novel number is printed.
2. **The rate** (Part 1): H₀ converted to a fractional rate per second
   and per year, the Hubble time 1/H₀, the Hubble radius c/H₀ — under
   both measured H₀ values.
3. **Its history** (Part 2): H(z)/H₀ = √(Ω_r(1+z)⁴ + Ω_m(1+z)³ + Ω_Λ) at
   recombination, z = 10, z = 1, today, and the t → ∞ de Sitter floor
   √Ω_Λ; the deceleration parameter q₀.
4. **Frame equivalence** (Part 3): define R(t) = L_cosmic/ℓ_atomic two
   ways — expanding frame (L = a(t), ℓ fixed) and shrinking frame
   (L fixed, ℓ = 1/a(t), i.e. Wetterich's growing-mass picture) — and
   compute d ln R/dt by central difference for the flat matter+Λ closed
   form a(t) ∝ sinh^{2/3}. Compare both to the analytic H(t). Compute
   the redshift of a photon emitted at t = 5 Gyr in both frames.
5. **Dirac's coincidence** (Part 4): N₁ = F_EM/F_grav (proton–electron)
   and N₂ = (c/H₀)/r_e recomputed; the drift rate Dirac's hypothesis
   implies (Ġ/G = H₀) set against the lunar-laser-ranging bound.

## Ground truth & validation

| Anchor | Computed | Known | rel. err |
|---|---|---|---|
| 1/(1 km/s/Mpc) in Gyr | 977.79 | 977.8 (textbook) | 8.0e-6 |
| Flat ΛCDM age, Planck 2018 inputs | 13.801 Gyr | 13.797 ± 0.023 Gyr | 2.7e-4 |
| Classical electron radius r_e | 2.8179403262e-15 m | CODATA 2.8179403262e-15 m | 1.7e-12 |

All three asserted in-script; the age is 0.03 % high because radiation is
neglected in the closed form, well inside Planck's error bar.

## Key results

| Quantity | Planck 2018 | SH0ES 2022 |
|---|---|---|
| H₀ | 67.36 km/s/Mpc | 73.04 km/s/Mpc |
| H₀ as a fractional rate | 2.18e-18 /s = **6.89e-11 /yr** | 2.37e-18 /s = **7.47e-11 /yr** |
| Ratio drifts by | 1 part in **1.45e10** per year | 1 part in **1.34e10** per year |
| Hubble time 1/H₀ | 14.52 Gyr | 13.39 Gyr |
| Hubble radius c/H₀ | 1.373e26 m | 1.267e26 m |

| H(t) history (Planck 2018, flat ΛCDM) | H/H₀ | 1/H |
|---|---|---|
| recombination (z = 1090) | 2.32e4 | 0.6 Myr |
| z = 1 | 1.79 | 8.1 Gyr |
| today | 1 | 14.5 Gyr |
| t → ∞ (de Sitter floor) | **√Ω_Λ = 0.8275** | 17.5 Gyr |

q₀ = −0.527 (accelerating); Ḣ/H² = −0.473 today (H still falling toward
the floor).

| Frame equivalence (Part 3) | |
|---|---|
| d ln R/dt, expanding vs shrinking frame vs analytic H(t), five epochs 1–50 Gyr | agree to **≤ 3.3e-7** (finite-difference floor) |
| Redshift of a photon emitted at t = 5 Gyr, both frames | z = 1.236216, difference **0.0** |

| Dirac coincidence (Part 4) | |
|---|---|
| N₁ = F_EM/F_grav (p–e) | 2.269e39 |
| N₂ = (c/H₀)/r_e | 4.873e40 |
| N₂' = t₀/(r_e/c) | 4.633e40 |
| N₁/N₂ | 0.047 (≈ 1.3 decades apart) |
| Ġ/G implied by Dirac's tie | 6.9e-11 /yr |
| LLR bound (Hofmann & Müller 2018) | < 7.1e-14 /yr → excluded by **×970** |

## Interpretation

**Yes, there is a rate, and it is H(t).** The ratio between the cosmic
scale and the atomic scale is the one thing that can actually be
measured — nobody measures "the size of an atom" except against
another length — and its logarithmic rate of change is the Hubble
parameter. Today that is about one part in fourteen billion per year.

**The rate is frame-independent (Part 3).** Whether the ratio grows
because the big end expands (metric stretching, atoms fixed) or because
the small end shrinks (metric fixed, masses grow so atoms contract as
1/a — Wetterich 2013), d ln R/dt is the same number and the redshift
on the detector is the same number. This is the numerical form of
absolute-relativity.md §4: "expansion and contraction are turns in the
same spiral." *Honest caveat:* the equivalence in Part 3 is a
**bookkeeping identity** — R is built so that only the ratio enters —
not an independent physical test. It shows the two narrations cannot be
distinguished by any ratio measurement; it does not show which one
"really" happens, because that question has no observable content.

**H is not a constant (Part 2).** It was ~2×10⁴ times larger at
recombination and is settling toward a floor of √Ω_Λ ≈ 83 % of today's
value. So the spiral's turn length (if 1/H is read as that — see canon
note) has been lengthening since the beginning and will lock to a fixed
pitch of ~17.5 Gyr in the de Sitter future.

**The rate is measured but disputed (Part 1).** The two independent
routes to H₀ disagree by 8.4 %, well outside their errors. This is the
Hubble tension, and it is a live open problem about exactly the number
this topic quotes. Both values are carried throughout.

**The Dirac coincidence survives recomputation, its mechanism does not
(Part 4).** N₁ and N₂ are both "~10⁴⁰" only at the decade level: they
differ by a factor ~20. Dirac's proposal that G varies as 1/t to keep
them tied implies |Ġ/G| = H₀ ≈ 7×10⁻¹¹/yr; lunar laser ranging bounds
it below 7×10⁻¹⁴/yr. The coincidence stays unexplained; varying-G is
not the explanation.

**What this does NOT show.** Everything here is standard ΛCDM cosmology
and CODATA constants assembled to answer the question. It does not
confirm the Alignment claim that scale is cyclical, that the big folds
back into the small, or that time is a spiral of cycles. It shows that
*if* one adopts that framing, the framing has a measured rate, the rate
has a measured history and floor, and the "which end moves" question is
correctly identified by the corpus as a story rather than a fact. It
also rules out one specific mechanism (Dirac's varying G) that a
"the small shrinks" story might have been tempted to reach for: any
shrinking of the atomic end must preserve every dimensionless ratio
(α, m_e/m_p, G m_p²/ħc), because those are bounded to ~10⁻¹⁶–10⁻¹⁴ per
year by atomic clocks, Oklo, and LLR.

## Canon disposition

**No canon change; no version bump.** This topic is lab provenance for
a conversational thread. The corpus lines it grounds (absolute-
relativity.md §1/§4, PHILOSOPHY.md domain VI) already say the
qualitative thing; nothing here contradicts them and nothing here is
new theory.

Two candidate canon moves are **flagged for CKR's decision, not made**:

- **H⁻¹ as the current turn length of the cosmic cycle.** the-cycle.md
  and PHILOSOPHY.md say time is a spiral of cycles; if that is meant
  literally at cosmic scale, 1/H(t) is the natural candidate for the
  turn length, and Part 2 gives its history (lengthening, then locking
  at ~17.5 Gyr). Whether the theory wants that identification is the
  author's call.
- **A vocabulary translation row** for the expanding/shrinking
  equivalence: *Alignment* "expansion and contraction are turns in the
  same spiral" ↔ *mainstream* "only dimensionless ratios are
  observable; Wetterich (2013) growing-mass cosmology is observationally
  identical to metric expansion."

Cross-links: [refresh-rate-ladder](../refresh-rate-ladder/README.md)
pins the *small* end of this same ratio (the Planck ceiling); this
topic pins the *rate* at which the two ends separate.

## Reproduce

```
python3 calculations/scale-ratio-drift/scale_ratio_drift.py
```

No dependencies beyond the Python standard library. Inputs are CODATA
2018 and Planck 2018 / SH0ES 2022 values hardcoded at the top of the
script with their sources.
