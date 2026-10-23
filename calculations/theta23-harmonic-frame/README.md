---
topic: theta23-harmonic-frame
title: "If the harmonic basis is not the flavor basis, how far must the harmonic frame sit from flavor to orient ν₂–ν₃, and is that angle special? (R1-T3b, candidate D3b)"
question: "GATE (item #25): does Haar SO(3) sampling reproduce the rotation-angle law (1 − cos t)/π, does the eigenframe angle χ on E of P_E R diag(n) Rᵀ P_E come out uniform on (−45°, 45°] for Haar R, does R = 1 reproduce T3's r* and χ(r) to 1e-12, and does a rotation inside E move θ₁₂, θ₁₃, θ₂₃ as frame labels (T0)? QUESTION (pre-registered below, not run): per label ratio r, the minimal rotation angle of R from the flavor frame that aligns Q_E with the ε-frame on ν₂–ν₃ (and jointly with the solar pair), against the Haar null; is that angle a divisor angle 360°/d?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-4, item #25 gate / R1-T3b)
authors: [CKR (direction), calculator-4 (implemented)]
status: ongoing (gate complete; T3b question pending the lead)
version-context: "v0.27.1 → none (calculation alone; no version bump)"
scripts: [harmonic_frame_gate.py]
runs: [run-2026-10-23.txt]
requires: [python3, numpy, scipy]
ground-truth: [Haar measure on SO(3) has rotation-angle density (1 − cos t)/π on [0, π], CDF (t − sin t)/π, mean π/2 + 2/π, E[t²] = π²/3 + 2; uniform unit quaternions and sign-fixed QR of a Gaussian matrix both sample Haar; Haar measure is left-invariant; for an SO(2)-conjugation-invariant 2×2 symmetric ensemble the eigenframe angle mod 90° is uniform; T3's closed-form r* = −U_μ2U_μ3/(U_τ2U_τ3) and its χ(r) (calculations/theta23-harmonic-label/); T0's frame-rotation table (calculations/theta23-premise-check/run-2026-10-23.txt:145-162)]
verdict: "Gate passed; T3b question pending."
canon: [drew from calculations/theta23-harmonic-label/ (T3: r*, χ(r), functions reused by AST load), calculations/theta23-premise-check/ (T0 frame-label table); test design from files/R1-plan.md "T3b = D3b"; no content/ change]
register: rigorous for the gate (closed forms and distribution tests with known answers); the T3b test design (external frame R, minimal angle, Haar null) is the manager's operationalization in R1-plan.md plus this record's pre-registration, not canon
---

# T3b (D3b harmonic frame ≠ flavor frame): gate

## Question

T3 put the harmonic labels on the flavor states and found that the label operator
is then a function of H_e (`theta23-harmonic-label/`). T3b drops that assumption.
The harmonic basis is an external frame R ∈ SO(3), Q = R diag(n) Rᵀ, in the real case
(δ ∈ {0°, 180°}). This record holds the gate (no flavor number) and the
pre-registered question. The question is not run until the lead opens it.

## Method

`harmonic_frame_gate.py`, numpy + scipy.

- **G1.** Two independent Haar samplers: unit quaternions from a 4D Gaussian
  (200000), and QR of a 3×3 Gaussian with the sign fix and det = +1 (50000). The
  rotation angle is t = arccos((tr R − 1)/2). It is tested against the CDF
  (t − sin t)/π by KS, with the mean, E[t²] and median compared to their analytic
  values (computed by quadrature and root find, and checked against the closed
  forms). Left invariance: angle(R) vs angle(R₀R), two-sample KS.
- **G2.** Haar R, Q = R diag(n) Rᵀ, M = Bᵀ Q B with B = (ν₂, ν₃) of the NuFIT NO-IC19
  data U at δ = 0. χ = ½ atan2(2M₁₂, M₁₁ − M₂₂) folded into (−45°, 45°], KS vs
  uniform, for n = (0, 1, r*), (0, 1, 2), (0, 7, 3), (1, −0.3, 0.5).
- **G3.** T3's functions `pdg, angles, fold, chi_of, implied, rstar` and its NUFIT
  table are loaded from `theta23-harmonic-label/t3_question.py` by parsing it (AST)
  and executing only those definitions. They are reused, not copied, and T3's
  script is not run. A general-R code path (`chi_general`, independent of T3's
  vectorised one) at R = 1 is compared with T3's χ(r) on r ∈ [−3, 3] (601 points),
  its root with T3's r*, and T3's r* with the 10-dp values printed in T3's capture.
  Four variants × δ 0/180.
- **G4.** T0's convention (`premise_check.py:40-46`, R[i,j] = −sin), U₀ = PMNS(33.7,
  8.5, 48.5). U₀·R₂₃(φ) and U₀·R₁₂(φ) at φ = 0, 10, 30, 60, 90° are compared with T0's
  table to its 2 dp. Plus |U_α3| invariance under R₁₂, and the φ-derivatives of the
  three angles under R₂₃ at φ = 0.

## Ground truth & validation

Run `run-2026-10-23.txt`, exit 0, every check PASS. A draft run (not captured)
failed one check, and that was a test-construction error: it compared the
quadrature mean to the spec's "126.47°" with a 0.005° tolerance, while the mean is
126.4756°, so the spec value is truncated. The check now compares against the
closed form π/2 + 2/π.

**Spec correction for the lead:** R1-plan.md and item #25 quote the Haar
rotation-angle median as 120°. It is **132.3465°** (root of (t − sin t)/π = ½). The
CDF at 120° is 0.3910. Both samplers agree with 132.35° (132.46°, 132.37°). The mean
126.47° in the spec is right (to truncation).

## Key results

| Gate | Result |
|---|---|
| G1 analytic | norm 1 (0.0e+00); mean 126.4756° = π/2 + 2/π; E[t²] 5.289868 = π²/3 + 2; median 132.3465° |
| G1 quaternion (n = 200000) | orthogonality 2.2e-15; KS D = 0.00300, p = 0.054; mean 126.5792° (se 0.0828°); E[t²] 5.29515; median 132.4578° |
| G1 QR (n = 50000) | orthogonality 1.6e-15; KS D = 0.00291, p = 0.791; mean 126.5071° (se 0.1655°); E[t²] 5.29084; median 132.3727° |
| G1 left invariance | two-sample KS D = 0.00223, p = 0.699 |
| G2 χ uniform, 4 label vectors | KS p = 0.646, 0.223, 0.759, 0.940; P(\|χ\| < 1°) = 0.02244, 0.02236, 0.02251, 0.02188 vs 1/45 = 0.02222 |
| G3 R = 1 vs T3 | r* root vs T3 rstar 2.2e-16; T3 rstar vs T3 capture (10 dp) 4.8e-11; χ(r) 2.8e-14° |
| G4 T0 table | R₂₃ and R₁₂ rows identical to 2 dp (max diff 0.0); R₁₂ leaves \|U_α3\| unchanged (0.0) |
| G4 R₂₃ derivatives at φ = 0 | dθ₁₂/dφ = 0.1243, dθ₁₃/dφ = −0.5548, dθ₂₃/dφ = 0.8412 (deg/deg) |

The quaternion KS p = 0.054 is one seed above the 0.01 threshold. The QR sampler and
the left-invariance test give p = 0.79 and 0.70, and the moments sit within 1.3 se.

## Interpretation

**What the gate shows.** The Haar null is sampled correctly by two routes. Its
projection onto E makes the eigenframe angle χ uniform, so P(|χ| < 1°) under the
null is 1/45 ≈ 0.0222 for any label vector. A random external frame aligns the
atmospheric pair to 1° at that rate, whatever the labels. At R = 1 the general-frame
code reproduces T3 exactly. A rotation inside ν₂–ν₃ moves all three PDG angles
(T0's frame-label fact, rates 0.12 / −0.55 / 0.84 deg/deg at the data frame), and a
rotation inside ν₁–ν₂ moves θ₁₂ only.

**What it does not show.** No minimal angle, no alignment rate for a structured R,
and no statement about whether any frame is special. The question is not run.

## T3b question — pre-registered (item #25, 2026-10-23; not run)

**Stated up front.** (b) fails by construction unless canon fixes R: an external
frame is a free SO(3) input (3 parameters) unless the theory supplies it. Logged for
Chazz: **"Does the theory fix a harmonic frame relative to flavor (a rotation R
between the basis the harmonics are diagonal in and the charged-lepton basis)?"**
Everything below is conditional on that answer.

**Objects.** As T3: NuFIT 6.0 central values (four variants), real U with δ ∈ {0°,
180°}, E = span(ν₂, ν₃) of the data U, ε-frame = (ν₂, ν₃). Labels n = (0, 1, r)
(linear form; n_e = 0 is no loss by affine invariance). Q = R diag(n) Rᵀ, χ(R; r) as
in G2/G3. r grid = T3's 2172 distinct linear r values (N ≤ 60, canonical residues)
plus r*.

**Question.** For each r: θ_min(r) = the smallest rotation angle t(R) over R ∈ SO(3)
with χ₂₃(R; r) = 0. Jointly: θ_min,joint(r) with χ₂₃ = 0 and χ₁₂ = 0 (solar pair
aligned too). Reported with each: the implied frame-label angles (θ₁₂′, θ₁₃′, θ₂₃′
are the data, by construction, when χ₂₃ = 0 on the data E). The statement to test is
which tilt from flavor the frame needs.

**Method (to be validated first).** Constrained minimisation of t(R) over a
quaternion parametrisation subject to χ = 0. Many starts. The stabiliser of
diag(n) (sign flips; label permutations are not allowed) is quotiented by taking
the minimum. Validation before any novel number: θ_min(r*) = 0; θ_min ≤ the
single-axis bound from rotations in the μ–τ plane (1D root find); θ_min ≤ the best
of a dense Haar search satisfying |χ| < 0.01°. Full diagonalisation (all three
pairs aligned) has a closed form, min over sign-matrices S with det(US) = +1 of
t(US), and is an upper bound on θ_min,joint.

**Null (d).** Haar R: P(|χ₂₃| < 1°) = 1/45 (gated). The question's null for θ_min is
the Haar angle law itself: the chance that a random frame lies within θ_min of the
flavor frame is F(θ_min) = (θ_min − sin θ_min)/π. Report F(θ_min) per r and the
distribution of θ_min over the r grid.

**(e) the number.** For the small-denominator labels in the grid (r with max(|p|,
q) ≤ 3: r = 0, ∞, 2, 1/2, 3, 1/3, 3/2, 2/3) and for the joint alignment, θ_min is
the scorable number. Divisor-angle test: is θ_min within its NuFIT-propagated
tolerance (from the 3σ θ₂₃ window, and the NO-IC19 1σ) of some 360°/d, d ≤ 60? The
look-elsewhere rate is the fraction of [0°, 180°] covered by those tolerance
intervals.

**Refutation.** D3b fails as a data-fixed θ₂₃ mechanism if (b) fails (holds
unless Chazz's answer fixes R). It is also not special if either holds: no
small-denominator r gives θ_min with F(θ_min) < 0.05 in all four variants at fixed
δ, or any divisor-angle coincidence has look-elsewhere rate ≥ 5%. D3b is "alive,
pending canon" only if a small-denominator r has F(θ_min) < 0.05 in all four
variants and its θ_min matches a 360°/d at look-elsewhere < 5%. That still needs
canon to fix R for (b).

### Amendment — 2026-10-23, before the run (manager, R1-plan.md "T3b amendment", item #27)

Approved with these changes to the pre-registration above. Everything not named
here stands.
- **r grid** = symmetric residues, both signs. Labels n_μ, n_τ ∈ (−N/2, N/2], N =
  2..60, n_μ ≠ n_τ, n_e = 0. The grid is their distinct r = n_τ/n_μ, including 0
  and ∞, plus r*. This replaces T3's canonical residues 0..N−1.
- **Small-denominator set** = ±2, ±1/2, ±3, ±1/3, ±3/2, ±2/3, and r = −1 (the
  traceless label (0, 1, −1)). This replaces the set {0, ∞, 2, 1/2, 3, 1/3, 3/2,
  2/3} above. The refutation clause reads with this set.
- The Haar median is 132.35°, not 120° (gate). F(θ) = (θ − sin θ)/π is unchanged.
- Implementation detail fixed now: the minimal angle is found by a dense
  axis-angle grid over the rotation ball, then SLSQP refinement from the best grid
  candidates. The constraint for (ν₂, ν₃) is linear in r, f = A(R) + r·B(R). The
  divisor tolerance is θ_min's spread when data θ₂₃ moves across the 3σ window (7
  points), and across the 1σ window for NO IC19.

## Canon disposition

None. No `content/` change.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/theta23-harmonic-frame/harmonic_frame_gate.py
```
