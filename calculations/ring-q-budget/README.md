---
topic: ring-q-budget
title: "What Q can we actually get on a real 12-site ring? — the hardware budget"
question: "CKR: what Q can we actually get on a real ring? (ring-test-build showed sensitivity λ_min ~ 2ω²/Q; this asks what Q is really available on hardware that can host TWELVE COUPLED sites, not a single resonator)"
date: 2026-08-01
logged: 2026-08-01
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (the question), Claude (implementation)]
status: complete
version-context: "v0.27.0. Terminal engineering node: ... → twelve-ring-which-m → ring-test-build → HERE. Converts the ring test from a validated pipeline into a costed hardware decision."
scripts: [ring_q_budget.py]
runs: [run-2026-08-01.txt]
requires: [python3, numpy]
ground-truth:
  - "centroid line-centre error scales as 1/SNR — verified numerically over a fixed window: 9.4× and 9.8× improvement per decade of SNR (a noise-dependent half-max threshold breaks this; the fixed window is what a real analysis uses)"
  - "Q values CITED from literature (WebSearch 2026-08-01): superconducting CPW Al best 4.4e6, spiral ~1e7, NbN 12-resonator array 1.07e6 at high power; SiN 2D photonic+phononic membrane 2.9e7 at ROOM TEMPERATURE; SiN corrugated/dissipation-diluted approaching 1e9 room temperature; SiN membrane 1.27e8 at 14 mK"
verdict: "THE NAIVE FORMULA BADLY UNDERSTATES EVERY TIER — and the correction is the main result. KEY CORRECTION: sensitivity is NOT linewidth-limited. A resonance CENTRE is measurable to FWHM/(2·S·√n_avg), so the real figure of merit is Q·SNR·√n_avg, not Q alone. At SNR=10³ with 10² averages (~10 min) that is a 10⁴× gain — four orders of magnitude, and it decides whether this is a garage build or a national-lab build. (Verified numerically: 1/S scaling confirmed at 9.4× and 9.8× per decade, using a FIXED-window centroid — a noise-dependent half-max threshold makes the selection itself jitter and breaks the scaling, a real bug found and fixed mid-build.) THE THREE TIERS (Q values cited): GARAGE — 12 coupled LC tanks or acoustic tubes, Q~3e2 → λ/ω² ~ 7e-7. Enough to validate the ENTIRE pipeline end-to-end on real hardware (P1 zero-shift on allowed modes, the null, the estimator) for essentially nothing, de-risking everything before a chip is fabbed. UNIVERSITY (the best-value build) — photonic CROW (12 coupled ring resonators, Q~5e5) or SiN membrane with phononic-crystal shielding (Q~2.9e7, and ROOM TEMPERATURE) → λ/ω² ~ 4e-10 to 7e-12. Twelve coupled sites is standard rather than exotic on both platforms, and mode-resolved readout is routine optical transmission. SPECIALIST — dissipation-diluted SiN (Q approaching 1e9, room temperature) or superconducting CPW arrays at 100 mK (Q 1e6–1e7) → λ/ω² ~ 2e-13. Twelve-resonator arrays on a common feedline are a SOLVED problem in circuit QED / kinetic-inductance-detector technology, with multiplexed readout of all 12 modes at once. AND THE CROSS-OVER TEST IS DIFFERENTIAL: protocol step 5 compares the SAME mode between two drive settings on the SAME hardware minutes apart, so drift, calibration, temperature and geometry are common-mode and cancel. Absolute frequency accuracy is not required — only short-term stability, typically 1e-8..1e-10 fractional for a temperature-stabilized resonator, comparable to or better than the SNR-limited numbers. HONEST FRAMING OF WHAT A BOUND MEANS: the theory predicts NO value for λ (dimensionful ⇒ barred by the scale-freedom theorem), so every one of these is a NEW BOUND, not a confirmation or a refutation. The test's real power is P1 — allowed modes must shift by ZERO — which is parameter-free and, at these Q values, testable to λ/ω² ~ 7e-12 on a ROOM-TEMPERATURE university bench with no cryogenics."
canon: ["calculations/ring-test-build (established the frequency-shift observable and λ_min ~ 2ω²/Q — this supplies the real Q values and the SNR correction that improves it by 1e4)", "calculations/twelve-ring-which-m (the m = gcd(n,12) protocol these platforms would run)", "calculations/the-pre-registered-ratio (P1/P2/P3 — P1 is what these Q values make testable)"]
register: "rigorous (numerical validation of the estimator scaling) + CITED hardware Q values (WebSearch 2026-08-01, tier: cited-not-measured-here; sources are the superconducting-CPW and SiN-membrane literature named in the run). Two real bugs found and fixed mid-build, both recorded: (1) the centroid estimator used a noise-dependent half-max threshold, which makes the selection jitter and breaks the 1/S scaling — replaced with a fixed window, which is also what a real analysis uses; (2) the verdict prose hardcoded sensitivity figures that overstated the computed table by 3–5 orders of magnitude — all verdict numbers are now wired to the computed values rather than typed by hand. Honest scope: no hardware was built or measured; this is a literature-based budget plus an estimator-scaling validation. The λ-bound framing is explicitly stated as a NEW BOUND rather than a test the theory can pass or fail, since λ is unpredicted."
---

# What Q can we actually get?

## The correction that matters most

**Sensitivity is not linewidth-limited.** A resonance *centre* is measurable to
FWHM/(2·S·√n_avg), so the real figure of merit is **Q · SNR · √n_avg**, not Q.

At SNR = 10³ with 10² averages (~10 minutes), that's a **10⁴× gain** over the
naive formula — and it's the difference between "needs a national lab" and "fits
on a bench."

*(Verified numerically at 9.4× and 9.8× per decade of SNR. Getting this right
required a **fixed-window** centroid — a noise-dependent half-max threshold makes
the selection itself jitter and destroys the scaling. Real bug, found and fixed.)*

## The three tiers

| tier | platform | Q | λ/ω² reachable |
|---|---|---|---|
| **garage** | 12 coupled LC tanks / acoustic tubes | 3×10² | **7×10⁻⁷** |
| **university** | photonic CROW (12 coupled rings) | 5×10⁵ | **4×10⁻¹⁰** |
| **university** | SiN membrane + phononic shield — **room temperature** | 2.9×10⁷ | **7×10⁻¹²** |
| **cryo** | superconducting CPW array (NbN/Al/spiral) | 10⁶–10⁷ | 2×10⁻¹¹ |
| **specialist** | dissipation-diluted SiN — **room temperature** | ~10⁹ | **2×10⁻¹³** |

## What to build, in order

**1. Proof-of-principle first — 12 coupled LC tanks or acoustic tubes.**
Q ≈ 300 is *enough to validate the entire pipeline on real hardware* — P1's
zero-shift on allowed modes, the null, the estimator. Costs essentially nothing
and de-risks everything before anyone fabs a chip.

**2. Best value — photonic CROW or SiN phononic-crystal array.**
Twelve coupled sites is *standard*, not exotic, on both. The SiN route runs at
**room temperature**. Mode-resolved readout is routine optical transmission.

**3. Strongest — superconducting CPW array at 100 mK.**
Twelve-resonator arrays on a common feedline are a **solved problem** in circuit
QED / KID technology, with multiplexed readout of all 12 modes simultaneously.
Needs a dilution fridge.

## The differential advantage

The cross-over test (protocol step 5) compares the **same mode** between two drive
settings on the **same hardware, minutes apart**. Drift, calibration, temperature
and geometry are common-mode and **cancel**. Absolute accuracy isn't required —
only short-term stability, typically 10⁻⁸–10⁻¹⁰, which is comparable to or better
than the SNR-limited numbers above.

## What a bound actually means

The theory predicts **no value** for λ (it's dimensionful — barred by the
scale-freedom theorem), so every number here is a **new bound**, not a
confirmation or refutation.

The real power is **P1: allowed modes must shift by zero.** That's parameter-free
— and at these Q values it's testable to **λ/ω² ~ 7×10⁻¹² on a room-temperature
university bench, with no cryogenics.**

## Reproduce

```
python3 calculations/ring-q-budget/ring_q_budget.py
```

Deterministic, numpy only. Q values are cited literature; the estimator scaling is
validated numerically.
