---
topic: refresh-rate-ladder
title: "Every refresh rate is a Compton clock; the Planck frequency is the ceiling"
question: "Pin the 'h, c, G as a harmonic refresh rate' thread into one object: is every internal refresh rate a Compton clock ω_C = mc²/ℏ, with the Planck frequency = the Compton clock of the Planck mass (1/t_P), and the ƛ_C = r_s crossover as its ceiling?"
date: 2026-07-25
logged: 2026-07-25
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.21.0 (run) — synthesis of compton-clock + planck-refresh-rate; no bump"
scripts: [refresh_rate_ladder.py]
runs: [run-2026-07-25.txt]
requires: [python3]
ground-truth: ["electron Compton wavelength vs CODATA-2018", "Planck length/time vs published", "the identity 1/t_P = m_P c²/ℏ to machine precision"]
verdict: "One object, one dial: every internal refresh rate is a Compton clock ω_C = mc²/ℏ — h and c are the fixed converters, the MASS is the dial. The Planck refresh rate 1/t_P is EXACTLY the Compton clock of the Planck mass (1/t_P = m_P c²/ℏ, rel 0.0), and it is the ceiling: at m_P the reduced Compton wavelength = ℓ_P and the Schwarzschild radius = 2ℓ_P (the black-hole edge). h,c alone can't make a rate; h,c+mass → per-particle rate; h,c+G → the universal ceiling. Standard physics (E=hf, E=mc², Planck units) assembled; the ladder/ceiling framing is the substrate lens."
canon: ["calculations/compton-clock (the per-particle rates)", "calculations/planck-refresh-rate (the Planck ceiling + LIV context)", "content/EQUATIONS.md §VI (Compton clock / internal-clock rows)", "conversational thread 2026-07-24/25 (f=1/T; h-c-G refresh rate)"]
register: rigorous (CODATA reproduction + exact identities) / synthesis
---

# Every refresh rate is a Compton clock; the Planck frequency is the ceiling

## Question

Three session threads — c as a refresh rate (`planck-refresh-rate`),
matter as a c-harmonic standing wave (`compton-clock`), and "have we
linked h to c as a harmonic refresh rate?" — converge on one object. This
note pins it down: **is every internal refresh rate a Compton clock, with
the Planck frequency as the ceiling that gravity picks out?**

## Method

Closed-form, stdlib only, CODATA-2018 constants. Compute ω_C = mc²/ℏ for
a mass ladder (electron → top quark → Planck mass), the ratio m/m_P (rungs
below the ceiling), the Planck units from (ℏ, c, G), the exact identity
1/t_P = m_P c²/ℏ, and the ƛ_C-vs-r_s crossover at m_P.

## Ground truth & validation

- electron λ_C = h/(m_e c) vs CODATA: rel 2.1e-12.
- ℓ_P, t_P vs published: rel ≤ 1e-7 (limited by G).
- **the identity 1/t_P = m_P c²/ℏ: rel 0.0 (machine-exact).**
- ƛ_C(m_P) = ℓ_P and r_s(m_P) = 2ℓ_P: both rel 0.0.

## Key results

**The ladder** (ω_C = mc²/ℏ; "rungs below" = log₁₀(m_P/m)):

| particle | mc² | ω_C [rad/s] | m/m_P | rungs below ceiling |
|---|---|---|---|---|
| electron | 0.511 MeV | 7.76e20 | 4.2e-23 | 22.4× |
| muon | 105.7 MeV | 1.61e23 | 8.7e-21 | 20.1× |
| proton | 938.3 MeV | 1.43e24 | 7.7e-20 | 19.1× |
| tau | 1.78 GeV | 2.70e24 | 1.5e-19 | 18.8× |
| W boson | 80.4 GeV | 1.22e26 | 6.6e-18 | 17.2× |
| Higgs | 125 GeV | 1.90e26 | 1.0e-17 | 17.0× |
| top quark | 173 GeV | 2.62e26 | 1.4e-17 | 16.8× |
| **Planck mass** | 1.22e19 GeV | **1.85e43** | **1.000** | **0× (ceiling)** |

**The ceiling.** 1/t_P = ω_C(m_P) = 1.855e43 rad/s, exactly. At m_P the
reduced Compton wavelength ℏ/(m_P c) = ℓ_P and the Schwarzschild radius
2Gm_P/c² = 2ℓ_P — quantum "size" meets gravitational "size" (the exact
ƛ_C = r_s crossover is at m_P/√2). So the Planck rate is the fastest a
localized quantum clock can tick before it becomes a black hole.

## Interpretation

**One object, one dial.** Every internal refresh rate is a Compton clock
ω_C = mc²/ℏ. **h and c are the fixed converters** (energy↔rate,
mass↔energy); the **mass is the dial**; and **G sets the ceiling** by
singling out m_P, whose Compton clock is the Planck frequency. The three
regimes: h,c alone can't make a rate (dimensionally — need a third scale);
h,c + mass → a per-particle rate; h,c + G → the universal ceiling.

**What this is NOT.** A new law. It is E = hf and E = mc² (de Broglie)
plus the Planck-unit definitions, assembled into one ladder. The
substrate framing — "refresh rate," the harmonic overtones n·f_C, the
Planck ceiling — is the lens; every number is textbook. That is the
honest value of the note: it collects a real, exact structure the
framework can point at, without claiming to have discovered it.

## Canon disposition

No `content/` change (a synthesis note over `compton-clock` +
`planck-refresh-rate`). Optional future ingestion: a short
`EQUATIONS.md`/`framework` note "the refresh-rate ladder — ω_C = mc²/ℏ,
Planck ceiling 1/t_P = m_P c²/ℏ" if the author wants it in canon; the
honest-boundary line above must travel with it.

## Reproduce

```
python3 calculations/refresh-rate-ladder/refresh_rate_ladder.py
```
