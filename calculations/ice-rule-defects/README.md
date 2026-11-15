---
topic: ice-rule-defects
title: "Are ice-rule violations conserved, mobile point charges?"
question: "In the ice-rule proton network, do violations of the 2-in / 2-out rule behave as exactly conserved, quantized charges that move and separate freely — and how does a single point defect carrying conserved charge sit against Law 9 (only linked defects carry conserved charge)?"
date: 2026-11-15
logged: 2026-11-15
session: claude/ice-rules-lab
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.27.1 (run) — no canon bump; Law 9 scope question surfaced for author ruling"
scripts: [ice_rule_defects.py]
runs: [run-2026-11-15.txt]
requires: [python3, numpy]
ground-truth: ["charge identity Σ_v Q_v = 0 and Gauss law Σ_R Q = (in − out)/2 — exact on 500 random non-ice configurations × random regions, square 12×12 and diamond 3×3×3 (0 violations)", "worm sampler vs exact enumeration of every pair weight W(t,h) on a 4×4 square torus and a 16-molecule diamond box: total-variation 0.0082 / 0.0084 over 2×10⁶ visits; closed states vs the exact ice ensemble: TV 0.0017 / 0.0032", "Coulomb-phase theory (literature: Henley 2010; Castelnovo, Moessner & Sondhi 2008) — entropic 1/r interaction in 3D (deconfined), logarithmic in 2D — used as the expectation for §6, not as an exact anchor"]
verdict: "Yes. An ice-rule violation is an exactly conserved, integer point charge (Q = n_in − 2, Gauss law exact). It is created only as a +1/−1 pair by a single proton hop, and moves by further hops that leave an invisible ice-rule-respecting string behind it. In 3D cubic ice the pair separates freely: its weight levels off (G/G_nn 0.757 → 0.731 from 4.1 to 7.5 nn, a Coulomb 1/r form fits best) — deconfined. In 2D square ice it keeps falling (0.639 → 0.527 over the same range; a power law fits best). Against Law 9: a single, unlinked point defect carries conserved charge here, so Law 9 holds only if read as being about loop defects, or if 'linked' includes linking with a measuring surface — surfaced to the author."
canon: ["content/framework/alignment-laws.md Law 9 (Protected Closure — scope question raised, not changed) + Law 6 (matter = quantized defect)", "calculations/protected-closure (Law 9's evidence base: Hopf linking of loops)", "calculations/ice-residual-entropy (companion: the counting half)", "calculations/triadic-simplex (cyclic frustration)", "content/PHILOSOPHY.md ('Matter is the memory of gentle defects')"]
register: "rigorous (identities + sampler validation) · exploratory (2D exponent η)"
---

# Are ice-rule violations conserved, mobile point charges?

## Question

Raised in conversation (2026-11-15). Ice obeys a local rule: two protons
near each oxygen. Breaking it creates **defects**. In water ice these are
the ionic defects H₃O⁺ (three protons near one oxygen) and OH⁻ (one). In
"spin ice", the magnetic twin of water ice, the same rule-breaking objects
behave as **emergent magnetic monopoles** (Castelnovo, Moessner & Sondhi
2008, observed in 2009). The corpus holds that matter is quantized defect
(Law 6) and that only *linked* defects carry conserved charge (Law 9). CKR
asked for the ice-rule thread to be logged. This topic asks: **are
ice-rule defects conserved, mobile charges, and what does that say about
Law 9?** The counting half is
[ice-residual-entropy](../ice-residual-entropy/README.md).

## Method

Same arrow model as the companion topic: one proton per bond, near one
end. The charge of a vertex is **Q_v = n_in(v) − 2**, so the ice rule is
Q = 0 everywhere. Lattices are square ice (2D torus) and cubic ice Ic
(diamond lattice, periodic conventional cells, coordinates in a/4). The
diamond bond graph is identical to nearest-neighbour spin ice: diamond
bonds are pyrochlore sites.

1. **Identities.** For 500 random *non-ice* configurations and random
   vertex regions, check Σ_v Q_v = 0 and Gauss's law Σ_{v∈R} Q_v =
   (in − out)/2 over the bonds crossing R's boundary.
2. **Pair creation.** Starting from equilibrated ice, flip one bond 1000
   times and check that exactly a +1/−1 pair appears on its two ends.
3. **Worm sampler.** Open a pair by flipping one of the tail's two
   incoming bonds. The +1 head then hops by flipping one of its 3 incoming
   bonds, chosen uniformly, until it lands on the −1 tail. This move is
   symmetric, so every open state (configuration, tail, head) is visited
   with equal weight. The head–tail histogram therefore measures the pair
   weight **W(t, h)**, the number of configurations with the pair at
   (t, h).
4. **Gauss surfaces.** On a 6×6×6 diamond box, hold a pair open about 4.4
   nearest-neighbour distances apart. Measure the enclosed charge and the
   boundary flux on spheres of growing radius around the head.
5. **Deconfinement.** Compute G(r) = W averaged over pairs at separation
   r, normalized to the nearest-neighbour value. Lattices: a 48×48 square
   torus and an 8×8×8 diamond box (4096 molecules), each with 2.4×10⁷ head
   visits. Fit ln G = ln G_∞ + A/r (3D Coulomb) and ln G = c − η ln r
   (2D logarithmic / power law) over 2 nn ≤ r ≤ 0.8 × half-box.

No selection projector is used anywhere.

## Ground truth & validation

- **Identities are exact.** Zero violations of Σ Q = 0 and of Gauss's
  law, on both lattices, for arbitrary non-ice configurations.
- **The sampler reproduces exact enumeration.** On a 4×4 square torus
  (2970 ice states, 363456 pair configurations) and a 16-molecule diamond
  box (3618 ice states, 395200 pair configurations), every pair weight
  W(t, h) was enumerated exactly. The worm's head–tail distribution
  matches with total-variation distance 0.0082 and 0.0084 (2×10⁶ visits;
  largest per-pair deviation 7.8% and 6.8%, consistent with counting
  noise). Closed states match the exact ice ensemble with TV 0.0017 and
  0.0032. Exactly two defects, at head and tail, were asserted every 97
  steps through the first 50 worms.
- The §6 comparison uses Coulomb-phase theory as the **expected form**
  only. No exact large-lattice anchor was computed, so the fitted
  constants (G_∞, A, η) are measurements, and **η is exploratory**.

## Key results

| Check | Result |
|---|---|
| Σ Q = 0, Gauss law (arbitrary configs) | exact, 0 violations |
| One bond flip from ice | exactly one +1 and one −1, 1000/1000 |
| Pair at 4.43 nn, spheres around the head | enclosed charge = boundary flux = **+1** for every sphere that excludes the tail; **0** once it encloses both |
| Mean worm length (3D / 2D) | 2465 / 838 hops |

**Pair weight G(r)/G(nn):**

| r (nn) | 2D square ice | 3D cubic ice |
|---|---|---|
| ≈ 4.1 | 0.6385 | 0.7567 |
| ≈ 7.5 | 0.5272 (r = 7.62) | 0.7312 (r = 7.48) |
| largest shown | 0.4010 (r = 23.7) | 0.7319 (r = 8.64) |
| best fit | power law, rms 0.0136 (vs 1/r 0.0408), η = 0.291 | Coulomb 1/r, rms 0.0036 (vs power 0.0047), G_∞/G_nn = 0.703 |

## Interpretation

**What the numbers show.**
- **The charge is conserved and quantized, and it is a boundary
  property.** Q is an integer at each vertex. The total is zero for every
  configuration, and the charge inside any region is fixed by the arrows
  crossing its surface. No rearrangement inside the region can change it.
  Charge can only leave by crossing the surface, so a defect cannot simply
  vanish.
- **Charges are born in pairs and annihilate only by meeting.** One proton
  hop makes a +1/−1 pair. Further hops move the +1 and leave behind a
  string of flipped bonds that still obeys the ice rule everywhere, so the
  string is invisible. It is the lattice analogue of a Dirac string.
- **In 3D the pair comes apart.** The pair weight levels off with
  distance: it falls only 3.4% between 4.1 and 7.5 nn, and a Coulomb 1/r
  approach to a finite G_∞ fits best. Pulling the pair apart costs no
  energy and only a bounded entropy, so the charges are **free**. This is
  the Coulomb phase, the same mathematics as spin-ice monopoles.
- **In 2D they stay entropically bound.** Over the same range the weight
  falls 17% and keeps falling (power law, η ≈ 0.29), a logarithmic
  attraction. Freedom is a 3D property.

**Against Law 9 (Protected Closure).** Law 9 says only linked
(dyadic-or-higher) closures carry conserved topological charge, and that
a single unlinked loop has Q_top = 0. The ice defect is not a loop. It is
a **single point that carries a conserved integer charge with nothing
linked to it**. Two readings:
1. **Law 9 is about loop/line defects and Hopf-type charge.** Then ice's
   point charges are a different kind of protection (Gauss, not Hopf) and
   sit outside its scope. No conflict, but the law's wording "only linked
   defects carry conserved charge" is broader than that.
2. **"Linked" includes the probe.** A point charge is detected by a
   closed surface around it. In 3D, a closed surface and a pair of points
   have a well-defined linking number: ±1 when the surface separates them,
   0 when it doesn't. Step 4 of the method shows the measured charge is
   exactly that: +1 while the sphere separates head from tail, 0 once it
   encloses both. On this reading, Hopf charge (loop links loop) and Gauss
   charge (point pair links surface) are both linking numbers, and Law 9
   generalizes instead of breaking. The linked object is then the **pair**,
   which echoes "persistence begins at the dyad": the charges are always
   born as a pair.

Choosing between these, or rewording Law 9, is a canon decision and is
**surfaced to the author, not made here**.

**What they do not show.**
- Real ice also has **Bjerrum defects** (a bond with zero or two
  protons), which the one-proton-per-bond model excludes. Ionic defects in
  real ice also carry real electric charge and energy costs, and this
  pure-entropy model has neither.
- The 3D fit range is short (half-box 9.2 nn), so the 1/r form is favoured
  but not pinned. Periodic boxes flatten G near the half-box. The 2D η is
  likely biased low by the same flattening.
- Nothing here derives the ice rule or these charges from substrate
  principles. They are standard lattice statistical mechanics,
  reproduced.

## Canon disposition

**None changed. No version bump.** One question is open for the author:
the **Law 9 scope**. Should Law 9 be restricted to loop defects
(reading 1), or generalized to "charge = linking with a probe, Hopf and
Gauss alike" (reading 2)? If reading 2 is adopted, this topic and
[protected-closure](../protected-closure/README.md) would be its joint
evidence base, through the ingestion protocol (alignment-laws.md Law 9,
EQUATIONS.md §V row, CHANGELOG, minor bump).

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/ice-rule-defects/ice_rule_defects.py
```

Seeded (`SEED = 20261115`), about 25 s on an Apple M4. The `ICE_SCALE`
environment variable multiplies step counts for smoke tests only; the
logged run uses the default of 1.
