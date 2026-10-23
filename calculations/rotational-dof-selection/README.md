---
topic: rotational-dof-selection
title: "The substrate's orientation sector — the SO(3) selection rule, the scalar-vs-vector DOF under-count, and the non-abelian residue (spin, Berry phase)"
question: "CKR's idea: 3D carries rotational DOF (SO(3)) that COMPOUND non-commutatively, and a scalar-phase framework may under-count them. Make it concrete: what is the substrate's ORIENTATIONAL selection rule, how much DOF does the scalar phase miss, and is the compounding real?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.26.0 (run). Sibling of substrate-symmetry-and-piezo (same orientation sector); follows the G,ℏ,c 'charge is the missing axis' result — the two together map the orientation-and-charge sector the scalar-phase framework under-treats."
scripts: [rotational_dof_selection.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth:
  - "SO(3) character χ_l(θ)=sin((2l+1)θ/2)/sin(θ/2); icosahedral rotation classes (size,angle): (1,0),(12,72°),(12,144°),(20,120°),(15,180°), |I|=60"
  - "icosahedral-invariant scalar harmonics: first non-trivial at l=6 (famous), l=1..5 forbidden; full I set {0,6,10,12,15,16,18,20,21,22,...}; l=15 first chiral pseudoscalar"
  - "under inversion D^l has parity (−1)^l ⇒ I_h keeps only even-l invariants of I (l=15 drops)"
  - "Clebsch–Gordan: D^l⊗D^1 = D^{l−1}⊕D^l⊕D^{l+1}"
  - "so(3): [Jx,Jy]=iJz cyclic; SU(2) double cover: spin-½ R(2π)=−𝟙, R(4π)=+𝟙; Berry phase around a loop = ½·(solid angle)"
verdict: "The orientation sector is a real, distinct, UNDER-COUNTED layer — an enrichment / gap-map, NOT a new prediction and NOT a derivation of spin or parity. All 13 gates pass. (1) IF the substrate is icosahedral (an ASSUMED, contested symmetry — in tension with the commensurate D360 'divide the cycle' law), its ORIENTATIONAL selection rule is the icosahedral-invariant harmonics l={6,10,12,15,16,18,20,21,...} (I_h: even only) — the SO(3) analog of the scalar 'divide the cycle' rule, and a DIFFERENT, richer object (NOT the divisor set of 360, NOT |I|=60 — sharing a small integer would be coincidence). First invariant l=6; first CHIRAL pseudoscalar l=15 (invariant under I, odd under inversion — a parity marker in orientation). (2) A real mode carries a polarization vector ⇒ lives in D^l⊗D^1: the orientation sector OPENS channels the scalar rule forbids (l=5 is scalar-forbidden but vector-allowed) and carries 3× the DOF per level — the concrete 'missing degrees of freedom'. (3) The compounding is real and non-abelian: so(3) doesn't commute (residual 2e-16); SO(3) is doubly connected so a 2π rotation is −𝟙 on spin-½ (spinors — spin lives in the topology of the rotational DOF); and closed-loop transport leaves a Berry-phase residue = ½·solid-angle (computed −2.003 vs Ω/2=2.003). The l=15 pseudoscalar is the natural contact point with the parity-violation thread and with the piezo result (which needs inversion-breaking) — a CONNECTION to flag, not a derivation. Reachable prize is dimensionless (the invariant l-set, the pseudoscalar, Berry solid-angles) — the only currency scale-freedom allows."
canon: ["calculations/substrate-symmetry-and-piezo (same orientation sector; icosahedral forbids linear piezo — needs the inversion-breaking this calc's l=15 pseudoscalar marks)", "calculations/ghc-dimensional-basis (charge = the missing 4th axis; together = the orientation-and-charge sector)", "calculations/cl3-signature + cl3-1-signature (the 3 rotation generators closing into i — the framework's existing orientation/spin thread)", "content/framework/spin.md, parity-violation.md (the l=15 chiral pseudoscalar as a parity contact point)", "memory framework-predicts-only-dimensionless; commensurate-vs-incommensurate-tension (icosahedral is a contested substrate symmetry); lean-generous-on-interpretive-claims"]
register: "rigorous (icosahedral SO(3) character sums + Clebsch–Gordan + so(3)/SU(2) algebra + a computed Berry phase, all gated) for the DOF/selection/spin facts; the 'framework under-counts the orientation sector' reading and the l=15↔parity contact are interpretive (flagged as enrichment + connection, NOT prediction/derivation)"
---

# The substrate's orientation sector

## Question

CKR's intuition: 3D space carries **rotational** degrees of freedom (the group
SO(3)); those axes **compound non-commutatively**; and a framework that tracks
only a scalar cyclic phase may be **under-counting** them. This calc turns that
into three gated computations: the substrate's *orientational* selection rule,
the *scalar-vs-vector* DOF gap, and whether the *compounding* leaves a real
residue.

## Key results (13/13 gates)

**Block 1 — the SO(3) selection rule.** The multiplicity of the trivial rep of
the icosahedral group in the (2l+1)-dim rep D^l, via the SO(3) character
χ_l(θ)=sin((2l+1)θ/2)/sin(θ/2) summed over the icosahedral rotation classes,
gives the **icosahedral-invariant harmonics**:

- chiral group **I**:  l = **0, 6, 10, 12, 15, 16, 18, 20, 21, 22, 24, …**
- with inversion **I_h**:  l = **0, 6, 10, 12, 16, 18, 20, 22, 24, …** (even only)

The **first non-trivial invariant is l=6** (the famous icosahedral harmonic;
l=1–5 are all forbidden). The **first chiral pseudoscalar is l=15** — invariant
under the rotation group I but *odd under inversion*, so it vanishes for I_h. This
is the substrate's *orientational* analog of the scalar "divide the cycle" rule —
and a **different kind of object**: the allowed set is {6,10,12,15,…}, distinct
from the divisors of 360 and from |I|=60. The overlap with divisors of 360 is
actually *substantial* (≈half the l≤30 are divisors) — which is exactly why the
discipline matters: **this calc makes zero use of the overlap.** The pun is
quarantined, not leveraged.

**Block 2 — the scalar-vs-vector under-count.** A real substrate mode carries a
**polarization vector**, so it lives in **D^l ⊗ D^1**, not D^l. By Clebsch–Gordan
(gate-checked) the invariant vector modes appear at

- invariant **scalar** l : {0, 6, 10, 12, 15, 16, …}
- invariant **vector** l : {1, 5, 6, 7, 9, 10, 11, …}

The sharp case: **l=5 is scalar-*forbidden* but vector-*allowed*** (it rides the
l=6 neighbour through D^5⊗D^1 ⊃ D^6). So a scalar-phase treatment misses (a) whole
orientation channels the scalar rule closes, and (b) a **factor of 3** in DOF per
level (the polarization vector). That is the concrete "missing degrees of freedom."

**Block 3 — the non-abelian residue is real.**

- **so(3) doesn't commute:** [Jx,Jy]=iJz cyclically (residual 2×10⁻¹⁶) — rotating
  about different axes genuinely compounds.
- **SO(3) is doubly connected:** a **2π** rotation is **−𝟙** on spin-½, +𝟙 only at
  **4π** (integer spin is +𝟙 at 2π). Spin — the hidden 2-valued orientation
  structure — **lives in the topology of the rotational DOF.**
- **Berry phase = ½·solid-angle:** transporting a spin-½ orientation around a
  closed cone loop leaves a geometric phase (computed −2.003 rad) equal to
  −Ω/2 (Ω/2 = 2.003 rad) — a residue of *pure compounding*, invisible to a scalar
  phase.

## Interpretation

**The orientation sector is a genuine, distinct, under-counted layer** — and the
honest framing is *enrichment / gap-map*, not a win. Everything here (icosahedral
harmonics, spin, Berry phase) is **standard physics**; the framework has simply
been developing the scalar cyclic-phase sector and leaving this one implicit. What
the calc adds:

- makes the **under-counting explicit and quantitative** (scalar rule starts at
  l=6, the vector/orientation rule opens l=5; ×3 DOF per level);
- exposes the sector's **dimensionless structure** (the invariant l-set; the l=15
  chiral pseudoscalar) — the only currency scale-freedom permits;
- supplies a **contact point with parity and the piezo result**: the l=15
  pseudoscalar is invariant under proper rotations but *odd under inversion*,
  exactly the kind of chirality the piezo calc showed you must break inversion to
  access. The framework's own Cl(3,0) thread (3 rotation generators → i) already
  stands in this sector.

### Over-credit guards (explicit)

- **Not a prediction.** No dimensionful quantity, no new number — the l-values and
  Berry phases are standard SO(3) representation theory / geometry.
- **Not a derivation of spin or parity.** Spin *lives in* the topology of the
  rotational DOF and the l=15 pseudoscalar *marks* chirality — these are contact
  points to develop, not claims that the framework derives spin or explains parity
  violation.
- **No small-integer pun.** The harmonic l-values {6,10,12,15,…} are a different
  object from the divisors of 360 and from |I|=60; the calc states this and makes
  no identification.

register: **rigorous** for the DOF/selection/spin/Berry facts (all gated);
**interpretive** for the "framework under-counts this sector" reading and the
l=15↔parity contact (flagged as enrichment + connection).

## Reproduce

```
python3 calculations/rotational-dof-selection/rotational_dof_selection.py
```

Deterministic, numpy only, no network. All 13 gates asserted at the end; every
gate touches a computed object (character sums, CG identity, so(3) commutators,
double-cover matrices, a discretised Berry phase).
