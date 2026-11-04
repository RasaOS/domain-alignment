# Run record — crew flavor-obstruction-paper, item #1 (R1), 2026-10-23

The scripts, captures and findings live in the Flavor worktree
`/Users/chazzromeo/rAI/galt-crews/flavor-paper-wt` (branch `crew/flavor-paper`), as the item instructed.
Commands (cwd `analysis/` there, `/opt/homebrew/bin/python3`, python 3.13.7, numpy 2.4.4):
- `python3 ../verify_theta23_obstruction.py` → ALL CHECKS PASS (`analysis/verify-run-2026-10-23.txt`)
- `python3 full3x3_fourier.py` → `full3x3_fourier-run-2026-10-23.txt`
- `python3 tilted_degenerate_eigenspace.py` → `tilted_degenerate_eigenspace-run-2026-10-23.txt`
- `python3 composite_operators.py` → `composite_operators-run-2026-10-23.txt`
- `python3 bloch_rederivation.py` → ALL CHECKS PASS (`bloch_rederivation-run-2026-10-23.txt`)
Findings: `AUDIT-theta23-paper.md` in that worktree.
