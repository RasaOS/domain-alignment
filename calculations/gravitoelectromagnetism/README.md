---
topic: gravitoelectromagnetism
title: "How far does 'magnetism is gravity' go? (the GEM parallel and its limits)"
question: "Is gravity structurally like electromagnetism — does a spinning mass have a magnetism-like field — and where does the parallel stop being an identity?"
date: 2026-07-26
logged: 2026-07-26
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 (run) — dialogue arbiter; the honest home of 'magnetism is gravity'"
scripts: [gravitoelectromagnetism.py]
runs: [run-2026-07-26.txt]
requires: [python3]
ground-truth: ["gravitoelectric static limit reproduces Newton g = GM/R² = 9.82 m/s²", "electric/gravitational force ratio: two protons 1.24e36, two electrons 4.17e42 (known)"]
verdict: "REAL structural parallel, not identity. Weak-field gravity is Maxwell-shaped: a gravitoelectric field (Newtonian pull) + a gravitomagnetic field (frame-dragging) — and a spinning mass genuinely drags spacetime (Lense-Thirring; Gravity Probe B measured 37.2±7.2 mas/yr, our order-of-magnitude ~82). But it is an ANALOGY, not the same force: (1) ~10^36 (protons) to 10^42 (electrons) weaker; (2) different source (mass-current vs charge-current — a spinning uncharged mass has frame-dragging, zero magnetism); (3) no negative gravitational charge (antimatter falls down) so masses only attract; (4) gravity is nonlinear (self-sourcing), EM linear. Same architecture, different building. The spin-2 vs spin-1 difference shows even in the equations (the factor of 4)."
canon: ["dialogue 2026-07-26 (magnetism-is-gravity thread)", "calculations/gravity-symmetry (the two-body companion)"]
register: rigorous (numerical validation) / exploratory (the framework reading)
---

# How far does "magnetism is gravity" go?

## Question

From the dialogue: the strong intuition that gravity and magnetism are "the
same thing," reinforced by the observation that a *spinning* mass twists the
fabric. Compute the real structural parallel (gravitoelectromagnetism, GEM)
and measure exactly where it stops being an identity.

## Method

Linearized-GR / Mashhoon GEM: gravity splits into a gravitoelectric field
E_g (= Newtonian g) and a gravitomagnetic field B_g (frame-dragging), obeying
Maxwell-shaped equations. Reproduce Newton in the static limit; display the
equation correspondence; estimate Earth's Lense-Thirring precession vs Gravity
Probe B; compute the EM/gravity strength ratios; enumerate the four breaks.

## Ground truth & validation

- Gravitoelectric static limit → Newton: g = GM/R² = **9.82 m/s²**. PASS.
- Electric/gravitational force ratio: two protons **1.236e36**, two electrons
  **4.166e42** — matches the known constants. PASS.

## Key results

- **The parallel is real:** weak-field gravity obeys Maxwell-shaped equations
  (gravitoelectric + gravitomagnetic). This is textbook GEM.
- **Gravity has a magnetism:** a spinning mass drags spacetime (Lense-Thirring).
  Our order-of-magnitude for Earth (~82 mas/yr) sits at the scale **Gravity
  Probe B measured** (37.2 ± 7.2 mas/yr; predicted 39.2). Real and confirmed.
- **Four breaks from identity:** ~10³⁶–10⁴² weaker; different source (mass-
  current vs charge-current); no negative gravitational charge (attraction-only
  between masses; antimatter falls down, ALPHA-g 2023); nonlinear vs linear.
- The **factor of 4** on the gravitomagnetic term and the **sign** on div E_g
  are the spin-2-vs-spin-1 fingerprints, visible right in the equations.

## Interpretation

This is the honest, computable home of "magnetism is gravity." The resemblance
the intuition keeps hitting is **real** — gravity carries its own magnetism
(gravitomagnetism), Maxwell-shaped in the weak field, and a spinning mass really
does twist spacetime. What it is **not** is the *same force*: different charge,
vastly weaker, one-signed, nonlinear. **Same architecture, different building.**
The claim that survives peer scrutiny is "gravity is EM-*structured* (GEM)," not
"gravity *is* electromagnetism."

## Canon disposition

No `content/` change — a dialogue arbiter, paired with `gravity-symmetry`. If a
canon note is ever wanted, the defensible statement is the GEM one (structural
analogy + its four limits), interpretive register, never "identity."

## Reproduce

```
python3 calculations/gravitoelectromagnetism/gravitoelectromagnetism.py
```
