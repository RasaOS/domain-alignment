---
topic: theta23-premise-check
title: "Does the θ₂₃ obstruction (paper v2) survive when E is the exact μ–τ plane (R1) vs the near-degenerate eigenspace of the data-fed H_ν (R2)?"
question: "Do Prop. obstruction and Thm. single-invariant hold, and is the rotation they leave free θ₂₃ in data, when E is (R1) the flavor μ–τ plane taken as exact vs (R2) a near-degenerate eigenspace of H_ν = U diag(m²) Uᵀ with NuFIT θ₁₂, θ₁₃?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator, item #2 / R1-T0)
authors: [CKR (direction), calculator (implemented)]
status: complete
version-context: "v0.27.0 → none (calculation alone; no version bump)"
scripts: [verify_theta23_obstruction.py, premise_check.py, validate-premise-check.py]
runs: [run-2026-10-23.txt, run-2026-10-23-validate.txt]
requires: [python3, numpy]
ground-truth: [paper-v2 closed forms tex:293-297 (Tr(H_e H_ν(θ)) = 2c_ec_ν + ½δ_eδ_ν cos2(θ+ψ₀)) and tex:343-344 (𝓔 = ½δ_e²δ_ν² sin²2(θ+ψ₀)) to <1e-12; 𝓔 ≡ 0 at exact degeneracy; the paper's own verify_theta23_obstruction.py run unmodified (exit 0)]
verdict: "Premise holds only under R1-as-an-assumption (H_ν|_E ∝ 1 on the μ–τ plane), which the data-fed H_ν violates (gap/mean 1.1–1.9); under the data-forced R2 the free rotation is θ₁₂, not θ₂₃ (|U_e3|,|U_μ3|,|U_τ3| unchanged to 0.0), and the only rotation that would move θ₂₃ (ν₂–ν₃, R2b) needs m₂≈m₃, which gives Σm_ν ≥ 0.33 eV, over all three cosmological bounds."
canon: [drew from the Flavor paper v2 (untracked, ~/rAI/Flavor, not registered); content/framework/flavor-alignment.md §4/Thm 3 (v0.20.1 restatement) and spectral-triple.md untouched; no content/ change]
register: rigorous (numerical; gate-validated) for the closed-form, harmonic, rotation and mass-arithmetic results; the data-feed to R1/R2 is the manager's operationalization (R1-plan.md), not canon
---

# Does the θ₂₃ obstruction survive on the μ–τ plane vs the data-fed degenerate eigenspace?

## Question

Paper v2 (no-go): if H_ν|_E ∝ 𝟙 on a 2-plane E, a rotation R(θ) in E leaves
H_ν and every functional of (H_e, H_ν) unchanged (Prop. obstruction) while
shifting θ₂₃; and any relational functional depends on θ only through
Tr(H_e H_ν(θ)) (Thm. single-invariant). Two readings of E:

- **R1:** E = the flavor μ–τ plane exactly; R(θ) rotates inside it.
- **R2:** E = the (near-)degenerate eigenspace of H_ν = U diag(m²) Uᵀ with NuFIT
  θ₁₂ = 33.7°, θ₁₃ = 8.5°. Two candidates for that pair: **R2a** E = span(ν₁,ν₂)
  (solar pair, Δm²₂₁/Δm²₃₁ ≈ 0.03, E = ν₃^⊥); **R2b** E = span(ν₂,ν₃)
  (requires m₂ ≈ m₃).

Refutation criteria written before the run (R1-plan.md T0): the premise is
refuted if (i) under R2 a non-inert harmonic fixes θ without external input, or
(ii) the rotation left free is not θ₂₃ in data, or (iii) m₂ ≈ m₃ is incompatible
with Δm²₃₁ and Σm_ν < 0.064 eV at the required ε.

## Method

`verify_theta23_obstruction.py` is the paper-v2 verifier copied byte-identical
from the Flavor folder (`cmp` identical; origin: `~/rAI/Flavor/`, not tracked in
this repo). `premise_check.py` (numpy only, deterministic, δ_CP = 0) does:

1. **Gate** on the paper's own 2×2 operators (verifier's de,dnu,ξ_e,ξ_ν,c_e,c_ν),
   plus a 3×3 block-decoupled embedding (e | μτ) to prove the 3×3 code carries the same closed forms.
2. **Harmonics.** H_e = diag(m_e²,m_μ²,m_τ²)/m_τ² rotated by R₂₃(ψ_e) (ψ_e = the external
   charged-lepton orientation; U_e = R₂₃(ψ_e)). H_ν(θ): R1 → R₂₃(θ)ᵀ(U₀DU₀ᵀ)R₂₃(θ);
   R2a → (U₀R₁₂(θ))D(·)ᵀ; R2b → (U₀R₂₃(θ))D(·)ᵀ; U₀ = PMNS(33.7°,8.5°,48.5°), D = diag(m²), NO,
   m₁ ∈ {0, 0.03} eV, Δm²₂₁ = 7.49e-5, Δm²₃₁ = 2.534e-3. Least-squares fit of
   {1, cos kθ, sin kθ}, k ≤ 8, on 512 points of [0,2π) for the four invariants
   Tr(H_eH_ν), Tr(H_e²H_ν), Tr(H_eH_ν²), ‖[H_e,H_ν]‖². Minimiser θ*(ψ_e) on an 18001-point grid and the PMNS
   angles at θ* (PMNS = U_eᵀU(θ*)), ψ_e ∈ {0,0.3,0.7,1.1} rad. Degeneracy measure gap/mean of the 2×2 block.
3. **Solar-pair test.** |U_e1|,|U_e2|,|U_e3|,|U_μ3|,|U_τ3| and angles under U → U R₁₂(φ) vs U → U R₂₃(φ).
4. **m₂≈m₃.** ε = |m₃−m₂|/m̄, m̄ = (m₂+m₃)/2 ⇒ |Δm²₃₂| = 2ε m̄²; NO |Δm²₃₂| = Δm²₃₁−Δm²₂₁,
   IO |Δm²₃₂| = 2.510e-3; m₁² = m₂² − Δm²₂₁. NuFIT inputs: arXiv:2410.05380v2 Table 1 as relayed by the
   manager (not independently re-fetched). Bounds 0.12 / 0.072 / 0.064 eV (Planck18+BAO; DESI DR1+CMB;
   DESI DR2+CMB arXiv:2503.14738) as relayed.

## Ground truth & validation

Passed before any other number (capture, `premise_check.py` header):

| check | result |
|---|---|
| max‖Tr(H_eH_ν(θ)) − closed form (tex:293-297)‖ | 1.776e-15 (< 1e-12) |
| max‖𝓔(θ) − ½δ_e²δ_ν² sin²2(θ+ψ₀) (tex:343-344)‖ | 1.243e-14 (< 1e-12) |
| 𝓔 at exact degeneracy | 0.000e+00 |
| 3×3 embedding vs closed forms | 1.776e-15 / 1.243e-14 |
| unmodified paper verifier | all checks PASS, exit 0 |

## Key results

All from `run-2026-10-23.txt`.

**Degeneracy of H_ν on E with data (gap/mean of the 2×2 block):**

| | m₁=0 | m₁=0.03 |
|---|---|---|
| R1 (H_ν|_μτ block) | 1.9181 | 1.1209 |
| R2a (ν₁,ν₂ block) | 2.0000 | 0.0799 |
| R2b (ν₂,ν₃ block) | 1.8852 | 1.1155 |

**Harmonics (m₁ = 0.03, ψ_e = 0).** Only even k appear; everything at k ≥ 5 is at the fit noise
(≲ 1e-13 relative to the largest oscillating harmonic), residual ≤ 4e-18. Oscillating-part/mean for the largest harmonic:

| invariant | R1 | R2a | R2b |
|---|---|---|---|
| Tr(H_eH_ν) | k=2 only, 0.557 | k=2 only, 0.011 | k=2 only, 0.49 |
| Tr(H_e²H_ν), Tr(H_eH_ν²) | k=2 only | k=2 only | k=2 only |
| ‖[H_e,H_ν]‖² | k=2 (0.093 of k=4) + **k=4** | k=2 (+ k=4 at 0.005 of k=2) | k=2 + k=4 (0.71 of k=2) |

(Exact per-harmonic tables for both m₁ in the capture.) Note ‖[H_e,H_ν]‖² in the 3×3 data-fed
setting is **not** the paper's single sin²2(θ+ψ₀): R1 is dominated by k=4.

**Minimiser vs the external orientation ψ_e (m₁=0.03).** θ* moves one-for-one with ψ_e
(R1, R2b: spread 63.03° / 57.7° for Δψ_e = 1.1 rad = 63.03°). PMNS θ₂₃ at the minimiser:
R1 → 89.88–90.00° for every ψ_e (spread 0.001°) — i.e. the aligned value, not 48.5°;
R2b → 89.96–90.00° (spread ≤ 0.037°), with θ₁₃ driven to 18.5–34.6° (data 8.5°) and θ₁₂ to 1.2–29.8°;
R2a → θ₂₃ = 48.50, 31.31, 8.39, 14.53° for ψ_e = 0, 0.3, 0.7, 1.1 (spread 40.1°), set by U_e/U₀, not by the
functional; the four invariants disagree with each other (commutator minimiser θ₁₂ = 7.51° vs 82.60° at ψ_e=0).

**Solar-pair test (U₀: θ = 33.7, 8.5, 48.5°).** U → U R₁₂(φ), φ = 0..90°: |U_e1|,|U_e2| change
(|U_e1| 0.8228 → 0.0638 at φ=60°; θ₁₂ 33.70 → 86.30°) while |U_e3| = 0.1478, |U_μ3| = 0.7407,
|U_τ3| = 0.6553 and θ₁₃, θ₂₃ are unchanged; max change of the third column over φ = 0.000e+00.
U → U R₂₃(φ): the third column changes by up to 0.4905; θ₂₃ 48.50 → 56.82 → 73.37 → 79.63 → 47.13°
(φ = 0,10,30,60,90°) and θ₁₃ 8.50 → 2.88 → 8.42 → 23.66 → 33.28°.

**m₂ ≈ m₃** (m_lightest / Σm_ν in eV; all rows exceed 0.12, 0.072 and 0.064):

| ε | NO m_lightest | NO Σ | IO m_lightest | IO Σ |
|---|---|---|---|---|
| 0.1 | 0.10498 | 0.32675 | 0.10643 | 0.34136 |
| 0.03 | 0.19922 | 0.60412 | 0.20146 | 0.61648 |
| 0.01 | 0.34879 | 1.05009 | 0.35249 | 1.06445 |
| 0.001 | 1.10826 | 3.32596 | 1.11971 | 3.36133 |

Hierarchical reference sums: NO (m₁=0) 0.05899 eV; IO (m₃=0) 0.10094 eV.

## Interpretation

**What the numbers show.**
- The paper's closed forms and the verifier are reproduced; the obstruction is a correct statement
  *about an operator with H_ν|_E ∝ 𝟙*.
- With the data-fed H_ν, no reading has H_ν|_E degenerate except R2a **at m₁ ≳ 0.03 eV**
  (gap/mean 0.08); at m₁ = 0 R2a is maximally non-degenerate (2.0). "Δm²₂₁/Δm²₃₁ ≈ 0.03" is a ratio of
  splittings to each other, not the pair's splitting relative to its own mean m².
- R1: the exact-μτ-plane reading does not satisfy the obstruction's hypothesis (gap/mean 1.1–1.9), so θ is
  not a flat direction; the functional is non-flat and its minimiser, ψ_e-independently, sets PMNS θ₂₃ to the
  aligned value (≈90°), consistent in kind with Thm 2 ("exact alignment"), not with 48.5°. θ* itself tracks the
  external ψ_e one-for-one. No harmonic fixes θ without U_e (refutation (i) not met).
- R2a: the rotation the degeneracy leaves free is U → U R₁₂(φ), which moves θ₁₂ and leaves |U_e3|, |U_μ3|, |U_τ3|
  exactly fixed. In data the free rotation is **not** θ₂₃ (refutation (ii) met for the data-forced pair).
- R2b: the rotation that does move θ₂₃ is ν₂–ν₃, and it also moves θ₁₃ and the third column; it needs
  m₂≈m₃. At ε = 0.1 Σm_ν = 0.327 (NO) / 0.341 (IO) eV, rising as ε falls — above 0.12, 0.072 and 0.064
  (refutation (iii) met). The NuFIT/Δm² inputs are as relayed.

**What they do not show.**
- They do not show the paper's θ₂₃ claim is wrong *as a statement about the abstract E ⊗ degenerate-H_ν model*;
  that is the gate. They show it does not transfer to the data-fed H_ν.
- H_e = diag(m_ℓ²) rotated by R₂₃(ψ_e), δ_CP = 0, NO m₁ ∈ {0, 0.03} and the R2 → "U R_E(θ) with fixed D"
  family are my operationalization of R-readings (R1-plan.md), not canon; other H_e (non-μτ-block, complex)
  were not run.
- The "minimiser" results use a grid (≈0.01°) and a minimum over θ∈[0,π); maxima/saddles not reported.
- Cosmological bounds and NuFIT numbers are relayed, not re-fetched; bounds are model-dependent (ΛCDM).
- Not tested: whether another Q on E (D1–D6) fixes θ — that is T1..T6.

## Canon disposition

None. No `content/` change. Touches (for the lead, not edited): flavor-alignment.md §4 (already restated at
v0.20.1) and the R1-plan C0/C1 items; the paper-v2 source is still unregistered.

## Independent reproduction

Validator, `validate-premise-check.py` → `run-2026-10-23-validate.txt` (exit 0, every check PASS).
Different route: explicit closed-form PMNS matrix (no rotation product); H_ν built in the mass basis as
Σ mᵢ²|uᵢ⟩⟨uᵢ|; harmonics by FFT (N=64) instead of least squares; minimisers by 3600-pt grid + bounded Brent;
Part 4 masses by `brentq` on m₂ instead of the closed form m̄ = √(|Δm²₃₂|/2ε). Results:
- (2) Harmonic amplitudes (k=0 and every non-noise harmonic, all 3 readings × 4 invariants × m₁ ∈ {0, 0.03})
  agree with the calculator's least-squares values to 6.1e-13 relative (tol 1e-9); no harmonic above degree 2
  (traces) / 4 (commutator), leakage ≤ 1.4e-13; gap/mean table agrees at 4 decimals; k₂/k₄ = 0.093 (R1) and
  0.71 (R2b) reproduced. Minimisers: θ* and PMNS θ₂₃ agree with the capture within 0.0098° / 0.0088°
  (the capture's grid is 0.01°, printed to 2 dp; tol 0.03°); R1 θ* shifts 63.0254° for Δψ_e = 63.0254°.
  Flipping the rotation sign convention (PDG signs) leaves the R1/R2a/R2b θ₂₃-at-minimiser conclusions unchanged.
- (3) Third column under U→U R₁₂(φ) is unchanged exactly (0.0); under R₂₃ the max change is 0.4905; all
  ten table rows' angles agree to 2 dp; with an exactly degenerate pair (m₁=m₂) H_ν itself is invariant under R₁₂ (<1e-15).
- (4) brentq masses equal the closed-form masses to 1.5e-13 relative (tol 1e-9) and the capture's printed
  table to rounding (≤5e-6 eV, 5 dp); all Σm_ν exceed 0.12 / 0.072 / 0.064 eV; Σ rises monotonically as ε falls.
Not independently checked: NuFIT/Δm² inputs and cosmological bounds (shared with the calculator, relayed);
the operationalization of R1/R2 (H_e, δ_CP = 0) is shared by construction. Verdict reproduced; no mismatch.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-premise-check/verify_theta23_obstruction.py
python3 calculations/theta23-premise-check/premise_check.py
python3 calculations/theta23-premise-check/validate-premise-check.py   # validator
```
