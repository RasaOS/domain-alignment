---
topic: flavor-extra-dimension
title: "Can an extra orientational dimension (stream / frequency index) supply the θ23 no-go's missing operator Q?"
question: "The θ23 no-go (theta23_obstruction_paper.tex, Cor. 'External input required') says an interior θ23 needs a Hermitian Q on the μ-τ plane E that is (a) non-inert and (b) oriented by data other than θ23. Hypothesis (CKR): the physics lives in a higher embedding where overlapping streams that look like one thing in 3-D resolve into separate streams at another scale — frequency acting as a dimension. Can such an extra index supply Q, and what does it predict?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-domain (child of manager crew flavor-obstruction, request R1)
authors: [CKR (hypothesis), Claude (implementation)]
status: complete
version-context: "branch claude/4d-emergent-triadic-closure-2ebb98 (v0.27.0 canon line). Does not bump the version; canon consequences listed below are proposals."
scripts: [flavor_extra_dimension.py, ref_verify_theta23_obstruction.py]
runs: [run-2026-10-23.txt]
requires: [python3, numpy]
ground-truth:
  - "paper's own verify script (ref_verify_theta23_obstruction.py, copied unmodified from the untracked Yukawa-Emergence clone) exits 0"
  - "G1 Tr(H_e H_ν(θ)) = 2c_e c_ν + ½δ_eδ_ν cos2(θ+ψ0) to 2e-15; G2 ‖[H_e,H_ν(θ)]‖² = ½δ_e²δ_ν² sin²2(θ+ψ0) to 2e-14"
  - "G3/G4 for ONE stream: stationary set ⊂ (π/4)ℤ and E is a function of the overlap alone (the paper's Thm 1/4 reproduced numerically before any extension is trusted)"
verdict: "YES formally, NO as a derivation. A stream index lifts the no-go's conclusion (Thm 1 fails, stationary set unfreezes, interior θ23 appears with an exact closed form), so an extra dimension CAN supply a non-inert Q. But it relocates the free parameter instead of removing it: θ23 becomes a function of the fine-scale stream amplitudes/orientations, which the coarse data do not fix, and the Z360 cycle-closure quantization has zero discriminating power. 13/13 gates pass."
canon: ["content/framework/flavor-alignment.md §4 (v0.20.1 θ23 correction)", "calculations/mirror-orientation-null (its deferred 'needs real flavor operators' test is this one)", "calculations/rotational-dof-selection (orientation sector)", "calculations/triadic-simplex (cyclic frustration)"]
register: "rigorous for the model as built (exact identities + brute-force cross-checks); the MODEL (stream-resolved H_ν, stream-blind H_e) is my construction, not a derivation from the framework"
---

# Flavor: does an extra orientational dimension supply Q?

## Method

E = μ-τ plane. Extend to E⊗ℂ^k (k "streams" = fine-scale/frequency slots). Charged side stream-blind, H_e^ext = h_e⊗1; neutrino side stream-resolved, H_ν^ext = ⊕_s H_s with gap δ_s and eigen-orientation ψ_s. The residual freedom is the diagonal rotation R(θ)⊗1. A 3-D observer sees the partial trace over the stream index. Functional = commutator norm on the extended pair (relational on the extended space).

## Results (all in run-2026-10-23.txt)

1. **The no-go reproduces for k=1** (G1–G4) and **breaks for k≥2**: E(θ) is no longer a function of the single overlap invariant (G5: 200/200 mirror pairs with identical overlap and different E). More joint invariants exist on E⊗ℂ^k; Thm 1 is specific to 2×2.
2. **A functional of the coarse pair stays frozen** (G7: coarse E reaches 0 in 100/100 draws) while the fine one is frustrated (100/100). So the no-go is *not wrong*; it is a statement about 3-D-visible operators, and any escape must act at the fine scale.
3. **Exact fine minimiser** (G8a): E_fine = const − ½Σ δ_s² cos4(θ−(ψ_s−ξ_e)), so θ* = ¼ arg Z4, Z4 = Σ δ_s² e^{4i(ψ_s−ξ_e)}. The fine scale selects through the **4th harmonic**; the coarse gap lives in the **2nd** (B = Σ δ_s e^{2i(ψ_s−ξ_e)}). Two streams at 90° cancel in B (coarse degenerate — "looks like one thing") and add coherently in Z4 (resolve at the fine scale). That is the hypothesis's mechanism, realised.
4. **Exact law** (G9x, k=2..5, max dev 0.12° at 0.25° grid): θ23 = fold(½ arg B − ¼ arg Z4).
5. **Octant pair** (G8b): the fine functional cannot distinguish θ from θ+π/2, so it returns {θ23, 90°−θ23} — the octant stays undetermined, as in experiment.
6. **45° is symmetry-forced, not derived**: equal-amplitude streams (stream-exchange symmetry) give θ23 = 45.000° for every offset ε (G9 table). Deviation from 45° needs δ1≠δ2. Same status as the μ-τ symmetry in the paper.
7. **No prediction without fixing the fine data** (G10): 3 fine parameters (δ1/δ2, ε, scale) vs 2 coarse observables (gap, θ23). Image covers 0–90°; near-cancelling draws (coarse gap <10%) put 8.2% in the 41–51° window vs 11.1% uniform — no preference for maximal mixing.
8. **Frequency-as-dimension, helical twist ψ_k = kα with cycle closure** (G11): for K≥3 with uniform weights some closure choices give Z4=0 — the flat direction returns by symmetry. A frequency dimension only lifts θ if the harmonic weights are non-uniform; the weights are then new free data.
9. **Z360 quantization null** (G12, labelled ℤ₃₆₀ context): offsets 2πj/d, d|360, give 181 distinct θ23 on a 0.5° grid; 11.6% in the 41–51° window vs 11.1% of the range. Cannot discriminate.

## What it answers

- **Can an extra dimension supply Q?** Yes in the formal sense: the fine-scale frustration operator is non-inert on E and its orientation is set by stream data (not by θ23), satisfying (a) and (b) of the Corollary.
- **Does it solve the problem?** No. (b) is met only nominally: the orientation datum moved from θ23 to the stream offsets/amplitudes. Needed next: a principle fixing the ratio δ1/δ2 and offset ε. Not provided by the cycle-closure quantization (G12) and not by uniform helices (G11).
- **What it predicts (structural, falsifiable in principle):** (i) octant pair {x, 90°−x}; (ii) θ23 = 45° iff stream-exchange symmetry holds; (iii) a residual fine-scale frustration energy E_min>0 that coarse data cannot see; (iv) mixing is a 4th-harmonic effect of the fine data while the splitting is 2nd-harmonic.

## Caveats (not hedges — things I did not test)

- The 4-D / SO(4) embedding (left/right isoclinic split) was **not** computed separately; I used the stream index as the extra dimension. SO(4) ≅ (SU(2)_L×SU(2)_R) with k=2 streams is a *mapping* I did not verify.
- Streams as extra internal copies enlarge the finite spectral triple beyond three generations, in tension with the NCG setting; they must be a non-internal (spacetime/harmonic) index to stay consistent. Not examined.
- H_e stream-blind was assumed; a stream-resolved H_e adds parameters.
- Real symmetric (x–z Bloch plane) only; CP phase not included.
- G9's small-ε formula is approximate (1.4° tolerance); the exact law is the gated claim.
