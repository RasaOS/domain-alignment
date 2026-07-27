---
topic: mackay-nested-shells
title: "The 'nested resonant cavity / phased array' made real: Mackay φ-shells (grows by scale, not primes)"
question: "CKR's brainstorm (from the E360/D360 phase-array docs): is the substrate a nested resonance cavity / phased array? Make the nested-shell intuition concrete and honest — what is it really, and how does it grow?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
version-context: "v0.24.0 (run) — brainstorm thread B (E360/D360 phase-array docs peek); adversarially verified (wf_3c05513f-5fe / task w0v6wncub); candidate canon input flagged (not applied)"
status: complete
scripts: [mackay_nested_shells.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth: ["Mackay icosahedral shell counts 10k²+2 → cumulative magic numbers 1,13,55,147,309,561 (observed; but SHARED by Lennard-Jones rare-gas & metal clusters — test packing, not quasiperiodicity)", "icosahedron 12 vertices, each 5-fold ({2,3,5})", "smallest INTEGER self-similarity of the primitive icosahedral quasilattice is ×φ³ (φ,φ² give half-integer maps; φ³∈GL(6,ℤ), det −1)", "cut-and-project model set fills flat 3-space: measured N(<R) log-log slope ≈ 3", "first icosahedral anisotropy is ℓ=6 → near-isotropic band gap"]
verdict: "The 'nested resonant cavity' is a REAL structure — the MACKAY (pseudo-Mackay) icosahedral cluster (magic numbers 1,13,55,147,309,561), the cluster type of real i-QCs Al-Pd-Mn (pseudo-Mackay) / Al-Cu-Fe (Mackay). A quasicrystal's diffraction is governed by the SAME coherent-interference / higher-D-projection mathematics as a phased array (an analogy on the math, not a literal object-identity). The nesting grows by SCALE, not primes: every shell is {2,3,5}; the INFINITE tiling self-similates by ×φ³ (integer inflation), the physical form of the φⁿΛ chain — and you do NOT climb 5→7 by nesting (thread A). Two honest growth directions: φ-SCALE (Mackay superclusters) and DIMENSION (the 6-D superspace, whose internal directions ARE the phason space). Fills flat 3-space (measured slope ≈3) and is near-isotropic (ℓ=6). The real, buildable version of the docs' 'harmonic phase array' is an icosahedral-quasicrystalline resonator array with a near-isotropic band gap (photonic/phononic quasicrystal — real, fabricated). CALIBRATION (verifier): (i) the sequence is MACKAY, NOT Bergman/Tsai (different families, different shell counts, different alloys); (ii) magic numbers are NON-discriminating — rare-gas packings share them, so they test SHELL PACKING not quasiperiodicity; the discriminating signature is τ(φ)-scaled 6-integer-indexed BRAGG diffraction with phason-broadened peaks; (iii) two growth modes kept distinct (Mackay shells linear in k; φ³ = the infinite tiling's self-similarity). Drop the docs' free-energy / zero-point / water-memory / D₃₆₀-divisor layer."
canon: ["brainstorm from E360/D360 phase-array docs (peek, not ingested)", "calculations/hyperbolic-237-curvature (thread A — can't climb to 7)", "calculations/six-d-embedding-icosahedral (the 6-D superspace / cut-and-project)", "calculations/quasicrystal-recovery-and-contact (the φⁿΛ chain; phason space)", "calculations/phason-elasticity-and-dynamics (ℓ=6 isotropy; the phason)", "adversarial verification wf_3c05513f-5fe / task w0v6wncub"]
register: rigorous (Mackay magic numbers + φ³ integer inflation + measured flat-space density slope, all verified/recomputed); adversarially verified — CKR-canon-relevant
---

# The nested resonant cavity, made real: Mackay φ-shells

## Question

The E360/D360 "phase array" docs describe a nested-Platonic-shells "resonant
cavity / phased array." Ignoring the metaphysics, what is that *really*, and how
does it grow?

## Key results

- **It's the Mackay icosahedral cluster** — concentric shells with the observed
  magic numbers **1, 13, 55, 147, 309, 561** (10k²+2 per shell), the cluster
  type of real i-QCs (Al-Pd-Mn, Al-Cu-Fe). Every shell is {2,3,5}.
- **The nesting grows by scale, not primes.** The infinite tiling self-similates
  by **×φ³** (the smallest integer inflation ∈ GL(6,ℤ); φ, φ² give only
  half-integer maps). Physical form of the φⁿΛ chain.
- **It fills flat 3-space** — measured on the actual cut-and-project set:
  N(<R) log-log slope **≈ 3** (contrast thread A's exponential hyperbolic
  growth). Near-isotropic (ℓ=6).

## Interpretation

The "nested resonant cavity" intuition is real — and it's the quasicrystal's own
Mackay/Bergman-supercluster hierarchy. But it grows by **φ-scale** (same {2,3,5}
shell, bigger by φ³) and by **dimension** (the 6-D superspace, whose internal
directions *are* the phason space) — **never by adding primes** (thread A: 5→7
is a curvature jump, not a nesting). The real, buildable version of the docs'
"harmonic phase array" is an **icosahedral-quasicrystalline resonator array**
with a near-isotropic band gap (a real, fabricated photonic/phononic
quasicrystal). Drop the docs' free-energy / zero-point / water-memory /
D₃₆₀-divisor layer — the last is what this session superseded.

### Calibration (verifier)

- **Mackay, not Bergman/Tsai.** The 10k²+2 sequence is the Mackay
  (pseudo-Mackay) sequence. Bergman (1-12-20-12) and Tsai (~66-atom) clusters
  are *different* families with different shell counts in different alloys
  (Al-Mg-Zn, Cd-Yb).
- **Magic numbers don't prove quasiperiodicity.** They're shared by
  Lennard-Jones rare-gas clusters (Xe, Ar) that are ordinary packings — so they
  test *icosahedral shell packing*, not quasicrystallinity. The discriminating
  observable is **τ-scaled, 6-integer-indexed Bragg diffraction with
  phason-broadened peaks**.
- **Two growth modes, kept distinct:** a single Mackay cluster grows *linearly*
  in shell index k (the magic numbers); the *whole tiling* self-similates by
  ×φ³. The Mackay shell-nesting itself does not "step by φ³."
- "A quasicrystal IS a phased array" softened to a **mathematical analogy**
  (coherent-interference / projection), not an object-identity. "Isotropic band
  gap" is leading-order (ℓ=6 anisotropy present).

## Canon disposition — candidate input (author ruling; not applied)

The nested-cavity intuition is real and maps onto Mackay φ-superclusters; the
substrate grows by φ-scale and by dimension, not by primes. The buildable device
is an icosahedral-QC resonator array (isotropic band gap), not a free-energy
engine. Routes through the ingestion protocol; no canon changes applied.

## Reproduce

```
python3 calculations/mackay-nested-shells/mackay_nested_shells.py
```
