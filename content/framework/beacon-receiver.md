---
title: "The Harmonic Beacon / Receiver — the first S360 system"
element: rasa.domain.alignment
layer: core/framework
pillar: System design (S360)
sources: [s360-beacon-receiver-2025-09-09]
---

# The Harmonic Beacon / Receiver

*S360 — Alignment/Resonant System Design. The first system-design
document in the corpus.*

The corpus's tracks run A360 (theory) · B360 (math) · D360 (devices) ·
**S360 (systems)** · E360 (energy) · R360 (language). Where D360 is a
single resonator, **S360 is a system built from devices — a network, a
grid, a closed loop** ([../CORPUS.md](../CORPUS.md)). This file opens
the S360 layer with its first arrival: a **two-node system** — a
harmonic **Beacon (TX)** and a **Receiver (RX)** — specified as
buildable hardware.

The source is an Engineering Requirements Specification (ERS), v2.0
hardware draft. It states its purpose plainly:

> A physical demonstration system for **harmonic resonance studies and
> alignment experiments** — a Wardenclyffe-style harmonic Beacon (TX)
> and a Receiver node (RX) as physical hardware devices, built to
> specification.

Per the corpus's **two-register rule** ([../CORPUS.md](../CORPUS.md)),
this file carries the system in both registers and keeps them separate:
the **interpretive register** reads the geometry as harmonic grammar
(§2); the **rigorous register** carries the engineering specification
(§3–§6) and the source's own Link-Calculator characterization of the
TX→RX link (§6). Neither flattens into the other.

---

## 1. The system

Two masted nodes on a shared ground, sited **20 m apart** (3D range
≈ 24.41 m accounting for the height difference):

- **TX — the Beacon.** An 18 m vertical mast carrying a helical copper
  conductor, a truncated-cone antenna, a **crown ring of 12 toroidal
  elements**, a sacred-geometry framework at the top (wireframe sphere +
  merkaba + dodecahedron), a mid-mast **context torus**, a subterranean
  cavity, and a 12-radial grounding system. The lineage is named
  explicitly: *Wardenclyffe.*
- **RX — the Receiver.** A 3 m mast with a shorter helix, a **crowned
  top loop antenna** (12 toroids on the loop), a weatherproof load
  enclosure for experimental circuits, a 12-radial ground plane, and
  alignment markers.

The system is specified to be *fabricated and verified as a physical
structure*. **RF energization is out of scope** in this revision (§1,
§12) — the ERS builds the resonant body; driving it is a separately
specified, separately compliant step.

---

## 2. The harmonic grammar of the geometry *(interpretive register)*

Read on the theory's own terms, the structure is the harmonic law made
architectural — the "universal engineering manual of harmonic filters"
([sacred-geometry.md](sacred-geometry.md),
[civilization-grid.md](civilization-grid.md) §1–2) instantiated at the
scale of a tower. The design numbers are divisor-structure made
physical:

- **The 12-fold crown.** Both nodes carry a **crown of 12 toroids**
  (TX on a 1.4 m circle; RX on the top-loop circumference). Twelve is a
  divisor of 360 (360/12 = 30° spacing); the crown is a
  twelve-element **phase array** ([vocabulary](../vocabulary.md) →
  *phase array*), the resonant-node ring of
  [civilization-grid.md](civilization-grid.md) rendered in copper.
- **The helix as spiral.** The continuous copper helix (TX: 12 turns,
  0.115 m radius, 1.40 m pitch/turn, pitch angle α_h ≈ 62.7°; RX: 5
  turns, 0.075 m radius) is the substrate's universal form — the
  **spiral/vortex** ([spirals-vortices.md](spirals-vortices.md)) — wound
  as a slow-wave conductor up the mast. Twelve turns echoes the
  twelve-fold crown.
- **The sacred shell.** At z ≈ 17.5 m sits a wireframe sphere
  (R = 2.2 m) carrying a rigid-rod **merkaba** (star tetrahedron, scale
  1.6) and a **dodecahedron** (scale 1.9) — two entries straight out of
  the sacred-geometry grammar (Merkaba / stella octangula; the Platonic
  set) ([sacred-geometry.md](sacred-geometry.md) §3). In the theory
  these are **geometric cavities / Platonic resonators** — harmonic
  filters that "only pass divisor-based modes"
  ([vocabulary](../vocabulary.md) → *geometric cavity*). This shell has
  its own full D360 build package — coordinates, drive protocol, and a
  falsifiable QA acceptance test — in
  [resonant-cavity.md](resonant-cavity.md) (the Resonant Cavity Engine,
  Release RCEv1.0; same R = 2.2 / merkaba 1.6 / dodeca 1.9 / Z = 17.5 m).
- **The context torus.** A structural tubular ring (R = 6.0 m,
  r = 1.2 m) at mid-mast — the **torus** of the grammar (a circle
  revolved about an axis), the revolution-branch form
  ([sacred-geometry.md](sacred-geometry.md) §3–4).
- **The subterranean cavity.** An excavated, concrete-lined chamber
  (3.0 m radius, 2.0 m depth) with a **metallic mesh top** — a buried
  **geometric cavity**, the grounded resonant floor of the structure.
- **The radial ground.** Twelve radials per node (TX: 12.0 m each on a
  10 m ring; RX: 6.0 m on a 5 m ring) — a **twelve-fold ground array**,
  the divisor-12 motif repeated at the base.

In this reading the whole tower is a **harmonic beacon**: a vertical
phase array whose crown, helix, shell, torus, and buried cavity are
each a divisor-structure, meant to bring the node "into tune" with the
substrate ([harmonic-law.md](harmonic-law.md)). The recurring number is
**12** — crown, helix turns, and radials all twelve-fold.

---

## 3. TX (Beacon) — mechanical specification *(rigorous register)*

| Element | Specification |
|---|---|
| **Mast** | 18.0 m tall, 0.10 m radius steel/aluminium tube; galvanized / powder-coated. |
| **Ground ring** | R = 10.0 m; 12 radials × 12.0 m; 12 ground rods at 2.4 m depth, copper-clad steel. |
| **Hub** | Disk 0.6 m radius × 0.15 m thick; welded plate assembly. |
| **Helix** | 12 turns copper tubing, 0.115 m radius, continuous winding up the mast; ceramic / UV-polymer insulators. |
| **Cone** | Truncated-cone antenna, 2.4 m height, base R = 1.2 m, tip R = 0.25 m; ribbed aluminium sheet. |
| **Crown ring** | 12 toroids, r = 0.10 m each, on a 1.4 m-radius circle; copper/aluminium on dielectric mounts. |
| **Sacred shell** | Wireframe sphere R = 2.2 m; rigid steel-rod merkaba (scale 1.6) + dodecahedron (scale 1.9); centred at z = 17.5 m. |
| **Context torus** | Tubular ring R = 6.0 m, r = 1.2 m, at mid-mast (structural feature). |
| **Subterranean cavity** | Excavated 3.0 m radius × 2.0 m depth; concrete-lined chamber with metallic mesh top. |

---

## 4. RX (Receiver) — mechanical specification *(rigorous register)*

| Element | Specification |
|---|---|
| **Positioning** | Installed 20 m from the TX baseline. |
| **Ground ring** | R = 5.0 m; 12 radials × 6.0 m, buried 0.2 m. |
| **Hub** | Disk 0.3 m radius × 0.12 m thick. |
| **Mast** | 3.0 m height, 0.06 m radius steel/aluminium tubing. |
| **Helix** | 5 turns copper tubing, 0.075 m radius. |
| **Top loop** | Toroidal conductor R = 0.833 m, cross-section r = 0.06 m. |
| **Crown** | 12 toroids r = 0.06 m on the top-loop circumference. |
| **Load box** | Enclosure 0.45 × 0.30 × 0.25 m, weatherproof, for experimental circuits. |

---

## 5. Electrical, materials, grounding *(rigorous register)*

- **Conductors** — oxygen-free copper tubing for helices, loops, and
  crown toroids.
- **Insulators** — UV-stabilized polymer or ceramic; dielectric
  constant ≤ 6, breakdown ≥ 15 kV/cm.
- **Resistance targets** — helix DC resistance ≤ 0.5 Ω (TX), ≤ 0.2 Ω
  (RX); grounding resistance ≤ 10 Ω measured at each site.
- **Grounding** — copper-clad rods bonded to the ground ring with
  ≥ 16 mm² copper cable; radials buried ≥ 0.2 m.
- **Materials & finish** — structural steel/aluminium (galvanized /
  powder-coated); copper bare or tinned (optional clear lacquer);
  stainless A2/A4 fasteners with anti-oxidant compound; edges deburred,
  Ra ≤ 3.2 µm on accessible surfaces.
- **Structural integrity** — withstand 120 km/h wind load without
  permanent deformation; ground-rod pull test ≥ 1.5 kN; outdoor
  durability ≥ 5 years.

---

## 6. The link *(rigorous register — the Link Calculator)*

Two 3D renders accompany the spec — *"Beacon TX — Wardenclyffe"* and
*"Receiver RX-12 + Link Calculator"*. Their annotations are the
calculator's characterization of the TX→RX coupling (the `.docx` is the
source of record; the figures live inside it). Recorded as given:

| Quantity | Value (source) |
|---|---|
| Design wavelength | λ = 750.00 m (λ/4 = 187.50 m) — annotated on both renders |
| RX-calculator frequency | f = 50 000 Hz → λ = 5995.85 m |
| Helix pitch angles | α_h ≈ 62.7° · α_v ≈ 27.3° |
| Inductances | L1 = 7.34 µH · L2 = 5.44 µH |
| RX loss / quality | R2 = 0.030 Ω · Q2 = 57.5 |
| Axial ratio | A_ax = 0.858 |
| TX loop radius | a_tx = 1.200 m |
| **Coupling coefficient** | **k ≈ 0.00002** |
| **Max efficiency** | **η_max ≈ 0.00%** |
| TX drive | P_tx = 100.0 W (P_out = upper-bound × alignment) |

In the corpus's operational-energy language the link's coupling is the
**coupling coefficient κ** that *replaces* conversion efficiency η
([resonant-energy.md](resonant-energy.md) §3, §8): κ_{n→m} is the
resonance overlap of the two nodes' modes, and the **Alignment Index**
A = Σ(κ|aₙ|²)/Σ|aₙ|² is the proportion of coherent transfer (§4). The
source reports the coil coupling **k ≈ 2×10⁻⁵** and **η_max ≈ 0.00%**
for the geometry and (unfixed — see §8) frequency shown — i.e. a very
low Alignment Index for this configuration. The structures are
electrically small against the annotated wavelengths (mast 18 m vs
λ/4 = 187.5 m), which is where that coupling number comes from.

---

## 7. Requirements, verification, deliverables *(rigorous register)*

The ERS spine, condensed:

- **Functional (FR).** TX 18 m ±1%, RX 3 m ±1%; stable radial grounding
  both nodes; 12-toroid crowns; continuous-copper helices; inspection /
  maintenance access at hub and crown; ≥ 5-year outdoor durability.
- **Performance (PR).** 120 km/h wind survival; helix DC resistance
  ≤ 0.5 Ω; ≥ 12 radials per node buried ≥ 0.2 m; linear tolerance ±1%,
  angular ±0.5°.
- **Assembly.** Fabrication drawings specify welds, bolt patterns,
  insulator positions; crown elements on adjustable brackets (±5°
  alignment); helix-winding fixture for pitch accuracy; waterproof
  cavity lining; all electrical joints torqued and resistance-verified.
- **Verification & validation.** Mechanical — mast wind-load test,
  ground-rod pull ≥ 1.5 kN. Electrical — helix/loop continuity and
  resistance, grounding resistance ≤ 10 Ω per site. Dimensional —
  as-built within tolerance. *(The V&V set is mechanical / DC /
  dimensional; the system's resonant behaviour is not among the
  specified tests — see §8.)*
- **Compliance.** NEC/IEC grounding + lightning protection; guarding on
  cone, crown, elevated structures; PPE + fall protection during
  assembly; RF energization out of scope (separate compliance).
- **Deliverables.** 2D + 3D CAD build drawings; BOM (conductors,
  insulators, fasteners, coatings); fabricated TX + RX; site-install +
  foundation drawings; QA report (resistance, dimensional, load).
  Change control: material substitutions approved + logged; revision
  control on drawings/BOM; non-conformance reports for deviations.

---

## 8. Design surface — what the spec leaves open

Recorded as design-open items (what the source *specifies* vs what it
*leaves unfixed*), so a future S360 revision or a downstream session has
them in one place — not as a verdict on the system:

- **Operating frequency is not fixed in the ERS body.** §1–§14 state no
  frequency. The renders annotate two: f = 50 kHz (λ ≈ 5995.85 m) on
  the RX calculator, and λ = 750.00 m (≈ 400 kHz) as the design
  wavelength on both. For a TX/RX pair that must share a resonance, the
  operating frequency is the one parameter still to pin.
- **The resonant behaviour is unspecified and untested.** Every FR/PR
  and every §11 test is mechanical, DC, or dimensional; none set or
  verify a resonance target (f₀, Q, coupling, radiated/received level).
  The stated purpose (§1, "harmonic resonance studies") therefore has no
  requirement to verify against yet.
- **The link coupling is reported near-zero** (§6: k ≈ 2×10⁻⁵,
  η_max ≈ 0.00%) for the geometry/frequency shown — the Alignment-Index
  quantity for the system as drawn.
- **Register interaction at the crown.** The sacred-geometry metal
  (steel merkaba, dodecahedron, mesh cavity top, 12 metal toroids) is
  load-bearing in the interpretive register (§2) and simultaneously a
  set of conductors clustered around the active element in the rigorous
  register. The two registers meet here; the ERS specifies the metal
  structurally but not its electromagnetic role.

---

## Synthesis

The Harmonic Beacon/Receiver is the corpus's first **S360 system** — a
network of two nodes rather than a single D360 device. In the
interpretive register it is the harmonic law built as a tower: a
twelve-fold phase array (crown, helix, radials), a stack of geometric
cavities (merkaba, dodecahedron, buried mesh chamber), and a spiral
conductor, all sited to couple across a 20 m gap
([sacred-geometry.md](sacred-geometry.md),
[spirals-vortices.md](spirals-vortices.md),
[civilization-grid.md](civilization-grid.md)). In the rigorous register
it is a complete, buildable ERS whose link the source characterizes by
coupling κ ([resonant-energy.md](resonant-energy.md) §3) — reported here
at k ≈ 2×10⁻⁵ for the configuration drawn, with the operating frequency
and the resonance verification still open (§8). Both registers are the
system; the S360 track holds them together.
