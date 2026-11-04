# Survivor P4c-e1-T1: island and predictions (#24, R1)

**Modification, not canon.** P4c-e1-T1 is M5 × C7 with the heavy state pinned on |5⟩, U_e = 𝟙, under the type-I
reading (`FIXFORWARD.md`; `README.md` "Fix-forward (#21)"). Its reading and its e-row labelling are unruled.

**Later note (#21 Addendum B, `run-2026-10-24-e2-survivor.txt`).** P4c-e1 also survives under the E2 reading, at a
different PSD point found by validator-2 (#26): χ²₄ 2.42 at (r, t) = (−0.12826, 0.32966). Its Σm_ν = 0.158-0.160 eV is
excluded by DESI DR2 ΛCDM and by Planck 2018 + BAO. This file covers the type-I point only. The record is in
`README.md` under "Addendum B results".

Script `survivor_island.py`, which imports `fixforward_modifications.py` and `fixforward_check.py` (no copies).
Capture `run-2026-10-24-survivor.txt`. Data: `data/cosmology_bounds.csv` (DESI DR2, Planck 2018; data, not canon).

## Pre-registration (committed before the script produced any number)

### Question

How large is the survivor's (r, 1/M) island, how fine-tuned is it, and what does it predict for the observables it
was not fit to (absolute masses, Σm_ν, m_β, m_ββ, δ, the θ23 octant)? Does it survive a ±1σ change of κ, taken from
its canon definition?

### Inputs (fixed)

- **Configuration.** `ff.mk_configs(...)["F-P4c-e1-T1"]` at κ = 0.24 (the value the survivor was found at).
- **Scoring.** `fixforward_check.score4`: the minimum over spectrum-consistent labellings × {IC24 NO, IO} of D₄
  and of χ²₄, both on the 3 angles + R.
- **Best point.** The captured (r, t) = (2.7217475, 1.9408967), with t = asinh(1/M), refined locally by
  Nelder–Mead.
- **Absolute scale.** s² = Δm²31 / (m3² − m1²), with Δm²31 the IC24 NO bfp, applied to the labelled model masses
  (arbitrary units). Under IO (if the labelling there is IO) it is |Δm²32| / |m3² − m2²|.
- **Derived masses.**
  - Σm_ν = s(m1 + m2 + m3).
  - m_β = s·√(Σ_i |U_ei|² m_i²).
  - m_ββ = s·|Σ_i U_ei² λ_i|. Here λ_i are the **signed** eigenvalues of m_ν = N(y), so each sign is the model's
    Majorana phase (0 or π), and U is the labelled PMNS.
  - With U_e = 𝟙 this equals s·|(m_ν)_{ee}|, where e is the flavor point the labelling calls e. That equality is a
    gate.
- **δ.** J = 0, so δ ∈ {0, π}, read by `sm.pmns_angles` (rephasing-invariant cos δ).
  - It is scored against the **committed NuFIT 6.0 Table 1 IC24 row** of its ordering: bfp, ±1σ, 3σ range. The
    report gives inside 1σ, inside 3σ, and an asymmetric-Gaussian pull.
  - **This is not the NuFIT Δχ² profile.** The profile is not committed, and nu-fit.org refused connection on
    2026-10-24. If it is committed later, a new run scores it.
- **θ23 octant.** Lower if θ23 < 45°. Compared with the IC24 bfp of the ordering.
- **κ stability.**
  - Canon definition: κ ≈ √(m_μ/m_τ) (`spectral-triple.md:145`, "a mass-ratio fit").
  - κ_def = √(m_μ/m_τ) at M_Z (Huang–Zhou, `flavor-emergence-baseline/data`), with σ_κ = κ_def · ½ · σ_rel(m_μ/m_τ)
    (σ_rel by quadrature).
  - Evaluated at κ ∈ {0.24, κ_def − σ_κ, κ_def, κ_def + σ_κ}:
    - (i) at the fixed best (r, t);
    - (ii) re-optimised: local Nelder–Mead from the best point plus 16 seeded starts in the island search box.
  - The C7 direction is recomputed at each κ.
  - A labelled sensitivity sweep is added: κ = 0.24 + {−0.01, −0.005, −0.001, +0.001, +0.005, +0.01}, re-optimised
    as in (ii). It is there because σ_κ is expected to be tiny.

### Island map

- **Grid.** A 401 × 401 grid in (r, t), centred on the refined best point, with half-widths (0.05, 0.05). If either
  region touches the box edge, both half-widths double and the grid is redone, up to 8 times.
- **Regions.**
  - A = {χ²₄ ≤ χ²₄,min + 4};
  - B = {D₄ = 0}, inside the 3σ box on all 4 observables.
- **Reported per region:**
  - area in (r, t);
  - area in (r, y = 1/M) (Jacobian cosh t);
  - extents in r and t;
  - the count of connected components (4-neighbour);
  - the min/max of Σm_ν, m_β, m_ββ, θ23 and δ over the region.
- **Fine-tuning measures:**
  - (i) area fraction f = area(r, t) / area of the #21 search domain [−5, 5] × [−asinh 10³, asinh 10³];
  - (ii) the Barbieri–Giudice-type sensitivity Δ_BG = max over the 4 observables O and p ∈ {r, y} of |∂ln O/∂ln p| at
    the best point (central differences, step 1e-6 relative).

### Gates

- **S1.** The captured survivor (χ²₄ 2.04288; angles 33.9394/8.5977/42.2533; R 0.030039) is reproduced to 1e-4.
- **S2.** The mass formulas on a hand-built case.
  - U = PDG(NuFIT IC24 NO bfp), δ = 0, with masses (0, √Δm²21, √Δm²31) and signs (+, −, +).
  - m_ββ must equal |c12²c13²·0 − s12²c13²m2 + s13²m3| (closed form).
  - m_β must equal √(s12²c13²m2² + s13²m3²).
  - The scale rule must return s = 1.
- **S3.** The area estimator on a known ellipse. For χ² = (x − x0)ᵀA(x − x0), the area of {χ² ≤ 4} is 4π/√det A.
  It must be reproduced to 1% on the same grid machinery.
- **S4.** The δ reader. A real PDG U at δ = 0 and at δ = π returns 0 and 180.
- **S5.** The m_ββ route agrees: Σ U_ei² λ_i = (m_ν)_ee at the survivor (U_e = 𝟙), to 1e-12.

### Predictions (written before running)

- The island is small. #21 found 0 of 150801 grid points (step 0.02 in r, 0.05 in t) in the D₄ box, so the B area is
  expected below about 1e-3 in (r, t).
- No numerical prediction for Σm_ν, m_β, m_ββ, δ or the octant. The #21 capture's ratio m_lightest/m_heaviest 0.18849
  implies a non-zero m1, so Σm_ν is expected above the NO minimum. Its value is not worked out here.

### Refutation / reporting clauses

- **Cosmology.**
  - Excluded at DESI DR2 (ΛCDM, 95%) if Σm_ν > 0.0642 eV over the whole of region B.
  - Excluded at Planck 2018 + BAO if > 0.12 eV over the whole of B.
  - Partial overlap is reported as such. These are data comparisons, not canon.
- **δ.**
  - Disfavoured if outside the IC24 3σ range of its ordering.
  - Reported, not decided, if inside 3σ but outside 1σ.
- **κ-fragile** if D₄ = 0 is lost after re-optimisation at κ_def or at κ_def ± σ_κ.
- Whatever the outcome, the survivor stays a 2-parameter fit of an unruled modification. Nothing here moves canon.
- A gate failure stops interpretation.

### Equations, read aloud

- **s² = Δm²31 / (m3² − m1²):** s squared (the absolute mass scale) equals delta-m-squared three-one (the measured
  atmospheric splitting) over m3 squared minus m1 squared (the model's third and first masses, in arbitrary units).
- **Σm_ν = s(m1 + m2 + m3):** sigma-m-nu (the sum of the neutrino masses) equals s times the sum of the three model
  masses.
- **m_β = s √(Σ_i |U_ei|² m_i²):** m-beta (the effective mass in tritium beta decay) is s times the square root of the
  sum over i of the squared absolute value of U-e-i (the electron row of the mixing matrix) times m_i squared.
- **m_ββ = s |Σ_i U_ei² λ_i|:** m-beta-beta (the effective mass in neutrinoless double-beta decay) is s times the
  absolute value of the sum over i of U-e-i squared times lambda-i (the signed i-th eigenvalue of the light neutrino
  mass matrix; its sign is the Majorana phase, 0 or π).
- **κ_def = √(m_μ/m_τ), σ_κ = κ_def · ½ · σ_rel:** kappa-def is the square root of m-mu over m-tau (the muon and tau
  masses). Sigma-kappa is kappa-def times one half times sigma-rel (the relative error of that mass ratio).
- **Δ_BG = max |∂ln O/∂ln p|:** delta-BG (the Barbieri–Giudice fine-tuning measure) is the maximum over observables O
  and parameters p of the absolute value of the partial derivative of the log of O with respect to the log of p.
- **Area of {χ² ≤ 4} = 4π/√det A:** the area of the region where chi-squared is at most four equals four pi over the
  square root of the determinant of A (the matrix of the quadratic form).

## Results (run-2026-10-24-survivor.txt, commit 67f2fba; 15.4 min)

**Modification, not canon.** Every number below is from the capture. The cosmology and NuFIT values are data, not
canon.

**Gates** (capture :14-18): all pass.

| gate | check | result |
|---|---|---|
| S1 | captured survivor | χ²₄ 2.04288, angles 33.9394/8.5977/42.2533, R 0.0300392 |
| S2 | m_ββ, m_β, scale on the hand-built NO case | m_ββ 1.491929e-3 = closed form; m_β 8.843009e-3 = closed form; s = 1.0 |
| S3 | ellipse area | 0.0855014 against 4π/√det A = 0.0855033 |
| S4 | δ reader | 0, 180 |
| S5 | m_ββ two routes | 9.284347541162e-3 both |

**Best point (κ = 0.24)** (capture :20-33).

- **Location.** (r, t) = (2.721747463, 1.940896701), so 1/M = 3.4107093 (M = 0.29319415).
- **Fit.** χ²₄ = 2.04288 at 2 dof (exact log10 p_loc −0.444). NO, labelling rows (2, 0, 1), cols (1, 2, 0).
- **Predictions (outputs not fit), with the scale fixed by NuFIT 6.0 IC24 NO Δm²31:**

| quantity | value |
|---|---|
| m1, m2, m3 | 0.009622, 0.012964, 0.051045 eV |
| eigenvalue signs (Majorana phases 0, 0, π) | +, +, − |
| Σm_ν | 0.073630 eV |
| m_β | 0.013105 eV |
| m_ββ | 0.009284 eV |
| Δm²21 (implied, not set) | 7.54885e-5 eV² |
| δ | 0° (J = 0) |
| θ23 | 42.2533°, lower octant (NuFIT IC24 NO bfp 43.3°, also lower) |

- **Cosmology** (data, not canon; `data/cosmology_bounds.csv`):
  - **Excluded** by DESI DR2 + CMB, ΛCDM (arXiv:2503.14744): Σm_ν < 0.0642 eV (95%).
  - Allowed by Planck 2018 + BAO (arXiv:1807.06209): < 0.12 eV.
  - Allowed by DESI w0waCDM: < 0.163 eV.
- **δ against NuFIT 6.0 IC24 NO Table 1** (bfp 212, +26, −41, 3σ 124-364):
  - δ = 0 sits inside 3σ, because 360 lies inside 124-364, and outside 1σ.
  - The asymmetric-Gaussian pull is 5.69. That is **not** the Δχ² profile. The profile is not committed, and
    nu-fit.org refused connection. Under the pre-registered clause, this is "reported, not decided".
- **Fine-tuning.** Δ_BG = 79.84, the maximum |∂ln O/∂ln p|. It comes from θ12 against r. Per-entry values are in
  the capture at :31-33.

**Island** (capture :35-48). The grid was 401 × 401 at half-widths (0.05, 0.05), and neither region touches the
edge.

| region | cells | comps | area (r, t) | area (r, 1/M) | r range | 1/M range | fraction of #21 domain |
|---|---|---|---|---|---|---|---|
| A: χ²₄ ≤ min + 4 | 41 | 1 | 2.5625e-6 | 9.10785e-6 | 2.72-2.7235 | 3.40893-3.41249 | 1.6857e-8 |
| B: D₄ = 0 | 144 | 1 | 9e-6 | 3.19895e-5 | 2.7185-2.72575 | 3.40627-3.41604 | 5.9203e-8 |

Across island B:

| quantity | range over B |
|---|---|
| Σm_ν | 0.072880-0.074435 eV |
| m_β | 0.013003-0.013257 eV |
| m_ββ | 0.008908-0.009793 eV |
| θ23 | 42.1897-42.3359° |
| δ | 0 |
| ordering | NO |

Under the DESI DR2 ΛCDM bound, **0 of B's cells (and 0 of A's) are allowed**. All cells pass Planck and DESI
w0waCDM.

**κ stability** (capture :50-61).

- κ_def = √(m_μ/m_τ) at M_Z = 0.24263817, with σ_κ = 3.373e-5. The survivor's κ = 0.24 sits 78.2σ_κ below κ_def.
- **At the fixed best (r, t),** the point leaves the box at κ_def − σ, κ_def and κ_def + σ (D₄ 1.24, 1.294, 1.348).
- **Re-optimised,** D₄ = 0 is recovered at all three, with χ²₄ 2.32526, 2.32919 and 2.33316. The island moves by
  about 0.0035 in r.
- The sensitivity sweep κ = 0.23-0.25 stays at D₄ = 0 after re-optimisation, with χ²₄ 1.45-3.38.
- So **the survivor is not κ-fragile** by the pre-registered clause. But (r, 1/M) must be re-tuned whenever κ moves
  by about 1e-3: the fixed point fails at κ ± 0.005.
- **Disclosure.** At κ = 0.24, the rebuilt configuration gives χ²₄ 2.04298 at the best point, against 2.04288 from
  the first build. Rebuilding recomputes the C7 direction numerically, and that is the difference. It is not
  investigated further.

**What the numbers show.**

- The one 2-parameter survivor of #21 lives on a single island of area 9e-6 in (r, t). That is 5.9e-8 of the
  searched domain, with Δ_BG ≈ 80.
- Its unfit outputs are Σm_ν ≈ 0.073-0.074 eV, m_β ≈ 0.013 eV, m_ββ ≈ 0.009 eV, δ = 0 and a lower octant.
- **Σm_ν is excluded by DESI DR2 + CMB under ΛCDM (95%) across the whole island.** It is allowed by Planck 2018 + BAO
  and by DESI under w0waCDM.

**What they do not show.**

- **No δ verdict.** The NuFIT Δχ² profile was not used. NuFIT 6.0 NO δ = 0 is inside 3σ in Table 1.
- **The DESI exclusion is cosmology-model-dependent.** The ΛCDM bound excludes; w0waCDM does not. The
  Feldman–Cousins figure in the same abstract was not entered.
- **No calibration of the fit.** The island's smallness says nothing about how often a random texture with the same
  freedom gets this close. That is #25's null test.
- **Nothing tested in canon.** The type-I reading and the e-row labelling are unruled. κ = 0.24 is the canon's
  rounded value, not its definition, and the fit re-tunes when κ moves.

**Equations, read aloud** are in the pre-registration above.
