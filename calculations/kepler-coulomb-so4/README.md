---
topic: kepler-coulomb-so4
title: "Kepler/Coulomb closure: LRL conservation, Bertrand precession, spring closure, the d-scan, and the hydrogen n² degeneracy"
question: "For a central force F = −r̂/r^(2+ε), is the Laplace–Runge–Lenz vector conserved at ε = 0, does the periapsis precess at the Bertrand rate for ε ≠ 0, is the apsidal angle independent of eccentricity only for the Bertrand pair (Kepler, spring), does the closed orbit's r(φ) live in the q·ℤ harmonic sector when Ω/κ = 1/q, does a Gauss-law force 1/r^(d−1) lose stable near-circular orbits at d ≥ 4, and does SO(4) give the hydrogen n² degeneracy?"
date: 2026-10-25
logged: 2026-10-25
session: crew/scale-and-universality-bridge-d25f (calculator-3, item #7, request R1)
authors: [CKR (direction), Claude (implementation, crew calculator-3)]
status: ongoing (pre-registered; no run yet)
version-context: "v0.27.1 (run) — no canon version fed"
scripts: [kepler_coulomb_so4.py]
runs: []
requires: [python3, numpy, scipy]
ground-truth: ["(pre-registered, see below)"]
verdict: "(pending)"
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
