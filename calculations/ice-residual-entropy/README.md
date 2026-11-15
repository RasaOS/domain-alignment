---
topic: ice-residual-entropy
title: "How much disorder does the ice rule leave at absolute zero?"
question: "Does exact counting of ice-rule (2-in / 2-out) proton configurations reproduce a non-zero entropy at T = 0 — Pauling's R ln(3/2), Lieb's exact square-ice value, and the measured residual entropy of ice?"
date: 2026-11-15
logged: 2026-11-15
session: claude/ice-rules-lab
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.27.1 (run) — no canon bump; lab provenance for the ice-rule thread (companion: ice-rule-defects)"
scripts: [ice_residual_entropy.py]
runs: [run-2026-11-15.txt]
requires: [python3, numpy, scipy]
ground-truth: ["brute-force enumeration = transfer-matrix trace, exact integers (square-ice tori L=2..5: 18, 148, 2970, 143224; diamond boxes of 16 and 32 molecules: 2970, 2898, 92394, 2616162, 2460354)", "diamond bond graph from the layer rule = independent coordinate neighbour search (nearest-neighbour distance √3a/4), every vertex degree 4", "Lieb 1967 exact square ice W = (4/3)^(3/2) = 1.5396007178 — reproduced to 3.1e-7 relative", "literature comparators (inputs, not outputs): Pauling 1935 W = 3/2; Nagle 1966 series W = 1.50685 ± 0.00015 (ice I); Giauque & Stout 1936 calorimetry 0.82 ± 0.05 cal/(mol K)"]
verdict: "Yes. The ice rule leaves an extensive number of ground states, so ice keeps entropy at T = 0. Square ice reproduces Lieb's exact W = 1.5396007 to 3e-7. In 3D (cubic ice), exact infinite-column transfer matrices fall monotonically toward Nagle's 1.5069 (largest column 1.5166, 0.65% above). Pauling's 3/2 is 2.6% low in 2D but only 0.45% low in 3D, and R ln W ≈ 3.37–3.46 J/(mol K) matches the measured 3.43 ± 0.21. Standard physics, reproduced; the 3D numbers are an approach from above, not a precision determination."
canon: ["none changed", "context: content/framework/alignment-laws.md Law 9 (defect charge) via companion topic ice-rule-defects", "calculations/triadic-simplex (cyclic frustration — a local rule with no unique satisfaction)", "content/PHILOSOPHY.md (water as the bridge domain of the cycle; corpus Part IV)"]
register: rigorous (numerical validation)
---

# How much disorder does the ice rule leave at absolute zero?

## Question

Raised in conversation (2026-11-15), after asking whether water can be
cooled toward 0 K the way helium is. Water freezes, but ice turns out
**never to become fully ordered**. Each oxygen must have exactly two
of its four hydrogen-bond protons near it (the **ice rule**, Bernal–Fowler
1933), and a crystal can satisfy that rule in exponentially many ways.
Pauling (1935) estimated the count as W = (3/2)^N, a residual entropy
S = R ln(3/2), and calorimetry (Giauque & Stout 1936) confirmed it. CKR
asked for the whole thread to be logged. This topic is the counting half:
**does exact counting reproduce a non-zero T = 0 entropy, and how good is
Pauling's estimate?** The defect half is
[ice-rule-defects](../ice-rule-defects/README.md).

## Method

Each bond carries an arrow (which end the proton sits near). A vertex obeys
the ice rule when exactly two arrows point in. W is the number of valid
configurations per molecule, and S = R ln W.

- **Pauling:** 2N bonds give 2^(2N) arrow choices, and a vertex is valid in
  6 of its 16 states, so W ≈ 4 · 6/16 = 3/2. This ignores every loop
  correlation, so it is exact only on a tree.
- **Square ice (2D):** a row-to-row transfer matrix on a periodic strip of
  width L. At each vertex the ice rule fixes the outgoing horizontal arrow
  from the other three, so a row is a product of local six-vertex maps with
  a carried horizontal arrow and a closed seam. W_L = Λ_max^(1/L) on
  infinite strips (L = 4…18), extrapolated with ln W_L = ln W + a/L² + b/L⁴.
- **Cubic ice Ic (3D, diamond lattice):** layered along (001). Each layer is
  a square lattice of molecules, and each molecule's ice rule reads
  "#up-arrows below = #up-arrows above". A layer-to-layer transfer matrix on
  periodic cross-sections of N_c molecules per layer, over one z-period
  (4 layers), gives W = Λ_max^(1/(4N_c)) for an infinite column. For each
  N_c = 4…12, the cross-section with the longest in-plane wrap vector is
  used (short wraps add artificial short loops).
- Λ_max is the Perron eigenvalue from ARPACK (`scipy.sparse.linalg.eigs`) on
  a matrix-free operator.

No selection projector is used. The only constraint is the ice rule.

## Ground truth & validation

1. **Transfer matrices = brute force, exact integers.** Square-ice L×L tori:
   Tr(T^L) equals backtracking enumeration for L = 2…5 (18, 148, 2970,
   143224). Diamond periodic boxes of 16 and 32 molecules on three
   cross-sections: Tr(T^nz) equals enumeration (2970, 2898, 92394, 2616162,
   2460354).
2. **Diamond geometry.** The bond graph built from the layer rule equals an
   independent coordinate search for pairs at √3a/4 under periodic images,
   and every molecule has degree 4.
3. **Lieb's exact square ice.** The strip extrapolation gives W =
   1.5396012 (L = 12…18 fit) against (4/3)^(3/2) = 1.5396007, a relative
   error of 3.1e-7. It is stable across fit windows: 1.3e-6, 5.9e-7, 3.1e-7.

The 2D solver is validated to seven digits. The 3D solver is validated
exactly on finite boxes, and its infinite-column values are novel numbers.

## Key results

| Quantity | Value | Source |
|---|---|---|
| Pauling W | 1.5 | estimate |
| Square ice W (this run) | 1.5396012 | strips L ≤ 18, extrapolated |
| Square ice W (Lieb, exact) | 1.5396007 | ground truth |
| Pauling's error in 2D | 2.57% low | |
| Cubic ice, column N_c = 9 / 10 / 11 / 12 | 1.52222 / 1.51972 / 1.51804 / 1.51659 | exact for the infinite column |
| Nagle's series, ice I | 1.50685 ± 0.00015 | literature |
| Pauling's error in 3D (vs Nagle) | 0.45% low | |
| S: Pauling / Nagle / largest column | 3.371 / 3.409 / 3.463 J/(mol K) | R ln W |
| S measured (Giauque & Stout) | 3.43 ± 0.21 J/(mol K) | 0.82 ± 0.05 cal/(mol K) |

The 3D column values fall monotonically with cross-section. Naive
extrapolations in 1/N_c (1.5007, or 1.4959 with a 1/N_c² term) land near
or below Pauling's 3/2 and below Nagle. So the finite-size form of these
columns is **not** established, and no extrapolated 3D value is claimed.

## Interpretation

**What the numbers show.**
- **The ice rule leaves ice disordered at absolute zero.** W > 1 per
  molecule in both 2D and 3D. The ground state is not one arrangement but
  an exponentially large family, and cooling cannot choose among them,
  because every member has the same energy under the rule. That is the
  measured residual entropy: R ln W ≈ 3.4 J/(mol K) matches calorimetry
  within its error.
- **Pauling's "independent vertices" estimate improves with dimension.**
  It misses loop correlations. Square ice is full of short 4-loops and the
  estimate is 2.6% low there. Ice's shortest loops are hexagonal 6-rings,
  and the estimate is only 0.45% low in 3D.
- **Constraint, not energy, sets the count.** This is the cleanest
  physical case of a *local rule that has no unique satisfaction*, the same
  shape of result the corpus met in
  [triadic-simplex](../triadic-simplex/README.md) as cyclic frustration.

**What they do not show.**
- Real ice can order: KOH-doped ice orders into **ice XI** below about 72 K (literature). The
  pure-ice disorder persists because proton rearrangement freezes out
  kinetically, not because order is forbidden. The counting is about the
  ice-rule manifold, not about which state nature reaches.
- The 3D values here are a **consistency approach from above**, not a new
  determination of W. Nagle's series and later Monte Carlo work remain the
  references.
- Nothing here derives the ice rule from substrate principles. The rule is
  an input (Bernal–Fowler chemistry).

## Canon disposition

**None changed. No version bump** (lab provenance). The thread's
corpus-facing content is the defect half. Its comparison with Law 9 —
Protected Closure — is recorded in
[ice-rule-defects](../ice-rule-defects/README.md) and surfaced to the
author there. If the ice rule is later ingested (water / Part IV of the
book outline, or a frustration entry), this topic is its counting evidence.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/ice-residual-entropy/ice_residual_entropy.py
```

Runtime about 2.5 min. The N_c = 12 column needs about 4.5 GB of RAM for
roughly 85 s.
