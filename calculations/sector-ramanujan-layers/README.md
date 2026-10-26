---
topic: sector-ramanujan-layers
title: "Is the canon V_m sector ladder the Ramanujan exact-period decomposition of ℤ_N?"
question: "For each cycle ℤ_N, is the canon sector V_m = m·ℤ_N (selection-rule.md §3, lines 96-135) exactly the direct sum of the Ramanujan subspaces S_q over q | N/m, with S_q of dimension φ(q), mutually orthogonal, summing to ℤ_N?"
date: 2026-10-25
logged: 2026-10-25
session: crew/scale-and-universality-bridge-d25f (calculator, item #3, request R1)
authors: [CKR (direction), Claude (implementation, crew calculator)]
status: complete
version-context: "v0.27.1 (run) — no canon version fed"
scripts: [sector_ramanujan_layers.py, validate_ramanujan_exact.py]
runs: [run-2026-10-25.txt, run-2026-10-25-validate.txt]
requires: [python3, numpy, scipy (version stamp only)]
ground-truth: ["G1: von Sterneck closed form c_q(n) = mu(q/g) phi(q)/phi(q/g), max residue 2.1e-12 over all five N, all q | N, all n", "G2: DFT shift theorem at N = 12, m = 3: support {0,3,6,9} <=> period 4, residues <= 5.7e-15", "Vaidyanathan 2014 (IEEE TSP): dim S_q = phi(q), orthogonality, completeness (published theorems the run reproduces)"]
verdict: "YES at all five moduli (12, 30, 60, 360, 64). Each Ramanujan layer S_q has dimension phi(q) and is the exact-period-q Fourier span; layers are mutually orthogonal (<= 1.3e-15), sum to N, satisfy Parseval (<= 1.4e-15); and every canon sector V_m = m.Z_N equals both the sum of S_q over q | N/m and the period-N/m fields (projector residues <= 2.4e-13). The canon sector ladder is the Ramanujan exact-period decomposition; the pre-v0.27.0 divisor mask D_N is not a sum of layers (it cuts 4-22 layers partially)."
canon: ["mainstream counterpart: P. P. Vaidyanathan, Ramanujan sums in the context of signal processing, Part I: Fundamentals, IEEE Trans. Signal Processing, 2014 (cited from memory, not opened in this item)", "content/framework/selection-rule.md §3 (V_m = m·ℤ_N, lines 96-135) — drew from", "content/framework/harmonic-law.md (sub-cycle correction v0.27.0) — drew from"]
register: rigorous (numerical verification of known theorems applied to the canon sector definition; gates passed)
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

`sector_ramanujan_layers.py` works in ℂ^N for each cycle ℤ_N. It computes
c_q(n) from its defining sum, builds S_q as the column span of the N cyclic
shifts of c_q, and takes an orthonormal basis by SVD (numerical rank at
1e-9 of the top singular value). P_q is the orthogonal projector onto S_q.
The canon sector V_m is the span of the DFT exponentials with m | k. The
period-t space is the eigenvalue-1 eigenspace of the shift by t. Projector
equalities are tested in the operator 2-norm. Random fields use
`numpy.random.default_rng(20261025)`, so the capture is reproducible.

**One deviation from the pre-registration.** The pre-registration said the
old divisor mask D_N would be "checked for shift-invariance". Every
Fourier-diagonal mask commutes with the shift, so that check cannot fail
and tells nothing (the run prints ‖[P_D, shift]‖ ≈ 1e-14 to show it). The
script replaces it with the discriminating test: is D_N a union of whole
layers? For each q, rank(P_D P_q) must be 0 or φ(q); a layer with rank
strictly between is cut partially. The change was made in the script
before its first execution; no run used the shift-invariance version.

## Ground truth & validation

| gate | check | result |
|---|---|---|
| G1 | c_q(n) defining sum vs von Sterneck closed form, all N, q \| N, n | max residue 2.085e-12, PASS |
| G2 | N = 12, m = 3: field with DFT support {0,3,6,9} is 4-periodic | max \|x(n+4) − x(n)\| = 5.684e-15 |
| G2 | random 4-periodic field: DFT outside {0,3,6,9} | max \|Y_k\| = 4.446e-16 (min on support 1.908) |
| G2 | ‖P_span{0,3,6,9} − P_period-4‖ | 2.378e-15, PASS |

G1 reads aloud: "c sub q of n equals mu of q over g, times phi of q, over phi
of q over g", where g is the gcd of q and n, μ (mu) the Möbius function and
φ (phi) Euler's totient.

Both gates pass, so the claims ran.

## Key results

Maximum residues per modulus (full output in `run-2026-10-25.txt`):

| N | #divisors | [1] dim S_q = φ(q) | S_q = exact-period-q span | [2] max \|⟨S_q,S_r⟩\| | [3] Σ dim / rank | [4] Parseval / reconstruction | [5] ‖P_{V_m} − Σ_{q\|N/m} P_q‖ | [6] ‖P_{V_m} − P_period(N/m)‖ |
|---|---|---|---|---|---|---|---|---|
| 12 | 6 | all | 3.8e-15 | 3.0e-16 | 12 / 12 | 6.5e-16 / 1.9e-15 | 2.9e-15 | 3.0e-15 |
| 30 | 8 | all | 8.6e-15 | 3.7e-16 | 30 / 30 | 9.8e-16 / 2.3e-15 | 8.2e-15 | 8.4e-15 |
| 60 | 12 | all | 2.0e-14 | 4.1e-16 | 60 / 60 | 1.2e-15 / 4.0e-15 | 1.9e-14 | 1.9e-14 |
| 360 | 24 | all | 1.0e-13 | 1.3e-15 | 360 / 360 | 1.4e-15 / 1.6e-14 | 1.0e-13 | 2.4e-13 |
| 64 | 7 | all | 1.6e-14 | 3.5e-16 | 64 / 64 | 1.1e-15 / 3.1e-15 | 1.6e-14 | 1.6e-14 |

Controls:

| N | wrong ladder Σ_{q\|m} P_q mismatches P_{V_m} for | old mask D_N cuts layers partially |
|---|---|---|
| 12 | 6 / 6 m | 4 / 6 (q = 3, 4, 6, 12) |
| 30 | 8 / 8 m | 6 / 8 |
| 60 | 12 / 12 m | 10 / 12 |
| 360 | 24 / 24 m | 22 / 24 |
| 64 | 6 / 7 m (matches at m = 8 only) | 5 / 7 (q = 4, 8, 16, 32, 64) |

The one control match, N = 64 at m = 8, is forced: m = N/m there, so the
wrong ladder and the right one sum over the same divisors. The test still
fails the wrong ladder at every other m.

## Interpretation

**What the numbers show.** At all five moduli, to machine precision:

V_m = ⊕_{q | N/m} S_q,  dim S_q = φ(q),  ℂ^N = ⊕_{q | N} S_q.

Read aloud: "V sub m equals the direct sum, over q dividing N over m, of S
sub q; the dimension of S sub q equals phi of q; and C to the N (the space
of all complex fields on the N-cycle) equals the direct sum, over q
dividing N, of S sub q."

So the canon sector ladder (selection-rule.md §3) is the Ramanujan
exact-period decomposition of signals on ℤ_N, the object Vaidyanathan's
Ramanujan-subspace framework studies. Each layer S_q holds the fields of
*exact* period q; sector V_m collects the layers whose period divides N/m.
Every field on ℤ_N splits uniquely and orthogonally into one piece per
divisor q, with energy additive across the pieces (Parseval). The ladder
nests: m | m′ implies V_{m′} ⊂ V_m, because the divisors of N/m′ are
among the divisors of N/m (this follows from the definitions; it was
not separately run).

The pre-v0.27.0 divisor mask D_N fails this structure: at every tested N it
splits Ramanujan layers (it keeps one exponential of a φ(q)-element layer
and drops the rest), except the q = 1 and q = 2 layers, where φ(q) = 1.

**What the numbers do not show.**
- Nothing physical. This is linear algebra on ℤ_N: a numerical check of
  known theorems against the canon definition. It does not say which N or
  which m any physical context has; that is set by the context's own
  symmetry ([P,H] = 0), as canon says.
- It does not test the Ramanujan *filter-bank* or period-estimation claims
  in the signal-processing literature, only the subspace decomposition.
- Five moduli are a sample, not a proof. The general statement is a
  published theorem; the run is a check that the canon objects are the
  theorem's objects, not an independent proof.
- The Vaidyanathan citation was given from memory; the paper was not opened
  in this item and volume/pages are unchecked.

## Independent reproduction

Validator (crew item #6), `validate_ramanujan_exact.py`, capture
`run-2026-10-25-validate.txt`. Different route: no SVD, no DFT, no floating
point in the claims. c_q(n) is computed as the integer
Σ_{d | gcd(q,n)} μ(q/d)·d ("the sum, over d dividing the gcd of q and n, of
mu of q over d, times d"), gated against the defining exponential sum
(2.085e-12). The projector onto S_q is taken as the circulant
P_q[i,j] = c_q(i−j)/N ("P sub q, entry i j, equals c sub q of i minus j,
over N"), so every claim becomes an exact integer identity on circulant
kernels. Result at N = 12, 30, 60, 360, 64: P_q idempotent with trace φ(q),
P_q P_r = 0 for q ≠ r, Σ_q P_q = I, Parseval on random integer fields,
N·P_{V_m} = Σ_{q|N/m} N·P_q and P_{V_m} = the period-(N/m) averaging
projector, all hold **exactly** (integer equality, every m | N). The
wrong-ladder control differs at 6/6, 8/8, 12/12, 24/24 and 6/7 m, the same
counts as the record. Gate N = 12, m = 3 passes exactly (DFT-built
projector residue 3.4e-16). Tolerance: exact equality for the integer
claims (an exact identity has no float tolerance to choose); the record's
float residues (≤ 2.4e-13) are consistent with zero. **Match.** Not
re-checked here: the D_N partial-cut control and the S_q = exact-period
Fourier-span residue column. The calculator's own script was not re-run.

## Canon disposition

No canon change. Candidate for the lead, not applied: selection-rule.md §3
(or vocabulary.md's translation table) could name "Ramanujan subspace /
exact-period decomposition (Vaidyanathan 2014)" as the standard counterpart
of the sector ladder. That is a canon edit and needs Chazz's ruling.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/sector-ramanujan-layers/sector_ramanujan_layers.py
```

Runs in about 8 s; output is deterministic (fixed seed).
