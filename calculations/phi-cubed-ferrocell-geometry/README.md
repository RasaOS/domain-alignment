---
topic: phi-cubed-ferrocell-geometry
title: "Is the ferrocell’s pattern an intrinsic φ³/pentagon geometry, or a polarization-optics artifact?"
question: "Wheeler (ledger C4/E1) reads the ferrocell rosette as φ³ "field incommensurability" (5+φ⁻³=5.236, a regular pentagon). Is the pattern intrinsic φ geometry, or set by crossed-polarizer optics?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [phi_cubed_ferrocell_geometry.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["5+φ⁻³ = φ³+1 = 5.236068 exact (φ³−φ⁻³=4)", "ferrocell = crossed-polarizer magneto-optic cell; Malus I∝sin²(2(α−α_pol))", "dipole brushes are 2/4-fold and track polarizer angle, not 5-fold"]
verdict: "φ identity true; pentagon is an optics artifact. 5+φ⁻³=φ³+1=5.236 is exact, but the ferrocell rosette is a Malus’s-law polarization caustic (I∝sin²(2(α−α_pol))) with 2/4-fold brushes that track the polarizer angle — the pentagon is a hand overlay, not intrinsic field geometry."
canon: ["content/reference/external/wheeler/CLAIMS.md (C4/E1)"]
register: rigorous (closed-form / measured-value gated) — external-source test
---

# Is the ferrocell’s pattern an intrinsic φ³/pentagon geometry, or a polarization-optics artifact?

## Question

Wheeler (ledger C4/E1) reads the ferrocell "rosette" as evidence of φ³
**field incommensurability**: he points at the identity 5 + φ⁻³ = 5.236 and
overlays a regular pentagon on the light pattern, calling the 5-fold symmetry
an intrinsic property of the magnetic field. Two questions, cleanly separable:
(1) is the φ arithmetic even correct, and (2) does the ferrocell image actually
carry an intrinsic pentagon, or is its geometry set by the viewing optics?

## Method

Two independent checks, no external libraries:

1. **The φ³ identity.** Compute φ³, φ⁻³, 5 + φ⁻³, and φ³ + 1 from the given
   φ, and confirm the closed-form algebra (φ² = φ+1 ⟹ φ³ = 2φ+1, φ⁻³ = 2φ−3,
   so φ³ − φ⁻³ = 4 and 5 + φ⁻³ = φ³ + 1 = 2φ+2 exactly).

2. **The ferrocell brush model.** A ferrocell is a magneto-optic cell viewed
   between **crossed polarizers**; the field sets a local optic-axis angle
   α, and the transmitted isogyre intensity follows Malus’s law
   I ∝ sin²(2(α−α_pol)). Model the field direction around the sample for two
   cases — a **radial** pole-face field (α = θ) and an in-plane **dipole**
   (α from the dipole field components) — then (a) locate/count the dark
   brushes, (b) rotate the polarizer α_pol and check whether the pattern
   rotates with it, and (c) test the pattern’s rotational symmetry for a
   72° (pentagon / 5-fold) period versus the 90° (4-fold) period optics
   predicts.

## Ground truth & validation

- **Arithmetic (given):** 5 + φ⁻³ = φ³ + 1 = 5.236068, exact because
  φ³ − φ⁻³ = 4. Reproduced to |lhs−rhs| ≈ 4×10⁻¹⁰ and within 2×10⁻⁸ of the
  target (residual is only the 10-digit truncation of φ). **PASS.**
- **Optics (known):** Malus extinction — the model goes fully dark
  (I = 0) when the field aligns with a polarizer and bright (I = 1) at 45°,
  reproducing the textbook crossed-polarizer response used to validate the
  brush model before interpreting it.

## Key results

| Check | Result |
|-------|--------|
| φ³ − φ⁻³ | 4.000000 (exact identity) |
| 5 + φ⁻³ vs φ³ + 1 | 5.236068 = 5.236068 (|Δ| ≈ 4e-10) |
| Malus extinction / bright | I(aligned)=0, I(45°)=1 (model valid) |
| Radial field, brush count | **4** brushes at 0/90/180/270° (Maltese cross) |
| Brush spacing | **90°**, not 72° |
| Rotate polarizer +30° | every brush moves +30° (pattern tracks polarizer) |
| Dipole field, brush count | **8** brushes (even-fold, never 5) |
| I(θ) symmetry: +90° / +72° | dev ≈ 4e-15 (is a symmetry) / 0.588 (is **not**) |

## Interpretation

The two halves of the claim split apart. The **arithmetic is genuinely true**:
5 + φ⁻³ = φ³ + 1 = 5.236 is an exact golden-ratio identity, so nothing is
wrong with Wheeler’s number. But the number is not what the *image* shows. The
ferrocell rosette is a **polarization caustic**: the dark brushes sit wherever
the field aligns with (or lies perpendicular to) a polarizer axis, which is a
4-fold condition — a radial field yields the classic 4-brush Maltese cross at
90° spacing, and even a dipole yields 8, always even-fold, never 5. Decisively,
**rotating the polarizers rotates the whole pattern**: a feature that moves when
you turn the analyzer belongs to the optics, not to an intrinsic geometry of the
field. And the pattern has exact 90°/180° symmetry but no 72° symmetry, so it
cannot *be* a regular pentagon. The pentagon in Wheeler’s image is a hand
overlay drawn onto a Malus caustic; the true 5.236 identity is not evidenced by
it.

**What this does NOT show:** it does not claim φ is absent from nature, nor that
the 5.236 identity is false (it is exact), nor that ferrocells show nothing
real — they beautifully image real in-plane field structure. It shows only that
*this specific inference* — "the rosette proves an intrinsic φ³/pentagon field
geometry" — does not follow: the pattern’s symmetry is fixed by the crossed
polarizers, not by φ. The model is a minimal Malus/dipole caricature, not a full
Jones-matrix simulation with finite retardance, so exact brush widths and
intensities are illustrative; the symmetry count and the polarizer-tracking
result are the load-bearing conclusions and are model-independent.

## Canon disposition

No CKR-canon change. This is a third-party (Ken Wheeler) claim test; it feeds
the Wheeler claims ledger row C4/E1
(`content/reference/external/wheeler/CLAIMS.md`), not the Alignment corpus. The
φ identity is confirmed as arithmetic; the physical/geometric inference is
marked unsupported (optics artifact). Nothing here touches the Alignment
selection-rule / harmonic canon.

## Reproduce

```
cd calculations/phi-cubed-ferrocell-geometry
python3 phi_cubed_ferrocell_geometry.py     # prints tests, asserts the GATE, prints VERDICT
```

Pure Python 3 standard library (`math` only) — no numpy/scipy, no file I/O, no
arguments. Exit 0 with "all GATE assertions PASSED" is the pass signal; the
captured run is `run-2026-07-27.txt`.
