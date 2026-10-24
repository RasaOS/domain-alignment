# Brief for child crew lab (Domain.Alignment, Physics Lead) — from the manager

You run under the repo's own Physics Lead card (`.galt/crew/leads/physics.md`): survey → question →
calculate → reproduce → challenge → canon, with `literature`, `theorist`, `calculator`, `validator`,
`adversary`, `scribe`. Chazz rules on canon; a canon item needs his quoted ruling — route that
question UP to the manager (`galt crew up <crew> --question`), never to the person directly.

Read this first. Cite `files/R1-audit.md` and `files/plan.md` (same folder) in your own short audit.

## 1. Base
Start your crew worktree from `origin/claude/4d-emergent-triadic-closure-2ebb98` (tag v0.27.0 + 6
commits = the newest canon, the sub-cycle correction; `main` is stale at 0.24.0). Pass
`--base origin/claude/4d-emergent-triadic-closure-2ebb98` to your start if it accepts it; otherwise
branch from it inside the worktree before any work.

## 2. Read, by range, never whole files
- `files/R1-audit.md`, `files/plan.md` (this folder).
- `calculations/README.md` (the lab contract) and `content/skills/calc/SKILL.md`.
- `calculations/flavor-transport/README.md` + `CODE-AUDIT.md`; `content/framework/flavor-alignment.md`.
- The paper v2 (the no-go draft; supersedes the registered docx):
  `/Users/chazzromeo/rAI/Flavor/theta23_obstruction_paper.tex` lines 64–91 and 185–470, and its
  verifier `/Users/chazzromeo/rAI/Flavor/verify_theta23_obstruction.py` — run it: your first
  ground-truth gate.
- On your base branch, the frontmatter verdicts (first ~20 lines) of `calculations/`
  `mirror-breaking-engine`, `mirror-orientation-null`, `rotational-dof-selection`, `cl3-1-signature`,
  `kk-tower-selection`, `ncg-framework-map`, `spectral-dimension`.

## 3. Work — one puzzle at a time (survey, then one question at a time)
1. **Premise check** topic first: does the obstruction and the single-invariant theorem survive
   realistic θ₁₂, θ₁₃ ≠ 0 (the degenerate eigenspace tilted off the μ–τ plane) and functionals of
   the full 3×3 pair? State the quasi-degenerate regime vs NuFIT 6.0 Δm²₃₁ and the cosmological
   Σm_ν bound with numbers and sources. If the premise fails, that is the first finding.
2. Then the candidate-dimension battery **D1..D6** in `files/plan.md`, ONE topic at a time, each a
   `calculations/<slug>/` folder per the contract: record from `TEMPLATE.md` with every field filled,
   the exact script, an env-stamped run capture, a ground-truth gate reproduced BEFORE any novel
   number, a null / look-elsewhere control for any angle match, adversarial re-verification by a
   second member before the verdict is written.
3. A candidate PASSES only if it meets the no-go's (a) non-inert on E and (b) orientation fixed by
   data other than θ₂₃, and yields a number / sign / discrete set scorable against NuFIT 6.0 without
   θ₂₃ as input. "Fails, because …" is a complete verdict. Reorder the battery only with a stated reason.

## 4. Canon
Register paper v2 as a source per the ingestion protocol (CLAUDE.md). Edit `flavor-alignment.md` /
`EQUATIONS.md` only for what the runs establish. No editorializing; preserve the author's voice;
never invent theory — an ambiguity about what the theory claims goes UP to the manager as a question
(`galt crew up <crew> --question`), never guessed. Version bump only if canon changes.

## 5. Rules
"Alignment" here is substrate orientational order, never AI safety. No absolute paths in committed
files. Never edit a past run capture. Report each topic's verdict up as it lands (the manager relays
it to the paper crew). Finish = a branch, never push. If a tool call is refused with
`COMPACTION BUDGET SPENT`, write `.claude/scratch/STATE.md` and end with
`PARTIAL: resume from .claude/scratch/STATE.md`.
