---
topic: decay-chain-endpoints
title: "Do the radioactive decay series terminate where Wheeler says (Pb-206/207/208; Np→Bi-209/Tl-205)?"
question: "Wheeler (ledger H3) states the decay-series endpoints Th-232→Pb-208, U-238→Pb-206, U-235→Pb-207, Np-237→Bi-209/Tl-205. Are these correct, and why do they land there?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [decay_chain_endpoints.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["alpha: ΔA=−4; beta: ΔA=0 → A mod 4 conserved", "Th-232(0)→Pb-208(0); U-238(2)→Pb-206(2); U-235(3)→Pb-207(3); Np-237(1)→Bi-209(1)/Tl-205(1)", "Bi-209 t½~1.9e19 yr; Tl-205 stable"]
verdict: "Correct — a genuine Wheeler corroboration. All four endpoints check (Th→Pb-208, U-238→Pb-206, U-235→Pb-207, Np→Bi-209/Tl-205); the reason is exact — alpha ΔA=−4, beta ΔA=0, so A mod 4 is conserved and each series is one residue class landing on its most-stable heavy nuclide. Standard nuclear physics, stated accurately."
canon: ["content/reference/external/wheeler/CLAIMS.md (H3 (corroboration))"]
register: rigorous (closed-form / measured-value gated) — external-source test
---

# Do the radioactive decay series terminate where Wheeler says (Pb-206/207/208; Np→Bi-209/Tl-205)?

## Question

Wheeler (ledger H3) states that the four natural/known radioactive decay
series terminate at:

- Th-232 → Pb-208 (thorium series)
- U-238 → Pb-206 (uranium/radium series)
- U-235 → Pb-207 (actinium series)
- Np-237 → Bi-209 (older tables) / Tl-205 (modern)

Are these endpoints correct, and — more importantly — *why* do the
chains land exactly there? This is a corroboration entry: a place where
Wheeler is repeating standard nuclear physics accurately rather than
making a "dielectric aether" claim. The task is to confirm the endpoints
and pin down the exact reason.

## Method

Pure integer bookkeeping over mass number A and atomic number Z. The two
decay modes that matter for heavy-element chains:

- **alpha decay:** ΔA = −4, ΔZ = −2 (emits a He-4 nucleus)
- **beta-minus:** ΔA = 0, ΔZ = +1 (a neutron becomes a proton)

Since only alpha decay changes A, and always by 4, the quantity **A mod 4
is invariant along an entire chain**. That single fact partitions all
heavy radioactive nuclides into four non-mixing families — the residue
classes 4n, 4n+1, 4n+2, 4n+3 — which is *why there are exactly four
series*.

The script (`decay_chain_endpoints.py`) does three things:

1. For each series, checks that start and endpoint share the same A mod 4
   and equal the declared series class; solves for the implied alpha and
   beta counts (n_α = (A_start−A_end)/4; n_β from Z bookkeeping) and
   requires them to be non-negative integers.
2. Confirms the four series cover the residue classes {0,1,2,3} exactly
   (completeness), and that the neptunium modern terminal step
   Bi-209 → Tl-205 is a single further alpha within class 1.
3. Prints the endpoints with their (given) stability annotations and the
   corroboration verdict.

No numpy/scipy, no file I/O, no invented physical constants — every A, Z,
and half-life figure is supplied ground truth.

## Ground truth & validation

- alpha: ΔA = −4, ΔZ = −2; beta-minus: ΔA = 0, ΔZ = +1 → A mod 4 conserved.
- Residue-class map: Th-232 (232 mod 4 = 0) → Pb-208 (0); U-238 (2) →
  Pb-206 (2); U-235 (3) → Pb-207 (3); Np-237 (1) → Bi-209 (1) → Tl-205 (1).
- Stability: Pb-206/207/208 stable (Pb-208 doubly magic, Z=82/N=126);
  Bi-209 half-life ~1.9×10¹⁹ yr (effectively stable, hence its historic
  role as the neptunium endpoint); Tl-205 stable (modern endpoint once
  Bi-209's weak alpha activity is accounted for).
- The GATE asserts all seven ground-truth relations; the run exits 0 with
  GATE PASS.

## Key results

| Series | Start (A mod 4) | Endpoint (A mod 4) | n_α | n_β | Match |
|---|---|---|---|---|---|
| Thorium (4n) | Th-232 (0) | Pb-208 (0) | 6 | 4 | YES |
| Uranium (4n+2) | U-238 (2) | Pb-206 (2) | 8 | 6 | YES |
| Actinium (4n+3) | U-235 (3) | Pb-207 (3) | 7 | 4 | YES |
| Neptunium (4n+1) | Np-237 (1) | Bi-209 (1) | 7 | 4 | YES |
| Neptunium (modern step) | Bi-209 (1) | Tl-205 (1) | 1 | 0 | YES |

Residue classes covered: {0, 1, 2, 3} — complete. GATE: 7/7 PASS.

## Interpretation

Wheeler's endpoints are all correct, and the underlying reason is exact
and elementary: because alpha changes A by 4 and beta by 0, A mod 4 is a
conserved label, so a chain can never leave its residue class. Each of the
four classes drains downhill until it reaches the most-stable heavy
nuclide *of that class* — the three lead isotopes Pb-206/207/208 (the Z=82
magic proton shell, with Pb-208 doubly magic) for classes 2, 3, 0, and
Bi-209/Tl-205 for class 1. The "why four series" fact and the "why lead"
fact both fall straight out of the arithmetic plus nuclear shell
stability. There is no dielectric/aether content here — it is textbook
nuclear physics, and Wheeler states it accurately.

**What it does NOT show:** this is a bookkeeping and corroboration check,
not a validation of any Wheeler mechanism. Confirming that A mod 4 fixes
the endpoints says nothing about *why* alpha/beta decay occur, the decay
rates, the branching ratios, or the intermediate nuclides — and it lends
zero support to any "dielectric" or aether interpretation Wheeler attaches
elsewhere. It only certifies that on this one factual claim he is
repeating standard nuclear physics correctly. It also does not
independently re-measure the half-lives or stability (Bi-209's ~1.9×10¹⁹
yr, the lead isotopes' stability) — those enter as supplied ground truth,
not as computed results.

## Canon disposition

No CKR-canon change. This is a third-party-source test: it feeds the
Wheeler claims ledger row H3 as a confirmed **corroboration** (Wheeler is
right here). It touches no framework file, no equation registry entry, and
no CKR theory claim. Ledger update is the parent's job — this topic folder
only supplies the record.

## Reproduce

```
cd calculations/decay-chain-endpoints
python3 decay_chain_endpoints.py
```

Pure Python 3 (tested on 3.13.7); no third-party packages. Expect exit 0,
`GATE PASS — all ground-truth checks hold`, and the corroboration VERDICT
block. Full captured output in `run-2026-07-27.txt`.
