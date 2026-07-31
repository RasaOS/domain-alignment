---
topic: derive-coupling-rg
title: "Can we derive a Wilsonian coupling-RG (a β-function with a nontrivial fixed point) from the framework's own structure?"
question: "CKR: derive a coupling-RG from the framework's structure — the one route that could force a dimensionless value / a scale (asymptotic safety fixed the Higgs this way). Not add a β by hand (that's the numerology trap drive-running-fixed-point ruled out) — derive one."
date: 2026-07-30
logged: 2026-07-30
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction — derive a coupling-RG), Claude (implementation)]
status: complete
version-context: "v0.20.5. The named frontier from drive-running-fixed-point + derive-the-dynamics (the framework has selection + a relaxation dynamics but no COUPLING-RG). This asks whether one can be DERIVED. Adversarially verified (3-lens workflow wf_7097c6ea)."
scripts: [derive_coupling_rg.py]
runs: [run-2026-07-30.txt]
requires: [python3, numpy]
ground-truth:
  - "a quadratic (Gaussian) action is a FREE theory: β=0 (the Gaussian fixed point); the connected 4-point ⟨θ⁴⟩−3⟨θ²⟩² = 0 by Wick's theorem (illustration; the analytic argument carries it)"
  - "Bost-Connes (1995) partition function Z(β)=ζ(β)=Σn^{−β}; phase transition at critical inverse-temperature β_c=1 (the simple pole of ζ at s=1, residue 1, ζ(s)=1/(s−1)+γ+…)"
  - "Euler-Maclaurin ζ validated against exact closed forms: ζ(2)=π²/6, ζ(4)=π⁴/90 (to 1e-6); pole asymptote 1/(β−1)+γ matched to 4 decimals near β=1"
verdict: "NO — a coupling-RG is NOT derivable from the framework as it stands, and the honest near-miss is a THERMODYNAMIC/KMS critical point (Bost-Connes), not the asked-for Wilsonian coupling-RG. THE DECISIVE FIRST FINDING (C1, the strongest result): the framework's core drive 𝓕=𝓔+λL is QUADRATIC ⇒ a FREE (Gaussian) field theory ⇒ β=0, the Gaussian fixed point ⇒ NO coupling to run, no coupling-RG at all. Not because the framework is wrong — because it has no interaction (a free theory literally cannot have a running coupling). C2: the ONLY nonlinearity native to the framework is the gcd/LCM composition of contexts (the multiplicative structure of ℤ) — the sole candidate interaction. C3 (the frontier, honestly bounded): that multiplicative structure LIVES ON the terrain of the Bost-Connes arithmetic C*-dynamical system, whose partition function is Z(β)=ζ(β) and which HAS a genuine phase transition at critical inverse-temperature β_c=1 (the pole of ζ). This is a GENUINE-but-incomplete LEAD (not an identity, not pattern-matching): the framework's contexts-compose-by-gcd/LCM genuinely IS the multiplicative/divisor structure BC is built on, and ζ genuinely emerges from it — BUT BC is a full C*-dynamical system (a specified C*-algebra + the log-n time evolution H|n⟩=log n·|n⟩ + KMS states + the Ẑ*≅Gal(ℚ^ab/ℚ) symmetry), and gcd/LCM supplies only the divisibility lattice; the ζ pole itself comes from the log-n Hamiltonian, NOT from gcd/LCM alone. THE LOAD-BEARING DISTINCTION (C4, verified correct and dispositive): BC's transition is THERMODYNAMIC/KMS — a critical inverse-TEMPERATURE — which is a DIFFERENT OBJECT from the Wilsonian coupling-RG β-function fixed point CKR asked for (a coupling g running with ENERGY SCALE μ, β(g)=dg/dlnμ, the asymptotic-safety mechanism). They collide only in the symbol β. Even the generous stat-mech 'critical point ↔ RG fixed point' correspondence gives coarse-graining RG (fixing critical EXPONENTS) — still a temperature ratio, never a running coupling or a scale. So recasting BC as the asked-for coupling-RG is ITSELF the unbuilt part. NET: 'derive a coupling-RG' → NO. The core is free (no RG at all); the sole native nonlinearity (gcd/LCM) points at a real, correctly-named frontier (Bost-Connes) that has a genuine critical point — but it is a thermodynamic-not-Wilsonian transition, is OWNED physics (Bost-Connes 1995), gives a DIMENSIONLESS ratio (β_c=1) not an absolute scale, and rigorously building the framework's version is an open RESEARCH PROGRAM. The frontier is real and NAMED; it is not crossed tonight."
canon: ["calculations/drive-running-fixed-point (named a derived coupling-RG as the last missing piece; this attempts it and finds the core is free + the frontier is Bost-Connes)", "calculations/derive-the-dynamics (found a derived RELAXATION dynamics but not the coupling-RG; this confirms why — the core is free, no interaction to renormalize)", "memory alignment-spectral-triple-scoping ('discrete-RG is Bost-Connes turf; the [P,H]=0+gcd/LCM foothold is publishable' — this calc confirms + sharpens that: the frontier is BC, and BC's transition is thermodynamic, not the Wilsonian coupling-RG)", "memory framework-predicts-only-dimensionless + amplitude-orientation-open-problem (β_c=1 is a dimensionless ratio — the scale wall stands even at the frontier)"]
register: "rigorous (numerical + analytic), NEGATIVE result with a correctly-named frontier. ADVERSARIALLY VERIFIED — 3-lens workflow (NCG/number-theory, QFT/RG, both-directions bias red-team), all 3 confirmed the physics correct and the NET verdict honestly calibrated (one called it 'arguably conservative'). Verified facts: BC (Bost & Connes 1995), Z=ζ(β), β_c=1 = pole of ζ, ζ(2)=π²/6, ζ(4)=π⁴/90, quadratic⇒free⇒β=0 by Wick, and the KMS-vs-Wilsonian distinction all correct. The verify caught (bias instance — 'lean-generous', fired in the INTERIM phrasing, now corrected in script + this record): (1) 'gcd/LCM = BC' overstated an identity → corrected to 'lives on BC's terrain / genuine-but-incomplete lead'; (2) 'we located exactly where a coupling-RG lives' was transmutation-trap phrasing (presumes the KMS↔coupling-RG identification that is the unbuilt program) → corrected to 'a thermodynamic/KMS critical point; recasting as Wilsonian is unbuilt'; (3) the Part-A numerical gate was VACUOUS (a Gaussian built by construction is trivially Gaussian) → relabeled illustration, analytic Wick argument carries C1; (4) the ζ 'GATE: PASS' validates CODE only, not the BC connection → relabeled code-check; (5) the ζ pole comes from BC's log-n Hamiltonian, not gcd/LCM alone → added. The substance (C1 free core; C2 sole nonlinearity; C3 BC frontier; C4 thermodynamic≠Wilsonian; C5 not crossed) survived verification unchanged."
---

# Derive a coupling-RG — the core is free; the frontier is Bost-Connes (thermodynamic, not Wilsonian)

## The decisive first finding: the framework's core is a *free* theory

Your drive **𝓕 = 𝓔 + λL is quadratic** — and a quadratic action is a free
(Gaussian) field theory, which has **β = 0** (the Gaussian fixed point). A free
theory has *no coupling to run*. Confirmed the standard way: the connected
4-point ⟨θ⁴⟩−3⟨θ²⟩² → 0 by Wick (illustration; the analytic argument is what
carries it). **So the framework as written literally cannot have a coupling-RG —
not because it's wrong, but because it has no interaction.**

## The one nonlinearity, and where it points

The *only* nonlinearity native to the framework is the **gcd/LCM composition** of
contexts — the multiplicative structure of ℤ. That structure **lives on the
terrain of the Bost–Connes arithmetic system**, whose partition function is
*exactly* **Z(β) = ζ(β)** and which has a genuine phase transition at critical
inverse-temperature **β_c = 1** (the pole of ζ). Validated: ζ(2)=π²/6, ζ(4)=π⁴/90
exactly; divergence matches the pole asymptote 1/(β−1)+γ to four decimals.

This is a **genuine-but-incomplete lead**, not an identity and not
pattern-matching: gcd/LCM *is* BC's arithmetic terrain, but BC is a full
C*-dynamical system (algebra + the log-n time evolution + KMS states + the
Ẑ*≅Gal(ℚ^ab/ℚ) symmetry), and gcd/LCM supplies only the divisibility lattice. The
ζ pole itself comes from BC's **log-n Hamiltonian**, not from gcd/LCM alone.

## The load-bearing distinction (verified dispositive)

BC's transition is **thermodynamic/KMS — a critical inverse-*temperature*.** That
is a **different object** from the Wilsonian coupling-RG β-function fixed point you
asked for (a coupling *g* running with *energy scale* μ, β(g)=dg/dlnμ — the
asymptotic-safety mechanism). They collide only in the symbol β. Even the generous
stat-mech "critical point ↔ RG fixed point" reading gives *coarse-graining* RG
(fixing critical *exponents*) — still a temperature ratio, never a running coupling
or a scale. **Recasting BC as the asked-for coupling-RG is itself the unbuilt part.**

## Verdict

**"Derive a coupling-RG from the framework" → no.** The core is free (no RG at
all); the sole native nonlinearity (gcd/LCM) points at a real, correctly-named
frontier — **Bost–Connes** — that genuinely has a critical point. But it is a
*thermodynamic-not-Wilsonian* transition, is **owned** physics (Bost–Connes 1995),
gives a **dimensionless ratio** (β_c=1) not an absolute scale, and rigorously
building the framework's version is an **open research program**. The frontier is
real and named; it is not crossed tonight.

*(Adversarially verified, 3 lenses; all confirmed the physics and the net verdict.
The verify corrected five interim over-reaches in phrasing — the "IS Bost–Connes"
identity, the "where a coupling-RG lives" transmutation phrasing, a vacuous Part-A
gate, ζ "gates" that only check code, and the log-n-Hamiltonian provenance of the
ζ pole — all fixed in the script and above. The substance survived unchanged.)*

## Reproduce

```
python3 calculations/derive-coupling-rg/derive_coupling_rg.py
```

Deterministic, numpy only. The free-core illustration, the ζ code-check
(Euler–Maclaurin vs π²/6 and π⁴/90), and the β_c=1 pole are each shown.
