# Brief for child crew paper (the Flavor repo, Yukawa-Emergence) — from the manager

Read this first. Cite `files/R1-audit.md` and `files/plan.md` (same folder) in your own short audit.

## 1. Worktree — your work home is NOT the crew's own worktree
The Flavor repo (`/Users/chazzromeo/rAI/Flavor`, origin ChazzCoin/Yukawa-Emergence) is not registered
with galt, so your crew was started under the Domain.Alignment repo id. Ignore the Domain.Alignment
worktree galt gave you (leave it empty). Your work home is a worktree of the Flavor repo the manager
prepared for you:

    /Users/chazzromeo/rAI/galt-crews/flavor-paper-wt   (branch crew/flavor-paper, from main @ 25a59d3)

Every member works and commits there (`git -C /Users/chazzromeo/rAI/galt-crews/flavor-paper-wt …`).
The paper is NOT committed anywhere yet. Copy these three untracked files from the main checkout into
that worktree and commit them first, on branch crew/flavor-paper only (never touch main):
- `/Users/chazzromeo/rAI/Flavor/theta23_obstruction_paper.tex` (the no-go draft, 2026-07-27 — the current paper)
- `/Users/chazzromeo/rAI/Flavor/verify_theta23_obstruction.py` (its reproducibility appendix)
- `/Users/chazzromeo/rAI/Flavor/limitative_draft.tex` (an earlier draft of the same pivot)
Leave the other untracked files alone. Finish = branch crew/flavor-paper in the Flavor repo, never pushed.

## 2. Gate
Run `python3 verify_theta23_obstruction.py` (NumPy only) and commit a captured output. Every theorem
must PASS before anything else is claimed.

## 3. Read, by range
`files/R1-audit.md`, `files/plan.md`; the paper lines 64–91 and 147–470.

## 4. Audit the paper adversarially → `AUDIT-theta23-paper.md` in the repo, numerically where possible
(i) The single-invariant theorem is proved on the 2×2 restriction to E. Do functionals of the full
    3×3 pair (H_e not block-diagonal when θ₁₂, θ₁₃ ≠ 0; the e-row rotates at frequency 1, not 2)
    still depend on θ only through cos 2(θ+ψ₀)?
(ii) The premise E = the μ–τ flavor plane: in the flavor basis the 2-3 block of
    H_ν = U diag(m²) U† is ∝ 𝟙 only if ν_e is an exact mass eigenstate (θ₁₂ = θ₁₃ = 0) and m₂ = m₃.
    With the PDG parametrization, check whether a rotation inside a TILTED degenerate eigenspace
    leaves θ₁₂, θ₁₃ unchanged (it changes |U_e3| in general), and say plainly what the obstruction
    then means physically (Δm²_atm = 0 makes θ₂₃ unobservable, not merely undetermined).
(iii) The quasi-degenerate regime the paper needs vs NuFIT 6.0 Δm²₃₁ and the cosmological sum bound
    — numbers with sources and versions.
(iv) Prop. minimal excludes H_eH_ν as non-Hermitian, but ½{H_e,H_ν} and H_eH_νH_e are Hermitian: do
    they evade the linear class, and does their eigenframe on E still reduce to alignment?
(v) Re-derive the Bloch-form algebra and the closed form 𝓔 = ½δ_e²δ_ν² sin²2(θ+ψ₀) independently.
(vi) docx v1 (registered in Domain.Alignment as `flavor-mixing-2026-07-02`) vs tex v2: list exactly
    what v2 withdrew.
Report the audit up to the manager.

## 5. Then
Wait for the manager's notes relaying the lab crew's candidate-Q results (D1..D6 in `files/plan.md`:
RG scale, Majorana-phase dimension, the framework's harmonic dimension, a 4th generation direction,
Cl(1,3), polarization). Extend the verifier with each candidate's check and draft the paper's
constructive section (which candidates meet conditions (a)/(b), which do not, and why) as LaTeX in
a NEW file — do not rewrite the proofs.

## 6. Rules
Report up to the manager only (never the person, never the other crew). No NuFIT value without a
version. Finish = a branch, never push. If a tool call is refused with `COMPACTION BUDGET SPENT`,
write `.claude/scratch/STATE.md` and end with `PARTIAL: resume from .claude/scratch/STATE.md`.
