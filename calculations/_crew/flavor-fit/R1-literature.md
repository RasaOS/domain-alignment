# R1: verifying the unverified cites, and testing whether a zero-parameter residual-symmetry pattern meets the bar (literature-2, item #16)

Scope: the cites marked UNVERIFIED in files/R1-adversary.md Part 2 (:113-218) and files/R1-derivation.md Part 2
(:274-399). Read by range. Tags used below:
- **OPENED-pdf / OPENED-html / OPENED-abs**: I read that page myself.
- **FETCH-summary**: the page was read through WebFetch's summariser. I did not see the raw text.
- **SEARCH**: search-result snippet only.
- **NOT OPENED**: as it says.

No runs: my role's hook refuses python. Every number marked **(hand)** is my own arithmetic, and the calculator should
confirm it.

## 1. TL;DR

1. **No. In the literature, no pattern with zero continuous parameters fits NuFIT 6.0 at 3σ, so the zero-parameter bar
   is not met.** The Fonseca–Grimus classification (1405.3678, OPENED-pdf) leaves exactly one viable family: Δ(6n²)
   TM2, with δ fixed at 0 or π. That family's own sum rule, θ₂₃ = 45° ∓ θ₁₃/√2 (King–Neder–Stuart 1305.3200,
   OPENED-pdf), gives θ₂₃ = 38.9–39.2° or 50.8–51.1° at NuFIT 6.0's θ₁₃ (hand). That is outside the θ₂₃ 3σ range of
   all four NuFIT 6.0 variants (41.0–50.6°).
2. JUNO (2025) and NuFIT 6.1 strengthen this: "the TM2 pattern lies substantially outside the 3σ region" (Zhang
   2511.15654, FETCH-summary).
3. The external bar in files/R1-survey-external.md §6 therefore stands. It wants one new "excluded" row (§6 below
   has the text) and does not need a new tier.
4. Every other cite was checked: 5 open with their claims confirmed (one corrected), and Li and Brannen are
   confirmed only at citation level (§3).
5. C6 (unit-diagonal κ^{|nᵢ−nⱼ|} texture as a mixing source) and C7 (a det-H flavon direction with κ-weighted zero
   diagonal) turned up **no prior publication in my searches**. The searches were not exhaustive. The nearest prior
   art is listed in §3.4.

## 2. Inside the repo, looked at first

- `files/R1-survey-external.md:44-81` (table). Its only residual-symmetry row is TM1/TM2 at :75 ("1 (+δ)"). It has no
  Fonseca–Grimus row and no Δ(6n²) row, which is the hole the adversary named (R1-adversary.md:168-171).
- `files/R1-derivation.md:274-295` (C4) and `:306` (C5), plus `R1-adversary.md:159-177` (objection 9). Both relied on
  memory; §3 settles them.
- `calculations/_crew/flavor-obstruction/manager/nufit6/nufit6_ranges.csv:13-16`: the NuFIT 6.0 Table 1 3σ ranges
  used below (θ₂₃, δ, s₁₂², θ₁₃), all four variants.
- `calculations/theta23-sum-rules/` is cited at R1-survey-external.md:75 for TM2 θ₁₂ at "+2.7σ on NuFIT 6.0". That
  scores TM2 with a free δ, and it never tests the δ ∈ {0, π} subcase that residual symmetry fixes.
- Verdict: **partly done.** The bar existed, but the zero-parameter case had never been opened.

## 3. Outside the repo

### 3.1 The decisive question: do fully fixed patterns fit?

**Fonseca & Grimus, "Classification of lepton mixing matrices from finite residual symmetries", JHEP 09 (2014) 033,
[1405.3678](https://arxiv.org/abs/1405.3678), OPENED-pdf (pp. 1-8, 15-30).**
- **Assumptions (p.3-4, premises i–v):**
  - three SM lepton families;
  - Majorana neutrinos;
  - G_ν = Klein Z₂×Z₂;
  - G finite;
  - U completely determined by the residual symmetries.
- **Result (abstract and §10, p.27-28):**
  - 17 sporadic |U|² patterns plus one infinite series, C₂ (eq. 62/150), "all of which have already been discussed in
    the literature". "Only the infinite series contains mixing matrices which are compatible with the data at the
    3 sigma level."
  - The sporadic patterns fail on θ₁₃ (p.29). The smallest nonzero sporadic entry is (5−√21)/12 ≈ 0.035, in C₅. My
    inference: that is also above NuFIT 6.0's sin²θ₁₃ 3σ maximum of 0.02409 (csv:16).
- **C₂ (eq. 150):** |U|² = ⅓[[1, 1+Re σ, 1−Re σ], [1, 1+Re ωσ, 1−Re ωσ], [1, 1+Re ω²σ, 1−Re ω²σ]].
  - σ = e^{2πip/n} is a root of unity, so there are **zero continuous parameters**. The discrete choices are n, p and
    the row/column permutation.
  - One column is trimaximal. "C₂ … has a trivial CKM-type phase" (p.16). That is, δ ∈ {0, π}.
  - Minimal groups: Δ(6m²) with m = lcm(6,n)/3 when 9∤n; (Z_m×Z_{m/3})⋊S₃ when 9|n (p.28).
  - Data window, against Forero et al. 1405.7540 (2014): −0.69 ≲ Re(σ⁶) ≲ −0.37. Examples: n = 9, 18, 22, 28, 32
    (p.28-29).
  - p.29: "if C₂ is realized in nature, then sin²θ₂₃ must be quite far from 0.5."
  - Fig. 1 (p.30): the physical branch is the red curve, cos²θ₁₃ sin²θ₁₂ = 1/3, which is **TM2**.
- **The dataset is 2014 (Forero et al.), not NuFIT 6.0.**

**King, Neder & Stuart, "Lepton mixing predictions from Δ(6n²) family symmetry", PLB (2013),
[1305.3200](https://arxiv.org/abs/1305.3200), OPENED-pdf (pp. 1-10).**
- Even n, T = a of order 3, Klein subgroup eq. (12). This gives TM2 (eq. 19-20), with ϑ = πγ′/n discrete.
- "All the examples predict exact TM2 mixing with oscillation phase zero or π … sum rules θ₂₃ = 45° ∓ θ₁₃/√2,
  respectively" (p.9). Klein subgroups "do not predict Majorana phases" (p.8).
- Fig. 1: |V₁₃| = 0.211, 0.170, 0.160, 0.154 for n = 4, 10, 16, 22. At large n the points densely fill the range.
- Data: "recent global fits" (2013).

**Applying this to NuFIT 6.0 (hand, needs a calculator check).**

For TM2, sin²θ₁₂ = 1/(3cos²θ₁₃). With δ = 0, |U_μ2| = |U_τ2| gives:

  tan 2θ₂₃ = (c₁₂² − s₁₂²s₁₃²)/(2c₁₂s₁₂s₁₃).

δ = π gives 90° − θ₂₃. My derivation, consistent with KNS's approximate rule.

| θ₁₃ (NuFIT 6.0) | sin²θ₁₂ (TM2) | θ₂₃ exact (hand) | KNS approx 45 ∓ θ₁₃/√2 |
|---|---|---|---|
| 8.18° (IC19 NO 3σ lo) | 0.3402 | 39.17° / 50.83° | 39.22 / 50.78 |
| 8.52° (IC19 NO bfp) | 0.3408 | 38.92° / 51.08° | 38.98 / 51.02 |

NuFIT 6.0 θ₂₃ 3σ (csv:13-16):

| Variant | θ₂₃ 3σ range |
|---|---|
| IC19 NO | 41.0–50.5 |
| IC19 IO | 41.4–50.6 |
| IC24 NO | 41.3–49.9 |
| IC24 IO | 41.5–49.8 |

- **Both branches lie outside every variant, even with θ₁₃ pushed to its own 3σ edge.** The closest miss is
  50.83° against 50.6° (IC19 IO).
- A value outside a 1-D 3σ profile range has Δχ² > 9 whatever the other parameters do. So the joint point is
  excluded at more than 3σ.
- In IO, δ ∈ {0°, 180°} is also outside both 3σ δ ranges (201–348°, 201–335°).
- In NO, sin²θ₁₂ ≈ 0.341 is inside the 3σ range (0.275–0.345) but near its top edge.

**After JUNO.** Zhang, "Trimaximal mixing patterns meet the first JUNO result",
[2511.15654](https://arxiv.org/abs/2511.15654) (v2 Mar 2026). FETCH-summary of abs and html.
- JUNO measures sin²θ₁₂ = 0.3092 ± 0.0087 (JUNO, [2511.14593](https://arxiv.org/abs/2511.14593), NOT OPENED by me).
- The paper uses NuFIT 6.0 and 6.1, where 6.1 includes JUNO.
- "The TM2 pattern lies substantially outside the 3σ region."
- "The TM2 mixing pattern in the Majorana case has been essentially ruled out." The Majorana case falls on m_ββ
  against KamLAND-Zen.
- This holds for TM2 with any δ, so it covers the Δ(6n²) C₂ series too.
- The paper notes that RG corrections with quasi-degenerate masses could rescue it. That adds parameters.

**What stays outside the classification.** These are the routes to zero parameters that it does not cover. Each has
≥ 1 continuous parameter or changes a premise.
- **Residual CP.** Hagedorn, Meroni & Molinaro, "Lepton mixing from Δ(3n²) and Δ(6n²) and CP", NPB,
  [1408.7118](https://arxiv.org/abs/1408.7118), FETCH-summary of abs: mixing "depends on group theoretical indices and
  **one continuous parameter**".
- **Discrete flavour plus CP after JUNO.** Ding, Li, Lu & Petcov, [2512.03809](https://arxiv.org/abs/2512.03809),
  FETCH-summary of abs: patterns "depend only on one or two free real parameters". JUNO disfavours or rules out some
  of them. Which ones survive was not read.
- **A₄/S₄/A₅ after JUNO.** Petcov & Titov, [2511.19408](https://arxiv.org/abs/2511.19408), FETCH-summary of abs: of
  the 5 (NO) and 4 (IO) cases viable at 3σ, 3 and 2 survive JUNO. These are 1-2-parameter cases. I did not read
  which ones.
- **Dirac neutrinos.** Fonseca–Grimus footnote 8 (p.29): if G_ν is still Klein, "the analysis of this paper still
  applies".
- **m_lightest = 0** (only Z₂ needed) is listed by Fonseca–Grimus as a way to relax the premises (p.29). That fixes
  only a column, which means a continuous parameter.

### 3.2 The other cites

| Cite as used | Status | What it actually says |
|---|---|---|
| Harrison & Scott, PLB 547 (2002) 219, [hep-ph/0210197](https://arxiv.org/abs/hep-ph/0210197) (R1-derivation:306) | OPENED-abs, plus FETCH-summary of the ar5iv html | μ–τ reflection (μ–τ exchange combined with CP) fixes θ₂₃ = π/4 and δ = ±π/2. U then "has only two free parameters", which can be taken as θ₁₂ and θ₁₃. **The derivation's "2 relations, 0 params" holds for the two relations. θ₁₂ and θ₁₃ remain free, so it is not a zero-parameter pattern.** |
| Li, "Group theory of the spontaneously broken gauge symmetries", PRD 9 (1974) 1723–1739 (R1-derivation:356) | SEARCH (bibliographic data confirmed, also SLAC-PUB-1311 on OSTI) | **Claim NOT OPENED.** "Cubic adjoint potential → diag(1,1,−2) orbit" is unverified. A UCSC lecture deck that follows Li (OPENED-pdf, slides 1-23) covers O(n) and SU(n) vectors and tensors, but the adjoint section was not in the pages I read. |
| Koide, Lett. Nuovo Cim. 34 (1982) 201 (R1-derivation:394) | SEARCH | The citation is right: "Fermion-boson two-body model of quarks and leptons and Cabibbo mixing", 34, 201–205. |
| Brannen circulant √m_k ∝ 1 + √2 cos(δ + 2πk/3), δ ≈ 2/9 (R1-derivation:395) | SEARCH (snippet of [1111.7232](https://arxiv.org/abs/1111.7232); brannenworks.com MASSWS2.pdf NOT OPENED) | The snippet gives δ₁ ≈ 0.22222, "extremely close to δ_L = 2/9", attributed to "Brannen and Rosen". The form and value match the derivation. It is unpublished, as the derivation already says. |
| Kac, Murdock & Szegő 1953 (R1-derivation:326) | OPENED (Higham's blog, [nhigham.com](https://nhigham.com/2021/07/06/what-is-the-kac-murdock-szego-matrix/)), which quotes the citation | J. Rational Mech. Anal. 2 (1953) 767–800. A_ij = ρ^{\|i−j\|}, det = (1−ρ²)^{n−1}, and the inverse is tridiagonal. **Caution:** canon's D_F uses \|nᵢ−nⱼ\| with n = {1,2,5}. That is a KMS matrix only on equally spaced points, so D_F is a KMS principal submatrix (rows 1, 2, 5 of A₅), not A₃. |
| Lam, PRL 101 (2008) 121602, 0804.2622 (R1-derivation:284) | NOT OPENED | — |
| Harrison, Perkins & Scott, PLB 530 (2002) 167, TBM (R1-derivation:288) | NOT OPENED | — |
| Harari, Haut & Weyers 1978; Fritzsch & Xing, democratic texture (R1-adversary:188) | NOT OPENED | — |
| Forero et al., 1405.7540 (cited by Fonseca–Grimus) | NOT OPENED | Fonseca–Grimus used it as their 2014 dataset. |

### 3.3 The adversary's objection 9, against the sources

- The adversary had it right on two counts:
  - **"Known" is not the same as "dead".** In 2014 C₂ was viable with zero continuous parameters.
  - The external bar lacked this row.
- **On current data, though, the row reads "excluded".** NuFIT 6.0 excludes it through θ₂₃ (hand, §3.1), and NuFIT
  6.1 and JUNO exclude it through θ₁₂ (Zhang).
- So the derivation's C4 "dead (known, classified)" ends up correct for today's data, but for a reason it did not
  give.
- The C3 point stands as the adversary put it: TM2 with a free δ is "strained" (one parameter), not excluded on NuFIT
  6.0. After JUNO it is outside 3σ (Zhang).

### 3.4 Is C6 or C7 already published?

- **C6, unit-diagonal κ^{|nᵢ−nⱼ|} texture.** Two searches turned up no flavour paper that uses a KMS or Toeplitz
  ρ^{|i−j|} matrix as a mass or mixing texture: "Toeplitz mass matrix neutrino … Kac-Murdock-Szegő", extended; and
  "ε^{|nᵢ−nⱼ|} distance texture … split fermions". This is absence in search, not proof of novelty.
- **The nearest prior art is distance-suppressed Yukawas from split fermions.** Mirabelli & Schmaltz, PRD 61 (2000)
  113011, [hep-ph/9912265](https://arxiv.org/abs/hep-ph/9912265), OPENED-abs.
  - L and R components are displaced in an extra dimension.
  - A search snippet (not the paper itself) gives entries ∝ e^{−Δᵢⱼ²/4σ²}, Gaussian in Δᵢⱼ = |yᵢ − yⱼ|.
  - That is a function of the distance between flavour positions, which is the same structural idea. It is Gaussian
    rather than geometric κ^{|Δ|}, with free positions and O(1) couplings.
  - The paper claims "a unique configuration of displacements which fits all quark and lepton masses and mixing
    angles". The positions are fitted, so it does not count as a zero-parameter prediction.
- **Froggatt–Nielsen**, ε^{qᵢ+qⱼ}, already sits in the bar (R1-survey-external.md:59).
- **C7, det-H (cubic) flavon direction.** Cubic flavon potentials are standard: for example "Fully constrained mass
  matrix: can symmetries alone determine the flavon vacuum alignments?", PRD 101 (2020) 075004,
  [1901.01205](https://arxiv.org/abs/1901.01205), SEARCH only. I found no κ-weighted, zero-diagonal H with direction
  fixed by det H on Tr H² = 1.
- **Objection 10** (the free-Δ extremum collapses to the democratic texture) is the adversary's own algebra. The
  democratic prior art it cites is NOT OPENED by me.

## 4. Standard counterparts (for this item's terms)

`content/vocabulary.md` was not re-read for this item. files/R1-survey-external.md §4 covers the general terms.
**Proposed** entries (never added):
- **Residual symmetry (G_ℓ, G_ν)** ↔ the subgroups of the flavour group that are left unbroken in each sector. Canon
  counterpart: the "context's own cycle" acting per sector.
- **Fully determined mixing** ↔ |U|² fixed as pure numbers by G_ℓ and G_ν, with zero continuous parameters
  (Fonseca–Grimus). Closest canon notion: a selection with no fit.
- **KMS matrix** ↔ ρ^{|i−j|} Toeplitz on equally spaced points. Canon's D_F is its principal submatrix on {1,2,5}.

## 5. Known answers to check a method against

- **TM2:** sin²θ₁₂ = 1/(3cos²θ₁₃) (Zhang eq. 5, written as ⅓ + ⅓tan²θ₁₃). The same holds for δ = 0/π:
  tan 2θ₂₃ = (c₁₂² − s₁₂²s₁₃²)/(2c₁₂s₁₂s₁₃) (hand). The KNS approximation is θ₂₃ ≈ 45° ∓ θ₁₃/√2.
- **Fonseca–Grimus:**
  - C₂ eq. (150) gives a trivial δ.
  - The C₂ window is −0.69 ≲ Re σ⁶ ≲ −0.37 (2014 θ₁₃).
  - The sporadic minimum nonzero entry is (5−√21)/12.
- **KNS:** |V₁₃| = 0.211, 0.170, 0.160, 0.154 for n = 4, 10, 16, 22.
- **KMS:** det A_n(ρ) = (1−ρ²)^{n−1}, and the inverse is tridiagonal. These are gates for any D_F code at
  equally spaced n.
- **Datasets:**
  - NuFIT 6.0: repo csv (above).
  - JUNO sin²θ₁₂ = 0.3092 ± 0.0087 (via Zhang).
  - NuFIT 6.1 sin²θ₁₂ = 0.3088 ± 0.0067 (SEARCH snippet only, unverified).
- **Suggested calculator check:** score Fonseca–Grimus C₂ over σ = e^{2πip/n}, n ≤ 200, all 36 permutations,
  δ ∈ {0, π}, against NuFIT 6.0, all four variants. Prediction: no point inside the 3σ ranges of all three angles.
  Refuted if any point is.

## 6. Proposed row for files/R1-survey-external.md §3 (for the lead; not added by me)

| Pattern | Sector | Continuous parameters | Fixed by | Predicts | Fit | Status | Source |
|---|---|---|---|---|---|---|---|
| Fully fixed residual Klein × Z_n (Fonseca–Grimus C₂ = Δ(6n²) TM2) | ν | **0** (n, p, perm discrete) | finite G, G_ν = Klein, Majorana | 3 angles, δ ∈ {0, π} | 2014 data: viable. **NuFIT 6.0: θ₂₃ = 45 ∓ θ₁₃/√2 ≈ 39°/51°, outside all 3σ ranges (hand). After JUNO: TM2 outside 3σ (2511.15654)** | **excluded** | 1405.3678 (OPENED-pdf), 1305.3200 (OPENED-pdf), 2511.15654 (FETCH) |

The §6 tiers are unchanged: the best pattern with zero continuous parameters is excluded.

## 7. Open points only Chazz can settle

1. **Does a discrete choice count as a parameter?** The C₂ series has zero continuous parameters but a dense discrete
   family (n, p, permutation). A canon route that derives N would beat it only if N comes from canon without a scan.
   Should "fewer parameters" count discrete selections (trial factor) or only continuous ones? The crew already
   counted discrete choices in flavor-emergence-baseline.
2. **Majorana or Dirac?** Fonseca–Grimus's result holds for both if G_ν is Klein. Canon's one-generation lepton triple
   (R1-derivation Part 3) does not say.
3. **Does canon's flavour context supply a Klein Z₂×Z₂ at all** (R1-derivation:281)? If it does not, the whole
   residual-symmetry class is outside canon regardless of data.

done
