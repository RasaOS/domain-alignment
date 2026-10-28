# R1 — internal survey: what the spectral triple + alignment operator fix vs fit (literature, item #1)

Read-only survey, 2026-10-24. Nothing was run by me; every number below is quoted from a committed capture
or a source file, with its path. Repo paths are relative to the crew worktree; `~/rAI/Flavor` is the
Yukawa-Emergence checkout.

## 1. TL;DR

1. **No, the ask isn't answered, and nothing in the repo yet predicts a Yukawa or PMNS number.** Every flavor number
   the canon quotes has already been audited as fit or chosen: masses, δ_CP, m₃, θ₂₃ and the Cabibbo angle.
2. Honest count for the canon §5 construction: **8 free reals for 7 outputs** (`calculations/yukawa-hierarchy/`).
   The one genuine κ-output is an *ordering* of small, CKM-sized angles. It can't make a PMNS-sized angle
   (`flavor-transport/` Test H).
3. The "no continuous parameters" emergence code (`~/rAI/Flavor/main_emergance_2.py`) swaps continuous inputs for
   about 20 discrete choices: 12 integer charges, the angle denominators 28/36/45/5, and a permutation picked by χ².
   Its own capture gives CKM θ₂₃ = θ₁₃ = 0 and lepton angles 13.9°/69.0°/31.4°.
4. Dead: SU(3)_A, κ→hierarchy, δ_CP = −87°, 𝓔-argmin→θ₂₃, the 1-3-7 transport layer, v1 Theorem 2, and all eleven
   θ₂₃ candidates (T0–T4, D7–D12).
5. Still open and untested: the three-sector **cyclic frustration** (the one internal object that forbids zero
   mixing at the minimum), the cubic Higgs invariant Tr(H³), and rebuilding the triple on the v0.27.0 sub-cycle
   sectors. §2.4 lists them.

## 2. Inside the repo

Verdict: **not done**. The setup is audited thoroughly. Prediction is absent.

### 2.1 What the setup is (canon)

- `content/framework/spectral-triple.md:22-48`: the triple (A_geom⊗ℂ³, H_geom⊗ℂ³, Φ̂⊗1+γ⊗D_F). Flavor points
  {1,2,5}, (D_F)_ij = κ^{|nᵢ−nⱼ|}, κ ≈ 0.24. A_F = ℂ³ is **abelian** (`:222`), KO-dim 1, and it is a one-generation
  prototype with 3 modes (`:226`).
- `:50-65` (v0.20.5): the divisor set is the projector algebra's *input*, not a Dirac-derived output.
- `:163-206` §5: M_f = D_F + H_vev, with masses m₃,₂ ≈ 1±κ(1+α₁) and m₁ ≈ 1−κ⁴(1+α₃)²−κ⁶(1+α₂)².
  Mixing goes θ₁₂ ≈ κ(1+α₁)/2, θ₂₃ ~ κ³, θ₁₃ ~ κ⁴. δ = φ₁₂+φ₂₃−φ₁₃. The canon already labels this a
  **fit/consistency construction** (v0.20.3).
- `:229-234` §7: the "chiral extension" promotes A_F to ℂ⊕ℍ⊕M₃(ℂ). That is Connes' SM finite algebra, and it
  isn't built anywhere in the repo.
- `content/framework/flavor-alignment.md:53-70` (Thm 2: A = αH_e+βH_ν unique) and `:72-123` (Thm 3: corrected
  v0.20.1). 𝓔's minimum is θ₂₃ → 0, and the measured value enters through `pmns_score` targets.
- `content/framework/operator-system.md:79-106`: the triadic functional E_△. Its real content is **cyclic
  frustration**: min E_△ > 0 even for isospectral sectors.
- `content/framework/selection-rule.md:96-134` (v0.27.0): the allowed set is V_m = m·ℤ_N, one sector per m | N.
  **spectral-triple.md was not re-stated after v0.27.0.** `:30` still reads H_geom = Span{|n⟩ : n ∈ D₃₆₀ ∩ D_N}, and
  the flavor points {1,2,5} are divisors chosen under the old reading.
- `content/EQUATIONS.md:161-163`: the triple row still says "one geometric coupling κ_A setting all the Yukawa mass
  hierarchies" (`:161`). That conflicts with the A-SM row (`:162`) and with the v0.20.3 reconciliation (`:323-334`).

### 2.2 Fixed vs fitted: the parameter ledger

**(a) Canon §5 lepton construction**, from `calculations/yukawa-hierarchy/README.md:57-65`, `run-2026-07-19.txt`:

| Input | Status | Evidence |
|---|---|---|
| flavor points {1,2,5} | discrete choice (exponents 1,3,4) | spectral-triple.md:36; not derived from any context's symmetry |
| κ ≈ 0.24 | **fitted**: κ ≈ √(m_μ/m_τ), a mass-ratio fit | `calculations/coupling-coincidence/` (spectral-triple.md:144-148) |
| α₁, α₂, α₃ (VEV terms) | **fitted**: α₁ = 2.70, α₃ = 16.35, α₂ undetermined | yukawa-hierarchy README:62 |
| overall scale | **fitted** (0.0468 eV, chosen to hit √Δm²_atm) | :64 |
| φ₁₂, φ₂₃, φ₁₃ | **free**: δ is uniform over them | :63 |
| **total** | **8 free reals ≥ 7 outputs** | :65 |

What κ alone gives: eigenvalues {0.760, 1.000, 1.241}, a 0.21-decade spread against the leptons' 3.54 decades, so
κ carries about 6% of the hierarchy and α carries about 94% (:59-61).
Derived: only the *ordering* θ₁₂ > θ₂₃ > θ₁₃, and it is CKM-sized. The largest folded PMNS-like θ₁₃ is 0.046°
against 8.6° measured (`calculations/flavor-transport/` Test H, README index line 188).

**(b) Alignment operator (flavor-alignment §3-4).**
- α/β is one real ratio.
- The μ–τ rotation angle θ is the θ₂₃ degree of freedom itself, set by scoring against 45°/49°
  (`calculations/flavor-transport/CODE-AUDIT.md`, EQUATIONS.md:351-362).
- So it is **≥ 1 fitted parameter for 1 output, with no prediction.**
- The degenerate-plane premise fails on data: with NuFIT-fed H_ν, gap/mean is 1.1–1.9. The near-flat pair is the
  *solar* pair (`calculations/theta23-premise-check/`).
- Thm 2's uniqueness is false as stated; A = H_e² is a counterexample (`calculations/_crew/flavor-obstruction/lab/CANON-PROPOSALS.md:54-60`).

**(c) Yukawa-Emergence "emergence" pipeline.** Sources: `~/rAI/Flavor/main_emergance_2.py`, capture inside
`~/rAI/Flavor/research-development/v5/Paper-emergent-4-x11.txt`. The docstring says "No continuous Yukawa parameters
are introduced; only discrete integer exponents" (`main_emergance_2.py:354-355`). The discrete inputs:

| Input | Where | Role |
|---|---|---|
| 12 integer charges q_{s,g} (u:[4,8,0], d:[5,5,0], e:[4,0,3], ν:[6,5,4]) | :357-366 | "chosen so that … the sorted mass ratios … approximate the observed SM hierarchies" (:346-348): **fitted by hand** |
| β = 1, kernel α = 3, form exp(−αλ²) | :326-332, :664-667 | chosen |
| phase couplings w₆ = w₅ = 1 (harmonics 6, 5), N = 200, seed 42, keep_fraction 0.05 | :149-169, :606-626 | chosen |
| θ_C = 2π/28 (cab_denom) | :399-401 | **Cabibbo is an input**: output θ₁₂_q = 0.2244 rad = 2π/28 |
| φ-order 5 → 72° rotations P_φ12, P_φ23 | :399-403 | chosen |
| N_SOLAR = 36, N_REACTOR = 45 → θ₁₂ν = 10°, θ₁₃ν = 8° | :408-424 | chosen |
| e/ν region assignment: 36 permutations, **best χ² kept** | Paper-emergent-4-x11.txt:42-129 | selected against data |

The scoring is loose: σ_log = 0.3 per mass ratio and σ = 0.2 rad (≈11.5°) per angle (`main_emergance_2.py:514, 522`).
The capture's best total is χ² ≈ 11.90 (`Paper-emergent-4-x11.txt:755-790`). Mass ratios land within ~factor 1.3.
CKM: θ₂₃_q = 5.4e-17 and θ₁₃_q = 3.4e-17, both **zero**, yet they score χ² 0.04/0.00 because σ is 0.2 rad.
Leptons: 0.2427/1.204/0.5481 rad, i.e. 13.9°/69.0°/31.4° against targets 33.5°/45.0°/8.6°.
A second capture in the same file's trailer (`main_emergance_2.py:839-851`) shows mass ratios near 1e-12, with χ²
contributions of 579–980 each. That is a different configuration, and I could not tell which one is current.
**Read:** with the discrete choices counted, this pipeline has more inputs than the 12 observables it scores. It
doesn't reproduce CKM θ₂₃/θ₁₃ or any PMNS angle.

**Reference count, standard:** the SM flavor sector with massive neutrinos has 20 parameters (Dirac) or 22
(Majorana). The tally: 6 quark masses + 4 CKM + 3 charged-lepton masses + 3 ν masses + 4 PMNS (+2 Majorana phases).
Item #2 sets the published-model bar against this count.

### 2.3 Dead: closed, don't re-run (topic folders)

| Claim / route | Verdict | Topic |
|---|---|---|
| SU(3)_A from the 2-3 lattice | [T₂,T₃] = 0; closure is su(2)⊕sp(2), dim 13 | `triad-first-tests/`, `ncg-framework-map/` |
| κ sets all Yukawa hierarchies; δ_CP = −87°; m₃ = 0.058 eV | fit / free-phase choice / scale fit | `yukawa-hierarchy/` (+CODE-AUDIT) |
| g ≈ 0.204, λ ≈ 0.224, κ ≈ 0.24 linked | coincidence (~1-in-10 null) | `coupling-coincidence/` |
| Tr(H⁴) triadic term | spurious; Tr(H⁴) = ½Tr(H²)² | `higgs-traces/` |
| 𝓔 argmin gives near-maximal θ₂₃ | argmin co-diagonalizes, θ₂₃ → 0 | `flavor-transport/` G |
| κ-hop operator gives PMNS angles | max θ₁₃ = 0.046° | `flavor-transport/` H |
| 1-3-7 transport layer explains flavor | all five gates fail | `flavor-transport/` |
| mirror-SSB picks θ₂₃ | no clean signal; rotor→angle map is free | `mirror-orientation-null/` |
| exact μ–τ degeneracy premise on data | fails; the flat pair is the solar pair | `theta23-premise-check/` |
| T1 RG running | fails (b) | `theta23-rg-running/` |
| T2 Majorana phase / μ–τ reflection | fails (b); the reflection is an input | `theta23-majorana-phase/` |
| T3 harmonic labels | fails; r* is a unitarity identity | `theta23-harmonic-label/` |
| T3b external harmonic frame | fails (b) | `theta23-harmonic-frame/` |
| T4 fourth direction (3+1) | fails (a) and (b) | `theta23-fourth-direction/` |
| D7/D8 sum rules, QLC | no rule special on θ₂₃(δ) | `theta23-sum-rules/` |
| D9 anarchy | Haar not disfavoured (p 0.35–0.49) | `theta23-anarchy/` |
| D10 modular τ = i | θ₂₃ = 36.2°/53.8°, outside every 3σ window | `theta23-modular-fixed-points/` |
| D11 J-extremum | octant-blind at all orders | `_crew/flavor-obstruction/manager/FINAL-REPORT.md:44` |
| D12 Littlest Seesaw n = 3 | fits (θ₂₃ 45.4/44.6°) but not special against its plane | `theta23-littlest-seesaw/` |
| v1 Thm 2 uniqueness | false (A = H_e²) | `_crew/flavor-obstruction/lab/CANON-PROPOSALS.md:54` |

### 2.4 Pieces that could still yield a prediction (untested; listed, not endorsed)

1. **Cyclic frustration (E_△).** Pairwise alignment always relaxes to zero mixing (`flavor-transport/` G). The one
   internal result that *forbids* zero mixing at the minimum is min E_△ > 0 for three mutually incompatible
   sectors (`triadic-simplex/`, `operator-system.md:102-106`). Nobody has minimized E_△ (or a four-sector u, d, e, ν
   version) over the rotations and then read off the mixing angles. If the frustrated minimum fixes angles from
   mass spectra alone, the angle count drops to zero continuous parameters. Ground truth to check against: the
   Hoffman–Wielandt bound already validated in that topic.
2. **κ ordering on the quark sector.** The κ-hop ordering is CKM-like and fails PMNS. No topic scores it against
   CKM. The exponent pattern on {1,2,5} is 1:3:4, while Wolfenstein's is λ:λ²:λ³. Test: fix κ from one quark input,
   predict the other CKM entries, and run a look-elsewhere control over point triples. Caveat: per
   `coupling-coincidence/` the triple as built is lepton-only and can't produce λ, so this needs the chiral
   extension or a quark copy.
3. **Cubic invariant det H = ⅓Tr(H³) = 2Δ₁₂Δ₁₃Δ₂₃κ⁸** (`higgs-traces/`). It is a candidate potential term that ties
   the three VEV differences together. It could cut the 3 free α to fewer. Untested.
4. **Re-derive the flavor points under v0.27.0.** Under the sub-cycle law the divisors index sectors and the modes
   are V_m. The choice {1,2,5} (and H_geom) is stale. If some context's sector structure *selects* three points, κ's
   exponents become derived, not chosen. Whether flavor space has its own context, and which, is a canon question
   (§6).
5. **The residual-symmetry route.** `theta23-harmonic-label/` found that flavor-diagonal labels act as the
   charged-lepton residual Z_N generator. That is the entry to direct model building (Lam; Fonseca–Grimus).
   There, Z_N (charged leptons) × Z₂×Z₂ (neutrinos) fixes PMNS columns with zero continuous parameters. D7 already
   showed the resulting TM1/TM2 sum rules aren't special on θ₂₃. What remains untested is whether the theory's own
   context fixes N, and the group, without choice.
6. **An honest likelihood for the emergence pipeline.** Rescore `main_emergance_2.py` with PDG/NuFIT σ in place of
   σ = 0.2 rad / 0.3 dex, and count the discrete choices as parameters with a look-elsewhere factor. That gives the
   baseline any new construction has to beat.

## 3. Outside the repo

Item #2 covers this. The prior crew's reading is on file and I re-use it as cited there; I did not re-open those
pages for this item. It covers: NuFIT 6.0 (arXiv:2410.05380, transcribed to `calculations/_crew/flavor-obstruction/manager/nufit6/`),
Lam PLB 656 (2007) 193, Fonseca–Grimus 1405.3678, Feruglio 1706.08749, Antusch et al. hep-ph/0305273,
BRSM hep-ph/9810328 and Drensky math/0506614 (`FINAL-REPORT.md:58-63`).

Standard result, stated from knowledge and **not re-opened here**: in Chamseddine–Connes–Marcolli (hep-th/0610241)
the Yukawa matrices are moduli of the finite Dirac operator, i.e. free inputs. That matters for §7's chiral
extension: promoting A_F to ℂ⊕ℍ⊕M₃(ℂ) inherits that freedom unless an extra principle fixes D_F.

## 4. Standard counterparts

`content/vocabulary.md` already maps:
- alignment operator → linear pencil of Hermitians (:153)
- alignment functional → Procrustes / simultaneous-diagonalization objective (:154)
- Alignment Spectral Triple → real even spectral triple (:159)
- flavor points {1,2,5} → geometrized Yukawa texture (:161)
- residual orientation obstruction → degenerate-eigenspace gauge freedom (:164)
- 𝓔 → commutator-norm variational principle (:166)

Stale: `:161` still says κ "encodes all Yukawa hierarchies from one geometric coupling", which contradicts v0.20.3.
**Proposed fix (not made):** "… κ ≈ 0.24 sets the mixing *ordering*; magnitudes are fit by the VEV terms
(v0.20.3)".

Proposed new entries (not added):
- **κ-hop ordering θ₁₂ > θ₂₃ > θ₁₃ ~ κ, κ³, κ⁴** ↔ Wolfenstein / Froggatt–Nielsen texture (powers of a small
  parameter)
- **cyclic frustration (E_△)** ↔ frustrated simultaneous diagonalization / geometric frustration
- **flavor-diagonal harmonic label** ↔ residual-symmetry generator (Lam)
- **integer sector charges q_{s,g}** ↔ Froggatt–Nielsen U(1) charges

## 5. Known answers to check a method against

- NuFIT 6.0 best fits and ranges, transcribed with provenance: `calculations/_crew/flavor-obstruction/manager/nufit6/nufit6_central.csv`,
  `nufit6_ranges.csv` (also `~/rAI/Flavor/analysis/data/`). IC24-with-SK NO: θ₁₂ 33.68°, θ₁₃ 8.56°, θ₂₃ 43.3°,
  δ 212°, Δm²₂₁ 7.49e-5, Δm²₃₁ 2.513e-3 eV².
- Lepton masses used in prior topics: m_e = 0.5110, m_μ = 105.66, m_τ = 1776.86 MeV (`calculations/yukawa-hierarchy/yukawa_audit.py:29`).
  Quark masses and CKM need PDG values that no topic has transcribed yet. The emergence code's TARGETS
  (`main_emergance_2.py:485-498`) are rough, unsourced, and shouldn't serve as ground truth.
- Gates already reproduced, reusable: the Hoffman–Wielandt minimum of E_direct (`triadic-simplex/`); Feruglio τ = i
  mixing to 1e-16 (`theta23-modular-fixed-points/`); the LS n = 3 predictions (`theta23-littlest-seesaw/`); Antusch
  RGEs to ≤ 9.3e-8 (`theta23-rg-running/`); Grimus–Lavoura reflection to ≤ 2e-12 (`theta23-majorana-phase/`).

## 6. Open points only Chazz can settle

1. **Does flavor space have its own context cycle, and what is it?** The projector-context rule forbids importing
   ℤ₃₆₀ (flavor-alignment.md:101-104 already says the code's ℤ₃₆₀ "is not flavor space's own cycle"). Without an
   answer, the flavor points {1,2,5} remain a choice.
2. **After v0.27.0, are the flavor points sectors (m | N) or modes (V_m)?** spectral-triple.md §1 needs re-stating
   either way.
3. **Do discrete choices count as parameters for the goal?** That covers integer charges, angle denominators,
   point sets, and permutations selected by χ². If they count, the emergence pipeline is not zero-parameter. The
   ruling sets the benchmark.
4. **Is the quark sector in scope?** The triple as built is lepton-only and one-generation.
5. **Pending from the prior crew** (`FINAL-REPORT.md:75-82`): register paper v2; candidate entries 2a–2c; the
   lepton harmonic labels; a harmonic frame; H_e on a sterile direction; rank > 1 seesaw η; and the mandatory
   restatement of v1 Thm 2 in flavor-alignment.md §3.
6. **Stale canon lines to rule on** (flagged, not edited): EQUATIONS.md:161 and vocabulary.md:161 ("all Yukawa
   hierarchies"); spectral-triple.md:30 H_geom under v0.27.0.
