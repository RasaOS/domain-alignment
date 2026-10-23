---
topic: kk-tower-selection
title: "Does the selection rule, applied to a compact dimension's KK tower, fix the extra dimension?"
question: "A compact extra dimension is a cycle whose KK modes are the harmonics n,2n,3n... — the same structure the selection rule lives on. Does [P,H]=0 / divisor / (n,2n,3n) selection, applied to the KK tower, predict R or N?"
date: 2026-07-26
logged: 2026-07-26
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 (run) — the differential-seam test; honest null with a structural reason"
scripts: [kk_tower_selection.py]
runs: [run-2026-07-26.txt]
requires: [python3, numpy]
ground-truth: ["free tower [P,H]=0 for arbitrary subsets", "context cos(Mθ) → mod-M projector commutes, random does not", "selection R-invariant"]
verdict: "NULL, with a precise structural reason. The selection rule DOES map naturally onto the KK tower (the extra dimension IS a cycle; its modes ARE the harmonics n,2n,3n...): free tower → [P,H]=0 selects nothing; a context of periodicity M → selects n mod M (gcd arithmetic). BUT every output is a function of the DIMENSIONLESS mode structure (which n; n mod M; n:2n:3n; divisors) — R never enters, so selection is byte-identical for R=1 and R=1000 (only masses rescale). Therefore the rule CANNOT fix R (it is scale-free) and is silent on N. To fix R a mechanism must ADD a dimensionful scale the ratio-based rule doesn't carry. Same scale-freedom kills any pure alignment-operator variant (orthogonal R* is scale-free too)."
canon: ["dialogue 2026-07-26 (n,2n,3n / KK / 'we have the answer' thread)", "calculations/extra-dimensional-gravity (ADD's free parameters R,N)", "calculations/emergence-stress-test + dirac-selection (free-ring [P,H]=0 selects nothing)", "content/framework/selection-rule.md §13 (the criterion tested here)"]
register: rigorous (numerical validation) — an honest negative result
---

# Does the selection rule fix the extra dimension?

## Question

The dialogue's convergence: a compact extra dimension is a **cycle**, and its
Kaluza–Klein modes are exactly the harmonics n = 1,2,3,… (masses m_n = |n|/R)
— the same n,2n,3n structure the selection rule lives on. So does the selection
rule ([P,H]=0 / divisor / (n,2n,3n) triad), applied to the KK tower, **predict**
the extra dimension's size R or count N? (The one thing that would turn ADD's
free parameters into a prediction — the first genuinely differential result.)

## Method

Finite KK tower (n = −20…20) on a circle radius R, masses m_n = |n|/R. Test:
(1) free tower — does [P,H]=0 constrain the surviving modes? (2) with a context
V ~ 2g cos(Mθ) coupling n↔n±M — what is conserved? (3) scale-freedom — is the
selected mode-set a function of R, or only of the dimensionless n?

## Ground truth & validation

- **Free tower:** ||[P,H]|| = 0 for 300 random mode-subsets → [P,H]=0 for **any**
  subset, selects nothing (reproduces the emergence-stress-test / dirac-selection
  free-ring result). PASS.
- **Context cos(Mθ):** the mod-M projector commutes (0); a random one does not
  (1.99) → selects n mod M (the gcd/composition arithmetic). PASS.
- **Scale-freedom:** selected mode-set(R=1) == selected mode-set(R=1000). PASS.

## Key results

The selection rule **lives here naturally** — the extra dimension is a cycle,
its modes are the harmonics. But every output (which n; n mod M; n:2n:3n;
divisors) is a function of the **dimensionless** mode index. R never enters:
for R=1 and R=1000 the selected n-set is *identical*; only the physical masses
m_n = n/R rescale.

## Interpretation

**Honest null, with the precise reason.** The selection rule cannot fix R or N,
because it selects **ratios / dimensionless structure** — it is invariant under
R → λR, so it carries no information about a dimensionful size, and it acts on a
given cycle's modes without determining how many cycles exist. This is the
structural edge of the "we have the answer" feeling: the pieces *do* assemble
into a coherent picture (selection rule ↔ KK tower ↔ n,2n,3n harmonics), but the
picture's **computed content is a NULL** — not a prediction of R or N.

**What a real mechanism would have to add:** a **dimensionful scale** (an
energy/length) that the ratio-based rule doesn't carry. Any pure
alignment-operator variant inherits the same problem (an orthogonal alignment
R* is scale-free). So the next question isn't "apply the rule harder" — it's
"where does a *scale* enter?" (a VEV, a tension, a coupling with dimensions).

## Canon disposition

No `content/` change. This is the honest resolution of the KK/(n,2n,3n)/extra-
dimension synthesis: the rule maps on but is scale-free. Records precisely why
"the selection rule fixes the extra dimension" fails, and what a real mechanism
must supply (a scale).

## Reproduce

```
python3 calculations/kk-tower-selection/kk_tower_selection.py
```
