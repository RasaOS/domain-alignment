---
topic: triangle-frustration-spectra
title: "Does the triadic functional E_tri, fed mass spectra only, produce any mixing or frustration?"
question: "With spectra-only input (diagonal H_i built from measured masses, one common unit) and real-orthogonal R_i, does min E_tri give any nonzero mixing angle or any frustration (min > sum of the pairwise Hoffman-Wielandt bounds B_ij), for (a) the 3-sector canon cycle E12+E23+E31, (b) the 3-sector script orientation E12+E13+E23, (c) K4 on (u, d, e, nu)?"
date: 2026-10-24
logged: 2026-10-24
session: crew/flavor-fit-emergence-of-b5a3 (calculator-2, item #6, R1)
authors: [CKR (direction), calculator-2 (crew flavor-fit-emergence-of-b5a3)]
status: ongoing (pre-registration; nothing run yet)
version-context: "v0.27.1 -> none (calculation only)"
scripts: [to be committed]
runs: [to be committed]
requires: [python3, numpy, scipy]
ground-truth: [pre-registered below]
verdict: "pending"
canon: ["draws on content/framework/operator-system.md sec 3 (E_tri, cyclic frustration), content/framework/flavor-alignment.md:27-29 (H_f = Y_f Y_f^dagger, mixing = relative eigenbases), content/EQUATIONS.md:158; reruns calculations/triadic-simplex/ frustration line (its capture is not edited); spec: crew file files/R1-derivation.md sec 7"]
register: pending (rigorous if all gates pass; the flavor reading of the minimizer is the canon's A4 identification, not this topic's)
---

# Does the triadic functional E_tri, fed mass spectra only, produce any mixing or frustration?

## Pre-registration (written and committed before any run)

**Question.** As in the frontmatter. Spec: crew file `files/R1-derivation.md` sec 7 (theorist, item #3).

**Functional.** E_ij = ||H_i R_j - R_i H_j||_F^2 (`operator-system.md` sec 3, `EQUATIONS.md:158`), summed over an
oriented edge list; R_i in O(3) (both det components); minimizer = the exact block-Procrustes coordinate descent of
`calculations/triadic-simplex/triadic_simplex.py:108-133`, imported (not copied), which already accepts any oriented
edge list; >= 40 random restarts.

**Inputs.** Diagonal H_f with the measured spectra, common unit GeV:
- charged fermions: Huang-Zhou running masses at mu = M_Z (`calculations/flavor-emergence-baseline/data/running_masses_hz2020.csv`, reused);
- neutrinos: NuFIT 6.0 IC24 NO, Delta m21^2 and Delta m31^2 (`calculations/theta23-littlest-seesaw/data/nufit6/nufit6_ranges.csv`, reused), lightest mass m1 = 0 (a choice; the prediction does not depend on it).
- primary H_f = diag(m^2) (A4: H = Y Y^dagger); secondary H_f = diag(m) (better conditioned; same prediction).
- triads: (u, d, e) and (e, nu, d) under (a) and (b); K4 on (u, d, e, nu) under (c), with i<j orientation and with the 4-cycle u->d->e->nu->u.

**Prediction (theorist, Steps 3-6).** min E_tri = sum over edges of B_ij = sum_k (lambda_ik - lambda_jk)^2 (sorted
descending) to machine precision; minimizer = one common diagonal sign matrix; every readout (R_i^T R_j and R_i)
gives all three mixing angles 0.

**Gates (ground truth, run before any flavor number is read):**
1. HW: pairwise min E_direct = sum (lambda_up - lambda_up)^2 on random symmetric pairs (Hoffman-Wielandt theorem).
2. Edge bound: random symmetric H_i, 10^4 random (R_i, R_j): E_ij >= B_ij always (von Neumann trace inequality).
3. Commuting: random diagonal H_i, descent from random R_i: min E_tri = sum B_ij.
4. Frustration, corrected: Hermitian isospectral H_i = Q_i H0 Q_i^T, independent Q_i -> min E_tri > 0 (predicted);
   shared Q -> min = 0 (predicted). Plus a re-run of the committed Q^T H0 Q' construction (two independent Q,
   non-symmetric) reproducing triadic-simplex's 4.3908 from its own seed sequence, to show where that number came from.
5. Orientation: identical random symmetric inputs under (12)(23)(31) and (12)(13)(23) give different minima (E_ij != E_ji).

**Refutation.** Any spectra-only run with min E_tri > sum B_ij beyond tolerance (relative 1e-9 of the largest term),
or a minimizer whose readout carries a mixing angle away from 0 in a direction whose energy cost is above numerical
resolution (a near-null direction from tiny eigenvalue products is reported as unresolved, not as mixing). Either
breaks Step 3 or Step 6 of the spec.

**Known numerical hazard, declared in advance.** With mass^2 in GeV^2 the light-generation and neutrino entries
are 10^-7 to 10^-21 of m_t^2; rotations among those directions cost energy below double precision, so the descent
cannot resolve them. The script reports, for each readout angle, the energy cost of that rotation, and calls an
angle "unresolved" when that cost is below 1e-12 of the total.
