---
topic: conserved-tensor
title: "Is the selection-rule #6 harmonic tensor a genuine conserved Noether stress tensor?"
question: "Is d^mu T_mu_nu = 0 on-shell for the selection-rule.md #6 tensor, given the FIXED divisor-projector penalty lambda_A(I-P_D)A -- does the penalty break translation invariance, and is the 'sum over allowed n' truncation conserved?"
date: 2026-07-19
logged: 2026-07-19
session: claude/alignment-tattoo-ideas-rmuxk9
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.20.3 -> proposes canon flag for selection-rule.md #6 + EQUATIONS.md:127 (not yet applied)"
scripts: [conserved_tensor.py]
runs: [run-2026-07-19.txt]
requires: [python3, sympy]
ground-truth: [Noether's theorem (no explicit x => canonical stress tensor conserved on-shell), Klein-Gordon EOM for a complex scalar, von Neumann/superselection criterion [P,H]=0]
verdict: "CONDITIONALLY CONSERVED -- the fixed projector penalty does NOT break translation invariance (it is an x-independent mass/potential term), so the FULL Noether tensor is conserved on-shell WITH the penalty; but the #6 'sum over n in D' tensor is conserved only when the allowed/forbidden sectors do not exchange momentum, i.e. iff [P_D,H]=0 -- which holds for the free theory and the corpus's own projector-wrapped interactions U[P_D A], and FAILS for any unwrapped cross-sector coupling."
canon: [content/framework/selection-rule.md (#4 action, #6 tensor, #13 emergence criterion), content/EQUATIONS.md:127, calculations/gravity-coupling (the "conserved one" claim), calculations/emergence-stress-test]
register: rigorous (symbolic validation)
---

# Is the #6 harmonic tensor a genuine conserved Noether stress tensor?

## Question

`selection-rule.md` #6 defines an action-derived stress tensor

```
T_mu_nu = sum_{n in D}[ (d_mu a_n*)(d_nu a_n) + (d_nu a_n*)(d_mu a_n) ] - eta_mu_nu * L(a_n)
```

labelled **`rigorous - derived`** and "**conserved on-shell and well-defined**,"
and (per the gravity-coupling audit) it is "the one to use when coupling to
gravity," superseding the hand-authored mode-intensity tensor `R^(A)` on
`EQUATIONS.md:127`.

Is `d^mu T_mu_nu = 0` on-shell? The action (#4) carries a penalty
`(lambda_A/2)||(I-P_D)A||^2` built from a **FIXED** divisor-harmonic projector
`P_D`. Adversarial worry: a fixed spectral filter can break spatial-translation
invariance (translating the field moves harmonics relative to the fixed filter),
which would spoil conservation. Does the penalty preserve or break conservation,
and does summing over only `n in D` silently drop the forbidden modes' momentum?

## Method

All symbolic (sympy 1.14), Minkowski 1+1, metric `diag(+1,-1)`, so
`d^mu T_mu_nu = d_t T_{t nu} - d_x T_{x nu}`. The corpus's `theta`-fiber is
handled in modes: `A(x,theta) = sum_n a_n(x) e^{i n theta}`, `P_D` keeps
`n in D`; the penalty `(lambda/2)||(I-P_D)A||^2 = (lambda/2) sum_{n not in D}|a_n|^2`
is a **potential** (no derivatives, no explicit x) that gives each forbidden mode
an effective `mass^2 = m^2 + lambda`.

1. **Anchor (Part 1).** Plain complex scalar `L = |d phi|^2 - m^2|phi|^2`. Build
   the symmetric tensor, take its divergence off-shell, substitute the KG EOM
   `box phi = -m^2 phi`, check it vanishes.
2. **Free two-mode (Part 2).** Allowed mode `a` (mass `m`) + forbidden mode `b`
   (penalty mass `m^2+lambda`), decoupled. Confirm the penalty's explicit
   `x`-derivative is zero, and that `T^a` and `T^b` are *separately* conserved on
   their own KG equations -- so the #6 allowed-only sum is conserved **with the
   penalty present**.
3. **Coupled two-mode (Part 3).** Add an **unwrapped** cross-sector interaction
   `V = g(a* b + b* a)` (a vertex NOT wrapped in `P_D`), giving EOM
   `box a = -m^2 a - g b`, `box b = -(m^2+lambda) b - g a`. Recompute the divergence
   of the allowed-only tensor `T^a` and of the full tensor.
4. **Commutator (Part 4).** 3-mode toy: `P_D = diag(1,1,0)`. Check `[P_D,N]`
   (number/translation generator), `[P_D,H_free]`, and `[P_D,H_leak]` with an
   allowed<->forbidden off-diagonal `g`.

## Ground truth & validation

Part 1 reproduces Noether exactly: for both `nu=t` and `nu=x`, the off-shell
divergence (37 ops) collapses to **`0`** once the KG equation is applied. The
plain-scalar stress tensor is conserved on-shell -- the anchor passes before any
corpus-specific claim is interpreted. Part 4's `[P_modM,...]` structure matches
the von Neumann/superselection criterion already used in
`emergence-stress-test/`.

## Key results

| Test | Result |
|---|---|
| P1 plain complex scalar, `d^mu T_mu_nu` on-shell | `0` (both nu) -- anchor PASS |
| P2 penalty `(lambda/2)|b|^2` explicit `x`-derivative | `0` (translation invariant) |
| P2 `d^mu T^a_mu_nu`, `d^mu T^b_mu_nu` on-shell | `0`, `0` -- separately conserved WITH penalty |
| P3 `d^mu T^a_mu_nu` (allowed-only), cross-coupled | `= -g(b d_nu a* + b* d_nu a) != 0` |
| P3 `d^mu T^FULL_mu_nu` (all modes + interaction) | `0` -- conserved |
| P4 `[P_D,N]`, `[P_D,H_free]` | `0` |
| P4 `[P_D,H_leak]` (coupling `g`) | `!= 0` (off-diagonal `+/-g`) |

## Interpretation

**The adversarial hypothesis is FALSE for the FULL tensor.** The fixed projector
enters only through the penalty, which is an `x`-independent potential/mass term
(constant `lambda`, no explicit spacetime coordinate). It gives forbidden modes a
large mass but does not break spacetime translation invariance -- Noether's
hypothesis holds and the **full** stress tensor (summed over ALL modes, penalty
included) is conserved on-shell. `P_D` acts only on the internal `theta`-fiber and
is diagonal in the harmonic index, so it even commutes with the internal
`theta`-rotation generator `N` (`[P_D,N]=0`): the penalty `|a_n|^2` is invariant
under `a_n -> e^{i n alpha} a_n`.

**But the #6 tensor as written -- the sum over `n in D` only -- is
CONDITIONALLY conserved.** It equals the allowed-sector stress-energy. That is a
genuine conserved tensor precisely when the allowed and forbidden sectors do not
exchange energy-momentum:

- **Free theory / soft selection:** modes decouple, each `T^(n)` separately
  conserved, so the partial sum over `n in D` is conserved. (Part 2.)
- **Projector-wrapped interactions `U_int[P_D A]`** (the corpus's own #4/#8
  prescription -- "wrap every nonlinear vertex with the projector"): the
  forbidden sector stays free and decoupled, so the allowed-sector tensor is
  still conserved.
- **Any unwrapped cross-sector coupling** (Part 3): `d^mu T^a_mu_nu = -g(...) != 0`.
  The allowed-only tensor picks up a source; only the FULL tensor is conserved.
  Truncating to `n in D` drops the momentum leaking into the forbidden sector.

**This is exactly the emergence criterion.** The allowed-only tensor is conserved
iff `[P_D, H] = 0` (Part 4) -- the same superselection condition #13 makes the
heart of the v0.17.0 pivot. And `emergence-stress-test/` already established that
`P_D360` commutes with *no generic context* (only the free ring / specially
symmetric ones). So "conserved on-shell" is true for the theory as the corpus
builds it (free + `P_D`-wrapped vertices), but it is a *conditional* statement
presented unconditionally.

**Honest caveats.** (i) This does not challenge that the tensor is the RIGHT one
to couple to gravity -- it confirms the gravity-coupling audit's point that this
action-derived `T_mu_nu` is the conserved object, unlike the mode-intensity
`R^(A)` (`EQUATIONS.md:126`, whose `nabla^mu R^(A) = 0` is unestablished). The
correction is only that #6 should *state its closure condition*. (ii) The 1+1
symbolic model with a single forbidden mode and a bilinear leak is a minimal
witness; it demonstrates the mechanism (decoupled => conserved; leak => sourced)
but is not a full 3+1 multi-mode proof. The mechanism is basis-independent
(sum of separately-conserved tensors vs. a cross-sector Poynting flux), so the
conclusion carries. (iii) `L(a_n)` in the #6 line must be read as the
allowed-sector Lagrangian; the penalty (nonzero only for `n not in D`)
contributes zero to the allowed-only tensor, which is self-consistent.

## Canon disposition

No `content/` files edited (audit is read-only on canon; flagged for the author).
Proposed flags:

- **`selection-rule.md` #6** -- qualify "conserved on-shell and well-defined."
  Suggested text: *"The allowed-sector tensor `T_mu_nu = sum_{n in D}[...]` is
  conserved on-shell (`d^mu T_mu_nu = 0`) provided the dynamics do not leak
  momentum across `P_D` -- i.e. for the free theory and for `P_D`-closed
  interactions `U_int[P_D A]` (#4/#8). Equivalently, the sum-over-allowed tensor
  is conserved iff `[P_D, H] = 0` (#13). Under an unwrapped cross-sector coupling
  the allowed-only tensor is sourced by the leakage and only the full-spectrum
  tensor is conserved. The fixed projector does NOT break translation invariance:
  the penalty is an x-independent mass/potential term, so the full Noether tensor
  is conserved with the penalty present."*
- **`EQUATIONS.md:127`** -- append a condition to "conserved on-shell": e.g.
  "conserved on-shell for `P_D`-closed dynamics (`[P_D,H]=0`)". The row's role as
  "the one to use when coupling to gravity" stands and is *confirmed* -- this is
  the Noether/Hilbert tensor; only the unconditional wording needs the closure
  caveat. Register `rigorous - derived` is appropriate for the full tensor;
  the allowed-only truncation is `derived (conditional)`.

Net: this is close to a PASS with a precision fix, not a falsification. The tensor
IS the genuine conserved stress tensor of the theory-as-built; the correction is
to name the closure condition (`[P_D,H]=0`) instead of asserting conservation
unconditionally.

## Reproduce

```
python3 calculations/conserved-tensor/conserved_tensor.py
```


---

**Resolved (v0.20.4).** Per CKR's go-ahead, `selection-rule.md` §6 was qualified: the **full-spectrum** tensor is confirmed conserved on-shell (genuine Noether/Hilbert tensor; the fixed projector penalty does not break translation invariance), and the **allowed-only** truncation is conserved **iff [P_D,H]=0** (the emergence criterion, §13). Synced to `EQUATIONS.md:127` + a Reconciliations entry. Confirms this is the gravity-coupling tensor (vs the mode-intensity R^(A)).
