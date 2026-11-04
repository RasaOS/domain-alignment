---
topic: kepler-coulomb-so4
title: "Kepler/Coulomb closure: LRL conservation, Bertrand precession, spring closure, the d-scan, and the hydrogen n² degeneracy"
question: "For a central force F = −r̂/r^(2+ε), is the Laplace–Runge–Lenz vector conserved at ε = 0, does the periapsis precess at the Bertrand rate for ε ≠ 0, is the apsidal angle independent of eccentricity only for the Bertrand pair (Kepler, spring), does the closed orbit's r(φ) live in the q·ℤ harmonic sector when Ω/κ = 1/q, does a Gauss-law force 1/r^(d−1) lose stable near-circular orbits at d ≥ 4, and does SO(4) give the hydrogen n² degeneracy?"
date: 2026-10-25
logged: 2026-10-25
session: crew/scale-and-universality-bridge-d25f (calculator-3, item #7, request R1)
authors: [CKR (direction), Claude (implementation, crew calculator-3)]
status: complete
version-context: "v0.27.1 (run) — no canon version fed"
scripts: [kepler_coulomb_so4.py]
runs: [run-2026-10-25.txt]
requires: [python3, numpy, scipy]
ground-truth: ["LRL conservation at eps = 0 (drift shrinks 1e3x with rtol 1e-9 -> 1e-12; tight max |dA|/|A| <= 1.3e-8)", "independent apsidal-angle quadrature vs ODE periapsis events: <= 2e-11 rad", "near-circular Bertrand rate 2pi(1/sqrt(1-eps)-1): quadrature at e = 0.01 differs by O(e^2) only", "Bertrand theorem: psi independent of e only for nu = -2 (pi) and nu = 1 (pi/2)", "Kepler Fourier ratio beta = (1-sqrt(1-e^2))/e to <= 1.4e-8; spring odd harmonics <= 1.3e-14", "near-circular Omega/kappa = 1/sqrt(4-d) to <= 1.5e-5", "so(4) brackets, L.A' = 0, Casimir n^2-1, dim n^2 (j = 0..3) to <= 7e-15", "hydrogen E_n = -1/(2n^2) and n^2 degeneracy, n = 1..4, finite differences to <= 6.3e-6"]
verdict: "ALL EIGHT GATES PASS. LRL is conserved at eps = 0 (drift is integrator error, shrinking with tolerance); the periapsis advances per radial period exactly as the apsidal quadrature gives, reducing to 2pi(1/sqrt(1-eps)-1) at small e; only nu = -2 and nu = +1 have an e-independent apsidal angle (Bertrand); the two closed families put r(phi) in the q.Z sector with Omega/kappa = 1/q (Kepler q = 1, every harmonic, ratio beta; spring q = 2, odd harmonics <= 1.3e-14); a Gauss-law force 1/r^(d-1) has Omega/kappa = 1/sqrt(4-d) and loses stable circular orbits at d >= 4 (d = 4 marginal, linear drift; d = 4.5 escapes); SO(4) gives dim n^2 and E_n = -1/(2n^2), confirmed by the finite-difference spectrum. No proposal-1.8 or gap-6.2 refutation found within the scan. Fix-forward (item #9): in the sector reading Kepler is q = 1, i.e. V_1, the whole space, so the inverse-square law selects nothing; only the spring (q = 2) is non-trivial, and no Z_N context exists. The criterion [P,H] = 0 is vacuous here (every spectral projector satisfies it); the discriminating Kepler object is [A,H] = 0, which is mainstream."
canon: ["files/R1-derivation.md §7 (the spec) and proposal 1.8 / gap 6.2 — drew from", "calculations/sector-ramanujan-layers/ — the Z_N period/support check of §7 is already logged there (cited, not repeated)", "no canon claim about orbits exists (R1-derivation §6 Q4)"]
register: rigorous for the gates (classical mechanics with closed forms); exploratory for the sector reading of r(φ) (proposal 1.8 is not canon)
---

# Kepler/Coulomb closure: LRL, Bertrand, spring, d-scan, hydrogen n²

## Pre-registration (written before any run)

**Spec source.** `files/R1-derivation.md` §7 (crew theorist). Units m = k = 1,
attractive central force of magnitude f(r) = r^ν, ν = −(2 + ε); potential
V(r) = r^(ν+1)/(ν+1).

**Runs and their ground truth.**

| Run | What | Ground truth | Pass |
|---|---|---|---|
| G1 | ε = 0, e ∈ {0.1, 0.5, 0.9}, 1000 orbits, DOP853 at rtol 1e-9 and 1e-12 | A = p×L − r̂ is exactly conserved; apsidal advance 0 | max \|A(t)−A(0)\|/\|A(0)\| and periapsis drift per orbit shrink when rtol shrinks; tight-tolerance drift < 1e-6 |
| G2 | ε ∈ {±1e-3, ±1e-2, 0.1}, e = 0.01 and 0.5: periapsis advance per radial period Δϖ from the ODE (periapsis events) | independent quadrature Δϖ = 2ψ − 2π, ψ = ∫ L/r² dr / √(2(E−V) − L²/r²) over [r_min, r_max]; near-circular limit 2π(1/√(1−ε) − 1) | ODE vs quadrature agree to < 1e-7 rad; at e = 0.01 quadrature vs near-circular formula differ only at O(e²) |
| G3 | Bertrand scan: ψ(e) by quadrature for ν ∈ {−2.75, −2.5, −2, −1, 0, 1, 2}, e ∈ {0.01, 0.3, 0.6} | Bertrand's theorem: ψ independent of e only for ν = −2 (ψ = π) and ν = 1 (ψ = π/2); near-circular ψ → π/√(3+ν) | spread of ψ over e < 1e-9 for ν = −2, 1; > 1e-4 for every other ν |
| G4 | r(φ) Fourier content over one revolution (Binet equation in φ), Kepler and spring, e ∈ {0.3, 0.6} | Kepler r = p/(1 + e cos φ): every harmonic non-zero, \|c_{n+1}/c_n\| = β = (1 − √(1−e²))/e; spring ellipse centred on the origin: r(φ) has period π, odd harmonics zero | spring odd-harmonic weight < 1e-10 relative; Kepler ratio matches β to < 1e-6 |
| G5 | d-scan, f = 1/r^(d−1) (ν = 1 − d), d ∈ {2.5, 3, 3.5, 3.9}: Ω/κ = ψ/π from quadrature at e = 0.01 | near-circular Ω/κ = 1/√(4 − d) | match to O(e²) (< 1e-3 relative) |
| G6 | d ∈ {3.9, 4, 4.5}: circular orbit at r = 1 with radial kick δ = 1e-3, 20 circular periods | stable iff 3 + ν > 0, i.e. d < 4 | d = 3.9: max \|r − 1\|/δ stays O(1/κ); d = 4, 4.5: \|r − 1\| grows past 100 δ |
| G7 | so(4) = su(2) ⊕ su(2): build J, K spin-j matrices, L = J + K, A' = J − K, for j = 0 … 3 | so(4) brackets; L·A' = 0; Casimir L² + A'² = n² − 1 with n = 2j + 1; dimension n²; Pauli E = −1/(2(C + 1)) = −1/(2n²) | bracket residues < 1e-12; dimension n² exact |
| G8 | hydrogen radial Schrödinger, finite differences, l = 0 … 5 | E_n = −1/(2n²) independent of l; level n carries Σ_{l<n}(2l+1) = n² states | relative error < 1e-3 for n ≤ 4; degeneracy counts 1, 4, 9, 16 |

**Z_N period/support check (§7 second check).** Already logged at
`calculations/sector-ramanujan-layers/run-2026-10-25.txt` for N = 12, 30, 60,
360, 64 (period N/m ⇔ DFT support in m·ℤ_N to ≤ 2.4e-13; dim S_q = φ(q);
divisor lists of length 6, 12, 24 for N = 12, 60, 360). Not re-run here.

**What would refute.**
- The code: secular A drift at ε = 0 that does not shrink with tolerance;
  ODE vs quadrature mismatch; failing any gate. Fix before interpreting.
- Proposal 1.8 (sector reading, exploratory): a closed orbit with Ω/κ = 1/q
  whose r(φ) has weight off q·ℤ beyond machine precision; or ψ independent of e
  for a ν other than −2, 1.
- Gap 6.2: a stable near-circular orbit at d ≥ 4.

Optional GR Mercury anchor: not run unless the lead asks.

## Deviations from the pre-registration

One trial execution (not captured) before the captured run surfaced two code
bugs; both fixed, no gate or threshold changed:
1. The apsidal quadrature formed 2(E − V) − L²/r² as a difference of nearly
   equal numbers and returned inf/nan at e = 0.01 (non-Kepler ν). Rewritten as
   (r − r_i) × mean of W′ on [r_i, r] with W = 2V + L²/r² (24-point
   Gauss–Legendre). Still independent of the ODE.
2. The integrator registered the starting periapsis (t = 0) as an event,
   shifting the per-orbit advance by −2π/K. Events at t ≤ 1e-6 are dropped.

## Question

The R1 derivation (`files/R1-derivation.md` §7) maps Kepler/Coulomb onto
the canon's closure language: SO(4) symmetry and the Runge–Lenz vector make
inverse-square orbits close; Bertrand's theorem says only two power laws close;
proposal 1.8 reads a closed orbit with Ω/κ = 1/q (Omega over kappa, angular over
radial frequency, equals one over q) as living in the q·ℤ harmonic sector; gap
6.2 ties closed orbits to d = 3 via Gauss's law. This topic checks every
mechanical step against closed forms. It tests no canon claim (none exists about
orbits).

## Method

Units m = k = 1, force magnitude f(r) = r^ν. Orbits are set by r_min = 1 − e,
r_max = 1 + e (E, L solved from the turning points). Time evolution: Cartesian
ODE with the swept angle φ as a fifth state, DOP853; periapses found as
sign changes of r·v. Apsidal angle ψ (psi): 1-D quadrature with the substitution
r = c − h cos θ. r(φ): Binet equation u″ + u = u^(−ν−2)/L², u = 1/r, integrated in
φ over one revolution and FFT'd at 256 points. d-scan: ν = 1 − d. SO(4): spin-j
matrices J, K, L = J + K, A′ = J − K on the j = k block. Hydrogen: radial
Schrödinger, uniform grid h = 0.005 to R = 150, tridiagonal eigensolver, l = 0…5.

## Ground truth & validation

Every gate is itself a ground-truth comparison (table above). All eight pass in
`run-2026-10-25.txt`:

| Gate | Result |
|---|---|
| G1 | max \|A−A₀\|/\|A₀\| at rtol 1e-12: 1.35e-8 (e = 0.1), 1.84e-9 (0.5), 8.55e-10 (0.9); each ~1000× smaller than at 1e-9; periapsis advance/orbit ≤ 1.3e-11 rad |
| G2 | \|ODE − quadrature\| ≤ 1.96e-11 rad over all 10 (ε, e) cases; at e = 0.01, quadrature − formula = 7.8e-8 (ε = 1e-3) … 8.6e-6 (ε = 0.1) |
| G3 | ψ spread over e ∈ {0.01, 0.3, 0.6}: 8.1e-14 (ν = −2), 3.1e-15 (ν = 1); 6.0e-2 … 3.3e-1 for ν = −2.75, −2.5, −1, 0, 2 |
| G4 | Kepler \|c_{n+1}/c_n − β\| ≤ 1.36e-8 (e = 0.3), 9.1e-12 (e = 0.6); spring max odd \|c_n\|/\|c_0\| = 1.31e-14, 7.64e-15 |
| G5 | Ω/κ vs 1/√(4−d): rel diff 5.2e-6 (d = 2.5), 2.6e-14 (3), 7.3e-6 (3.5), 1.5e-5 (3.9) |
| G6 | max \|r−1\|/δ: 3.17 (d = 3.9; 1/κ = 3.16), 125.7 (d = 4, 20 periods), 9.0e3 and escaped (d = 4.5) |
| G7 | j = 0…3: dim = n², bracket residues ≤ 3.6e-15, \|L·A′\| ≤ 2.2e-15, Casimir = n² − 1 to ≤ 7.1e-15, Pauli E = −1/(2n²) |
| G8 | n = 1…4: levels from l = 0…n−1 only, 1, 4, 9, 16 states, worst rel err 6.25e-6 |

## Key results

- **Bertrand closure, sector form (exploratory reading).** The two closed
  families are the two Bertrand cases, and their r(φ) sits in q·ℤ with
  Ω/κ = 1/q: Kepler q = 1 (all harmonics, geometric ratio β), spring q = 2 (odd
  harmonics zero to 1.3e-14). Every other ν scanned has ψ depending on e.
- **Precession.** Δϖ (delta varpi) per radial period from the ODE equals
  2ψ − 2π from the quadrature to ≤ 2e-11 rad; e.g. ε = 0.1, e = 0.01:
  0.33988209 rad vs near-circular 2π(1/√(1−ε) − 1) = 0.33987354 rad.
- **Dimension.** Ω/κ = 1/√(4 − d) holds across d = 2.5…3.9; d = 3 is the only
  scanned d with Ω/κ = 1 (closed, Kepler). At d = 4 the kicked circular orbit
  drifts linearly (r − 1 ≈ δt, 125.7δ at t = 40π); at d = 4.5 it leaves [0.1, 10]
  by t = 31.6.
- **Hydrogen.** SO(4) Casimir gives dim n² and E_n = −1/(2n²); the
  finite-difference spectrum shows the same n² degeneracy across l < n.

## Interpretation

What the numbers show: the mainstream layer-1/layer-6 steps of
`files/R1-derivation.md` (LRL conservation, Bertrand rate, Ω/κ = 1/√(4−d), the
d ≥ 4 instability, SO(4) → n²) are reproduced numerically, so the derivation's
mechanics are sound. The proposal-1.8 reading (closed orbit with Ω/κ = 1/q ⇒
r(φ) in q·ℤ) is consistent with both closed families; no refuting case was found.

What they do not show:
- Nothing here tests a canon claim; no canon orbit statement exists.
- Proposal 1.8 is checked only on the two Bertrand families, where it follows
  directly from r(φ) having period 2π/q. It is not shown to be canon's V_m
  structure (that is a ℤ_N statement; this is a Fourier series on the orbit's
  own angle) and no ℤ_N context is assigned to orbits.
- G6 at d = 4 is marginal (linear, not exponential, drift); "unstable" there
  means "not bounded", read over 20 periods.
- G5 and the Bertrand scan are near-circular / three-eccentricity samples, not a
  proof; Bertrand's theorem supplies the proof.
- The GR Mercury anchor was not run.

## Fix-forward (item #9, per `files/R1-adversary.md` obj 4–5)

No new run. These are readings of the existing capture and of the
definitions.

- **[P,H] = 0 is vacuous for the Kepler shells.** The shell projector P_n is
  a spectral projector of H. Every spectral projector of every Hamiltonian
  satisfies [P_n, H] = 0 ("the commutator of P sub n and H is zero"). The
  relation uses nothing about SO(4), the LRL vector or the accidental n²
  degeneracy. `calculations/dirac-selection/` already found that this
  criterion does not discriminate: on the free ring every Fourier-diagonal
  mask satisfies it. So "shell projectors are selection rules by the canon
  criterion" (R1-derivation 1.4) holds trivially and has no content. The
  object that does discriminate is [A, H] = 0 ("the commutator of the LRL
  vector A and H is zero"), which holds only for the 1/r potential. G1 and G7
  confirm it, and it is mainstream, not canon.
- **Proposal 1.8 selects nothing for gravity.** Kepler sits at q = 1. The
  q·ℤ sector at q = 1 is 1·ℤ = V₁ ("V sub one"), every harmonic, the whole
  space. Run G4 shows this directly: all harmonics are present, in the
  geometric ratio β (beta). In the sector reading, then, the inverse-square
  law is the trivial sector, and gravity's closed orbits carry no harmonic
  selection. Bertrand allows only one non-trivial exact case, the spring at
  q = 2. The reading lives on ℤ (a Fourier series in the orbit angle), not on
  ℤ_N, so no context cycle exists for the projector-context rule to name.
  Record 1.8 as a **negative result**. The bullet in Key results marked
  "consistent, no refuting case" is correct as arithmetic, but "consistent"
  there means "trivially, at q = 1".

## Canon disposition

None. Calculations alone do not change canon. Inputs for the lead / Chazz, not
applied: proposal 1.8 (orbit sectors) and gap 6.2 (d = 3 from closure) remain
author questions (`files/R1-derivation.md` §6); this record gives them their
numerical content. Per the fix-forward above, 1.8 is a negative result
(Kepler = V₁), and any EQUATIONS candidate row resting on [P_n, H] = 0 for
Kepler shells would put a vacuous instance into canon.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/kepler-coulomb-so4/kepler_coulomb_so4.py
```
(~25 s; the captured run used the crew venv `files/.venv-calc`.)
