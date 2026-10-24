---
topic: twelve-ring-which-m
title: "What m does a 12-site ring give us? — instantiating the pre-registration precondition"
question: "CKR: what m does a 12-site ring give us? (the corpus's own falsification device — selection-rule.md §9, alignment-laws.md Law 1 — now that v0.27.0 requires m named from the context's symmetry BEFORE the run)"
date: 2026-08-01
logged: 2026-08-01
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (the question), Claude (implementation)]
status: complete
version-context: "v0.27.0 (the sub-cycle correction). Direct follow-on to the-pre-registered-ratio, which established that m must be named from the context's symmetry in advance or the whole test collapses into the ICR post-hoc trap. This instantiates that requirement on the corpus's own device."
scripts: [twelve_ring_which_m.py]
runs: [run-2026-08-01.txt]
requires: [python3, numpy]
ground-truth:
  - "ℤ₁₂ has d(12) = 6 sectors (m = 1,2,3,4,6,12); V_3 = {0,3,6,9}"
  - "EXHAUSTIVE for all n = 1..12: the cyclic subgroup ⟨n⟩ in ℤ₁₂ equals V_gcd(n,12) — the cascade reach is exactly the sector"
  - "gradient energy of sector m scales as its lowest nonzero mode k=m, 𝓔 ∝ m² — monotonic, so argmin selects the trivial sector"
verdict: "A TWO-PART ANSWER: the bare ring gives SIX, not one — but the DRIVE fixes m exactly. (1) A BARE 12-RING GIVES SIX CANDIDATES. ℤ₁₂ has d(12) = 6 sectors (m = 1,2,3,4,6,12), each equally symmetry-protected (each is the fixed-point set of translation by 12/m). The context symmetry supplies the LATTICE of available sectors, never a selection — so a bare 12-ring does NOT discharge the pre-registration precondition, and choosing m after seeing the comb is exactly the post-hoc trap that killed the ICR {1,3,5,15} match. (2) NOR DOES THE THEORY PICK ONE. Testing the framework's own Truth = argmin 𝓕 directly: the gradient energy of sector m scales as its lowest nonzero mode, 𝓔 ∝ m², which is monotonic — so argmin always prefers the SMALLEST m, i.e. m=1 (V_1 = all 12 modes = no selection at all), and ultimately the uniform k=0 state (the trivial fixed point already found in derive-the-dynamics). The framework cannot select a nontrivial sector by itself; something external must fix m. (3) BUT THE DRIVE FIXES IT WITH ZERO FREEDOM: m = gcd(n_drive, 12). Verified exhaustively for all n = 1..12 — a nonlinear cascade from drive mode n generates {n, 2n, 3n, …} mod 12 = the cyclic subgroup ⟨n⟩, which IS V_gcd(n,12). Drive 5, 7 or 11 (coprime to 12) → all 12 modes (m=1, no selection); drive 2 or 10 → the evens; drive 3 or 9 → {0,3,6,9}; drive 4 or 8 → {0,4,8}; drive 6 → {0,6}. This is the corpus's own gcd composition rule doing genuine work. (4) THE CASCADE CONTENT IS NOT DISCRIMINATING — standard nonlinear mixing driven at mode n generates the same subgroup, so a comb confined to V_gcd(n,12) confirms both frameworks equally (likelihood ratio 1). (5) BUT THE INJECTION TEST IS DISCRIMINATING, and it is P1 of the pre-registration made concrete: drive n=2 (fixing m=2, evens), then DIRECTLY INJECT an odd mode (k=3) with a second actuator rather than letting the cascade make it, and compare its response against the n=3 configuration (m=3) where k=3 IS allowed. STANDARD predicts the same damping in both configurations — k=3 is a legitimate ring mode either way. THE FRAMEWORK predicts suppression by the extra mass λ in the m=2 configuration and R = 1 EXACTLY in the m=3 configuration. Same physical mode, same ring, same injector, compared across two drive settings — so the ring's dissipation, geometry and actuator response cancel in the ratio, leaving only the arithmetic. NET: the 12-ring answers 'which m' only once the drive is named, and then answers with zero freedom — the pre-registration precondition is MET BY CONSTRUCTION, converting the corpus's own device into the first genuinely discriminating experiment this investigation has produced."
canon: ["calculations/the-pre-registered-ratio (established the precondition — m named in advance; this instantiates it, and the injection test is its P1 made concrete)", "calculations/icr-harmonic-divisor-structure (the post-hoc-modulus trap that a bare ring would walk into)", "calculations/derive-the-dynamics (the trivial fixed point that part C reproduces — argmin 𝓕 drives to the uniform state)", "content/framework/selection-rule.md §9 (the 12-site ring experiment — this supplies its missing m and upgrades the protocol)", "content/framework/alignment-laws.md Law 1 (the falsification clause and its device)", "content/framework/operator-system.md §6 (the gcd composition rule — here doing real, verified work: m = gcd(n_drive, N))"]
register: "rigorous (exhaustive verification + closed-form group theory). Constructive terminal result. Both directions guarded: the NEGATIVE (a bare ring gives 6 candidates, and the framework's own variational principle picks the trivial one — so the device as specified fails the precondition) is stated first and not softened; the POSITIVE (the drive fixes m = gcd(n,N) with zero freedom, and the injection protocol is genuinely discriminating with the systematics cancelling) is established by exhaustive check rather than assertion, and its non-discriminating part (the cascade content coincides with standard nonlinear mixing — likelihood ratio 1) is flagged explicitly rather than glossed. Not separately workflow-verified: every load-bearing claim is an exhaustive computation or a closed-form fact about cyclic subgroups, and the interpretive layer is the likelihood-ratio-1 criterion already verified repeatedly in this project."
---

# What m does a 12-site ring give us?

## The bare ring gives six, not one

ℤ₁₂ has **d(12) = 6 sectors**:

| m | V_m | modes | field period |
|---|---|---|---|
| 1 | {0,…,11} | 12 | 12 |
| 2 | {0,2,4,6,8,10} | 6 | 6 |
| 3 | {0,3,6,9} | 4 | 4 |
| 4 | {0,4,8} | 3 | 3 |
| 6 | {0,6} | 2 | 2 |
| 12 | {0} | 1 | 1 |

Each is equally symmetry-protected. **The context symmetry supplies the lattice of
available sectors, never a selection** — so a bare 12-ring does *not* discharge the
pre-registration precondition, and picking m after seeing the comb is the ICR
post-hoc trap.

## Nor does the theory pick one

Testing **Truth = argmin 𝓕** directly: sector m's lowest nonzero mode is k=m, and
𝓔 ∝ m². That's **monotonic** — so argmin always prefers the *smallest* m, i.e.
m=1 (no selection at all), and ultimately the uniform state. **The framework
cannot select a nontrivial sector by itself.**

## But the drive fixes it — exactly

**m = gcd(n_drive, 12).** Verified for all n: a cascade from mode n generates
{n, 2n, 3n, …} mod 12 = the cyclic subgroup ⟨n⟩, which *is* V_gcd(n,12).

| drive n | m | reachable set |
|---|---|---|
| 5, 7, 11 | 1 | all 12 modes (no selection) |
| 2, 10 | 2 | evens |
| 3, 9 | 3 | {0,3,6,9} |
| 4, 8 | 4 | {0,4,8} |
| 6 | 6 | {0,6} |

Zero free parameters — and it is the corpus's own **gcd composition rule** doing
genuine work.

## The experiment that actually discriminates

The cascade *content* is standard (likelihood ratio 1). The discriminating move is
**P1 made concrete**:

1. Drive **n = 2** → m = 2, so the evens are allowed.
2. **Directly inject k = 3** with a second actuator — don't let the cascade make it.
3. Compare its response against the **n = 3** configuration (m = 3), where k = 3 *is* allowed.

| | prediction for k=3 |
|---|---|
| **Standard** | same damping both ways — k=3 is a legitimate ring mode regardless |
| **Framework** | suppressed by λ under m=2; **R = 1 exactly** under m=3 |

Same mode, same ring, same injector — so dissipation, geometry and actuator
response **cancel in the ratio**. Only the arithmetic survives.

## Net

The 12-ring answers "which m" only once you name the drive — and then it answers
with **zero freedom**. The precondition is met **by construction**, which turns the
corpus's own device into the first genuinely discriminating experiment this
investigation has produced.

## Reproduce

```
python3 calculations/twelve-ring-which-m/twelve_ring_which_m.py
```

Deterministic, numpy only. The cascade-reach claim is verified exhaustively for
all n = 1..12.
