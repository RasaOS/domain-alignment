---
topic: space-from-triple
title: "Does the divisor-circle spectral triple reconstruct space, and what is the R/360 'floor'?"
question: "Does the Alignment spectral triple's geometric sector reconstruct the circle metric (Connes distance = geodesic), and is the finest length R/360 (= 1/Λ from the registered Λ ∝ 360/R)?"
date: 2026-07-19
logged: 2026-07-19
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.20.0 (run) → motivates a possible spectral-triple 'space layer' (not ingested)"
scripts: [connes_circle.py]
runs: [run-2026-07-19.txt]
requires: [python3, numpy, scipy]
ground-truth: ["Connes' theorem: on S¹ the spectral distance equals the geodesic distance", "line element ds = D⁻¹ (Connes); D_geom = Φ̂ with Φ̂|n⟩ = n|n⟩ (spectral-triple.md §1)"]
verdict: "Partly CONFIRMED, partly a CORRECTION. Confirmed: the triple reconstructs the round circle — the Connes distance matches the geodesic to 3×10⁻⁸ (away from the antipodal cut locus); and the line-element spectrum ds = D⁻¹ = Φ̂⁻¹ has finest quantum R/360 = 0.002778 R, which equals 1/Λ from the registered Λ ∝ 360/R. Correction: R/360 is the finest LINE-ELEMENT quantum, NOT a point-to-point distance floor — the band-limited-algebra Connes distance resolves arbitrarily finely (ratio ≈ 1 down to separation 0.0008 ≪ π/N). A genuine distance-resolution floor ~π/N exists only for the operator-system (Toeplitz) truncation, which was not computed. The earlier informal phrase 'finest resolvable length R/360' is refined to 'finest line-element quantum R/360'."
canon: ["content/framework/spectral-triple.md §1 (D_geom = Φ̂), §6 (Λ ∝ 360/R)", "→ candidate 'geometry/space from the triple' section (not ingested; ds = Φ̂⁻¹ reading)"]
register: rigorous (numerical validation)
---

# Does the divisor-circle spectral triple reconstruct space, and what is the R/360 "floor"?

> **Context relabel (added 2026-07-30).** The `Λ ∝ 360/R` and finest
> line-element quantum `R/360` here are the **ℤ₃₆₀ context's** — the
> founding modulus of the divisor circle (`spectral-triple.md §6`) — **not
> a universal spatial cutoff.** A different context's circle carries its
> own top harmonic, hence its own Λ, not 360/R. Per the projector-context
> rule (`calculations/README.md`). The reconstruction result and the
> line-element-quantum correction stand unchanged.

## Question

The corpus builds the Alignment spectral triple (A, H, D) with the Dirac
operator D_geom = Φ̂, the phase operator (`spectral-triple.md §1`), but
only uses it for particle physics (the A-SM). This topic tests the
*metric* side — whether the triple reconstructs **space** — and checks a
session claim: that the line element ds = D⁻¹ = Φ̂⁻¹ makes the finest
length **R/360**, matching the registered UV cutoff **Λ ∝ 360/R** (§6).

## Method

The **Connes distance** d(p,q) = sup{ |a(p) − a(q)| : ‖[D,a]‖ ≤ 1 }. On
S¹ (radius R = 1) with D = −i d/dθ, the norm ‖[D,a]‖ = ‖a′‖_∞, so the
constraint is |a′(θ)| ≤ 1 and the distance is a supremum solved as a
**linear program**: maximize a(0) − a(t) over the mode coefficients of a
(algebra = span of the allowed harmonics), subject to |a′| ≤ 1 on a fine
grid. The function is evaluated *analytically* from its coefficients
(not on a coarse grid), so the derivative constraint is enforced
faithfully — an early coarse-grid version overshot the geodesic and was
discarded.

## Ground truth & validation

**No novel number is read until this passes.** Connes' theorem: on S¹
the spectral distance equals the geodesic distance. Verified: with a
band-limit of 120 harmonics, the LP reproduces R·Δθ at 30°, 60°, 90°,
135° to **max relative error 3×10⁻⁸** (the antipodal 180° cut locus is
excluded — the geodesic has a corner there). The method is sound.

## Key results

| Test | Result |
|---|---|
| Connes distance vs geodesic (30–135°) | match to **3×10⁻⁸** — the triple reconstructs the round circle |
| Hard distance floor? (band-limit N=24) | **none** — resolves to ratio ≈ 1.00 at separation 0.0008 ≪ π/24 |
| ds = D⁻¹ = Φ̂⁻¹ finest quantum | **R/360 = 0.002778 R** (= R/max harmonic) |
| vs registered Λ ∝ 360/R | 1/Λ ∼ R/360 = 0.002778 R — **MATCH** |

## Interpretation

Two things are true, and one earlier statement needed splitting apart:

- **The triple reconstructs space.** Connes distance = geodesic to
  1e-8. The metric side of the Alignment triple — never used in the
  corpus — works: (A, H, D) with D = Φ̂ gives back the circle.
- **R/360 is the finest line-element quantum.** ds = D⁻¹ = Φ̂⁻¹ has
  spectrum {R/n : n ∈ D₃₆₀}; its smallest value is R/360, and this
  **equals 1/Λ** for the registered Λ ∝ 360/R. The two numbers, derived
  by different routes (metric vs spectral action), agree — the
  convergence the session flagged is real, *for the line-element
  quantum.*

**The honest correction (what this topic caught):** the phrase "finest
*resolvable length* R/360" was too strong. The point-to-point Connes
distance with a band-limited **algebra** resolves *arbitrarily finely*
(ratio ≈ 1 far below π/N) — because a band-limited function can still
have local slope 1. There is **no hard distance floor** in this
formulation. A genuine distance-resolution floor ∼ π/N exists only in
the **operator-system (Toeplitz) truncation** of the circle
(D'Andrea–Lizzi–Martinetti; Connes–van Suijlekom), where *both* the
algebra and the states are truncated — an object this topic did **not**
compute. So R/360 is confirmed as the *line-element quantum* (and as
1/Λ), not as a point-distance resolution limit.

**What this does NOT show:** the operator-system distance floor (open);
and this is the S¹ geometric sector only — the full product triple and
its 4D reconstruction are untouched.

## Canon disposition

Motivates — but does **not** ingest — a candidate spectral-triple
**"geometry / space from the triple"** section: (A, H, D) reconstructs
space; ds = Φ̂⁻¹; the line-element quantum R/360 = 1/Λ. Ingestion (if
the author wants it) would state the *line-element* claim precisely and
either add the operator-system floor as a further `/calc` topic or flag
it open. No canon changed by this topic.

## Reproduce

```
pip install -r calculations/requirements.txt   # numpy + scipy
python3 calculations/space-from-triple/connes_circle.py
```
