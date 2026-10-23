---
title: "Standard Model Parameter Registry — the hard inputs and their Alignment interpretation"
element: rasa.domain.alignment
layer: core/tables
pillar: Research mathematics / gap-map
sources: [spectral-triple-notebook-2026-07-02, flavor-alignment-paper]
status: canon — LIVING DOCUMENT (ingested v0.26.0). Update each parameter's handle as new tests land.
verified: "wf_a8076bc8-4d9 (12 agents: 6 draft + 6 adversarial-verify, both directions), 2026-07-27"
---

# Standard Model Parameter Registry

*A living map of every hard-input parameter of physics — what it is, its
measured value, and exactly what (if anything) Alignment Theory does with
it. Built so we can see the holes and know which one a future dimensionless
handle could plug.*

> **Disambiguation (permanent).** "Alignment" here = the substrate's
> orientational order (Alignment Theory, CKR's crystalline-substrate
> physics). NOT AI-safety alignment.

## How to read the "handle" column

Every SM parameter is, by definition, a **free input** — none is predicted
by the SM. The question this registry asks is what the *framework* adds. The
strict taxonomy (weakest that honestly fits):

| Handle | Meaning |
|---|---|
| **none** | No framework handle at all — unaddressed, pure input. |
| **relabel** | The framework renames/reinterprets the parameter (gives it an ontological identity) but derives **no value and no ordering**. |
| **partial-fit** | The framework gives an **ordering or structure only, via a fit**, missing the magnitude. Cited to a specific calc. |
| **derived** | The framework computes the actual value from first principles. |

The hard baseline (a *theorem*, not an opinion): the framework's
**scale-freedom** means it structurally cannot derive any *dimensionful*
quantity — so every mass, energy scale, `v`, `G`, `Λ` is input in the
framework exactly as in the SM. Its only possible reach is *dimensionless
structure*.

## Scorecard — 30 parameters

| Handle | Count | Which |
|---|---|---|
| **derived / eliminated** | **0** | — |
| **partial-fit** (ordering-only, via a fit) | **6** | m_e, m_μ, m_τ (charged-lepton masses); θ₁₂, θ₁₃, θ₂₃ (CKM angles) |
| **relabel** (ontological rename, no value) | **20** | g₁, g₂, g₃; v, λ, m_H; the 6 quark masses; δ_CP(CKM); the 3 ν masses; θ₂₃(PMNS), δ_CP(PMNS); G, Λ |
| **none** (unaddressed) | **4** | θ_QCD; θ₁₂(PMNS), θ₁₃(PMNS); Majorana phases α₂₁,α₃₁ |

**Headline: the framework eliminates zero SM parameters.** Its contribution
is overwhelmingly *ontological relabeling* (20/30 — "force is a phase
gradient," "mass is phase inertia," "there is a medium"). The only
*quantitative* handles are **6 weak, fit-level ordering statements in the
charged-lepton/CKM flavor sector** — and even those carry, per the
`yukawa-hierarchy` audit, "≈zero predictive content in the masses" (κ ≈ 6%
of the hierarchy; the α-VEV fit carries 94%). The **sharpest outright
failures are in the neutrino sector** (the large PMNS angles).

---

## 1. Gauge couplings + strong-CP (4)

| Symbol | What it is | Value | Alignment interpretation | Handle | Plug? |
|---|---|---|---|---|---|
| **g₁ (g′)** | U(1)_Y hypercharge coupling | g′≈0.357 @ M_Z; α_em⁻¹≈128, sin²θ_W≈0.231 | U(1)_A **factor** derived as an algebra (phase operator e^{iθΦ̂}) + "force = phase gradient"; **no value**. The g=1/√24, 12:1:6 story is a coincidence *conditional on the withdrawn SU(3)_A*. | relabel | no |
| **g₂ (g)** | SU(2)_L weak coupling | g≈0.652 @ M_Z | The one cleanly-derived factor: an **exact su(2)** from the 5-fiber (d↔5d). But that's the *algebra*, not electroweak *structure* (no doublets/chirality shown) and not the value. | relabel | no |
| **g₃ (g_s)** | SU(3)_c strong coupling | g_s≈1.22 @ M_Z; α_s≈0.118 | Only the universal "force = phase gradient" relabel. The color group is **withdrawn** ([T₂,T₃]=0; the 2-3 grid overproduces su(2)⊕sp(2), a *wrong* algebra). No value. | relabel | no |
| **θ_QCD (θ̄)** | Strong-CP vacuum angle | \|θ̄\|<10⁻¹⁰ | **Unaddressed.** The "one cracked mirror" story is about **weak** P-violation — a *different* parameter; it says nothing about θ̄'s smallness. | **none** | no |

## 2. Higgs / electroweak-symmetry-breaking (2, +1 dependent)

| Symbol | What it is | Value | Alignment interpretation | Handle | Plug? |
|---|---|---|---|---|---|
| **v** | Higgs VEV / the electroweak scale | ≈246.22 GeV | Dimensionful ⇒ scale-free ⇒ **input**. Relabeled as the internal "alignment-misfit" Higgs VEV — but written in terms of *more* free parameters (a_i, κ). No value. | relabel | no |
| **λ** | Higgs quartic self-coupling | ≈0.129 | Dimensionless, yet still unfixed. The genuine structural fact — Cayley–Hamilton `Tr(H⁴)=½Tr(H²)²` (verified, `higgs-traces`) — constrains the invariant's **form**, not λ. §6 asserts only a **sign** (λ>0). | relabel | no |
| **m_H** *(dependent = √(2λ)·v)* | Higgs boson mass | ≈125.25 GeV | Dimensionful; both factors input. Only the generic "mass = phase inertia" relabel. | relabel | no |

## 3. Charged-fermion masses — the 9 Yukawas (9)

| Symbol | What it is | Value | Alignment interpretation | Handle | Plug? |
|---|---|---|---|---|---|
| **m_e** | electron Yukawa | 0.511 MeV | The one place a mass fit was actually run: κ≈0.24 on the lepton triple {1,2,5} places e in the ultra-light slot — a **generational ordering-direction only**. κ carries ~6% of the hierarchy; the α-VEV fit carries 94% ("zero predictive content in the masses"). Absolute value: input. | partial-fit | ordering-only |
| **m_μ** | muon Yukawa | 105.66 MeV | Mid slot of the *same* lepton fit. Note: κ is *defined* as √(m_μ/m_τ) — the ratio is the fit **input** that fixes κ, not an output. | partial-fit | ordering-only |
| **m_τ** | tau Yukawa | 1776.9 MeV | Heavy slot of the lepton fit; ordering only. | partial-fit | ordering-only |
| **m_u, m_d, m_s, m_c, m_b, m_t** | the 6 quark Yukawas | 2.16 MeV … 172.7 GeV | **No quark sector exists** in the construction — the κ ladder is a one-generation *lepton* prototype (`coupling-coincidence`; §7 unbuilt). No quark fit, no isospin split (m_d>m_u), no y_t≈1 explanation. Only "mass = phase inertia" + an *unbuilt* generic-ladder assertion. | relabel | no |

*(Verifier note: all 6 quark rows were **downgraded** partial-fit → relabel — the lepton κ-handle was never earned for quarks.)*

## 4. Quark mixing — CKM (4)

| Symbol | What it is | Value | Alignment interpretation | Handle | Plug? |
|---|---|---|---|---|---|
| **θ₁₂ (Cabibbo)** | 1–2 quark mixing | sinθ₁₂=λ≈0.225 | κ-hop gives θ₁₂ **largest** — matches the CKM hierarchy (ordering). But magnitude is imported (no quark sector), and λ≈κ is a documented **~1-in-10 coincidence** across disjoint sectors. | partial-fit | ordering-only |
| **θ₁₃** | 1–3 quark mixing | sinθ₁₃≈0.0037 | κ⁴ → **smallest** angle (ordering only); value input. | partial-fit | ordering-only |
| **θ₂₃** | 2–3 quark mixing | sinθ₂₃≈0.041 | κ³ → **middle** angle (ordering only); value input. *(The flavor-alignment θ₂₃ work is the LEPTONIC/PMNS angle — a different parameter, not credited here.)* | partial-fit | ordering-only |
| **δ_CP** | CKM CP phase | ≈65.5°; J≈3.1e-5 | δ≈φ₁₂+φ₂₃−φ₁₃ — a **sum of three free VEV phases**. Relabel; no value, no ordering. | relabel | no |

## 5. Neutrino sector (8)

| Symbol | What it is | Value | Alignment interpretation | Handle | Plug? |
|---|---|---|---|---|---|
| **Δm²₂₁** | solar splitting | ≈7.4e-5 eV² | Dimensionful ⇒ input. Generic "mass = phase inertia" relabel only; no value, no ordering. | relabel | no |
| **Δm²₃₁ (+ordering)** | atmospheric splitting + mass ordering | ≈2.5e-3 eV²; ordering unresolved | Dimensionful ⇒ input; the κ-ordering is CKM/lepton-targeted and does **not** pick normal-vs-inverted. | relabel | no |
| **m_lightest / Σmᵥ** | absolute ν mass scale | Σ≲0.12 eV (cosmo) | Dimensionful ⇒ input; framework doesn't fix the scale or even Dirac-vs-Majorana. | relabel | no |
| **θ₁₂ (PMNS, solar)** | 1–2 lepton mixing | ≈33.4° | **MISS.** κ/2≈7° vs 33°; and the κ-hierarchy has the **wrong PMNS ordering** (predicts the CKM pattern, but PMNS has θ₂₃ largest). | **none** | no |
| **θ₁₃ (PMNS, reactor)** | 1–3 lepton mixing | ≈8.6° | **Sharp quantitative MISS.** Max attainable from the κ-hop operator = **0.046°** vs 8.6° observed — off by >2 orders (`flavor-transport` Test H). One of the corpus's clearest failures. | **none** | no |
| **θ₂₃ (PMNS, atmospheric)** | 2–3 lepton mixing | ≈49° (near-maximal) | Theorem 1 (verified) identifies θ₂₃ as the residual μ–τ orientation DOF — real structure about the parameter's **role**. But §4 (corrected v0.20.1) *fits* the value to data, and the framework's *natural* minimum is θ₂₃→0 — the wrong corner. Relabel-with-data-fit; no value derived. | relabel | no |
| **δ_CP (PMNS)** | lepton CP phase | ≈1.1–1.2π (NO); poorly constrained | Sum of three free VEV phases; relabel, no value. | relabel | no |
| **α₂₁, α₃₁** | Majorana phases | unconstrained | **Wholly unaddressed** — framework doesn't even establish the Majorana nature these presuppose. | **none** | no |

*(Verifier note: PMNS θ₂₃ was **downgraded** partial-fit → relabel — Theorem 1 is structure about the DOF, not a handle on the value.)*

## 6. Gravity + cosmology (2, beyond the SM proper)

| Symbol | What it is | Value | Alignment interpretation | Handle | Plug? |
|---|---|---|---|---|---|
| **G (M_Planck)** | Newton's constant / gravity's strength | 6.674e-11; M_Pl≈1.22e19 GeV | Dimensionful ⇒ input. "There is a medium" whose stiffness is Planck (`substrate-vacuum`) — but that number **is G,ℏ,c re-expressed**, zero framework content. NCG parallel: G~1/Λ² (induced, an input cutoff). | relabel | no |
| **Λ** | cosmological constant / dark energy | ρ_Λ≈(2.3 meV)⁴; Ω_Λ≈0.69 | "The medium's vacuum energy" — but the naive prediction **over-shoots by ~10¹²³** (the standard CC catastrophe, reproduced, not solved). | relabel | no |

---

## Where the real handles are (and aren't)

- **The only quantitative territory is flavor *ordering*** — the 6 partial-fits
  (3 charged-lepton masses, 3 CKM angles), all resting on κ≈0.24 fit to the
  *lepton* masses, all "ordering-direction only," all missing magnitudes, and
  the headline mass audit is "≈zero predictive content."
- **The neutrino sector is where the framework visibly *fails*** — the large
  PMNS angles (θ₁₂≈33°, θ₁₃≈8.6°, θ₂₃≈49°) are missed by construction; θ₁₃ is
  off by >2 orders of magnitude. This is a genuine, quantified refutation of the
  κ-hop mixing mechanism *for neutrinos*, not a gap.
- **Everything dimensionful is a `relabel`** (scale-freedom theorem) — G, Λ, v,
  every mass. The framework names them ("there is a medium," "phase inertia")
  but supplies no number, by structural necessity.
- **4 parameters are untouched entirely** (θ_QCD, PMNS θ₁₂/θ₁₃, Majorana phases).

## How to use this (living gap-map)

When a *new dimensionless handle* appears (the session's real targets — the
phason **K₂/K₁**, the **φ³** log-periodic ratio, or the substrate's EM
coupling **α** if the symmetry work reaches it), check it against this table:
**which hole could it actually plug?** A dimensionless prediction can only
ever touch a dimensionless parameter (the angles, α, θ_QCD, λ) — never a mass
or scale (those are barred). The most *plug-able* honest targets, if a
mechanism arrives: **λ** (dimensionless, currently only sign-constrained),
**θ_QCD** (dimensionless, unaddressed), and the **PMNS angles** (where a
*correct* large-angle mechanism would overturn the current failure).

## Canon status — living document (ingested v0.26.0)

This registry is a **synthesis** of the already-corrected corpus
(`spectral-triple.md` v0.20.2/0.20.3, `flavor-alignment.md` v0.20.1) + the
calc ledger; it adds **no new theory claim** and changes no other canon.
Per CKR's ruling (2026-07-27) it is ingested as a **living document**:
whenever a new dimensionless handle is tested (K₂/K₁, φ³, an α-mechanism,
etc.), update the affected row's `handle` and `plug?` columns and the
scorecard, and log the driving calc in the row's interpretation. Any change
that upgrades a handle beyond `relabel` must cite a verified calc and route
through the ingestion protocol (a version bump).

**Provenance / verification:** every row's interpretation is cited to a
framework file or calc. Drafted + adversarially verified both directions by
a 12-agent workflow (`wf_a8076bc8-4d9`); the verify pass downgraded 7 rows
(6 quark masses + PMNS θ₂₃) for over-credit and upgraded 2 (g₃, Λ) for
under-credit — the both-directions calibration the domain requires.
