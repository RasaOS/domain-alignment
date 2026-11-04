---
topic: vortex-scale-check
title: "Planck-dense superfluid substrate — does the quantized-vortex spacing match planetary spacing, or only give a coherent plane?"
question: "If the substrate is a Planck-dense superfluid with circulation quantum kappa = h/m_P, what is the vortex-lattice spacing at solar-system rotation rates — planetary scale (matter pins to discrete vortex cores) or sub-atomic (matter pins into a continuous coherent plane)?"
date: 2026-08-03
logged: 2026-08-03
session: claude/planetary-orbital-plane-wscuga
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 (run) — no canon bump; gates a proposed A360 substrate-vorticity concept file"
scripts: [vortex_scale_check.py]
runs: [run-2026-08-03.txt]
requires: [python3]
ground-truth: ["Planck density rho_P = m_P/l_P^3 vs published 5.155e96 kg/m^3 (rel.err 2.9e-5)", "helium-4 circulation quantum kappa_He = h/m(He4) vs measured 9.97e-8 m^2/s (rel.err 7e-5)", "Feynman rotating-bucket vortex density n_v = 2*Omega/kappa ~ 2006 /cm^2 at Omega=1 rad/s vs He-II textbook ~2000 /cm^2"]
verdict: "Vortex spacing is angstrom-to-nanometer (0.7 A at Sun-spin, 2.8 A at Earth-orbit, 3.6 nm at Neptune-orbit) — ~5e20x below planetary spacing. STRONG reading (planets pin to discrete vortex cores => Titius-Bode) FAILS by ~20 orders and robustly (no Planck-dense assignment reaches AU-scale vortices without sub-Planck constituents). WEAK reading SURVIVES: the sub-atomic array is an effectively CONTINUOUS coherent plane, ideal for pinning matter into a plane. Coplanarity yes; planetary spacing must come from disk dynamics, not vortex sites."
canon: ["conversational thread 2026-08-03 (solar-system coplanarity / substrate-vorticity turn)", "gates proposed A360 concept file: substrate vorticity / rotational pinning (not yet written)"]
register: mixed (Planck units + Feynman rule numerically validated; the substrate = Planck-mass superfluid identification is the exploratory lens; the conclusion is a scaling/consistency result)
---

# Planck-dense superfluid substrate — vortex spacing vs planetary spacing

## Question

Under a substrate account of why the solar system is coplanar, two
authorial commitments were fixed in conversation:

- **Pinning.** Matter is a gentle topological defect *advected and pinned
  by* the substrate's vorticity — not identical to a vortex.
- **Hyperdensity = Planck-dense.** The substrate rests at Planck density
  ρ_P = m_P/l_P³ (one Planck mass per Planck volume); matter is a dilute
  rarefaction in an almost perfectly stiff medium.

Those two fix a number that decides the whole model. A rotating superfluid
carries angular momentum as an array of quantized vortices. **How far apart
are those vortices at solar-system rotation rates?** If the spacing is
planetary (~1 AU), the strong reading lives — planets pin to discrete
vortex cores and the framework could claim planetary *spacing* (a
Titius–Bode-type result). If the spacing is tiny, only the weak reading
lives — the array is an effectively continuous coherent *plane*, which
pins matter into a plane (coplanarity) but says nothing about spacing.

## Method

A superfluid cannot rotate rigidly (irrotational flow v = (ℏ/m)∇φ); it
nucleates quantized vortices of circulation **κ = h/m**. To mimic
solid-body rotation at angular velocity Ω, Feynman's rule sets the areal
vortex density **n_v = 2Ω/κ**, so the inter-vortex spacing is

> **a_v = 1/√n_v = √(κ / 2Ω).**

Under Planck-density with a Planck-mass constituent, κ = h/m_P. The script
computes a_v for Sun-spin, Earth/Jupiter/Neptune-orbit Ω, compares against
atomic (~10⁻¹⁰ m) and planetary (1 AU) scales, then **inverts**: demanding
a_v = 1 AU, it solves for the constituent mass and — holding Planck density
— the constituent spacing s = (m/ρ_P)^{1/3}, testing whether *any*
Planck-dense assignment can reach planetary-scale vortices. Stdlib only,
CODATA-2018 constants.

## Ground truth & validation

No novel number is quoted until these pass:

| Anchor | Computed | Known | rel.err |
|---|---|---|---|
| Planck density ρ_P = m_P/l_P³ | 5.1548e96 kg/m³ | 5.155e96 | 2.9e-5 |
| Helium-4 circulation κ_He = h/m(He4) | 9.9693e-8 m²/s | 9.97e-8 (measured) | 7.1e-5 |
| Feynman density n_v at Ω=1 rad/s | 2006 /cm² | ~2000 /cm² (He-II textbook) | ~0.3% |

Both gates PASS — the circulation-quantum + Feynman machinery reproduces
the measured liquid-helium vortex physics before it is applied to the
substrate.

## Key results

Substrate circulation quantum **κ = h/m_P = 3.04e-26 m²/s** (3.3×10¹⁸ ×
smaller than helium's). Vortex spacing:

| Ω source | Ω [rad/s] | a_v |
|---|---|---|
| Sun spin (25.38 d) | 2.87e-6 | **0.73 Å** |
| Earth orbit (1 yr) | 1.99e-7 | **2.77 Å** |
| Jupiter orbit (11.86 yr) | 1.68e-8 | **9.52 Å** |
| Neptune orbit (164.8 yr) | 1.21e-9 | **3.55 nm** |

- Earth-orbit a_v ≈ **2.8 Å** — a few atomic spacings.
- Planetary spacing / a_v = **1 AU / 2.8 Å ≈ 5.4×10²⁰**.
- **Robustness inversion:** forcing a_v = 1 AU requires κ = 8.9×10¹⁵ m²/s
  → constituent mass 7.4×10⁻⁵⁰ kg → constituent spacing **2.4×10⁻⁴⁹ m ≈
  10⁻¹⁴ l_P** (sub-Planck, unphysical). No Planck-dense assignment reaches
  AU-scale vortices.

## Interpretation

**The strong reading is dead, robustly.** A Planck-dense superfluid's
vortex lattice is *denser than atomic* (ångström–nanometer) across the
entire solar-system range, ~20 orders of magnitude below planetary
spacing — and no reassignment of the constituent (mass/volume) that still
holds Planck density escapes this, because reaching AU-scale vortices
demands sub-Planck constituents. So the framework **must not** claim
planetary spacing / Titius–Bode from vortices pinning to discrete cores.

**The weak reading survives cleanly, and is in fact strengthened.** Because
the vortex array is sub-atomic, at any macroscopic scale it behaves as an
*effectively continuous* coherent planar flow. That is exactly what the
pinning picture needs: matter (gentle defects) relaxes onto the coherent
plane because off-plane costs phase-gradient energy, and phase inertia
holds it there. **Coplanarity: yes. Common orbital direction: yes (the
winding has one sign).** Planetary *spacing* is a separate phenomenon that
must come from ordinary disk dynamics (resonances, migration), not from the
substrate vortex lattice.

**What this does NOT show.** (1) It does not establish that the substrate
*is* a superfluid, or that its constituent *is* Planck-mass — those are the
exploratory lens, taken as given here. (2) Feynman/Abrikosov machinery is
nonrelativistic; a Planck-dense medium with c_φ = c wants a relativistic
condensate treatment before any spacing number carries dynamical weight —
this calc is a *scaling* result, and the ~20-order gap is far too large for
relativistic corrections to reverse. (3) It does not model the pinning
force, the relaxation timescale onto the plane, or nested/local windings
(needed because the solar plane is tilted ~60° to the galactic plane).

## Canon disposition

No `content/` change (a calculation alone does not bump the version). This
topic **gates** a proposed A360 concept file on substrate vorticity /
rotational pinning: if that file is written, it may assert coplanarity and
common orbital sense from coherent planar flow, but must **explicitly
exclude** planetary spacing from the vortex mechanism, citing this topic.
Link record ↔ concept file both ways when the file lands.

## Reproduce

```
python3 calculations/vortex-scale-check/vortex_scale_check.py
```
