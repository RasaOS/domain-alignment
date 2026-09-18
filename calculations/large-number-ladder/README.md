---
topic: large-number-ladder
title: "Is there a structured relation hiding in the 61 decades between the Planck length and the Hubble radius?"
question: "Does the atomic-to-cosmic scale ladder contain a structured (harmonic / divisor) relation that would unify the two ends, and do the two known 'unifying' coincidences — Weinberg's mass relation and the dark-energy length as the geometric mean of Planck and Hubble — hold with current constants?"
date: 2026-09-18
logged: 2026-09-18
session: claude/gravity-4d-magnetism-wlhkos
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 (run) — no canon bump; follow-up to scale-ratio-drift"
scripts: [large_number_ladder.py]
runs: [run-2026-09-18.txt]
requires: [python3]
ground-truth: ["CODATA-2018 Planck length 1.616255e-35 m (reproduced to 1.5e-8)", "CODATA-2018 Planck mass 2.176434e-8 kg (1.6e-7)", "PDG critical density 1.87847e-26 h² kg/m³ (6.8e-5)", "PDG 2022 cosmological constant 1.088e-52 m⁻² (1.0e-3, PDG rounds h and Ω_Λ)", "CODATA-2018 Bohr radius 5.29177210903e-11 m (5.8e-12)"]
verdict: "No structured divisor relation found. The 61-decade ladder holds ONE coincidence, not several: the hadron sits at exponent x ≈ 1/3 on the log ladder from the Planck mass to the Hubble mass (Weinberg 1972) — x = 0.327 (pion) / 0.314 (proton), so the Weinberg mass m_W = 60 MeV misses the pion by ×2.3 and the proton by ×15.7. The 'dark-energy length = geometric mean of Planck and Hubble' coincidence is an exact algebraic identity, l_Λ = (8π/3Ω_Λ)^¼ √(l_P R_H), and so is only the statement Ω_Λ ~ 1. The Dirac numbers N₁, N₂, N_P are identities in (α, m_e, m_p, m_P, m_H) whose near-agreement is the same Weinberg coincidence. Every small-denominator rational hit on the ladder is at chance level (smallest p-value 0.21). The Weinberg exponent drifts with H (0.353 at recombination → 0.327 now → 0.327 at the de Sitter floor), so it is an accident of the present epoch that the floor is freezing in. Standard physics; no Alignment claim confirmed or refuted."
canon: ["content/framework/absolute-relativity.md §1 (anything too big cycles back to the small — tested here for a divisor structure: none found)", "content/PHILOSOPHY.md (the law: only harmonics that divide the cycle persist — the ladder fractions are NOT divisor-structured at any detectable level)", "calculations/scale-ratio-drift/ (the rate at which the two ends separate; this topic asks whether their separation is structured)", "calculations/refresh-rate-ladder/ (the Planck ceiling — the top rung of this ladder)"]
register: rigorous (numerical validation)
---

# Is there a structured relation hiding in the 61 decades between the Planck length and the Hubble radius?

## Question

Direct follow-up to [scale-ratio-drift](../scale-ratio-drift/README.md).
Having pinned the *rate* at which the cosmic and atomic scales separate
(H), CKR asked: *"Does any of this help show us a scale factor or a way
to unify the atomic and cosmic?"* The honest answer given in
conversation was: not by itself, but two known coincidences point at
where a unification would have to come from —

1. **Weinberg's empirical mass relation** (Gravitation & Cosmology,
   1972): m³ ≈ ħ²H₀/(Gc) lands near the pion mass.
2. **The dark-energy length** (ħc/ρ_Λc²)^¼ ≈ 85 µm sits near the
   geometric mean √(l_P R_H) ≈ 47 µm.

And the theory's own law — *only harmonics that divide the cycle
persist* — would predict that if atomic and cosmic scales are both
harmonics of one substrate cycle, their ratio should be **structured**
(a divisor relation), not arbitrary. This topic tests all three
claims with current constants, with a numerology guard so that a
"hit" has a stated chance level.

## Method

Stdlib Python. CODATA 2018 constants; Planck 2018 cosmology (H₀ =
67.36, Ω_m = 0.3153); PDG 2022 for ρ_crit and Λ; PDG pion masses.

- **Part 0** reproduces five known anchors before any novel number.
- **Part 1** places six lengths on a log ladder from l_P to R_H:
  Planck length, proton charge radius, electron reduced Compton
  wavelength, Bohr radius, dark-energy length, Hubble radius — as
  decades above Planck and as a fraction of the full span.
- **Part 2** computes the Weinberg mass m_W, shows the identity
  m_W³ = m_P² m_H with m_H = ħH₀/c² the "Hubble mass," and solves for
  each particle's ladder exponent x in m = m_P^(1−x) m_H^x (Weinberg
  ⇔ x = 1/3).
- **Part 3** compares l_Λ to √(l_P R_H) and derives the exact prefactor.
- **Part 4** writes the Dirac numbers N₁ = F_EM/F_grav, N₂ = R_H/r_e,
  N_P = R_H/l_P as identities in (α, m_e, m_p, m_P, m_H) and asks
  whether their near-agreement is independent of Part 2.
- **Part 5** (numerology guard) finds the nearest p/q with q ≤ 12 to
  every ladder fraction and mass exponent, and reports a p-value:
  for uniformly random x ∈ (0,1), P(within |r| of some Farey-F₁₂
  fraction) ≈ min(1, 2|r|·45).
- **Part 6** recomputes the Weinberg exponent at recombination, z = 1,
  today, and the de Sitter floor.

## Ground truth & validation

| Anchor | Computed | Known | rel. err |
|---|---|---|---|
| Planck length √(ħG/c³) | 1.616255e-35 m | CODATA 1.616255e-35 | 1.5e-8 |
| Planck mass √(ħc/G) | 2.176434e-8 kg | CODATA 2.176434e-8 | 1.6e-7 |
| ρ_crit = 3H₀²/8πG | 8.5227e-27 kg/m³ | PDG 1.87847e-26 h² | 6.8e-5 |
| Λ = 3Ω_ΛH₀²/c² | 1.0891e-52 m⁻² | PDG 2022 1.088e-52 | 1.0e-3 |
| Bohr radius | 5.291772e-11 m | CODATA 5.29177210903e-11 | 5.8e-12 |

All five asserted in-script.

## Key results

**The ladder** (span log₁₀(R_H/l_P) = 60.93 decades):

| Rung | Length | Decades above l_P | Fraction of span |
|---|---|---|---|
| Planck length | 1.616e-35 m | 0 | 0 |
| Proton charge radius | 8.414e-16 m | 19.72 | 0.324 |
| Electron reduced Compton | 3.862e-13 m | 22.38 | 0.367 |
| Bohr radius | 5.292e-11 m | 24.52 | 0.402 |
| Dark-energy length | 8.811e-5 m | 30.74 | 0.505 |
| Hubble radius | 1.373e26 m | 60.93 | 1 |

**Weinberg's relation** (m_W = 59.83 MeV; m_H = 2.56e-69 kg; identity m_W³ = m_P²m_H holds to 1e-12):

| Particle | m / m_W | Exponent x | x − 1/3 |
|---|---|---|---|
| π± | 2.33 | 0.3273 | −0.0060 |
| π⁰ | 2.26 | 0.3275 | −0.0058 |
| proton | 15.68 | 0.3137 | −0.0196 |
| electron | 0.0086 | 0.3673 | +0.0339 |

**Geometric mean:** l_Λ / √(l_P R_H) = 1.870271 = (8π/3Ω_Λ)^¼ **exactly**
(asserted to 1e-9). The relation is an identity, not a coincidence.

**Dirac numbers:** N₁ = 2.269e39, N₂ = 4.873e40, N_P = 8.497e60 — all
three reproduced as exact identities in (α, m_e, m_p, m_P, m_H).
N₂/N_P^(2/3) = 1.17 ⇔ m_e ≈ α·m_W (0.437 vs 0.511 MeV).
N₁/[α(m_p/m_e)N_P^(2/3)] = 0.0041 = (m_W/m_p)² exactly — the proton's
factor-15.7 miss of m_W enters N₁ squared.

**Numerology guard** (q ≤ 12, 45 interior Farey fractions):

| Quantity | Value | Nearest p/q | Residual | p-value |
|---|---|---|---|---|
| ladder: proton radius | 0.3236 | 1/3 | −0.0097 | 0.88 |
| ladder: electron Compton | 0.3673 | 4/11 | +0.0036 | 0.33 |
| ladder: Bohr radius | 0.4024 | 2/5 | +0.0024 | 0.21 |
| ladder: dark-energy length | 0.5045 | 1/2 | +0.0045 | 0.40 |
| exponent: π± | 0.3273 | 1/3 | −0.0060 | 0.54 |
| exponent: proton | 0.3137 | 3/10 | +0.0137 | 1.00 |
| exponent: electron | 0.3673 | 4/11 | +0.0036 | 0.33 |

Smallest p-value **0.21**. Nothing below 0.05.

**Time dependence** of the pion exponent: 0.3526 (recombination) →
0.3287 (z = 1) → 0.3273 (today) → 0.3269 (de Sitter floor). m_W was
1.7 GeV at recombination, is 60 MeV now, freezes at 56 MeV.

## Interpretation

**No structured relation was found.** Every ladder fraction and every
mass exponent sits within chance distance of some small-denominator
rational, and the guard says exactly how much chance: with 45 fractions
available at q ≤ 12, a random number lands within 0.006 of one about
half the time. The most suggestive-looking hit — the pion at x = 0.327
against 1/3 — has a p-value of 0.54. The proton, the particle the
theory would most want on a divisor, is the *worst* fit (p = 1.00).

**The two "unifying" coincidences are one coincidence.** Part 3 shows
the geometric-mean relation is an algebraic identity: l_Λ equals
√(l_P R_H) times (8π/3Ω_Λ)^¼, so the only content is that Ω_Λ is of
order one — which is the well-known "why now" coincidence problem
restated in lengths. Part 4 shows the Dirac numbers are identities
whose *largeness* is the single fact m_P/m_H ≈ 10⁶¹ and whose *mutual
agreement* is Weinberg's x ≈ 1/3. So the entire large-number folklore
collapses to one statement: **a hadron mass is roughly the 2:1
log-mean of the Planck mass and the Hubble mass.** That relation is
real, is about 2 % off in exponent for the pion (a factor 2.3 in
mass), is unexplained, and is the only candidate on the table for
"a way to unify the atomic and cosmic."

**And that one coincidence is not a constant of nature (Part 6).** The
exponent depends on H, which has fallen by a factor 2×10⁴ since
recombination. At recombination m_W was above the proton mass. The
relation holds *now* because H has fallen far enough, and the de
Sitter floor (H → 0.83 H₀) will freeze it near its present value
forever. A relation that was false in the early universe and is being
frozen in by dark energy is an epoch accident, not a harmonic law —
unless the theory chooses to say that the present epoch's ratio is
being *locked* (the floor as the cycle closing). That is a reading,
not a result.

**What this does NOT show.** It does not rule out a structured
relation at a *different* level than small-denominator rationals of
the log-span — e.g. a relation among dimensionless couplings rather
than among lengths, or a divisor structure in *rates* (Compton clocks)
rather than in scales. It tests exactly the question asked: is the
length/mass ladder divisor-structured? At q ≤ 12 it is not, at any
detectable level. It also does not touch the theory's ten axioms; the
harmonic law is a statement about persistence of modes within a
context, and nothing here claims the Planck–Hubble span is a single
context.

**For the theory, the useful negative.** The corpus says "anything too
big cycles back to the small" (absolute-relativity §1). If that were a
divisor relation on the length ladder, this topic would have seen it.
It did not. So whatever "cycles back" means, it is not "the Hubble
radius is a small-integer harmonic of the Planck length." The one
real link between the ends — Weinberg's — is a 2:1 log-mean, i.e. a
cube root, which *is* a kind of harmonic statement (x = 1/3) but one
that drifts with H and is only approximately satisfied.

## Canon disposition

**No canon change; no version bump.** Two things flagged for CKR:

- **A negative worth recording somewhere durable.** The corpus's
  cyclical-scale claim is not realized as a divisor structure on the
  Planck–Hubble ladder. If absolute-relativity.md ever acquires a
  "what this does / does not predict" line, this topic is the
  citation.
- **Weinberg's relation as a translation-table row.** *Alignment:*
  "the hadron is the harmonic that divides the Planck–Hubble span in
  thirds" ↔ *mainstream:* "Weinberg (1972) empirical relation
  m³ ≈ ħ²H₀/Gc, unexplained, epoch-dependent." Whether the theory
  wants to own that reading is the author's call.

Cross-links: [scale-ratio-drift](../scale-ratio-drift/README.md) (the
rate); [refresh-rate-ladder](../refresh-rate-ladder/README.md) (the
Planck rung).

## Reproduce

```
python3 calculations/large-number-ladder/large_number_ladder.py
```

Standard library only. All inputs hardcoded at the top of the script
with their sources.
