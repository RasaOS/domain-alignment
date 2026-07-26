---
topic: triad-first-tests
title: "First mathematical tests of the realm-triad idea: 2-3-5 vs 3-6-9 vs 1-3-7"
question: "Do the three candidate 'realm triads' — 2-3-5 (primes of 360), 3-6-9 (Tesla), 1-3-7 (Mersenne; support {3,7}) — pass first falsifiable tests: structure reproduction (emit a known Lie algebra), conservation ([P,H]=0), composition (inclusion/orthogonality/gcd-LCM), and the mod-9 layer?"
date: 2026-07-19
logged: 2026-07-19
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (implementation; multi-agent build + adversarial verification)]
status: complete
version-context: "v0.20.0 (run) → flags two canon discrepancies in spectral-triple.md §4 (ruling pending); no canon changed by this topic"
scripts: [test_a_gauge.py, test_b_conservation.py, test_c_composition.py, test_d_mod9.py]
runs: [run-2026-07-19.txt]
audits: [CODE-AUDIT.md]
requires: [python3, numpy, scipy]
ground-truth: ["su(2) relations on 2-rung fibers (spectral-triple.md §4's SU(2)_A — exact, machine precision)", "Bloch/von Neumann: a mod-M residue class is exactly conserved by M-periodic coupling", "τ(360)=24, τ(63)=6, gcd(360,63)=9, lcm=2520; 2 is a primitive root mod 9", "n ≡ digital-root(n) mod 9 (exhaustive to 10⁶)"]
verdict: "No triad survives as a stand-alone 'realm' in the naive sense; each resolves into something sharper. 2-3-5: owns an exact su(2) (5-fiber) and is the most triad-stable realm (closure fraction 1/2, its stable core = exactly D(60)) — but the corpus's SU(3)_A mechanism fails as stated ([T₂,T₃] = 0 exactly; the 2-3 grid emits su(2)⊕sp(2), dim 13, not su(3)). 3-6-9: not a realm — it is the zero-divisor arithmetic of ℤ₉ (real, base-10-dependent), the only exactly-conserved mask (as the mod-3 class — the set {3,6,9} per se plays no role), and multiplicatively only the wedge b≥a of the color sector (misses 12, 24, 72). 1-3-7: a structurally genuine parallel realm (own modulus 63, own exact su(2) 7-fiber, interfaces with the 360-realm exactly at D(9)={1,3,9}, interface speaks lcm=2520) — but categorically fails the corpus's triadic stability law: 63 is odd, so {n,2n,3n} closure is impossible (0/6). Bonus structural result: the triad-closed core of D(360) is exactly D(60) — base-60 falls out of the stability law with no base-60 input."
canon: ["content/framework/spectral-triple.md §4 (two discrepancies FLAGGED, not edited: '[T₂,T₃] ≠ 0' refuted — both [T₂,T₃] and [T₂,T₃†] are exactly 0 on the divisor box, which factorizes as C⁴⊗C³; and σ₃=[T₅,T₅†] closes with [σ₁,σ₂] = −2iσ₃, opposite orientation to the implied standard relations)", "content/framework/alignment-laws.md triadic closure (Law-adjacent {n,2n,3n}) — used as Test C's stability criterion", "content/framework/selection-rule.md §13 (emergence criterion + gcd/LCM composition — instantiated and confirmed in Tests B & C)", "content/framework/resonance-alphabet.md §2 (forbidden primes) — context"]
register: rigorous (numerical validation; multi-agent adversarial verification)
---

# First mathematical tests of the realm-triad idea

## Question

Three triads compete for the intuition "our realm": **2-3-5** (the primes
of 360), **3-6-9** (Tesla's triad), **1-3-7** (Mersenne numbers 2ⁿ−1;
prime support {3,7}, natural modulus 63 = 3²·7). Which passes *first
falsifiable tests*? Four batteries, each anchored to a known result
before any novel number is read; each built by one agent and
adversarially re-verified by another (scripts re-run, overclaims hunted,
two hardcoded verdict strings and one wrong witness fixed before
acceptance).

## Method

- **A — Structure:** build each triad's multiplicative lattice; shift
  operators T_p (partial isometries); test for exact known Lie algebras
  (su(2) fiber construction; full Lie closure by iterated commutators +
  SVD rank, identified by dimension, commutant, invariant forms,
  Killing form).
- **B — Conservation:** the corpus's own criterion [P,H] = 0 on
  plane-wave modes n ∈ [−180,180]; projector masks P₂₃₅ (divisors),
  P₃₆₉ (mod-3 class), P₁₃₇ ({3,7}-multiplicative); contexts H_gen,
  H_3per, H_9per; static commutators + dynamical drift.
- **C — Composition:** exact multiplicative closures, divisor-set
  intersections (gcd law), interface moduli (LCM), and the triadic
  stability fraction |{n : {n,2n,3n} ⊆ allowed}|/|allowed| per realm.
- **D — Mod-9:** digital-root theorems exhaustively to 10⁶; the
  doubling orbit; the D₃₆₀ hook; Pisano-period coincidence controls.

## Ground truth & validation

All four gates passed exactly: su(2) residual 0.0 (< 1e-12) ·
‖[P₃₆₉,H_3per]‖ = 0.0 (< 1e-13) · all number-theory identities exact ·
dr(n) ≡ n mod 9 with 0 exceptions in 10⁶.

## Key results (scoreboard)

| Test | 2-3-5 | 3-6-9 | 1-3-7 |
|---|---|---|---|
| A: exact known algebra | **PASS** — su(2) on the 5-fiber (residual 0) | PARTIAL — su(2) via T₉ only (generic 2-rung mechanism) | **PASS** — su(2) on the 7-fiber of the 63-lattice (residual 0) |
| A: su(3) emergence | **PARTIAL/REFUTED** — closure = su(2)⊕sp(2), dim 13, not su(3); [T₂,T₃] = 0 exactly | FAIL — own closure is unstructured full su(9) | PARTIAL — 3-line gives spin-1 su(2) (generic to 3-chains) |
| B: exactly conserved | FAIL under all tested contexts (needs emergence — consistent with v0.17.0) | **PASS** — exact under 3-/9-periodic contexts (as the mod-3 class; deflationary: 'mod 3', not the set {3,6,9}) | FAIL under all tested contexts (sparsest; leakiest dynamically) |
| C: composition role | The enclosing realm; most triad-closed (12/24 = 0.5; **stable core = exactly D(60)**) | Sub-structure: the wedge b ≥ a of the color sector (misses 12, 24, 72); the *shared* mod-9 layer of the other two | Genuine parallel realm (D(360)∩D(63) = D(9) = {1,3,9}; interface = lcm = 2520) — but **categorically triad-open: 0/6** (odd modulus ⇒ 2n∤N ever) |
| D: mod-9 reality | 360 ≡ 0 mod 9; divisor digital roots split exactly along 3\|d (16/8); **no divisor of 360 has digital root 7** | **PASS as arithmetic** — {3,6,9} = the zero-divisors of ℤ₉; the doubling circuit = the units, 2 a primitive root. Base-10-dependent (base 12 → ℤ₁₁, a field: no analogue) | 63 ≡ 0 mod 9 (9-aligned like 360 and 2160; 60 is not) |

**Cross-cutting facts (computed, exact):** gcd(360,63) = 9 and
D(360) ∩ D(63) = {1,3,9} — the 2-3-5 and 1-3-7 realms interface
*exactly at the mod-9 layer*, tying all three triads into one diagram;
lcm(360,63) = 2520 = 2³·3²·5·7 — composing the realms forces the
interface across the 7-wall; π(9) = 24 = |D₃₆₀| is quarantined as a
mechanism-free coincidence (controls: π(6) = π(12) = 24 too);
Fibonacci mod 9 visits all residues including {3,6,9} — no "avoided
sector" in natural arithmetic.

## Interpretation

**What died, and what each triad actually is:**

- The naive picture — three rival triads, one of which is "our realm" —
  did not survive. What survives is sharper: **2-3-5 is the enclosing
  realm** (richest, most stable, owns exact su(2) machinery); **3-6-9
  is not a realm but the shared arithmetic backbone** — the ℤ₉
  zero-divisor structure, the only exactly-conserved mask, and the
  mod-9 layer at which the other two realms literally interface;
  **1-3-7 is a structurally genuine parallel realm that the corpus's
  own stability law forbids from holding stable triads** (odd modulus
  ⇒ {n,2n,3n} never closes — it would need to marry a factor of 2,
  i.e. 126 or the interface modulus 2520, to become stable).
- **The strongest positive surprise:** the triad-closed core of D(360)
  is *exactly D(60)* — the Babylonian base-60 divisor set falls out of
  the {n,2n,3n} stability law applied to 360 with **no base-60 input**.
  The A360↔B360 link is a theorem-shaped fact, not a design choice.
- **The strongest deflationary findings:** (i) 3-6-9's conservation win
  is *"mod 3 is a residue class"* — any all-multiples-of-3 context
  works; the specific set {3,6,9} plays no role; and the digital-root
  magic is base-10-dependent. (ii) "Emits an exact su(2)" fails as a
  triad discriminator — it is a property of any 2-rung fiber
  (truncation artifact in a precise sense), which all three lattices
  can exhibit.

**Canon flags (ruling pending — nothing edited):**

1. `spectral-triple.md §4` asserts **[T₂,T₃] ≠ 0** as the seed of
   SU(3)_A. Refuted computationally *and* by hand-derivation: on a full
   divisor box both [T₂,T₃] and [T₂,T₃†] are **exactly zero** — the box
   factorizes as C⁴⊗C³ and all cross-prime structure is abelian. The
   honest Lie closure of the 2-3 grid is **su(2)(spin-1) ⊕ sp(2)≅so(5),
   dim 13** — structured, exactly closing, but nothing selects su(3).
   The "A₂-root-lattice precursor" is exponent-space *geometry*, not
   gauge algebra. (First-party source claim; per the fidelity rules the
   framework file is not edited — author's ruling needed on whether to
   log this in EQUATIONS.md § Reconciliations.)
2. `spectral-triple.md §4`'s literal σ₃ = [T₅,T₅†] closes with
   **[σ₁,σ₂] = −2iσ₃** (orientation flipped vs the implied standard
   relations). Exact su(2) either way; the sign as written is wrong.

**What this does NOT show:** Test B used only additive (translation)
couplings — multiplicatively-defined sets (P₂₃₅, P₁₃₇) structurally
cannot be conserved by those; their natural contexts are multiplicative
shifts, untested here (open follow-up). Lie-algebra identifications use
numerical rank plus invariant-form/Killing checks at dims ≤ 80. The
1-3-7 "Mersenne" reading was tested only through its prime support
{3,7}; Mersenne-specific structure (2ⁿ−1) was not separately exercised.

## Canon disposition

No canon changed. Two discrepancy flags raised against
`spectral-triple.md §4` (above) for the author's ruling; one positive
candidate result (triad-closed core of D(360) = D(60)) available for
ingestion if the author wants it stated in canon; the odd-modulus
triadic-exclusion fact is available as a corollary note to the triadic
closure law. This record links to the flags; any canon edit follows the
ingestion protocol with the author's go-ahead.

**Code audit (2026-07-19 — `CODE-AUDIT.md`).** A source audit of the
author's own `Yukawa-Emergence` repo corroborates both flags: **no file
implements the T₂/T₃/T₅ raising operators or the emergent SU(3)_A**; where
divisors act as operators they are **diagonal projectors**
(`proj_div(d)=diag(n%d==0)`, which commute exactly — consistent with
[T₂,T₃]=0), the internal flavor algebra is explicitly *"commutative … no
explicit SU(3) yet,"* and the only SU(3) present is the standard hardcoded
Gell-Mann set. The σ₃=[T₅,T₅†] fiber is absent from code. So flag 1 is
refuted by computation *and* unbacked by implementation (the emergent-SU(3)
claim is aspirational); flag 2 is a notebook-only hand-derivation.

**Resolved (2026-07-19, v0.20.2).** Per CKR's go-ahead, `spectral-triple.md`
§4 was corrected: **U(1)_A (phase) + SU(2)_A (5-fiber) derived exactly;
SU(3)_A aspirational/not-derived** (2-3 lattice [T₂,T₃]=0, closure
su(2)⊕sp(2) dim 13); σ₃ orientation fixed; the 12:1:6 "divisor-class
unification" flagged conditional; §2's ten Connes axioms untouched. Synced
edits to §7, the Synthesis, `vocabulary.md`, and `EQUATIONS.md`
(+ Reconciliations). This record + `CODE-AUDIT.md` are the provenance. (The
positive D(60) = triad-closed core result remains available for ingestion if
the author wants it stated in canon.)

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/triad-first-tests/test_a_gauge.py
python3 calculations/triad-first-tests/test_b_conservation.py
python3 calculations/triad-first-tests/test_c_composition.py
python3 calculations/triad-first-tests/test_d_mod9.py
```
