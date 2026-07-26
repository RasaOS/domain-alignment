---
topic: cl3-1-signature
title: "Does the triadic closure force the Lorentzian signature?"
question: "If the emergent closure element (I=e1e2e3, I²=-1) becomes a genuine 4th dimension, is the 4D signature FORCED to be Lorentzian (-+++), or is Euclidean (++++) equally allowed?"
date: 2026-07-24
logged: 2026-07-24
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.19.0 (run) — resolves the open verdict of cl3-signature; no bump this run"
scripts: [cl3_1_signature.py]
runs: [run-2026-07-24.txt]
requires: [python3, numpy]
ground-truth: ["Clifford relations {γ_μ,γ_ν}=2 η_{μν} I for Cl(1,3) with explicit 4×4 Dirac gammas"]
verdict: "FORCED, given one demand. In the spacetime algebra Cl(1,3), 3D space is exactly the relative (even) subalgebra: σ_k=γ_kγ0 satisfy σ_k²=+1 and regenerate Cl(3,0), and the 3D pseudoscalar = the 4D pseudoscalar (ω²=-1). The identity σ_k²=-(γ_k²)(γ0²) makes it exact: a proper Euclidean relative 3-space (σ_k²=+1) arises ONLY for opposite signatures (Lorentzian Cl(3,1)/Cl(1,3)); Euclidean Cl(4,0) gives σ_k²=-1. So IF observed 3-space is the even/relative part of the 4D closure, the 4th direction is forced timelike → Lorentzian. Derives the 3+1 split; does NOT prove physical spacetime realizes the construction or that dynamics are Lorentz-invariant (that is causal-invariance)."
canon: ["calculations/cl3-signature (the 3D closure I²=-1 this extends)", "calculations/causal-invariance (the dynamics counterpart)", "memory: alignment-spectral-triple-scoping / emergent-time-scoping (why-Lorentzian open problem)"]
register: exploratory (Clifford algebra rigorous; the physical spacetime identification is the interpretive leap)
---

# Does the triadic closure force the Lorentzian signature?

## Question

[cl3-signature](../cl3-signature/README.md) showed the closure of three
Euclidean directions (Cl(3,0)) yields one emergent element I = e1e2e3
with **I² = −1**, but left open whether this *derives* physical time /
the Lorentzian signature. The sharp version: if that emergent element is
promoted to a genuine 4th **dimension**, is the 4D signature *forced*
Lorentzian (−+++), or is Euclidean (++++) equally consistent?

## Method

Build the spacetime algebra **Cl(1,3)** with explicit 4×4 Dirac gamma
matrices, metric η = diag(+,−,−,−): γ0² = +I, γ_k² = −I. Compute (1) the
4D pseudoscalar ω = γ0γ1γ2γ3; (2) the **relative-space** bivectors
σ_k = γ_k γ0; (3) the exact identity σ_k² = −(γ_k²)(γ0²) across all four
4D signatures. "Relative space" is the Hestenes spacetime-algebra
construction: 3D space as seen relative to a chosen time direction γ0.

## Ground truth & validation

Clifford relations {γ_μ, γ_ν} = 2 η_{μν} I verified as exact 4×4 matrix
identities (γ0² = +I, γ_k² = −I). PASS.

## Key results

1. **Pseudoscalar:** ω² = −I (the Lorentzian marker; general rule
   ω² = (−1)^q, q = 3). Dirac γ5 = iω has γ5² = +I.
2. **3D space is the even/relative part of spacetime:** σ_k = γ_kγ0
   satisfy σ_k² = +I and {σ_i,σ_j} = 2δ_ij I — they **regenerate
   Cl(3,0)** (the Pauli algebra). The 3D pseudoscalar σ1σ2σ3 equals the
   4D pseudoscalar ω (both square to −1): the emergent element is shared.
   So **Cl(3,0) [3D space] = even subalgebra of Cl(1,3) [spacetime].**
3. **The forcing** (from σ_k² = −(γ_k²)(γ0²)):

   | 4D algebra | γ_k² | γ0² | σ_k² | relative 3-space |
   |---|---|---|---|---|
   | Cl(4,0) Euclidean | +1 | +1 | **−1** | wrong-sign (no) |
   | Cl(3,1) | +1 | −1 | **+1** | Euclidean (ok) |
   | Cl(1,3) | −1 | +1 | **+1** | Euclidean (ok) |
   | Cl(0,4) | −1 | −1 | **−1** | wrong-sign (no) |

   Only **opposite** signatures (three space of one sign, time of the
   other) — i.e. **Lorentzian** — give a proper Euclidean relative
   3-space. Same-sign Euclidean 4D does not.

## Interpretation

This is the strongest form of the cl3-signature prize. **Given** (a)
observed 3-space is Euclidean and (b) it is the relative/even part of the
4D geometric algebra (3D space = space relative to a time direction),
the 4th direction is **forced** to have opposite signature to the three
— **Lorentzian, not Euclidean.** It *derives* the 3+1 signature split
rather than assuming it, and it explains why cl3-signature's I² = −1
appeared: the emergent element is the shared pseudoscalar of both 3D
space and 4D spacetime.

**What this does NOT show (honest caveat).** The result is rigorous
Clifford algebra under two stated demands; it does not prove that
*physical* spacetime realises the even/relative-part construction, nor
derive the metric of general relativity, nor establish that the
*dynamics* are Lorentz-invariant — that last is the separate
[causal-invariance](../causal-invariance/README.md) result ([P,Poincaré]
= 0). Register: rigorous algebra, exploratory physics.

## Canon disposition

No `content/` change this run. Resolves cl3-signature's open "does the
closure derive Lorentzian signature?" to *"yes, given the even-part
construction."* Candidate ingestion (author's call): a note in
`framework/` (spin/particles) or a `cl3-signature`-linked EQUATIONS row
recording that Cl(3,0) = even part of Cl(1,3) and the signature forcing —
paired with the honest caveat. Not done here.

## Reproduce

```
python3 calculations/cl3-1-signature/cl3_1_signature.py
```
