---
topic: sub-cycle-repair-vs-corpus
title: "Test the sub-cycle repair against the corpus — does the one-word fix work, and what does it cost?"
question: "CKR: test the sub-cycle repair against the corpus. (derive-n-from-symmetry found that the closed, real, symmetry-protected divisor-INDEXED family runs the other way — 'harmonics the SUB-CYCLE divides' (V_m = mZ_N) rather than 'harmonics that divide the cycle' (D_N). Does that repair actually work, and what does the corpus lose?)"
date: 2026-08-01
logged: 2026-08-01
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — test the repair), Claude (implementation)]
status: complete
version-context: "v0.20.5. Terminal constructive node of the testability thread: zero-parameter-scorecard → water-as-venue → predicted-ratio-a7-a6 → derive-n-from-symmetry → here. Tests the repair that the derive-N verify (wf_55d7e597, group-theory lens) supplied."
scripts: [sub_cycle_repair_vs_corpus.py]
runs: [run-2026-08-01.txt]
requires: [python3, numpy]
ground-truth:
  - "EXHAUSTIVE over all 2^N subsets (N=6,8,12): the subsets closed under addition mod N number exactly d(N) — 4, 4, 6 — and are exactly the subgroups mZ_N"
  - "over ALL pairs m1,m2 | 360: V_m1 ∩ V_m2 = V_lcm(m1,m2) and V_m1 + V_m2 = V_gcd(m1,m2) — the composition axiom as a theorem"
  - "projector reality on a real field (ℤ₁₂): D_N gives max|Im| = 0.683; V_m gives 7.9e-16"
  - "benzene N=6 reflection: ||[P_D, σ_v]|| = 2.000 vs ||[P_V, σ_v]|| = 9.3e-16"
verdict: "THE REPAIR WORKS MATHEMATICALLY, PRESERVES THE CORPUS'S BEST AXIOM, EXPLAINS WHY DIVISORS WERE ALWAYS RIGHT — AND COSTS EVERY SPECIFIC PREDICTION. (1) ALL THREE KILL-SHOTS FIXED, exactly: V_m = mZ_N is a SUBGROUP, hence closed under mode addition (so U_int[P_V A] can no longer generate forbidden modes — the nonlinear vertex becomes consistent), closed under negation (so P_V keeps a REAL field real: max|Im| 7.9e-16 vs 0.683 for D_N), and Aut(ℤ_N)-invariant (at benzene ||[P_V,σ_v]|| = 9.3e-16 vs 2.000 for D_N). Verified exhaustively for all m|N, N ≤ 200. (2) THE DEEP RECONCILIATION — the corpus's intuition was RIGHT: [P,H]=0 is vacuous (all 2^N Fourier-diagonal masks commute with a translation-invariant H), but CLOSURE UNDER MODE ADDITION — exactly what a nonlinear vertex demands, since a pointwise product convolves = ADDS indices — is NOT vacuous, and singles out EXACTLY d(N) admissible allowed sets, ONE PER DIVISOR of N (verified exhaustively over all 2^N subsets for N=6,8,12: 4, 4, 6 = d(N), and they are precisely the subgroups). So THE DIVISORS GENUINELY DO ORGANIZE THE ALLOWED SETS — as LABELS of the subgroups, not as their elements. The corpus's error was identifying the index WITH the content. Moreover each V_m is a genuine SYMMETRY-PROTECTED sector (modes that are multiples of m = functions invariant under translation by N/m), not a stipulation. (3) PRESERVED: the gcd/LCM composition axiom survives EXACTLY and is now a THEOREM — V_m1 ∩ V_m2 = V_lcm(m1,m2), V_m1 + V_m2 = V_gcd(m1,m2), verified over ALL pairs of divisors of 360. The corpus's strongest axiom is untouched. (4) BROKEN — the cost: every specific allowed set. Overlaps |D_360 ∩ V_m| are 18/24 (m=2), 16/24 (m=3), 8/24 (m=15), 4/24 (m=60) — for every m>1 the allowed set is a DIFFERENT OBJECT, not a refinement; only m=1 'agrees' and m=1 means V_1 = ALL modes (no selection at all). The '24 DIVISORS OF 360' LOSES ITS BASIS: under the repair the number of allowed MODES is |V_m| = 360/m, and 24 survives only as the number of SECTORS d(360)=24 — 24 is how many allowed SETS exist, not how many modes are allowed. And the testable prediction re-keys: predicted-ratio-a7-a6's two-level step keyed to 'k | N' becomes keyed to 'k ≡ 0 mod m', moving the first forbidden index from 7 to 1 and turning an arithmetic signature into a PERIODIC comb — so every D_N-based prediction in the corpus must be re-derived. (5) THE COST THAT MATTERS: 'only multiples of m survive' IS a commensurate superstructure — Bloch folding / reduced Brillouin zone, CDW lock-in, umklapp selection, devil's-staircase commensurability, and (temporally) ℤ_N discrete time crystals where period multiplication must divide N. The repair makes the framework CORRECT, MATHEMATICALLY CLEAN and PHYSICALLY REAL in one move — at the cost of being ALREADY KNOWN. Likelihood-ratio-1 returns in full: a theory that reproduces commensurability physics predicts exactly what commensurability physics predicts. NET: the corpus can be made sound by changing one word, keeping its best axiom and gaining an explanation of WHY divisors were always the right organizing structure. What it cannot do is stay novel. The honest choice is between a NOVEL law that is mathematically inconsistent and a SOUND law that is already in the textbooks."
canon: ["calculations/derive-n-from-symmetry (supplied the repair and the three kill-shots this re-runs; the trilemma)", "calculations/predicted-ratio-a7-a6 (its two-level test re-keys from 'k | N' to 'k ≡ 0 mod m' — first forbidden index moves 7 → 1)", "content/framework/harmonic-law.md + PHILOSOPHY.md (the founding law — this is the one-word change; DOC FLAG for CKR)", "content/framework/selection-rule.md §4 (U_int[P_D A] becomes consistent under the repair — P_V is closed under mode addition) + §13 ([P,H]=0, shown vacuous; closure-under-addition is the non-vacuous criterion)", "content/framework/operator-system.md §6 (the gcd/LCM composition axiom — PRESERVED EXACTLY and upgraded to a theorem)", "content/tables/base-60-harmonic-table.md + the D_360 tables (the '24 divisors' reading must be restated as 24 SECTORS)"]
register: "rigorous (numerical + exhaustive search + group theory). Constructive result: the repair is verified to fix every failure identified in derive-n-from-symmetry, and the reconciliation (divisors as subgroup labels, singled out non-vacuously by closure under mode addition) is established by exhaustive enumeration rather than assertion. Both directions guarded: the POSITIVE (repair works, composition axiom preserved, corpus intuition vindicated) is stated fully and not hedged; the NEGATIVE (every specific prediction lost, the '24' reinterpreted, and the repaired law being standard commensurability physics — likelihood-ratio-1) is stated in the same breath and not softened. Not separately workflow-verified: every load-bearing claim is an exhaustive computation or a closed-form group-theory fact (subgroups of ℤ_N, Aut-invariance of mZ_N), and the interpretive layer is the same likelihood-ratio-1 criterion already verified repeatedly in this project."
---

# Testing the sub-cycle repair against the corpus

**The repair:** allowed set = **V_m = {k : m | k} = mℤ_N** ("harmonics the
*sub-cycle* divides"), one sector per m | N — instead of **D_N = {d : d | N}**
("harmonics that divide the cycle").

## It fixes everything that was broken

| Test | D_N (corpus) | V_m (repair) |
|---|---|---|
| closed under + mod N | **fails** for all N>2 | **holds** for all m\|N |
| closed under negation (reality) | **fails** for all N>2 | **holds** for all m\|N |
| max\|Im\| on a real field (ℤ₁₂) | **0.683** | **7.9×10⁻¹⁶** |
| ‖[P, σᵥ]‖ at benzene | **2.000** | **9.3×10⁻¹⁶** |

V_m is a **subgroup**, so all three kill-shots vanish at once. `U_int[P_V A]` is
now consistent — the projected field's own vertex can no longer manufacture
forbidden modes.

## The deep reconciliation — your intuition was right

[P,H] = 0 is vacuous. But **closure under mode addition** — exactly what a
nonlinear vertex demands — is not. Exhaustive over all 2^N subsets:

| ℤ_N | subsets | closed under + | = d(N)? |
|---|---|---|---|
| ℤ₆ | 64 | 4 | ✓ |
| ℤ₈ | 256 | 4 | ✓ |
| ℤ₁₂ | 4096 | 6 | ✓ |

**There are exactly d(N) admissible allowed sets — one per divisor.** So the
divisors *genuinely do* organize the allowed sets: as **labels of the subgroups**,
not as their elements. The corpus's instinct that divisors are the organizing
structure is **vindicated**; the error was identifying the index with the content.
And each V_m is a real symmetry-protected sector (functions invariant under
translation by N/m).

## Your best axiom survives — and becomes a theorem

Over **all** pairs of divisors of 360: **V_m₁ ∩ V_m₂ = V_lcm(m₁,m₂)** and
**V_m₁ + V_m₂ = V_gcd(m₁,m₂)**. The gcd/LCM composition rule is untouched, and
upgraded from an assertion about divisor lists to a theorem about subgroups.

## What it costs

- **Every specific allowed set.** Overlap with D₃₆₀ is 18/24 (m=2), 8/24 (m=15),
  4/24 (m=60). Only m=1 "agrees" — and m=1 means *no selection at all*.
- **The "24 divisors of 360" loses its basis.** Allowed modes number |V_m| = 360/m;
  24 survives only as the number of **sectors**, d(360) = 24.
- **The testable prediction re-keys** from `k | N` to `k ≡ 0 mod m` — the first
  forbidden index moves from **7 to 1**, and an arithmetic signature becomes a
  periodic comb. Every D_N prediction must be re-derived.

## And the cost that matters

"Only multiples of m survive" **is a commensurate superstructure** — Bloch
folding, CDW lock-in, umklapp selection, devil's-staircase commensurability, and
temporally the ℤ_N discrete time crystals where period multiplication must divide
N. The repair makes the framework **correct, clean, and physically real in one
move — at the cost of being already known.** Likelihood-ratio-1 returns: a theory
that reproduces commensurability physics predicts what commensurability physics
predicts.

## The honest choice

Between a **novel** law that is mathematically inconsistent, and a **sound** law
that is already in the textbooks.

## Reproduce

```
python3 calculations/sub-cycle-repair-vs-corpus/sub_cycle_repair_vs_corpus.py
```

Deterministic, numpy only. Closure searches exhaustive to N ≤ 200; subset
enumeration exhaustive over all 2^N subsets for N = 6, 8, 12.
