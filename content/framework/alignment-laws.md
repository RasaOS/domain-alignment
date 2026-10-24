---
title: "The Alignment Laws: axioms, equations, and falsifiable experiments"
element: rasa.domain.alignment
layer: core/framework
pillar: Foundation (formal) — the axiom set
sources: [alignment-laws-2026-07-06]
---

# The Alignment Laws

*Axioms & Experiments (v1) — nine laws, each with minimal equations, a
falsifiable prediction, a reference device, and success/fail criteria*

This is the corpus's **axiomatization**: the whole theory stated as
nine laws on a shared unified-field backbone (the **AUFT** — Alignment
Unified Field Theory), each written as a one-page brief with **(A)
axioms · (B) minimal equations · (C) falsifiable prediction · (D)
reference device · (E) success/fail criteria**. It is the most
rigorous-register document in the corpus — every law is equipped with a
concrete experiment that can say *no*. Canonical equation homes are in
[../EQUATIONS.md](../EQUATIONS.md); this file is the laws' home.

> **Context note (v0.17.0 — the D₃₆₀ in every law below is the *founding
> instance*, not a universal claim).** Each law is written on the ℤ₃₆₀
> founding cycle for concreteness: D₃₆₀ = the 24 divisors of 360, the
> ring-test / Base-60 engineering modulus. The **universal** reading was
> **withdrawn at v0.17.0** — selection is contextual ("the cycle is the
> context's own"), so the context-general form of every "n ∈ D₃₆₀" below
> is **n ∈ D_{N(t)} / σ(H)**: the allowed set of *that* context, fixed by
> its own symmetry (**[P,H] = 0**) and composed across contexts by
> **gcd/LCM**. D₃₆₀ is **never** applied to a context whose own cycle is
> not 360 — a quasicrystal's is the golden φ-orbit / ℤ[φ] units;
> spacetime's (Law 5), a triad's, a KK tower's are their own. This aligns
> the laws with [../EQUATIONS.md](../EQUATIONS.md) (rows A₃₆₀, Ŝ₃₆₀,
> Divisor law — already tagged "founding instance; universal claim
> withdrawn v0.17.0"). *Drift caught 2026-07-30 by
> `calculations/gravity-coupling` + `divisor-window-diffraction`;
> doc-sync consistency patch, no axiom changed.*

---

## The nine laws

### Law 1 — Harmonic Selection (sub-cycle form)

> **Restated v0.27.0 (the sub-cycle correction).** The pre-v0.27.0 form —
> "reality supports only harmonics whose index divides N (n ∈ D_N)" — is
> **withdrawn as a mode set**: D_N is not closed under mode addition, not
> closed under negation (so its projector maps a real field to a complex
> one), and not Aut(ℤ_N)-invariant (so it violates the reflection symmetry
> and fails Law 2's own [P,H] = 0 criterion). See
> [harmonic-law.md](harmonic-law.md) for the full correction note.

- **Axiom:** a context of cycle N carries **d(N) sectors**, one per divisor
  m | N. Within sector m, reality supports exactly the harmonics the
  sub-cycle divides — n ∈ V_m = { n : m | n } = m·ℤ_N. All fields are
  superpositions of that sector's allowed modes; a surviving field has
  period N/m (a commensurate superstructure).
- **Equations:** Ψ(x) = Σ_{n∈V_m} aₙe^{inx}; projector
  P̂_m[f] = Σ_{n∈V_m} aₙe^{inx}; permitted-only energy density
  T₀₀(x) = Σ_{n∈V_m} |aₙ(x)|² h₀₀^(n).
- **Why V_m and not D_N:** V_m is a *subgroup*, hence closed under mode
  mixing (so a nonlinear vertex cannot generate forbidden modes), real,
  and symmetry-protected — it is the fixed-point set of translation by
  N/m. Closure under mode addition singles out **exactly d(N)** such sets,
  one per divisor: the divisors index the sectors.
- **Falsifiable:** a phase-array/cavity driven at a mode **outside** the
  sector shows no persistent line above noise; in-sector modes light up
  immediately. **Device:** 12-element ring (Utron) or 8-cavity Casimir
  array, drive pattern φ_k = 2πnk/N. **Pass:** out-of-sector modes
  < −40 dBc. **Fail:** any reproducible out-of-sector peak.
  *(Honest scope, v0.27.0: this is now the standard commensurate-lock-in
  signature — a positive result confirms the repaired law and standard
  physics equally. See `calculations/sub-cycle-repair-vs-corpus/`.)*
  (The field-theory of this law: [selection-rule.md](selection-rule.md).)

### Law 2 — Contextual Selection (dynamic eigenbasis)

- **Axiom:** the allowed set itself depends on context.
- **Equations:** Ψ_context(x,t) = Σ_{n∈D_{N_context(t)}} aₙ(t)e^{inx};
  N_context(t) = f(E,T,G,I,C). (Canonical home:
  [selection-rule.md](selection-rule.md) §12.)
- **Falsifiable:** changing G (e.g. 8→12 resonators) or T reconfigures
  the spectral lines to D_N with step-like changes in |aₙ|². **Pass:**
  bright-line set changes exactly to D_N; **Fail:** no systematic
  relation between N and the observed set.

### Law 3 — Bounded-Amplitude / No-Singularity

- **Axiom:** each allowed harmonic has a hard cap |aₙ| ≤ a_max from the
  substrate potential; divergences → saturation.
- **Equations:** saturating potential V(A) = λ(|A|² − v²)² ⇒ effective
  cap a_sat. (The dynamical form of the Born–Infeld saturation,
  [selection-rule.md](selection-rule.md) §7 — "the substrate does not
  rip.")
- **Falsifiable:** in a high-Q resonator, |aₙ| vs input power **plateaus**
  at a_sat even where linear theory diverges. **Pass:** repeatable
  a_sat, no blow-up.

### Law 4 — Phase Dynamics (Aligned Newton)

- **Axiom:** dynamics reduce to phase dynamics; mass = resistance to
  phase change.
- **Equations:** temporal F = m·θ̈; spatial F = m·∇²θ(x), θ the local
  alignment phase. (Companion to the Phase Gradient Law F = −∇φ,
  [phase-mechanics.md](phase-mechanics.md) §2–3 — F = −∇φ is the static
  force from a phase gradient; F = m·θ̈ is the dynamical response.)
- **Falsifiable:** a ring of coupled phase oscillators under a known
  phase ramp φ̇(t) shows θ̈ ∝ F/m with **constant m across amplitudes**.
  **Device:** 12-node RF phase ring.

### Law 5 — Harmonic-Tensor Gravity

- **Axiom:** replace stress–energy with a harmonic tensor built from
  allowed mode intensities.
- **Equations:** T_μν(x) = Σ_{n∈D₃₆₀} |aₙ(x)|² h_μν^(n); curvature
  **G_μν = 8π Σ_{n∈D₃₆₀} |aₙ|² h_μν^(n)**. The 8π **matches Einstein's
  constant** (κ = 8πG/c⁴): it is fixed by the **Newtonian limit**
  (8π = 2, from the linearized G_tt = 2∇²Φ, × 4π, from Poisson), **not
  derived** from the harmonic structure — the mode intensities supply the
  *source*, not the coupling. (Corrected v0.20.3 —
  `calculations/gravity-coupling/`; this supersedes the earlier "fixes
  K = 8π" reading. Note the coupled mode-intensity tensor is **not** the
  conserved action-derived T_μν of
  [selection-rule.md](selection-rule.md) §6, so ∇^μT^(A) = 0
  is unestablished. Tensor-form reconciliation:
  [../EQUATIONS.md](../EQUATIONS.md).)
- **Falsifiable (analog):** in a metamaterial where |aₙ|² is sculpted,
  probe beams follow bent geodesics ∝ the programmed Σ|aₙ|² profile
  (lensing analogue); re-mapping re-routes them predictably.

### Law 6 — Topological Alignment Conservation

- **Axiom:** matter = quantized defects (vortex/knots) with conserved
  topological charge Q_top, except during threshold nucleation/
  annihilation; defect sources couple only to allowed modes.
- **Equations:** Q_top = (1/16π²)∫ε^{μνρσ} A_μ∂_νA_ρ∂_σA d⁴x (a
  Hopf-type invariant); source J_defect restricted to n ∈ D₃₆₀;
  nucleation when |Ψ_aligned| > threshold. (The defect picture:
  [particles-duality.md](particles-duality.md), [spin.md](spin.md).)
- **Falsifiable:** in a driven lattice, vortices appear only above the
  measured threshold and carry **integer, conserved winding** until
  pair-events. **Device:** skyrmion-like spin-texture film.

### Law 7 — Observation–Disruption Principle

- **Axiom:** every measurement is an interaction adding a source term;
  undisturbed symmetry is therefore unobservable.
- **Equations:** AUFT with measurement drive
  D_μD^μA + ∂V/∂A = J_defect + S_meas(x,t); observables are projections
  of Ψ after disturbance. (The formalization of "seeing is touching,"
  [measurement.md](measurement.md).)
- **Falsifiable:** increasing pickup coupling (probe Q-spoiling)
  **monotonically** reduces coherence (broader lines, lower |aₙ|²).
  **Device:** single high-Q cavity, variable pickup.

### Law 8 — Alignment–Entropy Relation (second-law analogue)

- **Axiom:** define an alignment index α = Σ_{n∈D₆₀} |aₙ|². High α =
  coherent order (low entropy); low α = thermalization (high entropy).
- **Equations:** closed-context drift α̇ ≤ 0 unless coherently driven;
  learning/entrainment α(t+1) = α(t) + η[S(t) − α(t)];
  coherence-energy release ΔE_align = k_align(α_i − α_f). (This α joins
  the Alignment Index and α_context — reconciled in
  [../EQUATIONS.md](../EQUATIONS.md).)
- **Falsifiable:** heating/ionizing water **decreases** a
  harmonic-decomposition α; coherent audio/EM drive **increases** it;
  changes track dielectric/NMR proxies. **Device:** water cell with
  harmonic spectroscopy (baseline → NaCl/heat → phase-aligned stimulus).

### Law 9 — Protected Closure (topological persistence)

*Added v0.20.0; session-derived, validated in
[calculations/protected-closure](../../calculations/protected-closure/README.md).*

- **Axiom:** a defect persists in proportion to its **linking**. Only
  linked (dyadic-or-higher) closures carry conserved topological charge;
  a single, unlinked loop has Q_top = 0 and is **unprotected** — it may
  decay by shrinking with no charge barrier. Persistence-by-protection
  begins at the dyad. (Bridges Law 6 — matter = quantized defect — and
  the persistence ⟺ closure reading of the selection law: closure buys
  persistence, *linking* buys protection.)
- **Equations:** **Q_top ≠ 0 ⇔ the defect is linked** — by Whitehead's
  theorem Q_top equals the linking number of the field's preimages, so a
  single loop → Q_top = 0, a Hopf-linked dyad → |Q_top| = 1, a (2,2k)
  chain → |Q_top| = k. (Builds on Law 6's Q_top; the linking content is
  the 3D spatial Hopf/Whitehead invariant — whether the registered
  4-index Q_top is read as that or as the 4D θ-term is a reading noted in
  the calc record.)
- **Falsifiable:** in a driven lattice, only defects whose cores **link**
  carry conserved integer charge and survive below the cutting
  threshold; **unlinked loops decay (shrink) with no charge barrier**,
  while linked pairs persist until a threshold cut. **Device:** linked
  vortex rings in a BEC, or a knotted/linked spin-texture film.

---

## The shared AUFT backbone

All eight laws ride one unified field equation
([resonant-energy.md](resonant-energy.md) §6,
[selection-rule.md](selection-rule.md) §4 — the same object, here named
AUFT):

```
Unified field equation:   D_μD^μ A + ∂V/∂A = J_defect + S(x,t)
Mode dynamics (resonant):  äₙ + ωₙ² aₙ = Sₙ(t)   (Sₙ built by array phasing)
```

**Implementation notes** (from the source): use lock-in detection and
matched-phase pickup for clean divisor-mode readout; precompute D_N per
geometry; include randomized-phase calibration runs to quantify the
forbidden-mode floor. Reference device packs: the phase-array ring
(Utron) with exact phasing, and a Casimir cavity P-A-R with
φ_k = 2πnk/N drive.

---

## Synthesis

The Alignment Laws are the theory made **falsifiable and buildable**:
nine axioms, each reduced to minimal equations and paired with a device
and a pass/fail line, on one AUFT backbone. They gather the corpus's
threads — the selection rule (Laws 1–2), saturation (Law 3), phase
dynamics (Law 4), harmonic-tensor gravity with **K = 8π** matched to
Einstein (Law 5), topological defects (Law 6), measurement-as-disruption
(Law 7), an alignment–entropy second law (Law 8), and protected closure
— only linked defects carry conserved charge (Law 9) — into a single
experimental programme. Where the interpretive register says "only what
divides the cycle persists," this file says: *here is the ring, the
drive pattern, and the dBc threshold that would prove it wrong.* The
per-equation canonical homes and the tensor/α reconciliations are in
[../EQUATIONS.md](../EQUATIONS.md).
