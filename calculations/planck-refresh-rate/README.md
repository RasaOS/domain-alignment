---
topic: planck-refresh-rate
title: "c = one cell per tick — the implied refresh rate, and does a fixed tick survive Lorentz bounds?"
question: "If c = l/tau (one cell per tick), what refresh rate does a Planck-scale tick imply, and can a fixed position-space tick survive the Lorentz-invariance-violation bounds?"
date: 2026-07-24
logged: 2026-07-24
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.18.0 (run) — no canon bump; flags a real differential test"
scripts: [planck_refresh_rate.py]
runs: [run-2026-07-24.txt]
requires: [python3]
ground-truth: ["computed Planck length/time/energy vs published (l_P=1.616255e-35 m, t_P=5.391247e-44 s, E_P≈1.22e19 GeV)"]
verdict: "The units resolve trivially: c = l_P/t_P by construction, giving a refresh rate 1/t_P ≈ 1.855e43 Hz. The real content is the confrontation, which is OBSERVATIONAL, not computed: a naive fixed position-space lattice producing linear-order Lorentz violation at the Planck scale is DISFAVORED (Fermi-LAT GRB bounds E_QG,1 > ~1.2 E_Planck). So a literal 'universal frame rate on a spatial lattice' is in tension — the tick must be gauge (causal invariance) or in mode space. That discrimination is the open test."
canon: ["conversational thread 2026-07-24 (c-as-frame-rate turn)", "memory: why-Lorentzian / preferred-frame open problem"]
register: mixed (Planck units rigorous; the LIV bound is a cited observation, the discrimination is open)
---

# c = one cell per tick — the refresh rate, and the Lorentz test

## Question

"c is the universal frame rate." Dimensionally c is a speed, so the rate
is c/ℓ = 1/τ for some fundamental length ℓ. Take ℓ = Planck length: what
is the rate, and is a naive fixed spatial lattice at that scale allowed
by observation?

## Method

Planck units from ℏ, G, c: ℓ_P = √(ℏG/c³), t_P = √(ℏG/c⁵) = ℓ_P/c,
E_P = √(ℏc⁵/G). Refresh rate = 1/t_P. Then compare against the
observational Lorentz-invariance-violation (LIV) horizon.

## Ground truth & validation

Computed Planck units vs published:

| | computed | published | rel.err |
|---|---|---|---|
| ℓ_P | 1.616255e-35 m | 1.616255e-35 m | 1.5e-8 |
| t_P | 5.391246e-44 s | 5.391247e-44 s | 1.0e-7 |
| E_P | 1.956082e9 J | 1.956100e9 J | 9.4e-6 |

Max rel.err 9.4e-6 (limited by G's precision). PASS.

## Key results

- **c = ℓ_P/t_P = 2.997925e8 m/s** — exact by construction.
- **Refresh rate 1/t_P = 1.855e43 Hz.**
- **E_Planck = 1.221e19 GeV.**
- **The real test (observational input, not computed here):** Fermi-LAT
  GRB photon time-of-flight bounds the linear quantum-gravity scale at
  **E_QG,1 > ~1.2 · E_Planck ≈ 1.47e19 GeV**. A naive fixed spatial
  lattice giving linear-order LIV *at* the Planck scale is **disfavored**.

## Interpretation

The refresh-rate number is a trivial units result (consistency). The
**content** is the confrontation: a literal "universal frame rate on a
position-space lattice" would imprint a preferred frame and linear LIV,
and current data pushes that above the Planck scale — so the naive
version is in tension. The escapes are exactly the two flagged
in-session: **(a) the tick is gauge/unobservable via causal invariance**
(Wolfram-style), or **(b) the discreteness lives in mode space, not
position space**, so it never nails down a preferred spatial frame.

**What this does NOT show.** The script does not test which escape (if
either) works — that requires either a causal-invariance proof for the
selection rule or a mode-space dispersion calculation. This is the
notebook's clearest **differential-test seam**, left open on purpose.

## Canon disposition

No `content/` change. Flags the open Lorentz test tied to the
"why-Lorentzian / preferred-frame" problem; a natural follow-up topic is
"is the selection rule causal-invariant?".

## Reproduce

```
python3 calculations/planck-refresh-rate/planck_refresh_rate.py
```
