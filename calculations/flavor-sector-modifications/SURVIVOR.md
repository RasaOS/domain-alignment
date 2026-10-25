# Survivor P4c-e1-T1: island and predictions (#24, R1)

**Modification, not canon.** P4c-e1-T1 is M5 × C7 with the heavy state pinned on |5⟩, U_e = 𝟙, under the type-I
reading (`FIXFORWARD.md`; `README.md` "Fix-forward (#21)"). Its reading and its e-row labelling are unruled.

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
