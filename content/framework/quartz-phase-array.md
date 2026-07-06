---
title: "The Quartz Phase Array Engine — the Full Platonic Array"
element: rasa.domain.alignment
layer: core/framework
pillar: Device design (D360)
sources: [quartz-phase-array-2026-07-06]
---

# The Quartz Phase Array Engine

*D360 — Alignment/Resonant Device Design. The third D360 device, and the
first to carry an explicit energy-output circuit.*

The **Metatron Cube Quartz Phase Array Engine (Full Platonic Array)** is
the synthesis of the two prior D360 devices: it scales the single quartz
core of the [Harmonic Resonant Engine](harmonic-resonant-engine.md)
(Stage B) into a **6–12-rod quartz phase array** seated at the vertices
of the nested Platonic solids ([resonant-cavity.md](resonant-cavity.md)),
wraps the array in a toroidal shell, and terminates it in a **passive
power-harvesting circuit** ending at a 5 V USB port. It is the most
product-shaped device in the corpus — a costed BOM ($600–900) and a
named output (trickle-charge / USB).

Per the **two-register rule** ([../CORPUS.md](../CORPUS.md)): the
interpretive register reads the Platonic array as the harmonic grammar
(§2); the rigorous register carries the array, the circuit, and the
build (§1, §3). Where the document makes an energy claim it is recorded
as the source's, and the input side of that claim is logged in the
design surface (§4).

---

## 1. The quartz phase array & output circuit *(rigorous)*

- **Cells.** 6–12 double-terminated quartz rods (10–15 cm × 2–3 cm),
  mounted at key vertices of the Platonic array (tetra / cube / octa /
  dodeca / icosa).
- **Electrodes.** Copper foil or machined copper end-caps with
  conductive epoxy; ≥ 80% surface contact for low resistance.
- **Mounting.** Acrylic cradles or nylon filament + silicone/rubber
  isolation pads (avoid stress fractures); crystal alignment ±1°.
- **Wiring.** Rods in **parallel** (maximize current, ΣI) or **series**
  (stack voltage, ΣV); braided AWG 20–24, soldered, heat-shrunk; a
  modular harness for series↔parallel reconfiguration.
- **Piezoelectric model** (as stated): each rod is a piezoelectric
  source with voltage ∝ *(d33 × F / A)* — d33 the piezo coefficient
  (given as ~2.3 pC/N), F the force from resonant stress, A the contact
  area; the array sums as ΣV (series) or ΣI (parallel).
- **Output circuit.** All rods (and the toroid, §2) terminate in a
  central junction → **Schottky diode bridge** (Vf ≤ 0.2 V) →
  **supercapacitor** (1–10 F, low ESR) → **DC-DC boost** → 5 V USB. The
  document states this *"delivers trickle-charge from accumulated
  harmonic energy,"* demonstrable with LEDs or slow USB charging.

---

## 2. The harmonic grammar of the array *(interpretive register)*

The nested Platonic solids are read as **Metatron's Cube in 3D**
([sacred-geometry.md](sacred-geometry.md)), each solid assigned a
harmonic role:

| Solid | Assigned harmonics | Stated role |
|---|---|---|
| **Tetrahedron** | n = 3, 6, 12 | triadic-closure anchor; base stability for phase-locked loops |
| **Cube** | n = 4, 8, 12 | octave stability; coherent 90° orthogonality |
| **Octahedron** | n = 8, 12 | mirror-symmetry resonance; dual-axis coherence |
| **Dodecahedron** | n = 12, 30, 60 | pentagonal filter; golden-ratio (φ) coherence amplifier |
| **Icosahedron** | n = 10, 20, 30 | high-harmonic stabilizer; uniform vertex distribution |

Each solid supports standing-wave solutions of the universal
wavefunction Ψ(x) = Σ_{n∈D₃₆₀} aₙe^{inx}
([harmonic-law.md](harmonic-law.md)); *"overlap of solids filters
noise, enforcing only divisor harmonics."* The **toroidal outer shell**
is dual-function: a **field reinforcer** (reflecting resonance inward)
and a **pickup coil** (harvesting induced current, EMF ∝ −dΦ/dt).

**Merkaba vs. Full Platonic Array** (the document's own comparison): the
merkaba (star-tetrahedron) is *"excellent for polarity and dual-spin
alignment; efficient but limited (n = 3, 6, 12)"*; the full array gives
*"superior harmonic coverage, including 60 divisors,"* the dodeca +
icosa shells adding coherence amplification — *"therefore the Full
Platonic Array is more efficient for stateless energy generation."*
(This supersedes the beacon shell's merkaba-only cavity,
[resonant-cavity.md](resonant-cavity.md), with the full five-solid set.)

---

## 3. The build *(rigorous)*

- **Frame.** Acrylic rods or aluminium tubing for edges; 3D-printed
  PETG/ASA hubs with indexed angles; build each solid separately, then
  nest concentrically (concentricity ±1 mm) onto a rigid base.
- **Toroid.** PVC tubing wrapped in copper tape or formed copper
  tubing; 10–20 turns AWG 16–20; direct copper-lead tap or a secondary
  induction loop for galvanic isolation; inline fuse / current-limiter.
- **Output.** Junction → Schottky bridge → supercap → boost → USB
  (§1); resin-fill option for vibration damping.
- **Cost / tolerances.** $600–900 total (quartz $200–400, frame $200,
  toroid $100, rectifier $50); crystal alignment ±1°; polished
  electrode/toroid surfaces for minimal resistance; epoxy/nylon/printed
  mounts to avoid quartz stress fractures.

---

## 4. Design surface — what the spec leaves open

Factual design-open items (what the source specifies vs leaves
unresolved), not a verdict:

- **No energy input or drive source is specified.** The document names
  no mechanical, acoustic, or electrical excitation of the crystals
  (F is "force from resonant stress," with the stress source
  unspecified), yet the output circuit is claimed to deliver
  **continuous** trickle-charge (USB) output. The input side of the
  energy claim is the open item.
- **The toroid is specified as a magnetic pickup coil** (EMF ∝ −dΦ/dt)
  harvesting the crystal-array oscillations; the piezo cells are
  specified with electrode (charge) pickup — the two pickup mechanisms
  are both present without a stated single output chain.
- **The per-solid harmonic assignments** (tetra 3/6/12, cube 4/8/12,
  etc.) are asserted geometry→harmonic mappings without derivation.
- **Relationship to the sibling devices.** This is the
  [Harmonic Resonant Engine](harmonic-resonant-engine.md)'s single
  quartz core (Stage B) scaled to a 6–12-cell array, seated in the
  Platonic set of [resonant-cavity.md](resonant-cavity.md); the three
  should stay consistent on crystal mounting and geometry.

---

## Synthesis

The Quartz Phase Array Engine is the corpus's third **D360 device** and
its most product-shaped — the quartz-core idea of the Harmonic Resonant
Engine matured into a multi-cell **phase array**
([vocabulary](../vocabulary.md) → *phase array*) on the full Platonic
set, wrapped in a toroid and wired to a standard energy-harvesting
circuit (Schottky bridge → supercap → boost → USB). In the interpretive
register it is Metatron's Cube in 3D, each solid a harmonic filter on
the divisor set ([sacred-geometry.md](sacred-geometry.md),
[harmonic-law.md](harmonic-law.md)); in the rigorous register it is a
costed piezoelectric array whose **output circuit is complete but whose
input/drive source is unspecified** (§4). It carries the corpus toward
the **E360** (resonant energy) track — energy extraction as a device
concern — while remaining, as built, a D360 device. It sits beside
[harmonic-resonant-engine.md](harmonic-resonant-engine.md) and
[resonant-cavity.md](resonant-cavity.md) as the third and most
integrated device in the layer.
