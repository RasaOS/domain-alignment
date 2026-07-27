---
topic: charge-flux-rederivation
title: "Re-deriving Wheeler's Q = Φ×Ψ with units: charge, flux, and 'the Planck'"
question: "Wheeler's Q = Φ × Ψ ('magnetic flux × dielectric flux = charge = the Planck', ledger F2). What is the product dimensionally, and what are the correct charge↔flux relations?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source re-derivation; calibrated after adversarial review (wf_66995bff)"
scripts: [charge_flux_rederivation.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["Φ_mag(Wb)×charge(C) = kg·m²·s⁻¹ = action (J·s), not charge", "Φ0=h/2e ⇒ 2e·Φ0=h is definitional (tautology)", "Gauss: ε0·Φ_E = charge (ε0·(e/ε0)=e)", "under Ψ=electric flux, Wb×(V·m) is neither action nor charge"]
verdict: "Mislabeled quantity. With Ψ=charge (Dollard's displacement-flux convention), Φ_mag×Ψ is ACTION (J·s): Wheeler's 'the Planck' label is dimensionally acceptable, but his 'charge Q' label is WRONG (action ≠ charge). That relabel is the real correction. It does NOT derive or express flux quantization — 2e·Φ0=h is the DEFINITION of the flux quantum (a tautology), the product merely SHARES h's action dimension, and even that reading hinges on choosing Ψ=charge (under Ψ=electric flux it is neither action nor charge). The genuine charge↔flux law is Gauss Q=ε0·Φ_E; E and B unify as the tensor F_μν, not a product of two independent fluxes."
canon: ["content/reference/external/wheeler/CLAIMS.md (ledger F2)", "adversarial review wf_66995bff", "companion re-derivations: wheeler-atom-formula, aether-elasticity-density-G, standing-wave-synthesis"]
register: rigorous (SI dimensional analysis + CODATA); adversarially reviewed — external-source test
---

# Re-deriving Q = Φ×Ψ with units

## Question

Wheeler's charge formula Q = Φ × Ψ calls the product of a magnetic flux and
a "dielectric flux" both "charge Q" and "the Planck." What is the product
dimensionally, and what are the correct charge↔flux relations?

## Method

SI dimensional vectors over [kg, m, s, A] for the product (taking Ψ=charge,
per Dollard's Ψ_D=Q), for Gauss's law, and for the Ψ=electric-flux
alternative; plus the numerical checks 2e·Φ0=h and ε0·(e/ε0)=e.

## Ground truth & validation

Φ_mag(Wb=V·s) × charge(A·s) = kg·m²·s⁻¹ = action (J·s); ε0·Φ_E = A·s =
charge (Gauss); 2e·Φ0 = h exactly (Φ0 ≡ h/2e). Gates PASS.

## Key results

| Check | Result |
|-------|--------|
| Φ_mag × charge | **action (J·s)** — matches "the Planck", **not** charge |
| 2e·Φ0 = h | true but **definitional** (Φ0 ≡ h/2e) — a tautology, not a derivation |
| Ψ = electric flux instead | Wb×(V·m) = kg²·m⁵·s⁻⁵·A⁻² — neither action nor charge (reading is contingent on Ψ=charge) |
| Gauss Q = ε0·Φ_E | = charge ✓ — the real charge↔flux law |
| E, B | one tensor F_μν (boost mixes them); charge sources it |

## Interpretation

The honest correction is a **relabel**: with Ψ=charge the product is
*action*, so "the Planck" is a dimensionally-acceptable name and "charge Q"
is simply wrong (action ≠ charge). **What this does NOT show:** that
Wheeler's formula derives or encodes flux quantization. `2e·Φ0 = h` is the
*definition* of the flux quantum (a tautology), the product only *shares*
h's dimension, and that reading itself depends on the arbitrary choice
Ψ=charge — under Ψ=electric flux the dimensions are neither action nor
charge. (My first draft over-credited this as "IS flux quantization"; the
adversarial pass corrected it.) The genuine charge↔flux law is **Gauss
Q = ε0·Φ_E**, and E/B unify as **F_μν**, not a product of two fluxes. Same
pattern as P=fC³ and G=elasticity/density: a real intuition (charge, flux,
and action are related; E and B are conjugate) around a mislabeled,
dimensionally-loose formula.

## Canon disposition

No CKR-canon change; feeds the Wheeler ledger (F2). Cross-links the sibling
re-derivations.

## Reproduce

```
python3 calculations/charge-flux-rederivation/charge_flux_rederivation.py
```
