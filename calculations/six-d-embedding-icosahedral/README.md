---
topic: six-d-embedding-icosahedral
title: "Bridge (ii) / the 6-D embedding: is the icosahedral φ-quasicrystal a commensurate ℤ⁶ shadow, and does its {2,3,5} connect to the divisor lattice?"
question: "Bridge (i) landed on an icosahedral φ-quasicrystal (incommensurate), in tension with the framework's commensurate 'divide the cycle' law. Does the 6-D cut-and-project embedding (A) resolve that tension by making the quasicrystal the shadow of a periodic ℤ⁶, and (B) connect the icosahedral {2,3,5} to the divisor-lattice {2,3,5} (bridge ii)?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
version-context: "v0.24.0 (run) — bridge (ii) of the two bridges from icosahedral-235-selection; follows crystallographic-restriction-quasicrystal (bridge i); adversarially verified (wf_0733da0d-fa2 / task wc0n7af9b, 5 lenses + synthesis); candidate canon input flagged (not applied)"
status: complete
scripts: [six_d_embedding_icosahedral.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth: ["primitive-icosahedral cut-and-project (Katz–Duneau/Elser): b_i=(a_i,φa'_i) orthogonal equal-norm 4+2φ ⇒ scaled ℤ⁶; E∥ columns = the six 5-fold axes (|a_i|²=2+φ, pairwise |cos|=1/√5)", "E⊥=σ(E∥), Galois σ:√5↦−√5, φ'=1−φ=−1/φ, φ·φ'=−1", "smallest INTEGER inflation is φ³∈GL(6,ℤ) det=−1 (φ,φ² fail as exact half-integers — P→centered signature); icosahedral group = integer signed-perm P, P⁵=I, commutes with M", "Euler-φ(n) minimal embedding dims (5→4, 7→6); icosahedral→6=3+3'", "rad(360)=30 = rhombic-triacontahedron faces = icosahedron edges; 360 = smallest integer with 24 divisors (max d(m<360)=20); |I_h|=120=2³·3·5; |Weyl(E8)| carries prime 7"]
verdict: "TWO separable answers, both adversarially confirmed (all 6 gates reproduce under independent from-scratch recompute; zero math errors). A (TENSION) — PARTIAL, not the clean 'resolved' the first draft claimed. What is TRUE: the incommensurate icosahedral φ-quasicrystal IS the cut-and-project shadow of an honest integer lattice ℤ⁶; φ enters only via Galois σ:√5↦−√5; even the φ³ self-similarity is an integer M∈GL(6,ℤ) and the icosahedral group is an integer signed-perm commuting with M — so 'φ is IRREDUCIBLY incommensurate' is DEFEATED. But (equivocation caught by 4/5 lenses) 'commensurate = integer lattice ℤ⁶' is NOT the framework's 'commensurate = divide the cycle': ℤ⁶ is free/infinite with no cycle, no modulus, no divisor relation, and the operative selection rule upstairs is the acceptance WINDOW |E⊥|≤r, not divisibility. So the tension resolved is irrational-vs-integer; the divisor law is DISPLACED, not vindicated. Cost: abandon 360/3-D-divisor-lattice as fundamental, relocate substrate to unobservable 6-D, swap 'divide the cycle' for the window. B (BRIDGE ii) — NOT built, no steelman survives. The two {2,3,5}s are different objects: embedding 2=[ℚ(√5):ℚ] field degree, 3=spatial-irrep dim, 5=radicand; divisor-lattice {2,3,5}=prime factors (exps 3,2,1). Calibrated from 'coincidence' to COMMON CAUSE (both 5-smooth at the prime-5 frontier): rad(360)=30 IS natively present (triacontahedron window), but the embedding stops at the squarefree core and the exponent-lift to 2³·3²·5 is supplied downstairs by number theory (360=smallest 24-divisor number, non-geometric); 5-smoothness is a filter, not a map. A's success IS B's failure — buying ℤ⁶ is what severs 360."
canon: ["calculations/crystallographic-restriction-quasicrystal (bridge i — this is bridge ii)", "calculations/icosahedral-235-selection (defines the two bridges)", "memory commensurate-vs-incommensurate-tension", "memory framework-predicts-only-dimensionless", "framework core law: only harmonics that divide the cycle persist (D₃₆₀)", "framework quasicrystal-golden chamber", "adversarial verification wf_0733da0d-fa2 / task wc0n7af9b"]
register: rigorous (primitive-icosahedral cut-and-project, all verified + independently recomputed); adversarially verified (5 lenses + synthesis) — CKR-canon-relevant
---

# Bridge (ii): the 6-D embedding

## Question

Bridge (i) (`crystallographic-restriction-quasicrystal`) landed on an
icosahedral **φ-quasicrystal** — *incommensurate* (φ = most-irrational), in
tension with the framework's *commensurate* core law ("only harmonics that
divide the cycle persist"). The sharp test: the **6-D cut-and-project
embedding**. Two separable questions —
- **A (tension):** is the incommensurate quasicrystal literally the shadow of a
  *periodic integer* lattice ℤ⁶, with φ only a projection artifact?
- **B (bridge ii):** does the embedding's {2,3,5} (and 6, and 360) map
  *naturally* onto the divisor lattice of 360 = 2³·3²·5, or is the label-match a
  coincidence?

## Method

Standard primitive-icosahedral cut-and-project (Katz–Duneau/Elser), built and
run first-party: construct the six 5-fold-axis star and its Galois conjugate;
verify the orthogonal ℝ⁶ = E∥ ⊕ E⊥ split (a scaled ℤ⁶); confirm E⊥ = σ(E∥);
**search** for the smallest integer inflation matrix; verify the icosahedral
group acts by integer signed permutations commuting with it; cut-and-project a
model set; then account for {2,3,5}/6/360 across the two structures, with the
steelman footholds (rad(360), group orders, 24-divisor fact, Weyl(E8)) computed.

## Ground truth & validation

All six gates PASS and were **independently reproduced from scratch** by a
recompute agent (icosahedron rebuilt from its 12 canonical vertices, inflation
search re-derived) to machine precision. Gram off-diag ~5e-16; |a_i|²=2+φ,
pairwise |cos|=1/√5 (63.435°); φ·φ'=−1; φ and φ² give non-integer M (exact
half-integer, the P→centered signature), **φ³ gives integer M∈GL(6,ℤ), det=−1**,
eigenvalues {φ³×3, φ'³×3}; P⁵=I, [P,M]=0; model set 3549 points. Zero
arithmetic/logic/code errors across five verifier lenses.

## Key results

- **A is TRUE but narrow.** The icosahedral φ-quasicrystal is the shadow of an
  integer lattice ℤ⁶; φ lives only in the Galois-conjugate direction; the φ³
  self-similarity and the icosahedral group are *both integer maps* upstairs.
  The "φ is irreducibly incommensurate" objection is **defeated** — but this is
  the *definition* of a model set (true of every icosahedral quasicrystal), so
  it carries near-zero framework-specific content.
- **The equivocation (4/5 lenses).** "Commensurate = ℤ⁶ integer lattice" is
  **not** the framework's "commensurate = divide the cycle." ℤ⁶ is free and
  infinite — no cycle, no modulus, no divisor relation. The selection rule
  operative upstairs is the **acceptance window** |E⊥|≤r, *not* divisibility.
  So the tension resolved is **irrational-vs-integer**, and the divisor law is
  **displaced, not vindicated**.
- **B is NOT built; no steelman survives.** The two {2,3,5}s are different
  objects (field-degree/spatial-dim/radicand vs prime factors); dimensions don't
  even align (6=2·3 vs 3=#primes). Calibrated to **common cause** (both 5-smooth
  at the prime-5 frontier): rad(360)=30 *is* natively present (the triacontahedron
  acceptance window has 30 = 2·3·5 faces), but the embedding stops at the
  **squarefree core** — the exponent-lift to 2³·3²·5 comes from number theory
  (360 = smallest 24-divisor number, a *non-geometric* fact), and 5-smoothness
  is a *filter*, not a map. The E8 route dilutes (Weyl(E8) carries 7).

## Interpretation

The 6-D embedding is a real, clean result — and its honest lesson is a **fork,
not a bridge**. **A's success is B's failure, the same coin:** the very move
that resolves the mathematical tension (adopt the uniform integer parent ℤ⁶) is
what *severs* the framework's 360/divisor structure — ℤ⁶ has no 360, no divisor
grid, and its selection rule is the window, not "divide the cycle." So the two
substrate pictures — (i) the icosahedral φ-quasicrystal and (ii) the D₃₆₀
divisor lattice — are **genuinely different objects that share the alphabet
{2,3,5} by common cause** (the prime-5 frontier), not by any structure-preserving
map. Bridge (ii) does not build.

This pushes the earlier three-way choice toward **resolution (c): supersession,
not reconciliation.** If the substrate is the quasicrystal, "divide the cycle"
is likely the *wrong operationalization* of the harmonic-selection law — on a
quasicrystal the natural harmonic selection is **φ-self-similar** (the ℤ[φ]-indexed
Fourier module, selected by inflation), not divisor-based. The most valuable
untested construction the verifiers named: **run the selection law on the
diffraction/Fourier module, not the direct lattice** — that is where a
harmonic-persistence law would actually apply.

### Honest limits / scope (verifier-sourced)

- **φ³ is primitive-lattice-specific.** On the face-centred (F) icosahedral
  lattice (real AlPdMn quasicrystals) φ *itself* is the integer inflation. The
  only arithmetic "2" here is the P→F centring index — not a {2,3,5} fact.
- **Self-similarity is φ³ = irrational Pisot** (eigenvalues 4.236/−0.236). What
  is integer is the lattice *map* M, not the *scale* — so "commensurate" upstairs
  cannot mean "rational ratio."
- **§4c is corroborating, not load-bearing.** 100% window-closure holds for any
  origin-symmetric window under a |φ'|<1 contraction; 12/12-on-axes is
  near-tautological. The proof of commensurate self-similarity is M (§4a) +
  commuting P (§4b), not the model-set demo. A ball window is a valid model set
  but not the physical rhombic-triacontahedron i-phase.
- **Verifier calibration:** two lenses initially phrased A as clean "resolved"
  (right on math, under-weighting the framework cost); three downgraded to
  PARTIAL via the equivocation — I side with them. The steelman correctly held B
  at NOT-connected despite finding rad(360)=30.

## Canon disposition — candidate input (author ruling; not applied)

For the two-bridges program and `commensurate-vs-incommensurate-tension`: the
6-D embedding **resolves the mathematical (irrational-vs-integer) tension but
does not build bridge (ii)** and does not vindicate the divisor law — it
*displaces* it. The framework faces a real fork: keep the D₃₆₀ divisor lattice,
or adopt the icosahedral quasicrystal — they are different substrates, not two
views of one. If the quasicrystal, "divide the cycle" likely gives way to
φ-self-similar Fourier selection (the untested next construction). Routes through
the ingestion protocol for CKR's ruling; no canon changes applied here.

## Reproduce

```
python3 calculations/six-d-embedding-icosahedral/six_d_embedding_icosahedral.py
```
