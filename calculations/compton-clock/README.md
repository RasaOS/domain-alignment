---
topic: compton-clock
title: "The internal vibration frequency of matter, set by c"
question: "Is a massive particle a standing wave 'ticking' at a harmonic fixed by the speed of light, and what is that frequency for real particles?"
date: 2026-07-24
logged: 2026-07-24
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.18.0 (run) — no canon bump; anchors the pending 'fermion = redirected standing wave' + dτ∝dL ingestion"
scripts: [compton_clock.py]
runs: [run-2026-07-24.txt]
requires: [python3]
ground-truth: ["CODATA-2018 published Compton wavelengths: electron 2.42631023867e-12 m, proton 1.32140985539e-15 m, neutron 1.31959090581e-15 m"]
verdict: "Rest mass IS an oscillation at f_C = m c^2 / h — computed Compton wavelengths reproduce CODATA to ~1e-12; the electron's internal clock runs at 1.236e20 Hz, the proton's at 2.269e23 Hz. Standard physics (de Broglie 1924 / Dirac zitterbewegung); it makes the framework's standing-wave picture of matter quantitative, and it does NOT confirm any Alignment-specific claim."
canon: ["content/framework/particles-duality.md (fermion = standing wave, not a crack)", "content/PHILOSOPHY.md:53 (matter is the memory of gentle defects)", "content/framework/phase-mechanics.md (mass as phase inertia)", "content/EQUATIONS.md:113 (E = rho c_phi^2 |Psi|^2 — the substrate phase speed c_phi)"]
register: rigorous (numerical validation)
---

# The internal vibration frequency of matter, set by c

## Question

The conversational thread (2026-07-24, this branch) converged on a
claim: **a fermion is not a "crack"/defect but the substrate's own wave
*redirected* into a standing pattern that reads as a localized defect —
matter is light tied into a c-harmonic standing wave.** The immediate,
checkable piece: if rest mass is an internal vibration set by the speed
of light, what *is* that frequency, and does the picture reproduce known
numbers for real particles?

The physics it rests on is standard and old:

- **de Broglie (1924):** every particle carries an internal periodic
  clock at frequency ν₀ = m c² / h.
- **Dirac zitterbewegung:** the electron "trembles" at ~2 m c² / ℏ.
- **Rest energy as oscillation:** m c² = h f_C = ℏ ω_C.

## Method

Closed-form, stdlib only. CODATA-2018 constants inlined for provenance
(c, h, ℏ, elementary charge — all SI-exact except the particle masses).
Rest energies m c² taken in MeV (CODATA), converted to joules, and fed
through:

```
f_C = m c² / h      ω_C = m c² / ℏ      λ_C = c / f_C = h/(m c)      xbar_C = c / ω_C
```

for electron, muon, proton, neutron. Zitterbewegung reported as 2 f_C.
"Tick count" is just f_C read as cycles per second of proper time.

## Ground truth & validation

The computed Compton wavelength λ_C = h/(m c) must reproduce the
**CODATA-2018 published** values before any number is used:

| particle | computed λ_C | CODATA λ_C | rel. err |
|---|---|---|---|
| electron | 2.426310e-12 m | 2.42631023867e-12 m | 2.1e-12 |
| proton | 1.321410e-15 m | 1.32140985539e-15 m | 1.9e-14 |
| neutron | 1.319591e-15 m | 1.31959090581e-15 m | 2.1e-13 |

Max relative error 2.1e-12 (float-precision limited) → **PASS**.
Self-consistency: f_C·λ_C = c to 9 figures; λ_C/(2π·xbar_C) = 1.

## Key results

| particle | m c² [MeV] | f_C [Hz] | ω_C [rad/s] | λ_C [m] | T_C [s] |
|---|---|---|---|---|---|
| electron | 0.510999 | **1.23559e20** | 7.76344e20 | 2.42631e-12 | 8.093e-21 |
| muon | 105.658 | 2.55481e22 | 1.60523e23 | 1.17344e-14 | 3.914e-23 |
| proton | 938.272 | **2.26873e23** | 1.42549e24 | 1.32141e-15 | 4.408e-24 |
| neutron | 939.565 | 2.27186e23 | 1.42745e24 | 1.31959e-15 | 4.402e-24 |

Zitterbewegung is 2× each f_C (electron 2.471e20 Hz). Read as a clock:
an electron completes **1.236e20 internal cycles per second of its
proper time** (3.9e27 per year); a proton, 2.269e23 per second.

## Interpretation

Matter has a real, exact internal frequency, fixed by c and its own
rest mass: **the heavier the particle, the higher its note.** This makes
the framework's standing-wave picture of matter (fermion = confined /
redirected wave; "mass is phase inertia"; "time is the spiral of
cycles") *quantitative* — the spiral's frequency is m c²/ℏ, and proper
time is the count of those internal cycles.

**What this does NOT show (honest caveat).** Every number here is
textbook de Broglie / Dirac. Reproducing CODATA validates that the
picture is *consistent with* known physics — nothing more. It does not
confirm any Alignment-specific claim, because there is no
Alignment-specific claim in these numbers yet: standard QM is exactly
the source of the ground truth. This is a **consistency-ledger** entry,
not a differential test. The step that would *test* the framework is a
place where "matter as a c-harmonic standing wave" predicts something
the plain de Broglie relation does not — that is a separate, open topic.

## Canon disposition

No `content/` change this run. This record anchors two pending
ingestion items raised in the same session (author's call, per the
ingestion protocol — not done here):
1. `particles-duality.md` / `PHILOSOPHY.md` — sharpen "fermion = crack"
   to **"fermion = redirected standing wave appearing as a defect."**
2. A new equation row for the Compton clock (f_C = m c²/h) and the
   dτ ∝ (internal phase) relation, once the companion topic
   `proper-time-as-action` lands.

## Reproduce

```
python3 calculations/compton-clock/compton_clock.py
```
