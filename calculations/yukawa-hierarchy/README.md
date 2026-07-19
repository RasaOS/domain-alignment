---
topic: yukawa-hierarchy
title: "Does the single coupling kappa DERIVE the Yukawa mass hierarchy and the numbers (m3~=0.058 eV, delta_CP~=-87 deg), or is it a FIT?"
question: "In the Alignment spectral triple (spectral-triple.md §5), does ONE geometric coupling kappa=0.24 on flavor points {1,2,5} actually derive the fermion mass hierarchy and the claimed outputs (m3~=0.058 eV, delta_CP~=-87 deg), or do the alpha (VEV) terms and complex VEV phases carry the physics — a fit dressed as a derivation?"
date: 2026-07-19
logged: 2026-07-19
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (implementation; adversarial audit)]
status: complete
version-context: "v0.20.2 (run) → flags spectral-triple.md §5 + EQUATIONS 'Alignment Spectral Triple' row for author ruling (no bump made here)"
scripts: [yukawa_audit.py]
runs: [run-2026-07-19.txt]
audits: [CODE-AUDIT.md]
requires: [python3, numpy, scipy]
ground-truth: ["diagonal matrix singular values = |diagonal| exactly (err 0.0)", "symmetric [[2,1,0],[1,2,1],[0,1,2]] eigenvalues = {2, 2±√2} (err 2.2e-16)"]
verdict: "FIT dressed as derivation. kappa alone yields three O(1) eigenvalues on {1,2,5} (0.21-decade spread) vs the leptons' 3.54-decade hierarchy — kappa supplies ~6% of the hierarchy, the alpha VEV terms ~94%. 3 masses are exactly fit by 3 free alpha (+ overall scale); delta_CP = φ12+φ23−φ13 is a sum of 3 unconstrained phases (uniform on the circle — −87° is a choice, not a prediction); m3=0.058 eV is an overall-scale fit to the known atmospheric mass. 8 free reals ≥ 7 claimed outputs. The one genuine kappa-output is the small-angle mixing ORDERING (θ12>θ23>θ13 ~ κ/2,κ³,κ⁴) — CKM-like, too small for PMNS."
canon: ["content/framework/spectral-triple.md §5 (M_f eigenvalues, θ mixing, m3/delta_CP claims — FLAGGED, not edited)", "content/EQUATIONS.md 'Alignment Spectral Triple' row (κ_A 'sets ALL Yukawa mass hierarchies' — FLAGGED)", "calculations/flavor-transport/ (Test H: κ-hop → small angles, no PMNS; prior code audit of same repo)"]
register: rigorous (numerical validation) + source audit
---

# Does the single coupling kappa DERIVE the Yukawa hierarchy, or is it a FIT?

## Question

spectral-triple.md §5 and the EQUATIONS.md "Alignment Spectral Triple" row
claim **one geometric coupling κ_A ≈ 0.24** on flavor points **{1,2,5}**,
via `(D_F)_ij = κ^{|n_i−n_j|}`, sets **all** the Yukawa mass hierarchies —
with concrete outputs m3 ≈ 0.058 eV and δ_CP ~ −87°. This audit asks the
adversarial question: does κ **derive** the hierarchy and those numbers, or
do the α (VEV) terms and complex VEV phases φ_ij carry the physics — a fit
wearing a derivation's clothes? **Count genuine free parameters vs outputs.**

## Method

Ground truth first (diagonal SVD; a closed-form symmetric 3×3 eigenproblem).
Then build `(D_F)_ij = κ^{|n_i−n_j|}` on {1,2,5} (exponents |1−2|=1, |2−5|=3,
|1−5|=4) with κ=0.24, and:
1. read its α=0 spectrum and compare the ratio spread to the observed lepton
   hierarchy (m_e:m_μ:m_τ);
2. fit the α to reproduce the lepton ratios exactly, and count params;
3. decompose the hierarchy: what fraction (in log10 decades) does κ set vs α;
4. Monte-Carlo δ = φ12+φ23−φ13 over uniform free phases;
5. trace m3 = 0.058 eV to an overall-scale choice;
6. tabulate the parameter ledger.
A **code audit** (`CODE-AUDIT.md`) checks the author's `Yukawa-Emergence`
repo for whether masses/δ_CP are derived or scored against measured targets.

## Ground truth & validation

Both anchors pass before any novel number is read:
- diagonal-matrix singular values = |diagonal|: **max err 0.0**;
- `[[2,1,0],[1,2,1],[0,1,2]]` eigenvalues vs closed form {2, 2±√2}:
  **max err 2.2e-16**.

## Key results

| Probe | Number | Reading |
|---|---|---|
| κ-only spectrum on {1,2,5}, α=0 | eigs **{0.760, 1.000, 1.241}** | three O(1) values — no hierarchy |
| model ratio spread (α=0) | **0.21 decades** (max/min 1.63) | vs leptons **3.54 decades** (m_τ/m_e=3477) |
| κ's share of the hierarchy | **6.0%** | α (VEV) terms supply **94.0%** |
| fit α to leptons | a1=**2.70**, a3=**16.35** (a2 free/undetermined) | O(1)–O(10) knobs; ratios matched to **7.9e-17** |
| δ = φ12+φ23−φ13 over free phases | **uniform** (bin density 8.3%±0.08pp) | −87° is one of a continuum |
| m3 = 0.058 eV | overall scale = **0.0468 eV** on an O(1) eigenvalue | = √(Δm²_atm), a scale fit |
| ledger | **8 free reals ≥ 7 outputs** | overdetermined-free |

Formula check: the §5 closed forms
(m3≈1+κ(1+α1), m2≈1−κ(1+α1), m1≈1−κ⁴(1+α3)²−κ⁶(1+α2)²) reproduce the true
matrix eigenvalues to **3e-3** at α=0 — they are faithful approximations, so
the audit is of the real object.

## Interpretation

**The single coupling κ does NOT derive the mass hierarchy.** On {1,2,5} it
produces three O(1) eigenvalues clustered within a factor 1.6 (0.21 decades),
whereas the charged leptons span 3.54 decades. Quantitatively κ sets ~6% of
the hierarchy; the α VEV terms carry ~94%. The three masses are then an
**exact fit**: 3 free α (a1 does the 2-3 split, a2/a3 the light state — and
the a1 fit needs α₁≈2.7, an O(1) knob, not a small correction) plus one
overall scale, for 3 masses. That is params ≥ outputs with parameters to
spare — **zero predictive content in the masses**.

**δ_CP ~ −87° is not a prediction.** δ = φ12+φ23−φ13 is a linear combination
of three unconstrained VEV phases; over uniform phases δ is uniform on the
full circle (−87° draws are ~2.8% within ±5°). It is a *choice of phases*,
matching (unsurprisingly) the measured near-maximal-CP value. The author's
code confirms δ is *read off* (Jarlskog-style arg) a unitary built from those
free phases — extracted, not pinned.

**m3 = 0.058 eV is a scale fit.** The eigenvalue is dimensionless and O(1);
the eV magnitude comes entirely from the overall (VEV × Yukawa-norm / seesaw)
scale, tuned so m3 hits √(Δm²_atm) ≈ 0.05 eV. The model never fixes an
absolute scale.

**The one genuine κ-output** is the *ordering* of the mixing angles
(θ12>θ23>θ13 ~ κ/2, κ³, κ⁴) — a real qualitative structure, but CKM-sized
and, as `flavor-transport` Test H already showed, too small to make any
PMNS-sized angle (max folded θ13 = 0.046° vs 8.6° needed).

### What this does NOT show
- It does not fault the §2 ten-axiom NCG pass (a genuine result).
- It does not claim the construction is *wrong physics* — a textured Yukawa
  sector reproducing masses and a CP phase is legitimate; it is simply **not
  the parameter-free "one coupling sets all hierarchies"** the §5/EQUATIONS
  wording asserts.
- The α fit here uses the §5 closed forms; the full matrix + complex phases
  have *more* freedom, only strengthening "fit."

## Canon disposition — FLAG for the author (NOT edited)

Per corpus fidelity rules, first-party claims are **flagged, not
unilaterally edited**. Proposed flag (author's ruling needed), directly
parallel to the v0.20.1 §4/Thm-3 correction:

> **spectral-triple.md §5 / EQUATIONS.md "Alignment Spectral Triple" row —
> "one geometric coupling κ_A setting **all** the Yukawa mass hierarchies"
> is an overclaim.** Numerically (`calculations/yukawa-hierarchy/`), on
> {1,2,5} κ=0.24 yields three O(1) eigenvalues (0.21-decade spread) and
> supplies ~6% of the charged-lepton hierarchy; the α (VEV) terms carry ~94%
> and fit the 3 masses exactly (3 α + scale). δ_CP = φ12+φ23−φ13 is a sum of
> 3 free phases (uniform — −87° is a choice); m3=0.058 eV is an overall-scale
> fit to √(Δm²_atm). The author's `Yukawa-Emergence` code corroborates
> (`CODE-AUDIT.md`): its own mass ratios come out O(1) (top=1.0, charm≈0.775,
> up≈0.565), δ_CP is read off a unitary built from free phases, and mixing is
> scored against measured PDG angles. **Recommend restating §5 as a
> consistency/fit construction** (as §4 was in v0.20.1): κ derives the
> *mixing-angle ordering* only; the mass hierarchy magnitude, the eV scale,
> and δ_CP are carried by free VEV parameters. The §2 axioms and the
> EQUATIONS "10 Connes axioms" note are unaffected.

No version bump is made by this record (lab provenance, like `reference/`);
the canon change, if CKR rules for it, follows the ingestion protocol.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/yukawa-hierarchy/yukawa_audit.py
```


---

**Resolved (v0.20.3).** Per CKR's go-ahead, `spectral-triple.md` §5 was corrected: the fermion masses / mixing / δ_CP / m₃ are restated as a **consistency/fit construction** (κ derives the mixing *ordering* only; the α VEV terms carry the hierarchy magnitudes; δ_CP is a free-phase choice; m₃ a scale fit). Synced to `EQUATIONS.md` (A-SM row + a Reconciliations entry). The §2 ten-axiom NCG pass is untouched. This record + `CODE-AUDIT.md` are the provenance.
