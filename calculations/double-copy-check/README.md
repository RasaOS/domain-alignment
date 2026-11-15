---
topic: double-copy-check
title: "DM-1 double-copy check: is the 4-graviton tree the KLT product of two colour-ordered 4-gluon trees?"
question: "Does the 4-graviton tree amplitude equal the KLT product of two colour-ordered Parke-Taylor 4-gluon amplitudes at random complex kinematics?"
date: 2026-11-15
logged: 2026-11-15
session: crew/test-the-dark-sector-d0d1 (calc-b, item #11)
authors: [CKR (direction), calc-b (Claude Sonnet 5.5)]
status: complete
version-context: "v0.27.1 -> none (no canon change)"
scripts: [klt_four_point.py, validate_hodges.py]
runs: [run-2026-11-15.txt, run-2026-11-15-validate.txt]
requires: [python3, numpy, scipy]
ground-truth: ["exact momentum conservation (1.6e-14) and s_ij = <ij>[ji]", "Parke-Taylor: s13 A(1,2,4,3) = s23 A(1,2,3,4) to 5e-14; A4 = -i <12>^2[34]^2/(s12 s23)", "little-group weights of gluon and graviton amplitudes", "hand case 90 degrees: |A4| = 2, |M4| = 4s"]
verdict: "Yes, as standard GR/YM algebra: M4_KLT = -i s12 A4(1234) A4(1243) equals the closed form i<12>^8[12]/(<34>N(4)) times the constant -1 at all 2000 random complex points (max deviation 1.2e-14); the -1 is a convention fact of the quoted phases."
canon: [none - the double copy has no corpus content; no Alignment reading of graviton = gluon^2 is stated in content/]
register: rigorous (standard GR/YM amplitude algebra, numerically checked); the 'strong <-> gravity two sides of a coin' reading is interpretive and untested
---

# DM-1 double copy: graviton = gluon^2 at tree level

## Question

Does the stripped 4-graviton tree amplitude equal the KLT product of two colour-ordered gluon amplitudes? Written before the run. Refutation: a ratio not constant across kinematic points, or a violated little-group weight or Bose symmetry. Conventions are the theorist's (files/R1-theory-DM7-DM1.md section 3.3): all momenta outgoing, helicities (1-,2-,3+,4+), couplings and colour stripped. This is standard Yang-Mills/GR algebra; no projector, ring Z_N or dark-sector model enters. CKR's framework makes no statement here (gap G5 in the theory file).

## Method

2000 random complex massless 4-point configurations: spinors lambda_i random, lambdatilde_1,2 random, lambdatilde_3,4 solved so that sum k_i = 0 exactly. Amplitudes: Parke-Taylor A4 = i<12>^4/(<12><23><34><41>); M_KLT = -i s12 A4(1,2,3,4) A4(1,2,4,3); independent closed form M_BGK = i<12>^8[12]/(<34> prod_{i<j}<ij>). s_ij is computed independently from bispinor determinants. The KLT prefactor/phase and the closed form are as quoted in the theory file from memory (Bern, Living Rev. Rel. 5 (2002) eq. 10; BGK closed form); I did not open either source.

## Ground truth & validation

Capture sections 1-3, all passing at rounding level (2000 points): momentum conservation 1.6e-14; s_ij = <ij>[ji] with ratio -1 exactly, meaning the code's bracket sign convention is s_ij = -<ij>[ij] (consistent use throughout); s12=s34, s13=s24, s14=s23 to 4e-13, s12+s13+s14 = 0 to 2e-13; s13 A(1,2,4,3) = s23 A(1,2,3,4) to 5.5e-14; reflection and cyclicity to 3e-15 and 8e-16; A4 s12 s23/(i<12>^2[34]^2) = -1 to 6e-14; little-group weights t^(-2h) for h = -1,-1,+1,+1 (gluon) and -2,-2,+2,+2 (graviton) to ~1e-15 on every leg, for A4, M_KLT and M_BGK.

## Key results

| quantity | value (capture) |
|---|---|
| M_KLT / M_BGK, mean over 2000 points | -1.000000000000 + 0j |
| max deviation of the ratio from its mean | 1.2e-14 |
| max abs(abs(ratio) - 1) | 6.4e-15 |
| Bose 3<->4 / 1<->2 deviation, KLT | 4.7e-16 / 8.8e-15 |
| Bose 3<->4 / 1<->2 deviation, BGK | 5.0e-15 / 1.0e-14 |
| hand case 90 deg, s = 1: abs A4(1234), abs A4(1243), abs M_KLT, abs M_BGK | 2, 2, 4, 4 (as predicted 4s) |

## Interpretation

Shown: with these quoted phases the KLT product and the independent closed form agree in magnitude and kinematic dependence at every point, and differ by the single constant -1. That sign is a statement about the phase conventions as quoted (the -i in the KLT prefactor against the i in the closed form), not about the physics; I report it and did not tune it. The magnitude agreement is also an algebraic identity (|M| = s12^3/(s13 s14)), so the numerical check mainly confirms that the code and the quoted formulas are mutually consistent.

Not shown: that the two quoted formulas are the literature's (neither source was opened; the Parke-Taylor and BGK forms and the KLT prefactor are from memory via the theory file); coupling normalizations (gap G6) are stripped; only the 4-point MHV helicity configuration (--++) was tested; no loop-level or higher-point statement. Whether an Alignment-framework reading of gravity as the square of the gauge sector exists is not tested and not claimed.

## Independent reproduction

Validator, 2026-11-15. `validate_hodges.py` takes a different route on three counts: (1) kinematics from CM-frame 4-vectors with complex angle, energy and azimuth (1000 points), spinors by column/row factorization of the momentum matrix, instead of random spinors with solved lambdatilde; (2) both bracket sign conventions for [ij]; (3) a third graviton formula, Hodges' reduced determinant `<12>^8 Phi_44/(<12><23><31>)^2` with random reference spinors. KLT prefactor/phase and the BGK form are still the quoted ones (neither source opened by me either). Run: `run-2026-11-15-validate.txt`. Results (1000 points):
- M_KLT/M_BGK = -1.0000000000 with the record's [ij] convention, **+1.0000000000** with the opposite sign (s_ij = <ij>[ji]); spread 1e-15. This reproduces the record's constant -1 and confirms it is a bracket-sign convention, not physics.
- M_KLT/M_Hodges is a constant of modulus 1 (+i with the record's convention, -i with the other; spread 2e-12 at worst); M_BGK/M_Hodges = -i in both. The Hodges phase is my normalization (I took M_H = <12>^8 det' without the overall i or (-1)^(n+1) factors), so only the constant modulus-1 ratio is claimed, not the phase.
- Hodges is independent of the reference spinors to 1.1e-15; Bose/kinematic checks hold (momentum conservation 2.5e-14, s12 = s34 to 9e-14).
- Real physical angles (theta = 0.2 ... 3.0): |M_KLT| = |M_H| = |s^3/(t u)| to the printed 6 digits, and |M| = 4 at 90 degrees as the record's hand case.
Tolerance 1e-9 relative for the constant-ratio statements (observed 1e-12). Not shown: the same limits as the record - only the --++ 4-point configuration; the quoted phases remain unverified against the literature; coupling normalization is stripped.

## Canon disposition

None. No content/ change, no version change. Per the theory file, at most a vocabulary line (double copy <-> KLT/BCJ) if Chazz states an Alignment reading; that needs his ruling.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/double-copy-check/klt_four_point.py
```
