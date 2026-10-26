---
topic: sector-ramanujan-layers
title: "Is the canon V_m sector ladder the Ramanujan exact-period decomposition of ℤ_N?"
question: "For each cycle ℤ_N, is the canon sector V_m = m·ℤ_N (selection-rule.md §3, lines 96-135) exactly the direct sum of the Ramanujan subspaces S_q over q | N/m, with S_q of dimension φ(q), mutually orthogonal, summing to ℤ_N?"
date: 2026-10-25
logged: 2026-10-25
session: crew/scale-and-universality-bridge-d25f (calculator, item #3, request R1)
authors: [CKR (direction), Claude (implementation, crew calculator)]
status: ongoing (pre-registered; results pending)
version-context: "v0.27.1 (run) — no canon version fed"
scripts: [sector_ramanujan_layers.py]
runs: [pending]
requires: [python3, numpy]
ground-truth: [pending]
verdict: "pending"
canon: ["content/framework/selection-rule.md §3 (V_m = m·ℤ_N, lines 96-135) — drew from", "content/framework/harmonic-law.md (sub-cycle correction v0.27.0) — drew from"]
register: pending
---

# Is the canon V_m sector ladder the Ramanujan exact-period decomposition of ℤ_N?

## Pre-registration (written before any run)

**Question.** Canon (selection-rule.md §3) puts one sector per sub-cycle m | N:
V_m = { n : m | n } = m·ℤ_N, the Fourier modes that are multiples of m; a field
in V_m has period N/m. The mainstream counterpart is the Ramanujan-subspace
(exact-period) decomposition of signals on ℤ_N (P. P. Vaidyanathan, "Ramanujan
sums in the context of signal processing — Part I: Fundamentals", IEEE Trans.
Signal Processing, 2014 — cited from memory, volume/pages not checked). The
question: is every canon sector exactly a sum of Ramanujan layers, with the
layers exact-period pieces?

**Context.** Each N is its own cycle ℤ_N, and every projector here is built
from that N's own divisors. N = 360 is the ℤ₃₆₀ context, one test modulus
among five (12, 30, 60, 360, 64), not a universal selector.

**Objects.**
- Ramanujan sum: c_q(n) = Σ_{1≤k≤q, gcd(k,q)=1} exp(2πi k n / q).
  Read aloud: "c sub q of n equals the sum, over k from 1 to q with the
  greatest common divisor of k and q equal to 1, of e to the power 2 pi i
  times k times n over q."
- Ramanujan subspace: S_q = span{ c_q(n − l) : l = 0, …, N−1 } ⊂ ℂ^N, for q | N.
  Read aloud: "S sub q is the span of the shifted sequences c sub q of n minus
  l, for l from 0 to N minus 1."
- Canon sector: V_m = span{ e^{2πi k n / N} : m | k }.
  Read aloud: "V sub m is the span of the exponentials e to the 2 pi i k n
  over N, for every k that m divides."

**Claims to test (for N ∈ {12, 30, 60, 360, 64}).**
1. dim S_q = φ(q) for every q | N.
   Read aloud: "the dimension of S sub q equals phi of q, Euler's totient of
   q (the count of numbers up to q coprime to q)."
2. S_q ⟂ S_r for q ≠ r (max |⟨u, v⟩| over orthonormal bases below 1e-10).
   Read aloud: "S sub q is orthogonal to S sub r whenever q is not r."
3. Σ_{q|N} dim S_q = N, and the layers together span ℂ^N.
   Read aloud: "the sum over divisors q of N of the dimension of S sub q
   equals N."
4. Parseval across layers: for random real fields x, ‖x‖² = Σ_{q|N} ‖P_q x‖²
   and x = Σ_{q|N} P_q x, with P_q the orthogonal projector onto S_q.
   Read aloud: "the norm of x squared equals the sum over q dividing N of the
   norm of P sub q applied to x, squared."
5. V_m = ⊕_{q | N/m} S_q for every m | N, as projectors: ‖P_{V_m} − Σ_{q|N/m} P_q‖ < 1e-10.
   Read aloud: "V sub m equals the direct sum, over q dividing N over m, of
   S sub q."
6. V_m equals the fixed space of the shift by N/m (the period-N/m fields).

**Gate (run first; the novel checks are void if it fails).**
- G1: c_q(n) matches von Sterneck's closed form
  c_q(n) = μ(q / gcd(q, n)) · φ(q) / φ(q / gcd(q, n)), for all q | N, all n
  (μ is the Möbius function).
  Read aloud: "c sub q of n equals mu of q over the gcd of q and n, times phi
  of q, divided by phi of q over the gcd of q and n."
- G2: N = 12, m = 3. A field with DFT support in {0, 3, 6, 9} is 4-periodic,
  and a 4-periodic field has DFT support in {0, 3, 6, 9}.

**Ground truth.** Von Sterneck's formula (G1); the DFT shift theorem (G2);
dim S_q = φ(q), orthogonality and completeness are Vaidyanathan's 2014
theorems (published, so they validate the solver rather than being
discovered by it).

**Discrimination control.** The wrong-direction ladder Σ_{q|m} P_q must
*fail* to match P_{V_m} for some m (a test that cannot fail is no test).
The pre-v0.27.0 divisor mask D_N = span{ e^{2πi d n / N} : d | N } is checked
for shift-invariance; a non-sum-of-layers result there is expected.

**Refutation.** Any one of: a dim S_q ≠ φ(q); an orthogonality residue above
1e-10; Parseval or reconstruction residue above 1e-10; a projector mismatch
in claim 5 or 6 above 1e-10 for any (N, m). Any such failure means the canon
ladder is *not* the Ramanujan decomposition at that N.

**Register.** If G1 and G2 pass: rigorous (numerical verification of a known
theorem, applied to the canon sector definition). The identification adds no
new physics; it names the mainstream object canon V_m already is.

## Method

## Ground truth & validation

## Key results

## Interpretation

## Canon disposition

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/sector-ramanujan-layers/sector_ramanujan_layers.py
```
