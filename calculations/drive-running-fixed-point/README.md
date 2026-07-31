---
topic: drive-running-fixed-point
title: "Give the drive a running and test for a fixed point — can that force the scale?"
question: "CKR: give the drive a running (a beta function) and test for a fixed point — the one non-numerological route by which structure could force a scale (dimensional transmutation) or a dimensionless value (a nontrivial fixed point, as asymptotic safety fixed the Higgs)."
date: 2026-07-30
logged: 2026-07-30
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — give the drive a running, test for a fixed point), Claude (implementation)]
status: complete
version-context: "v0.20.5. The capstone of the scale thread (can-structure-force-scale named this as the ONLY non-numerological route). Tests whether the framework's drive, given a running, forces a scale/value."
scripts: [drive_running_fixed_point.py]
runs: [run-2026-07-30.txt]
requires: [python3, numpy]
ground-truth:
  - "asymptotic-freedom transmutation: β=-b0 g³ generates Λ=μ0·exp(-1/(2 b0 g0²)); numeric RG blow-up matches the closed form to <5%"
  - "Banks-Zaks fixed point: β=-b0 g³+b1 g⁵ has g*=√(b0/b1); the IR flow is attracted to g* from both sides (validated to 1e-3)"
  - "the divisor/selection allowed-set is scale-INDEPENDENT (d(allowed)/d ln μ = 0): no intrinsic running"
verdict: "The route is REAL and validated, but the framework does NOT supply it: its selection is kinematic (scale-independent), so it has no intrinsic running, no fixed point to find, and choosing one is the RG numerology trap. PART A — the mechanism works (gates pass): (A1) a running coupling with asymptotic freedom (β=-b0 g³) TRANSMUTES a scale, Λ=μ0·exp(-1/(2 b0 g0²)) — the numeric flow blows up right at the analytic Λ. BUT the scale is relative to μ0 (the transmutation trap: a ratio forced, an absolute scale still needs μ0). (A2) a Banks-Zaks running (β=-b0 g³+b1 g⁵) has a nontrivial fixed point g*=√(b0/b1), and the IR flow is drawn to it from both sides — a FORCED dimensionless value (the conformal-window mechanism; asymptotic safety's UV analog fixed the Higgs). So running + fixed points genuinely DO force numbers. PART B — but the framework can't supply the running: (B1) THE TRAP — if you CHOOSE β, the fixed point sits at g*=√(b0/b1) = whatever you pick (b0,b1) to make it (verified exact for targets 0.3, 1.0, 2.5, 7.0). So 'we found a fixed point' when you pick β is the RG numerology trap — zero information, the 137 null in RG clothing. A legitimate fixed point needs β DERIVED from structure. (B2) the framework's selection is a FIXED allowed-set per context (24 divisors of 360, 40 of 2160) — identical at every scale, d(allowed)/d ln μ = 0. It is KINEMATIC: no intrinsic scale-dependence, hence NO beta function and NO fixed point to test. To make it run you must ADD a rule — a context-flow N=N(μ) or a coupling-flow β(g) — which the framework does not specify. NET: the mechanism is real (a derived running with a fixed point would force a value; transmutation forces a scale-ratio), but the framework has selection (kinematics) and no dynamics (a β), and the β is exactly what forces the scale. This precisely closes the scale thread: the last missing piece is not a number to guess but a DERIVED running — a genuine scale-dependent dynamics the framework does not have, and building it is the (unsolved) hard task."
canon: ["calculations/can-structure-force-scale (named the running/fixed-point route as the only non-numerological one — this tests it and finds the framework lacks the running)", "calculations/look-elsewhere-137 (B1 is the same look-elsewhere null in RG clothing: a freely-choosable fixed point carries zero info)", "calculations/alignment-drive-entropy-force + drive-gauge-forcing (the framework has a drive/selection but no derived running — confirmed here)", "memory framework-predicts-only-dimensionless + amplitude-orientation-open-problem (the missing piece is a derived dynamics: a β(g) / N(μ), not a value)"]
register: "rigorous (numerical validation): the transmutation Λ, the Banks-Zaks g*=√(b0/b1) IR attractor, and the freely-placeable fixed point (B1) are all validated/exact. The verdict is a NEGATIVE (the framework can't force a fixed point) with the numerology trap demonstrated IN the calc (B1). Over-credit risk is therefore low and was actively guarded (the trap I most feared — falsely claiming a forced fixed point — is exactly what B1/B2 rule out); under-credit guard: the one place a running COULD legitimately arise (a derived context-flow N(μ)) is named as the missing ingredient, not dismissed. Not separately workflow-verified, given the deflationary + self-trap-demonstrating result. Two bugs found and fixed mid-build: the Banks-Zaks fixed point is IR-attractive (first integrated toward the UV → ran away); B1's point is algebraic (g*=√(b0/b1)), not an integration (which was numerically unstable across the range)."
---

# Give the drive a running, test for a fixed point

## Question

`can-structure-force-scale` named a **running + a fixed point** as the *only*
non-numerological way structure could force a scale. This builds it: give the
drive a beta function, look for a fixed point.

## Part A — the mechanism is real (validated)

- **Transmutation (A1):** an asymptotically-free coupling, β = −b₀g³, **generates
  a scale** Λ = μ₀·exp(−1/(2b₀g₀²)) — the numeric RG flow blows up right at the
  analytic Λ. *Real — but the scale is relative to μ₀* (the transmutation trap: a
  ratio is forced, an absolute scale still needs μ₀).
- **Fixed point (A2):** a Banks–Zaks running, β = −b₀g³ + b₁g⁵, has a nontrivial
  fixed point **g* = √(b₀/b₁)**, and the IR flow is drawn to it from both sides —
  a **forced dimensionless value.** (This is the conformal-window mechanism;
  asymptotic safety's UV analog is what *fixed the Higgs mass*.)

So running + fixed points **do** force numbers. The route is genuine.

## Part B — but the framework doesn't supply the running

- **The trap (B1):** if you *choose* β, the fixed point sits at g* = √(b₀/b₁) =
  **whatever you pick** (verified exact for g* = 0.3, 1.0, 2.5, 7.0). So "we found
  a fixed point" when you hand-pick β carries **zero information** — the
  look-elsewhere-137 null in RG clothing. A legitimate fixed point needs β
  *derived*, not chosen.
- **No derived β (B2):** the framework's selection is a **fixed allowed-set per
  context** (24 divisors of 360, 40 of 2160), *identical at every scale* —
  d(allowed)/d ln μ = 0. It is **kinematic**: no intrinsic scale-dependence,
  hence **no beta function and no fixed point to test.** To make it run you must
  *add* a rule — a context-flow N = N(μ) or a coupling-flow β(g) — that the
  framework does not provide.

## The answer (and the honest close of the scale thread)

**The mechanism works; the framework can't invoke it.** A derived running with a
fixed point *would* force a dimensionless value (and transmutation *would* force
a scale-ratio) — but the framework has **selection (kinematics) and no dynamics
(a β)**, and the β is *exactly* what forces the scale. Choosing one is numerology
(B1); the framework doesn't derive one (B2).

So the last missing piece is now named precisely: **not a number to guess, but a
*derived running*** — a genuine scale-dependent dynamics (a β(g), or a context
flow N(μ)) grown from the framework's own structure. That is a real, hard,
*unsolved* task — essentially "give the selection a dynamics," which is the
quantum-gravity-level problem nobody has cracked. The scale thread ends here:
**structure it has; the dynamics that would force the scale, it (like everyone)
does not.**

## Reproduce

```
python3 calculations/drive-running-fixed-point/drive_running_fixed_point.py
```

Deterministic, numpy only. Transmutation Λ, the Banks–Zaks g* IR attractor, and
the freely-placeable fixed point (the trap) are validated.
