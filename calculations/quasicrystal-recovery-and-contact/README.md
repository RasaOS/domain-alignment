---
topic: quasicrystal-recovery-and-contact
title: "Test-first: does the quasicrystal substrate recover the divisor framework's content and make contact with measured reality?"
question: "CKR chose the quasicrystal substrate over the divisor lattice. Before rewriting canon: (A) what does 'divide the cycle' BECOME on the quasicrystal — what's recovered, what drops? (B) does the quasicrystal make CONTACT with measured physics the divisor lattice never did (realization; τ-scaling; the phason)? (C) does the switch escape the scale-freedom wall?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
version-context: "v0.24.0 (run) — follows CKR's substrate choice after fourier-module-selection; adversarially verified (wf_c4bdf2d8-64a / task wmttx1ixk, 4 lenses + synthesis: physics-recompute, recovery-fairness, phason-overcredit-guard, contact-honesty); candidate canon input flagged (not applied)"
status: complete
scripts: [quasicrystal_recovery_and_contact.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth: ["subgroups of ℤ/N ↔ divisors of N (Lagrange): 360 → 24, divisibility poset = product of chains 4,3,2", "φ is a UNIT of ℤ[φ] (N(φ)=φ·φ'=−1, φ⁻¹=φ−1) ⇒ φⁿℤ[φ]=ℤ[φ] ∀n (module does NOT nest); nesting is the model-set chain φⁿΛ", "cut-and-project hydrodynamics (Bak; Lubensky-Ramaswamy-Toner; Socolar-Lubensky-Steinhardt): phonon δphase ∝ k∥, phason δphase ∝ k⊥; E∥⊥E⊥ exact; periodic ⇒ k⊥≡0 ⇒ no phason", "phasons real+measured (diffuse scattering, phason-strain broadening of weak/large-k⊥ peaks, distinct elastic constants; i-AlPdMn de Boissieu); diffusive ω~−iDk²", "×φ³ minimal integer inflation for P-type (φ,φ² non-integer, φ³∈GL(6,ℤ)); F-type i-QCs invert by ×φ; τ=φ position self-similarity is type-independent"]
verdict: "TEST-FIRST result, adversarially calibrated. RECOVERY: the quasicrystal recovers only the IDEA of self-similar nesting — as the model-SET inflation chain φⁿΛ (φΛ⊂Λ); the MODULE ℤ[φ] does NOT nest (φ is a unit). The 360/24/Base-60 numerology has no analog in a geometric φ-orbit and does NOT survive as fundamental; {2,3,5} recurs only as a same-primes coincidence (icosahedral axis orders |I|=60,|I_h|=120), near-trivial (2,3 generic; only 5-fold is a real QC signature), NOT a carryover of 360. (The faithful algebraic analog of the divisor grid would be the ℤ[φ] ideal monoid, which branches; the single φ-branch is the physical inflation choice.) CONTACT: honest and bounded. The substrate is physically REALIZABLE (real i-QCs: Al-Mn/Al-Pd-Mn/Al-Cu-Fe/Zn-Mg-Ho/Cd-Yb; the divisor lattice matches no physical substrate) and reproduces measured τ=φ self-similarity — but both are contact-via-IMPORT (bridge (i) CHOSE icosahedral), not predictions, and the switch does NOT escape scale-freedom. THE PHASON, split: (i) the EXISTENCE of a second internal phase field is FORCED by cut-and-project, real, and measured — a genuine falsifiable structural difference the divisor lattice can't match; (ii) the IDENTITY 'framework-phase = phason' is SPECULATIVE — the two 'phases' are different objects (density-modulation vs quantum/wave), the 'phase'+'-on' name carries zero weight, the framework's phase maps more naturally to the PHONON, and there is a live falsifier (mass=phase-inertia ⇒ propagating, but real phasons are diffusive/over-damped). NET: buys rigor+coherence+realizability+a PROSPECTIVE falsifiable handle; costs the divisor numerology; does not break the scale-freedom wall. Sharp next test: derive a phason property from a framework axiom and check vs measured i-QC phason hydrodynamics."
canon: ["CKR substrate choice (this session) after fourier-module-selection", "calculations/six-d-embedding-icosahedral (the substrate / E∥⊕E⊥)", "calculations/crystallographic-restriction-quasicrystal (bridge i)", "memory commensurate-vs-incommensurate-tension", "memory framework-predicts-only-dimensionless (scale-freedom, unbroken)", "framework: everything is phase (force=∇φ, mass=phase inertia)", "adversarial verification wf_c4bdf2d8-64a / task wmttx1ixk"]
register: rigorous (subgroup/ℤ[φ]-unit algebra + standard cut-and-project phason hydrodynamics, all verified/independently recomputed); adversarially verified (4 lenses incl. a dedicated phason over-credit guard) — CKR-canon-relevant
---

# Test-first: recovery, contact, and the phason

## Question

CKR chose the **quasicrystal** substrate over the divisor lattice (the two are a
fork; see `fourier-module-selection`). Before rewriting canon, test what the
choice implicitly claims: (A) does the quasicrystal **recover** the divisor
framework's useful content? (B) does it make **contact** with measured reality
the divisor lattice never did? (C) does switching escape the **scale-freedom**
wall? Nothing here asserts canon — it measures what the switch buys and costs.

## Method

Compute, first-party: the subgroup/divisor structure of ℤ/360 and its
quasicrystal analog; the realization + τ-scaling of the imported i-QC; and the
phonon/phason split of cut-and-project (E∥ vs E⊥). Then adversarially split the
phason into its forced (structural) and speculative (identity) halves.

## Ground truth & validation

Subgroups ↔ divisors (Lagrange): 360→24 nodes, product of chains 4,3,2 —
verified. **φ is a unit of ℤ[φ]** (N(φ)=−1, φ⁻¹=φ−1) — verified, so `φⁿℤ[φ]=ℤ[φ]`
(the module does not nest). Phonon∝k∥ / phason∝k⊥ with E∥⊥E⊥ exact — standard
hydrodynamics, independently recomputed. All gates pass; no arithmetic errors.

## Key results

- **Recovery is thin.** Only the *idea* of self-similar nesting survives — as
  the model-**set** chain φⁿΛ (not the module, which doesn't nest). The
  **360 / 24 / Base-60 numerology does not survive** as fundamental (no analog
  in a geometric φ-orbit). **{2,3,5}** recurs only as a same-primes
  *coincidence* (icosahedral axis orders), near-trivial — 2 and 3 are generic,
  only 5-fold is a genuine QC signature; 360 itself is gone.
- **Contact is real but bounded.** The substrate is physically **realizable**
  (real i-QCs exist; the divisor lattice matches no known physical substrate)
  and reproduces the measured **τ=φ** self-similarity — but both are
  contact-via-**import** (bridge (i) *chose* icosahedral), not predictions.
- **The phason (the live lead), split honestly.** *(i) Forced/genuine:* adopting
  the i-QC makes E⊥ non-optional, so a **second internal phase field — the
  phason — exists as a theorem**, is real and measured, and is impossible on the
  divisor lattice. A genuine, falsifiable structural difference between the two
  substrate choices. *(ii) Speculative:* the identity "framework's phase = phason"
  has **zero weight from the name** — the phason's phase is the density-modulation
  (perp-space) phase, the framework's is a quantum/wave phase; the framework's
  phase maps more naturally to the **phonon**; and there's a **live falsifier**
  (mass=phase-inertia ⇒ a *propagating* mode, but real phasons are
  *diffusive/over-damped*).
- **Scale-freedom is unbroken.** φ, the ratios, the symmetry, the phason are all
  dimensionless; a real i-QC's lattice constant is still an input. Switching
  substrates reorganizes the house; it does not escape the wall.

## Interpretation

The honest answer to "does the quasicrystal recover the divisor stuff and touch
reality?" is: **recovers little of the specific content (the numerology drops;
only the self-similar-nesting idea survives), but reaches a real, realizable
substrate with one genuinely new, measured, forced structural feature the divisor
lattice cannot have — the phason.** That phason is the first *place* this theory
could touch data. Whether it *does* depends on an identity that is currently
speculative and faces a concrete falsifier (inertia vs diffusion). So the switch
is well-motivated (rigor, coherence, realizability, a falsifiable handle) and
costs the 360/Base-60 numerology — but it is **not** a contact-with-data result,
and it does not break scale-freedom.

### Honest limits (verifier-sourced)

- The recovered nesting object is the model **set** φⁿΛ, **not** the module
  ℤ[φ] (φ is a unit ⇒ the module is constant under inflation). The faithful
  algebraic analog of the divisor grid is the ℤ[φ] **ideal monoid** (which
  branches); the single φ-branch is the *physical* inflation choice.
- ×φ³ is the minimal integer inflation for the **P-type** module used here;
  real F-type i-QCs invert by ×φ. The type-independent statement is the τ=φ
  self-similarity of peak positions.
- "Phason unique" means **unique vs the periodic/divisor lattice** (the relevant
  comparison); phasons exist in all aperiodic/superspace crystals.
- The `corr(k∥,k⊥)≈0` figure is a symmetric-sampling identity (by construction);
  the load-bearing fact is the exact orthogonality **u∥·u⊥ = 0**.
- B1 realization ≠ prediction (icosahedral was *chosen* in bridge (i), not
  forced by "divide the cycle"); B2 τ-scaling is a faithfulness check on that
  import, same category as B1.

## Canon disposition — candidate input (author ruling; not applied)

For `commensurate-vs-incommensurate-tension` and the substrate choice: adopting
the quasicrystal **recovers only self-similar nesting** (φⁿΛ), **drops** the
360/24/Base-60 numerology, and **reaches a real substrate** whose unique measured
excitation — the **phason** — is a *prospective* falsifiable handle resonant with
the framework's phase ontology (identity untested, faces the inertia-vs-diffusion
falsifier). Scale-freedom is unbroken. The sharp, concrete next test: **derive a
phason property (elastic-constant ratio, diffusive dispersion, k⊥-coupling) from
a framework axiom and check it against measured i-QC phason hydrodynamics.**
Routes through the ingestion protocol for CKR's ruling; no canon changes applied.

## Reproduce

```
python3 calculations/quasicrystal-recovery-and-contact/quasicrystal_recovery_and_contact.py
```
