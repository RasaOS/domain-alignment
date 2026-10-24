---
topic: spectral-dimension
title: "Does the substrate force a dimension? Hard-coded (#primes) vs emergent — exhausting the search"
question: "The one dimensionless target scale-freedom leaves reachable is the dimension COUNT. Does the framework's substrate FORCE a dimension, or is it an input? Measured across moduli 360 & 2160 and every natural graph construction."
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 (run) — tests the last open seam of the scale-freedom theorem; adversarially reviewed (wf_f64ff29d); candidate canon input flagged (not applied)"
scripts: [spectral_dimension.py]
runs: [run-2026-07-27.txt]
requires: [python3, numpy]
ground-truth: ["heat-kernel d_s method validated: ring→1, torus→2, grid8³→2.9, 4-torus→4 (finite-size bias, converges with N)", "divisor lattice of n ≅ grid ∏C_{a_i+1} (verified by isomorphism)", "embedding dimension = ω(n) = #distinct primes (theorem)"]
verdict: "HARD-CODED for the static substrate, with an honest scope. EXACT theorem: the divisor lattice of n is the grid ∏C_{a_i+1}, so its embedding dimension = ω(n) = #distinct primes (spectral d_s: 360→2.95, 2160→2.89 — both 3 because both = 2^a·3^b·5^c; 2160 cleaner only because bigger). 2520=2³3²5·7 → 4-D. So the dimension = the primes you choose; and each graph construction gives its own (cycle→1, gcd→~2, triadic→~2.5-3, Cayley→5-7). Among STATIC maps n→graph, none derives a unique dimension without inputting the primes/connectivity — the last dimensionless seam closes the same way as every scale: an input. SCOPE (adversarial): dimension emergence IS real in DYNAMICAL/ensemble mechanisms (CDT flows d_s 2→4 from an action; percolation d_s=4/3) — a universal 'no emergence' claim is false — but none of those forces THREE or {2,3,5}. The strongest {2,3,5} hook is genuine: (2,3,5) is the LAST finite spherical triangle group (icosahedral; E8/McKay) — special, but not a derivation of the substrate."
canon: ["memory framework-predicts-only-dimensionless (the dimension COUNT was the one open differential seam — this tests it)", "content/reference/external/wheeler/CLAIMS.md (the G=c²/scale-freedom thread)", "framework spectral-triple 2-3-5 (retracted SU(3), v0.20.2)", "adversarial review wf_f64ff29d"]
register: rigorous (verified theorem + validated spectral estimator); adversarially reviewed — CKR-canon-relevant
---

# Does the substrate force a dimension?

## Question

The scale-freedom theorem says the framework can predict dimensionless
structure but no scale. The **one** dimensionless target it leaves open is
the **dimension count** N. Does the substrate *force* a dimension, or is N
an input like every scale? Exhaust the search: measure the spectral
dimension of every natural substrate graph over moduli 360 and 2160.

## Method

Heat-kernel spectral dimension d_s = −2 dlnP̃/dlnt, P(t)=(1/N)Σe^{−λ_k t}
on the graph Laplacian (Weyl's law in heat-kernel form — "hearing the
drum"). Validated on lattices of known dimension. Graphs: plain cycle,
divisor lattice (Hasse), Cayley (divisor generators), triadic n→2n,3n,
gcd-coupling — for n = 360 and 2160, plus the divisor-lattice family.

## Ground truth & validation

ring→1.08, 2-torus→2.41 (→2.04 at 200²; finite-size bias), 8³ grid→2.88,
4-torus→4.02. The estimator converges to the exact integer with N; noise
is finite-size/anisotropy, understood. The load-bearing fact is the
**exact theorem** (divisor lattice ≅ grid, verified by isomorphism), which
the spectral numbers merely illustrate.

## Key results

| Substrate | dimension |
|-----------|-----------|
| divisor lattice of 360 = 2³·3²·5 | **3** (d_s 2.95) — 3 primes |
| divisor lattice of 2160 = 2⁴·3³·5 | **3** (d_s 2.89) — 3 primes, cleaner |
| divisor lattice of 2520 = 2³·3²·5·**7** | **4** — 4 primes |
| plain cycle C_n | **1** (any n) |
| triadic n→2n,3n | ~2.5–3 |
| gcd-coupling | ~2 |
| Cayley (divisor gens) | 5–7 (dense) |

**dim(divisor lattice) = ω(n) = # distinct primes** — exact.

## Interpretation

**Hard-coded, not emergent — for the static substrate.** The dimension is
a deterministic function of (chosen modulus → its primes) × (chosen graph
construction); nothing internal selects either. 360 and 2160 give the same
3-D because they share the primes {2,3,5}; 2160 "reads better" only because
its lattice is bigger. So even the last dimensionless target traces to an
input. **What this does NOT show (adversarial correction):** that dimension
*cannot* emerge. In dynamical/ensemble geometry it genuinely does — CDT's
spectral dimension flows 2→4 as an *output* of an action; critical
percolation gives d_s=4/3. Those are real emergent dimensions — but none
forces THREE or {2,3,5}; they replace "choose the primes" with "choose the
action/tuning." So the framework-scoped verdict stands; a universal
no-emergence claim would overreach.

**The one genuine lead for "why {2,3,5}":** (2,3,5) is the *last finite*
spherical triangle group (1/2+1/3+1/5 = 31/30 > 1) — the icosahedral group,
tied to the binary icosahedral group and **E8 (McKay)**. That 2-3-5 is
special is real; but no one has *derived* "the substrate must be 2^a·3^b·5^c"
from it, and the corpus's own 2-3-5→SU(3) claim was retracted (v0.20.2). So
it's an evocative resonance, not (yet) a forcing.

**Scale = dimension:** the factorization encodes both — dimension = #primes,
per-axis extents = the exponents. A dimension *is* a scaling exponent
(content ~ size^d). Caveat: the grids are anisotropic, so N=ℓ^d with a
single ℓ is an analogy; and it's all dimensionless — a physical length
needs a lattice spacing (input). That last step is the scale-freedom wall.

## Canon disposition — candidate input (author ruling; not applied)

Result for `framework-predicts-only-dimensionless`: the one open differential
seam (dimension count) is, for the static divisor substrate, **an input
(=#primes), not derived** — closing the seam at the framework level. Two
real avenues remain that the search did *not* cover: (1) a **dynamical /
CDT-style** substrate where dimension is an action-output (would still need
tuning to give 3); (2) a derivation of **{2,3,5}** from the icosahedral /
E8 mathematics. Both are number-theoretic/symmetry targets — the framework's
home turf. Routes through the ingestion protocol for CKR's ruling.

## Reproduce

```
python3 calculations/spectral-dimension/spectral_dimension.py
```
