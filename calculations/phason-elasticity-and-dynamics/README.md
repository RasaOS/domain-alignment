---
topic: phason-elasticity-and-dynamics
title: "The phason test: elastic isotropy (ℓ=6, non-discriminating) + the inertia test (mass=phase inertia NOT excluded)"
question: "First attempt to make CKR's framework touch measured data. (§1) Does icosahedral symmetry force the measured phonon elastic isotropy? (§2) The framework says mass=phase inertia; the measured phason is diffusive — does that constrain the framework, and is the phason its 'hidden phase'?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
version-context: "v0.24.0 (run) — the phason test; §2 CORRECTED (was too harsh) after two rounds of adversarial verification (wf_c4bdf2d8-64a/wmttx1ixk raised the phason; wf_07ba15b9-9fd/wesi2ud45 caught the over-harsh error; wf_3c05513f-5fe/w0v6wncub caught the over-generous re-swing); candidate canon input flagged (not applied)"
status: complete
scripts: [phason_elasticity_and_dynamics.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth: ["elasticity tensor SO(3)-decomposes as 2·(ℓ0)⊕2·(ℓ2)⊕1·(ℓ4)=21 (Backus/Forte–Vianello); #constants(G)=2a₀+2a₂+a₄", "icosahedral a₂=a₄=0 ⇒ 2 phonon constants (isotropic; first anisotropy ℓ=6); cubic a₄=1 ⇒ 3; cross-checked hex=5, tetragonal=6", "real i-QCs measured elastically isotropic (phonon sector)", "damped-Goldstone ρω²+iΓω−Kk²=0: slow root → −i(K/Γ)k² INDEPENDENT of ρ at long λ; propagating branch above k*=Γ/2√(ρK); massless stays diffusive", "standard phason dynamics is first-order (Model A; LRT 1985): diffusivity = no conserved momentum conjugate, not zero mass", "5 i-QC elastic constants = 2 phonon + 2 phason (K₁,K₂) + 1 coupling (character projection)"]
verdict: "TWO scale-free contacts, both bounded. §1 PHONON ISOTROPY: icosahedral symmetry FORCES phonon elastic isotropy (2 constants; first anisotropy ℓ=6>4), and real i-QCs are measured isotropic — but NON-DISCRIMINATING (follows from any icosahedral medium; glasses have it too). Contact-via-import. §2 THE INERTIA TEST — CORRECTED (was too harsh, then guarded against over-swinging generous): the measured phason is diffusive, but that does NOT force the framework's internal phase to be non-inertial — a massive-but-over-damped phason gives the SAME long-λ ω=−iDk² as a massless one (inertia INVISIBLE at long λ; verified massive ρ=1 ≡ massless ρ→0 below k*). So 'mass=phase inertia' is NOT EXCLUDED — but not 'confirmed' either: standard phason dynamics is first-order (Model A, no inertial term), so keeping it means ADDING an unobservable-at-long-λ ρ∂ₜ²w term. Reading (c)'s propagating branch above k* is FALSIFIABLE but NON-DISCRIMINATING: a massless Maxwell-Cattaneo/telegraph mode (finite relaxation time, zero mass) gives the IDENTICAL branch, so seeing it confirms 'finite relaxation time', not 'mass=phase inertia'. STATUS: phason identity ALIVE-BUT-NON-DISCRIMINATING (harsh 'non-inertial' verdict withdrawn; nothing framework-specific confirmed). DISCRIMINATING next test: K₂/K₁ (the 2 phason elastic constants) — dimensionless + anisotropic (separates i-QC from glass) — but symmetry fixes only the NUMBER (2), not the ratio (material-dependent), so the framework must supply an internal-sector variational/closure principle to predict it. Scale-freedom wall unbroken."
canon: ["calculations/quasicrystal-recovery-and-contact (raised the phason)", "calculations/crystallographic-restriction-quasicrystal + mackay-nested-shells (the ℓ=6 isotropy)", "calculations/six-d-embedding-icosahedral (E∥⊕E⊥; phonon/phason)", "framework: everything is phase, mass=phase inertia", "memory framework-predicts-only-dimensionless (scale-freedom, unbroken)", "memory lean-generous-on-interpretive-claims (this file fired BOTH bias directions)", "adversarial verifications wmttx1ixk, wesi2ud45, w0v6wncub"]
register: rigorous (elastic-tensor character projection + damped-Goldstone dispersion, all verified/recomputed); adversarially verified across three rounds (both bias directions caught) — CKR-canon-relevant
---

# The phason test: isotropy (§1) + the inertia test (§2)

## Question

First attempt to make the framework touch *measured* data. §1: does icosahedral
symmetry force the measured phonon elastic isotropy? §2: the framework says
mass = phase inertia, but the measured phason is diffusive — does that refute
it, and is the phason the framework's "hidden phase"?

## Key results

- **§1 — phonon isotropy, real but non-discriminating.** Icosahedral symmetry
  forces the phonon elastic tensor to be **isotropic** (2 constants; first
  anisotropy ℓ=6>4, so no rank-4 anisotropy survives) — cubic gives 3. Real
  i-QCs are *measured* isotropic. But elastic isotropy follows from *any*
  icosahedral medium (glasses have it too), so it doesn't distinguish the
  framework. Contact-via-import.
- **§2 — the inertia test, corrected twice.** The measured phason is diffusive,
  but that does **not** force the internal phase to be non-inertial: a
  massive-but-over-damped phason gives the **same** long-λ ω=−iDk² as a massless
  one (the inertia is invisible; verified ρ=1 ≡ ρ→0 below k*). So **"mass = phase
  inertia" is NOT EXCLUDED** — but keeping it means adding an unobservable-at-
  long-λ inertial term to standard first-order (Model A) phason dynamics, so it's
  "not excluded," not "confirmed."
- **The propagating branch is non-discriminating.** Reading (c)'s propagating
  phason above k* is falsifiable but a massless Maxwell-Cattaneo mode (finite
  relaxation time, zero mass) gives the identical branch — so it confirms "finite
  relaxation time," not "mass = phase inertia."

## Interpretation

Two scale-free contacts, both honestly bounded. **Phason identity status:
ALIVE-BUT-NON-DISCRIMINATING** — the earlier harsh "the data forces non-inertial"
verdict is withdrawn (wrong), and no framework-specific claim is confirmed
either. This file fired **both** documented bias directions in sequence: first
too harsh (claimed refutation), then too generous (called the generic
propagating branch "CKR-favorable"); the calibrated middle is "not excluded, not
distinctive."

**The discriminating next test is K₂/K₁** — the two phason elastic constants
(the 5 i-QC constants = 2 phonon + 2 phason + 1 coupling, by character
projection). The ratio is dimensionless (reachable under scale-freedom) and
anisotropic (separates a real i-QC from an isotropic glass, which §1 cannot) —
but **symmetry fixes only the number (2), not the ratio** (material-dependent).
So to make K₂/K₁ a *prediction*, the framework must supply an internal-sector
variational/closure principle beyond symmetry. Scale-freedom wall unbroken.

### Honest limits (verifier)

- §1 elastic isotropy is contact-via-the-imported-icosahedral-substrate, not a
  prediction (glasses are isotropic too).
- "mass = phase inertia" is *not excluded*, not *confirmed*: it's an added term
  invisible at long λ; the propagating branch is generic relaxational
  hydrodynamics (degenerate with a zero-mass memory kernel).
- Do **not** quote a specific measured K₂/K₁ value — the verifier's ≈−0.5 for
  i-AlPdMn was from memory and must be sourced before any durable use.

## Canon disposition — candidate input (author ruling; not applied)

The phason gives the arc's first *measured* handle, but it is
alive-but-non-discriminating: "mass = phase inertia" survives as not-excluded,
and nothing here is framework-specific. The one genuinely discriminating,
scale-free target is **K₂/K₁**, and it needs an internal-sector framework
principle to become a prediction. Sharpest next calc:
**`icosahedral-phason-elastic-tensor`** — derive the 2+2+1 elastic structure
from the icosahedral character table, the phason stability window bounding
K₂/K₁, and whether the closure rule pins K₂/K₁ into a sub-band (→ the first
discriminating dimensionless prediction, or an honest hit on the scale-free
wall). Routes through the ingestion protocol; no canon changes applied.

## Reproduce

```
python3 calculations/phason-elasticity-and-dynamics/phason_elasticity_and_dynamics.py
```
