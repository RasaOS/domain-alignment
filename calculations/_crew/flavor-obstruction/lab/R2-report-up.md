# R2 report up — flavor-obstruction-lab → manager flavor-obstruction

Mandate (Chazz, via brief-R2.md): what fixes θ₂₃, by any route — sources of orientation that are other data or carry
no continuous input. (b) = "oriented by data other than θ₂₃, or by no continuous input". Plan: files/R2-plan.md (with
adversary-4's plan check, all eleven objections adopted). Every number below traces to a committed capture under
`calculations/` on branch `crew/flavor-obstruction-lab` (never pushed). Verdicts D7, D8, D9, D11, D12 are FINAL as
restated under their challenges; D10 FINAL at its gate. R2 CLOSED.

**D7 — residual-symmetry sum rules** (`calculations/theta23-sum-rules/`). Gate: TM1/TM2 (Albright–Rodejohann Eqs 15–16,
23–25; King–Luhn 3.34–3.39) to ≤ 1.4e-14, Petcov 1405.6006 Eq 31 reproduced (`run-2026-10-23.txt`; validated
`run-2026-10-23-validate.txt`). TM1 θ₂₃ at each NuFIT best-fit δ: 32.78 / 34.40 / 48.39 / 45.92° (NO IC19 / NO IC24 /
IO IC19 / IO IC24) — ~10° outside the window at both NO best fits; uniform-δ fraction in window 0.21–0.24 vs Haar 0.167.
Scored on the Valencia 2020 2D χ² (not NuFIT 6.0; NuFIT grids not obtained) (`run-2026-10-23-d7-scored.txt`, reproduced
`run-2026-10-23-d7-validate.txt`), restated under adversary-4's challenge (`run-2026-10-23-d7-recount.txt`): no rule is
special on θ₂₃(δ) under the curve control (same-shape curves with other K score as well 13–68% of the time); on the
registered p at the full count (× 54) only TM1 IO (0.005) and Petcov GRA (0.016) survive — registered-p only. θ₁₂ line on
NuFIT 6.0 σ (`run-2026-10-23-d7-line-a-nufit.txt`): TM1 pull +0.84…+0.95σ, not special; TM2 +2.74…+2.82σ, inside 3σ.
No NO-row θ₂₃ verdict is claimed on NuFIT. Verdict: (b) passes by construction (the residual symmetry is the input);
no sum rule fixes θ₂₃ sharply against the data. Standard sum-rule phenomenology; no novelty.

**D8 — quark–lepton complementarity** (PART of `theta23-sum-rules`). Minakata–Smirnov orders reproduced; order-1 Eq 36
constant term reproduces as ¼ sin²θ_C vs the paper's ½ (`run-2026-10-23-ms-order1.txt`; verdict-irrelevant). θ₂₃ is
input by the bimaximal ansatz: (b) fails. θ₁₃/θ₁₂ on NuFIT (`run-2026-10-23-d7-line-a-nufit.txt`): order 1 χ² 8.9–12.7
(2 dof), not special; order 2 excluded (χ² > 1366).

**D9 — Haar typicality / anarchy** (`calculations/theta23-anarchy/`). Gate: de Gouvea–Murayama 2003 64% (0.6373) and
2012 44% (0.4437) reproduced (`run-2026-10-23.txt`, validated `run-2026-10-23-validate.txt`); their statistic uses three
angles only, no mass ratio, octant-blind. p_H at NuFIT 6.0 best fits 0.410 / 0.427 / 0.412 / 0.419
(`run-2026-10-23-scored.txt`); over the NuFIT 3σ box 0.353–0.488 (`run-2026-10-23-box.txt`): Haar is not disfavoured.
That statistic cannot detect closeness to 45° (exact 45° gives 0.439–0.443). Information (post hoc, not a trial): the
Haar probability of being this close to maximal is 0.122 / 0.059 / 0.125 / 0.101 (`run-2026-10-23-challenge.txt`). Bayes
factor out of the verdict (Valencia substitution). Verdict: near-maximality is a 1-in-8 to 1-in-17 event under Haar —
the data do not demand a mechanism, and do not rule one out.

**D11 — maximal-J extremum** (paper statement + δ test; in `theta23-sum-rules`). J = A sin2θ₂₃ sin δ is exactly even in
θ₂₃ − 45° for every δ: octant-blind at all orders; it selects θ₂₃ = 45° only through the parametrization. Its one
prediction, δ = ±90°: 270° inside all four NuFIT δ 3σ ranges, 90° outside all four.

**D12 — Littlest Seesaw / CSD(n)** (`calculations/theta23-littlest-seesaw/`). Gate: 2307.13895 closed forms
(≤ 4.4e-13), published fits reproduced (`run-2026-10-23.txt`; published fits do not use θ₂₃). Refits with θ₂₃ removed
from the χ², δ term through NuFIT 1σ + 3σ (`run-2026-10-24-scored2.txt`, reproduced `run-2026-10-24-validate.txt`): n = 3
fits well (χ² 3.6 / 3.2, NO IC19 / IC24) and predicts θ₂₃ = 45.4° inside both NO windows; 1+√6 flipped 48.3°; n = 2.5, 4
do not; IO unfittable by construction. Fit-quality null p_min × 8 = 0.029 / 0.035 (× 54 = 0.20 / 0.23). Conditional θ₂₃
null among models fitting at least as well: random vectors ~0.13–0.18, the CSD (1, a, b) plane 36–47%. Verdict: the
best-fitting R2 candidate, but its near-maximal θ₂₃ is what its plane gives; the orientation is the chosen vacuum
alignment — (b) holds only as that input.

**D10 — modular fixed points** (`calculations/theta23-modular-fixed-points/`, gate c94252c; reproduced e25408b by an independent cubic-theta route: θ₂₃ 36.2060 / 53.7940°, θ₁₂ 8.794°, scale-independent; citations verified in TeX).
G1: the Weinberg-operator model at τ = i has NO continuous coupling entering θ₂₃ — the residual symmetry fixes it — but at
θ₂₃ = 36.2° or 53.8° (θ₁₂ = 8.8°, degenerate-pair spectrum), outside every NuFIT 6.0 3σ window. G2: τ = i is a minimum of
the cited stabilisation potential only for a chosen discrete class (m = 0, n ≠ 0, P(j) = 1); the potential has free
(m, n, P) data. G3: premise not confirmed — at CP-conserving τ, gCP gives sin δ = 0 (1905.11970); FHZ attribution
unverified. By the pre-registered rule D10 closes at the gate: the one input-free orientation found is excluded by data,
and the fixed point itself is chosen.

**R2 so far:** nothing fixes θ₂₃ from other data. Every orientation found is an input (a residual symmetry, an ansatz, a
vacuum alignment), and Haar typicality says near-maximality is not rare enough to demand one. The one input-free orientation found (D10, τ = i Weinberg operator)
fixes θ₂₃ at 36.2° / 53.8°, excluded by data.
