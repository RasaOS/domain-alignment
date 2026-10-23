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
scripts: [verify_theta23_obstruction.py, premise_check.py, validate-premise-check.py, crosscheck-paper-audit.py, validate-challenge-runs.py]
runs: [run-2026-10-23.txt, run-2026-10-23-validate.txt, run-2026-10-23-crosscheck.txt, run-2026-10-23-challenge.txt]
requires: [python3, numpy]
ground-truth: [paper-v2 closed forms tex:293-297 (Tr(H_e H_ν(θ)) = 2c_ec_ν + ½δ_eδ_ν cos2(θ+ψ₀)) and tex:343-344 (𝓔 = ½δ_e²δ_ν² sin²2(θ+ψ₀)) to <1e-12; 𝓔 ≡ 0 at exact degeneracy; the paper's own verify_theta23_obstruction.py run unmodified (exit 0)]
verdict: "The premise holds only under R1 taken as an assumption (H_ν|_E ∝ 1 on the μ–τ plane), and there only for E-restricted functionals; ‖[H_e,H_ν]‖² in the full 3×3 is not a single cosine. The data-fed H_ν violates the premise (gap/mean 1.1–1.9). Under the data-forced R2a the free rotation is θ₁₂, not θ₂₃ (|U_e3|, |U_μ3|, |U_τ3| unchanged to 0.0). The rotations that move θ₂₃ (ν₂–ν₃, and also ν₁–ν₃) need ν₃ degenerate with a solar state. For ν₂–ν₃ in ΛCDM cosmology, Σm_ν ≤ 0.12 / 0.072 / 0.064 eV forces ε₂₃ ≥ 0.61 / 1.23 / 1.37 (NO), i.e. maximal splitting. The cosmology-independent KATRIN bound m_β < 0.45 eV does not exclude it: it allows ε₂₃ ≥ 0.006."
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
| unmodified paper verifier | all checks PASS, exit 0. Its Prop. 1 loop is vacuous (`t` is unused; paper-crew audit, gate) and is not counted. Prop. 1 (H_ν invariant under rotation inside an exactly degenerate pair) rests on validator check (3) in `run-2026-10-23-validate.txt` (<1e-15) and cross-check (A) in `run-2026-10-23-crosscheck.txt` (≤8.7e-19). |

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

Hierarchical reference sums: NO (m₁=0) 0.05899 eV. IO (m₃=0): **0.09945 eV**
(`run-2026-10-23-challenge.txt`). The 0.10094 eV printed in `run-2026-10-23.txt` comes from a sign slip in the
sanity line (`premise_check.py:255` uses m₁² = |Δm²₃₂| + Δm²₂₁). In inverted ordering m₁ < m₂, and the ε table
itself uses m₁² = m₂² − Δm²₂₁, which matches to 1.5e-13. The capture is not edited. No conclusion changes:
0.09945 is still above 0.072 and 0.064.

**Inverted: minimum ε allowed by each bound** (`run-2026-10-23-challenge.txt`; ε = |m_j−m_i|/mean of the pair,
which is monotone decreasing in m_lightest, so a Σ bound sets a floor on ε):

| bound (ΛCDM, relayed) | NO m_lightest | NO min ε₁₂ / ε₂₃ / ε₁₃ | IO m_lightest | IO min ε₁₂ / ε₂₃ / ε₁₃ |
|---|---|---|---|---|
| Σ < 0.12 | 0.03007 | 0.0398 / 0.6081 / 0.6440 | 0.01571 | 0.0138 / 1.0789 / 1.0691 |
| Σ < 0.072 | 0.00867 | 0.3423 / 1.2263 / 1.4196 | IO excluded (Σ_min 0.09945) | — |
| Σ < 0.064 | 0.00398 | 0.8214 / 1.3652 / 1.7078 | IO excluded | — |
| (m_lightest = 0) | 0 | 2.0000 / 1.4132 / 2.0000 | 0 | 0.0151 / 2.0000 / 2.0000 |

The IO rows of the ε table above are therefore redundant for 0.072 and 0.064.

**Cosmology-independent check: KATRIN 2024, m_β < 0.45 eV (90% CL, arXiv:2406.13516, relayed and not
re-fetched).** m_β = √(Σ|U_ei|² mᵢ²) for the ε₂₃ rows: NO 0.10536 / 0.19942 / 0.34890 / 1.10830 eV and
IO 0.11718 / 0.20735 / 0.35588 / 1.12078 eV for ε = 0.1 / 0.03 / 0.01 / 0.001. KATRIN allows ε₂₃ ≥ 0.00604 (NO)
and 0.00623 (IO). The ε = 0.1, 0.03 and 0.01 rows are **allowed** by KATRIN; only ε = 0.001 is excluded. The
exclusion of m₂ ≈ m₃ is therefore a ΛCDM-cosmology statement.

**Solar test extended by ν₁–ν₃ (`run-2026-10-23-challenge.txt`).** U → U R₁₃(φ) moves θ₂₃. In T0's sign
convention: θ₂₃ 48.50 → 54.28 → 67.74 → 80.42 → 29.00° and θ₁₃ 8.50 → 16.76 → 32.64 → 51.86 → 55.37° for
φ = 0, 10, 30, 60, 90°, with column 2 unchanged (0.0). The adversary's hand number (φ = 10°: θ₂₃ 42.7, θ₁₃ 16.8,
|U_μ3| 0.650, |U_τ3| 0.703) is reproduced as θ₂₃ 42.72, θ₁₃ 16.76, 0.650, 0.703 under PDG-sign U₀ with +R₁₃.
The direction of the θ₂₃ shift depends on the sign convention; that θ₂₃ moves does not.

**Wider functional class (`run-2026-10-23-challenge.txt`; m₁ = 0.03, ψ_e ∈ {0, 0.3, 0.7, 1.1}).** The run
added Tr(H_e²H_ν²), ‖[H_eH_νH_e, H_ν]‖² and the CP-odd Im Tr([H_e,H_ν]³), at δ = 0 and δ = 197°. PMNS θ₂₃ at
the minimiser:
- R1, all six CP-even invariants: 89.88–90.00° at both δ.
- R2b: 89.96–90.00° (δ = 0) and 88.38–89.28° (δ = 197°).
- R2a: unchanged, 48.50 / 31.31 / 8.39 / 14.53°, set by U_e.
- The CP-odd invariant is identically 0 at δ = 0. At δ = 197° its range is 1.9e-13 and its R1 minimiser sits at
  θ₂₃ = 45.00° for every ψ_e. This is a signed functional, and J ∝ sin 2θ₂₃ is extremal at 45°: a consistency
  check, not a finding.

H_e is still real (a real ψ_e rotation). For complex H_e|_E see cross-check (C) below.

## Interpretation

**What the numbers show.**
- The paper's closed forms and the verifier are reproduced. Under H_ν|_E ∝ 𝟙, Prop. obstruction holds:
  H_ν is invariant. Thm. single-invariant and the frozen stationary set hold for **E-restricted functionals**
  (the 2×2 restriction, or a block-decoupled 3×3). In the full 3×3 with a tilted H_e the trace functionals keep
  the one-cosine form, but ‖[H_e,H_ν]‖² does not. It picks up an unlocked k=2 term, its asymmetry/range is
  5.6e-3, and its minima (62.24°/152.09°) are nonzero and unequal. Sources: paper-crew audit (i), reproduced in
  cross-check (B) below (`run-2026-10-23-crosscheck.txt`).
- With the data-fed H_ν, no reading has H_ν|_E degenerate except R2a **at m₁ ≳ 0.03 eV**
  (gap/mean 0.08); at m₁ = 0 R2a is maximally non-degenerate (2.0). "Δm²₂₁/Δm²₃₁ ≈ 0.03" is a ratio of
  splittings to each other, not the pair's splitting relative to its own mean m².
- R1: the exact-μτ-plane reading does not satisfy the obstruction's hypothesis (gap/mean 1.1–1.9), so θ is
  not a flat direction; the functional is non-flat and its minimiser, ψ_e-independently, sets PMNS θ₂₃ to the
  aligned value (≈90°), not 48.5°. *Consistency check, not a finding:* this is the paper's Lemma/Thm "monotone"
  and canon since v0.20.1. *Consistency check:* θ* tracks the external ψ_e one-for-one by weak-basis covariance
  (the paper's ψ₀, tex:294). Refutation (i) is not met, and no relational functional could meet it, since every
  such functional depends on θ only relative to U_e.
- R2a: the rotation the degeneracy leaves free is U → U R₁₂(φ), which moves θ₁₂ and leaves |U_e3|, |U_μ3|, |U_τ3|
  exactly fixed. *Consistency check:* in PDG form, U R₁₂(φ) = R₂₃R₁₃R₁₂(θ₁₂+φ), so the third column is fixed by
  construction; θ₁₂ is unphysical at Δm²₂₁ = 0 (textbook). In data the free rotation is **not** θ₂₃ (refutation
  (ii) met for the data-forced pair).
- R2b: ν₂–ν₃ moves θ₂₃, and it also moves θ₁₂, θ₁₃ and the third column (cross-check (A)). It needs m₂ ≈ m₃.
  ν₁–ν₃ moves θ₂₃ as well (extended solar test above). Either way, θ₂₃ moves only if ν₃ is degenerate with a
  solar state. At ε = 0.1, Σm_ν = 0.327 (NO) / 0.341 (IO) eV, rising as ε falls. That is above 0.12, 0.072 and
  0.064 in ΛCDM, and inverted: those bounds force ε₂₃ ≥ 0.61 / 1.23 / 1.37 (NO). Refutation (iii) is met **in
  ΛCDM only**: KATRIN's m_β < 0.45 eV allows ε₂₃ ≥ 0.006. The NuFIT, Δm², cosmology and KATRIN inputs are as
  relayed.

**What they do not show.**
- They do not show the paper's θ₂₃ claim is wrong *as a statement about the abstract E ⊗ degenerate-H_ν model*;
  that is the gate. They show it does not transfer to the data-fed H_ν.
- H_e = diag(m_ℓ²) rotated by R₂₃(ψ_e), δ_CP = 0, NO m₁ ∈ {0, 0.03} and the R2 → "U R_E(θ) with fixed D"
  family are my operationalization of the R readings (R1-plan.md), not canon. The validator added δ = 197° and
  two more invariants (above). A complex H_e|_E was run only in the 2×2 (cross-check (C)), and non-μτ-block H_e
  was not run.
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

## Cross-check vs paper-crew audit

Validator, item #6: `crosscheck-paper-audit.py` → `run-2026-10-23-crosscheck.txt` (exit 0, every check PASS).
Compared against the flavor-obstruction-paper crew's `AUDIT-theta23-paper.md` (sections (ii), (i), (v)) and
its `analysis/` captures. Own code: no import from `premise_check.py` or the paper crew's `flavor_common.py`.
**Result: agree on every number checked. T0's verdict is unchanged.**

- **(A) Their (ii) vs T0's R2b: it is the same rotation.** Both use U → U(1⊕R(t)) on mass columns 2,3. The
  difference is the input. They impose m₂ = m₃ (illustrative Δ = m₁²−m² = −7.4e-5 eV²), so H_ν is invariant.
  T0's R2b uses the data-fed m₃, so H_ν is not invariant. Reproduced: the flavor 2-3 block gap equals
  |Δ|(1−|U_e1|²) = 2.357743e-05 eV², with 1−|U_e1|² = 0.318613886530; this is exact by the rank-1 form and
  matches to <1e-18 eV². Max|ΔH_ν| is 8.7e-19 and the |U_α1| drift is 0.0. Their angles at t = 5, 10 and 20°
  match to 3 dp. Their θ₁₃ = 0 point ("t = 15.35°, 0.0068° on grid") is at t* = 15.362082° by brentq,
  which equals the closed form atan(tan θ₁₃/s₁₂). There θ₁₂ = 34.3647° (closed form, same) and θ₂₃ = 36.2225°
  (theirs: 36.232° on the grid). For δ = 197°, θ₁₃ ranges over 2.423–34.255°. The lifted coefficient
  max|ΔH_ν(t=20°)|/ε is 0.2908 for δ = 0 and 0.3132 for δ = 197°, flat over ε = 2.5e-3…2.5e-6.
  On T0's U₀ the same rotation moves θ₁₂ as well (33.70 → 34.53 → 33.72 → 26.06 → 10.18° at φ = 0, 10, 30,
  60, 90°). T0's text named only θ₂₃, θ₁₃ and the third column; |U_α1| is fixed (drift 0.0). With m₃ := m₂,
  H_ν is invariant (≤3.3e-19). With T0's data D, max|ΔH_ν| = 2.051e-03 eV². Reconciliation: their "all three
  angles are frame labels when Δm²_atm = 0" is the m₂ = m₃ limit of T0's R2b. Their premise Δm²₃₁ ≈ Δm²₂₁ is
  the tension they deferred to item (iii); T0's part (4) prices it at Σm_ν ≥ 0.327 eV.
- **(B) T0's k=2 content in ‖[H_e,H_ν]‖² is the same effect as their reflection asymmetry.** All three T0
  readings belong to their case 1: one matrix has E as an eigenblock, and the other couples into E through its
  e-row. Their default case reproduced: asymmetry/range 5.6405e-03 (theirs 5.64e-3); minima at 62.240° and
  152.092° with values 4.3639e-04 and 9.8167e-04 (theirs 62.24/152.09°, 4.364e-4/9.817e-4); the ground truth
  is <1e-7. With T0's inputs (ψ_e = 0, δ = 0; m₁-independent, as expected since m₁² shifts H_ν by a
  multiple of 𝟙):

  | reading | k2/k4 | sin(φ₄−2φ₂) | asymmetry/range | minima (°, value) |
  |---|---|---|---|---|
  | R1 | 0.0929 | +0.371 | 1.175e-02 | (48.749, 2.69e-07), (138.498, 2.39e-09) |
  | R2a | 198.4 | +0.0073 | 2.6e-05 | (138.792, 2.94e-06) |
  | R2b | 1.4029 | +0.0114 | 2.531e-03 | (49.044, 2.10e-09), (139.175, 2.39e-06) |

  So the k=2 and k=4 phases are not locked, the function is not a single cos 2(θ+ψ₀), and the minima are
  nonzero and unequal. This is their finding, carried to T0's data-fed setting. Tilt scaling for R1, with
  (θ₁₂, θ₁₃) → λ·(33.7, 8.5)°: the k=2 amplitude equals |e-row of H_ν in E|² to a ratio of 0.99999 at
  λ = 1, ½, ¼, ⅛. The asymmetry falls 1.175e-2 → 3.64e-3 → 9.58e-4 → 2.43e-4, and at λ = 0 it is 3e-16 with
  k2 at 2.7e-22. This is their stated mechanism: the e-row coupling sets the size. T0's R1 k2/k4 ratio and
  R2b k4/k2 ratio (0.093 and 0.71) are reproduced. The effect sits inside T0's "not the paper's single sin²2(θ+ψ₀)".
  It does not touch the minimiser results (θ₂₃ ≈ 90° at the minimiser) or the solar-pair and mass results.
- **(C) Their (v) holds.** For 2000 random complex 2×2 H_e|_E (seed 20261023), min_t 𝓔 matches
  ½δ_e²δ_ν²(1−r²) to 2.5e-15 relative (tolerance 1e-9). T0 used real H_e (δ_CP = 0). Re-running T0's R1/R2b
  with U₀ at δ = 197° changes k2/k4 to 0.0928 (R1) and 1.3811 (R2b) and gives the same unlocked-phase
  structure, with asymmetry/range 1.124e-2 and 2.533e-3. The minima positions move by about 7°. R1's two
  minimum values are unchanged (2.39e-09, 2.69e-07). R2b's change: 3.83e-09 and 2.37e-06, against 2.10e-09 and
  2.39e-06 at δ = 0.

Tolerances: closed forms 1e-9 (the derivations are exact; float noise is ~1e-15). Their printed numbers: 1%
on asymmetry, 0.01° on minima, 0.1% on minimum values (theirs are printed to 3–4 significant figures). The
ground-truth asymmetry tolerance is 1e-7: a first run at 1e-9 failed at 8.9e-9, which is the floor of the axis
search, not signal. That run was not kept as a capture; the script comment records it.
Not shown: section (iii) (Δm²₃₁ tension) and section (iv) (composites) were not run. The inputs (illustrative
spectra; NuFIT as relayed) are shared, not re-fetched.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-premise-check/verify_theta23_obstruction.py
python3 calculations/theta23-premise-check/premise_check.py
python3 calculations/theta23-premise-check/validate-premise-check.py   # validator
python3 calculations/theta23-premise-check/crosscheck-paper-audit.py   # validator, vs paper-crew audit
python3 calculations/theta23-premise-check/validate-challenge-runs.py  # validator, adversary-challenge runs
```
