---
title: "The Resonant Cavity Engine — the Beacon's shell as a falsifiable resonator"
element: rasa.domain.alignment
layer: core/framework
pillar: Device design (D360)
sources: [d360-resonant-cavity-2026-07-06]
---

# The Resonant Cavity Engine

*D360 — Alignment/Resonant Device Design. The second D360 device, and
the corpus's first document with a full pass/fail acceptance protocol.*

The Resonant Cavity Engine (Release RCEv1.0) is a **sphere ·
merkaba · dodecahedron** open-lattice harmonic filter. It is not a new
standalone engine — it **is the sacred shell of the Beacon (TX)**
([beacon-receiver.md](beacon-receiver.md) §2–3, §6) given a full build
package: *"This assembly forms the top resonant cavity of the A360
Beacon."* The parameters are identical to the beacon's one-line shell
spec — sphere R = 2.2 m, merkaba scale 1.6, dodecahedron scale 1.9,
geometric centre Z = 17.5 m — so this file is the **cross-track bridge**
where an S360 system's sub-assembly becomes a D360 device in its own
right.

It is also the strongest-specified device in the corpus: it carries
real vertex coordinates, a drive protocol, an extraction kit, and — the
part the beacon spec lacked — a **falsifiable resonance QA protocol**
(§4).

Per the **two-register rule** ([../CORPUS.md](../CORPUS.md)): the
interpretive register reads the geometry as harmonic filtering (§1–§2);
the rigorous register carries the equations, extraction, QA, and build
(§3–§5).

---

## 1. Operating principle & geometry

The three nested forms each do one job (operating anchor n = 60, D₃₆₀):

- **Sphere wireframe** — *"establishes isotropic boundary conditions and
  great-circle phase equalization"* (8 latitudes + 12 meridians; treated
  as **cosmetic / non-structural** — the structural skeleton is merkaba
  + dodeca).
- **Merkaba** (two interlocked regular tetrahedra) — *"sets 4-fold /
  6-edge phase locks and creates dual counter-rotating phase channels."*
- **Dodecahedron** (12 faces, 20 vertices) — *"introduces pentagonal
  harmonic filters that map to 36, 60, 72, 120 divisors, closing the
  resonance loop."*

**Core Law** (verbatim): *"Only harmonics that divide the cycle persist.
The lattice suppresses off-cycle modes; permitted modes couple into the
cavity as standing phase arrangements (coherent nodes at
vertices/edge midpoints)."* — the harmonic law
([harmonic-law.md](harmonic-law.md)) applied to a physical cavity.

Two production scales: **1:1** (values as given) and a **1:20 lab
model** (all linear dims × 0.05).

---

## 2. The harmonic-engine pathway *(interpretive → rigorous)*

The device runs a five-step pathway, each step coupled to one form:

```
Growth (φ) → Spiral transport (π) → Dual Fibonacci (Fₙ/Fₙ₊₁)
           → τ-sealed cycle closure → Recursive emission
```

| Step | Coupling | Physical implementation |
|---|---|---|
| **φ — golden growth** | Dodecahedron | φ-spacer jig holds pentagon planarity → favours pentagonal divisor modes (5, 10) and their closure (20). |
| **π — spiral transport** | Sphere wireframe | route sense/drive lines on log-spiral paths; 12-step azimuthal progression, Δθ = 30°, to avoid fixed node-locking. |
| **Fₙ/Fₙ₊₁ — dual encoding** | Merkaba edges | label the 12 edges with a repeated Fibonacci sequence, amplitude gates so Aₙ₊₁/Aₙ ≈ φ — "amplitude grammar for mode buildup without exciting forbidden primes." |
| **τ — cycle closure** | Spherical equalization | verify full 2π closure (< 1° cumulative phase error) across antipodal sensor pairs. |
| **Recursive emission** | Edge coils (optional) | three coil groups implement (n, 2n, 3n) triads for coherent burst extraction. |

The **Alignment-Closure ladder** runs the build/operation as phases of
the cycle: Phase 60 (φ growth / parts cut) → 120 (π transport / dual
tetra lock) → 180 (Fibonacci stabilized / pentagonal filter seated) →
240 (τ closure / spherical equalization) → 360 (recursive emission
coherent — extraction window opens).

---

## 3. Operational equations *(rigorous — the corpus math instantiated)*

- **Universal wavefunction:** `Ψ(x) = Σ_{n∈D₃₆₀} aₙ e^{inx}` — the
  Alignment Formula ([harmonic-law.md](harmonic-law.md)) as the cavity's
  mode expansion.
- **Metatron Subset Driver:** `n ∈ {2,3,4,5,6,8,10,12,20}` — the driven
  divisor set.
- **Energy storage:** `E(x) = Σ_{n∈D₃₆₀} |aₙ(x)|² h₀₀(n)` — *"only
  divisor modes store real energy"* ([resonant-energy.md](resonant-energy.md) §1).
- **Burst window:** `E_burst = |Σ_{n∈D₃₆₀} aₙ e^{iφₙ}|²` — maximised by
  aligning φₙ across the (n, 2n, 3n) triad; this is **superradiant
  extraction** ([resonant-energy.md](resonant-energy.md) §5).
- **Mode policy:** prefer anchors n = 12 or n = 10; confirm 2n and 3n
  within ±0.5% frequency tolerance and ~120° phase spacing — the
  **triadic-closure** signature {n, 2n, 3n}
  ([operator-system.md](operator-system.md) §3).

---

## 4. Extraction, drive & the QA acceptance protocol *(rigorous)*

**Retrofit extraction kit.** *Edge coils on the dodeca shell* — 3
non-adjacent pentagon rings → groups G₁ (n) / G₂ (2n) / G₃ (3n),
10–40 turns/edge of 0.3–0.6 mm litz, added mass < 2%, star return at
centre. *Piezo sensing on the sphere* — two orthogonal great-circle
strips, target SNR ≥ 20 dB at divisor peaks. *Plasma/EM visualization
(optional)* — dielectric tube ring, carrier n = 12 with 2n/3n
sidebands, strict HV/RF safety.

**Drive protocol (phase-locked).** φ amplitude ramp on tagged merkaba
edges → π phase circulation along meridians (12 × 30°) → Fibonacci edge
alternation for 8–13 cycles → τ-lock (antipodal phase error < 5°, drift
< 0.2°/cycle over 10 cycles) → emission: sequence coils G₁→G₂→G₃,
capture 5–50 ms burst windows to dummy/capacitive loads.

**Acceptance criteria (the falsifiable part the beacon spec lacked):**

| Check | Pass condition |
|---|---|
| **Divisor dominance** | non-divisor peaks ≥ 15 dB below divisor peaks across the sweep band |
| **Triad integrity** | (n, 2n, 3n) present with predicted spacing; ~120° phase separation |
| **Fibonacci conformity** | RMS error of Aₙ₊₁/Aₙ from φ ≤ 5% over an 8-cycle window |
| **Repeatability** | burst-energy coefficient of variation ≤ 10% over 20 trials |

**Mode check:** excite with a low-amplitude **acoustic sweep
(30–720 Hz)**; observe stable nodes at vertices/edge midpoints; permitted
peaks at divisors of 360 (30, 40, 45, 60, 72, 90, 120, 180, 360 *in
scaled frequency space*). Optional electrostatic check: small DC bias on
copper-taped edges; off-cycle modes should damp quickly.

---

## 5. Dimensional spec, fabrication & geometry *(rigorous)*

**From code defaults:** sphere R = 2.2 m; merkaba scale Sₘ = 1.6 →
edge Lᴹ ≈ 2.6128 m; dodeca scale S_d = 1.9 → edge Lᴰ ≈ 1.3559 m.
Keep-out L = R + max(S_d, 0.6) ≈ 4.1 m (1:1). Tolerances: 1:1 ±2.0 mm
rod length / ±0.5° angle; 1:20 ±0.3 mm / ±0.5°.

**Structure & cut lists.** Indexed vertex hubs (Tetra-hub 3 rods @ 60°;
Dodeca-hub 3–4 rods @ > 60°; laser-engraved IDs A0–A3, B0–B3, D0–D19).
Merkaba: 12 edges (6 per tetra × 2) to Lᴹ. Dodecahedron: 30 edges to Lᴰ.
Matte finish inside the cavity (suppress stray specular/optical modes).
BOM material paths: **A** lightweight (Ø25–32 mm carbon-fibre tube +
printed PETG/ASA nodes), **B** transparent (acrylic rod + polycarbonate
hubs), **C** metallic (Ø19–25 mm 6061-T6 aluminium + water-jet nodes).

**Geometry data** (centred at Z = 0; add +17.5 m for the Beacon stack):

- *Merkaba* — Tetra A vertices at (±0.9238, …) permutations; Tetra B = −A;
  edge Lᴹ ≈ 2.612789 m. (Self-consistent: 0.9238·√3 = 1.60 = Sₘ;
  2·0.9238·√2 = 2.6128 = Lᴹ.)
- *Dodecahedron* — 20 vertices on the standard golden-ratio coordinate
  set {(±1,±1,±1), (0, ±0.618, ±1.618), (±0.618, ±1.618, 0),
  (±1.618, 0, ±0.618)}; 30 edges; edge Lᴰ ≈ 1.355924 m.

Assembly is the phase-locked sequence of §2 (pre-build → merkaba →
dodeca shell → sphere wireframe → final lock & QA), with concentricity
within 1% of R and tetra dihedrals ~70.53°.

---

## 6. Design surface — what the spec leaves open

Factual design-open items (what the source specifies vs leaves
unresolved), not a verdict:

- **It is the Beacon's shell.** This blueprint details
  [beacon-receiver.md](beacon-receiver.md) §6's one-line "sacred shell";
  the two must stay dimensionally locked (R 2.2 / merkaba 1.6 /
  dodeca 1.9 / Z 17.5).
- **The frequency → n mapping is given as "scaled frequency space,"**
  not fixed to the cavity's physical dimensions in the document — so the
  divisor-dominance check's mapping from measured Hz to divisor n is not
  pinned a priori in the text.
- **The dodecahedron coordinate table and cut list differ.** The §4.2
  vertices use the unit golden-ratio set (max |coord| = φ, circumradius
  √3 ≈ 1.732 → edge 2/φ ≈ 1.236 m), while the cut list states
  Lᴰ ≈ 1.356 m (scale S_d = 1.9); the coordinates are unscaled relative
  to the cut list by ≈ 1.9/√3 ≈ 1.097. The merkaba table, by contrast,
  is self-consistent (§5).
- **Drive medium vs extraction medium.** The engine is declared
  media-agnostic (acoustic/EM/piezo/plasma); the mode-check drive is
  acoustic (30–720 Hz) while the extraction kit is EM edge coils —
  the source does not pin one end-to-end drive→extraction chain.
- **Emission is framed as extraction;** the document does not state an
  energy budget (drive-stored vs generated).
- RF/HV/plasma options carry explicit safety gating.

---

## Synthesis

The Resonant Cavity Engine is the corpus's second **D360 device** and
its most fully specified — the Beacon's **sacred shell**
([beacon-receiver.md](beacon-receiver.md)) lifted into a standalone,
buildable, *testable* resonator. In the interpretive register it is the
sphere/merkaba/dodeca harmonic filter running the φ→π→Fibonacci→τ→emission
pathway ([sacred-geometry.md](sacred-geometry.md),
[spirals-vortices.md](spirals-vortices.md)); in the rigorous register it
instantiates the corpus math directly — Ψ(x) the Alignment Formula, the
(n, 2n, 3n) triads triadic closure, E_burst superradiant extraction
([harmonic-law.md](harmonic-law.md),
[operator-system.md](operator-system.md),
[resonant-energy.md](resonant-energy.md)) — and, uniquely so far,
carries a **pass/fail QA protocol** (divisor dominance, triad integrity,
Fibonacci conformity, repeatability). It sits beside
[harmonic-resonant-engine.md](harmonic-resonant-engine.md) as the second
device in the D360 layer, and back-links into the S360 beacon it forms
the crown of. Both registers are the device; the D360 track holds them
together.
