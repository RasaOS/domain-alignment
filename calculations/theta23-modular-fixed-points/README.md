---
topic: theta23-modular-fixed-points
title: "Modular fixed points (R2-D10): does a modular-flavour fixed point (tau = i, omega) fix theta23 with no free orienting parameter?"
question: "GATE (item #62, reading + pre-registration only): at tau = i, do named modular models leave any continuous coupling that enters theta23, and is tau = i itself forced by the modulus potential?"
date: 2026-10-23
logged: 2026-10-23
session: crew/flavor-obstruction-lab (calculator-5, item #62 / R2-D10)
authors: [CKR (direction), calculator-5 (implemented)]
status: complete (gate #62; no scored run, no refit)
version-context: "v0.27.1 -> none (calculation alone; no version bump)"
scripts: [fixed_point_gate.py, validate-weinberg-tau-i.py]
runs: [run-2026-10-23.txt, run-2026-10-23-validate.txt]
requires: [python3, numpy]
ground-truth: [Feruglio 1706.08749 tau=i closed forms: Y ~ (1,1-sqrt3,-2+sqrt3), sin^2th12=(11-6sqrt3)/26, sin^2th23=(16-4sqrt3)/26, |Ue3|=(3-sqrt3)/6; constraint Y2^2+2Y1Y3=0; q-series Y1=1+12q+36q^2, Y2=-6q^(1/3)(1+7q), Y3=-18q^(2/3)(1+2q)]
verdict: "Gate: D10 closes. G1 passes for the Weinberg-operator model (no coupling enters; the residual symmetry at tau=i fixes theta23 = 36.2 deg or 53.8 deg, outside every NuFIT 6.0 3-sigma window, with theta12 = 8.8 deg and a degenerate-pair spectrum). G2 fails: tau = i is the minimum only for a chosen discrete class (m=0, n!=0, P(j)=1) of the potential, which has free (m,n,P) data. No scored run is warranted."
canon: [files/R2-plan.md D10; no content/ change]
register: rigorous for the Y_i(tau) and tau=i mixing algebra (checked to 1e-16 against the paper's closed forms); reading-based for G2/G3 (primary TeX read, not re-derived)
---

# R2-D10 modular fixed points: gate

## Pre-registered decision rule (written before the script was run)

- **G1.** For >= 2 named modular models at tau = i, count the continuous
  couplings left at the fixed point and state whether any enters theta23.
  A model with a coupling that enters theta23 fails (b) by construction.
- **G2.** Is tau = i (or omega) a minimum of the modulus potential with
  no free orienting parameter?
- **G3.** What do the gCP models say at the fixed point (theta23, delta),
  and which side of D11 (delta = 270 deg allowed, 90 deg excluded at 3 sigma)?
- **Rule.** Full D10 only if G1 finds a named model with NO continuous
  coupling entering theta23 AND G2 finds tau = i as a minimum with no free
  orienting parameter. Otherwise D10 closes at the gate: "fails (b): the
  fixed point is chosen, or has free couplings". A theta23 value that merely
  lands in a window is never a verdict alone (family-wise rule, see the
  D12 record).

## Method

`fixed_point_gate.py` (numpy only) builds the A4 (Gamma_3) level-3 weight-2
forms Y_i(tau) from Dedekind-eta log-derivatives (eta'/eta = (i pi/12) E2),
exactly the Feruglio definitions, then (B) diagonalises the Example-1
Weinberg-operator mass matrix at tau = i, (C) the Example-2 seesaw with the
coupling g swept, (D) the Example-3 no-flavon seesaw with the complex ratio
g2/g1 swept (2000 random draws, seed 1). Angles come from |U| of the Takagi
factor; the charged-lepton row permutation (theta23 <-> 90 - theta23) is an
ambiguity in the source, so both readings are printed.

## Ground truth & validation (passes before any interpretation)

| check | result (run-2026-10-23.txt) |
|---|---|
| Y(i)/Y1(i) vs (1, 1-sqrt3, -2+sqrt3) | max deviation 3.5e-16 |
| constraint Y2^2 + 2 Y1 Y3 at tau = i | 5.2e-16 |
| q-series vs eta-form at tau = 0.31+0.97i | max relative 4.1e-5 (truncation O(q^2)); constraint 2.3e-16 |
| Example 1 at tau=i: s13^2 | 0.04466 = ((3-sqrt3)/6)^2 |
| Example 1: s12^2 | 0.02337 = (11-6 sqrt3)/26 |
| Example 1: s23^2 | 0.34892 = (16-4 sqrt3)/26 (permuted reading 0.65108) |
| Example 1 spectrum | signed eigenvalues (-m, 0, +m): m3 = 0, m1 = -m2, dm21^2 = 0 (paper: "inverted ordering, dm_sol = 0, Majorana phase pi") |

A first pass used |U| from m^dag m, which is ill-defined for the degenerate
+/-m pair (printed in the capture as s12^2 = 0.894); the signed real-symmetric
eigendecomposition is the correct one and reproduces the paper. Both are in the capture.

## Key results

**G1 (continuous couplings at tau = i; all three examples from Feruglio 1706.08749, primary TeX read).**

| model (source) | couplings left | enters theta23? | theta23 at tau = i |
|---|---|---|---|
| Ex. 1 Weinberg operator (Sec. "Models based on Gamma_3", Ex. 1) | none; m_nu fixed by tau up to overall v_u^2/Lambda | no | s23^2 = 0.349 / 0.651, i.e. 36.2 / 53.8 deg |
| Ex. 2 seesaw (Ynu = g P23, M_R from Y) | g, only as overall scale (paper: "g only enters in g^2/Lambda") | no (s23^2 = 0.651/0.349 for all g tested: 0.3, 1, 2.7, i, 0.5+0.5i) | same 36.2 / 53.8 deg; but two massless states, so theta12 is undefined and varies with g |
| Ex. 3 no flavons (g2/g1 complex free) | g2/g1 (complex), alpha/gamma, beta/gamma | not in this reading: for g2/g1 != 0 the heavy-state entries are s23^2 = 0.5000, s13^2 = 1/3 for all 2000 random draws, but the spectrum is rank 1 (two massless states), so these angles are not physical | for g2 = 0: s23^2 = 0.444/0.556, s12^2 = 0.815, s13^2 = 0.759 (nonphysical, masses 0, 0.94, 1) |

So the residual S symmetry at tau = i does fix theta23 in the Weinberg and
seesaw examples with no free coupling entering it. The fixed value is 36.2 or
53.8 deg. The NuFIT 6.0 3-sigma theta23 windows in the repo CSV
(`theta23-littlest-seesaw/data/nufit6/nufit6_ranges.csv`) are 41.0-50.5
(IC19 NO), 41.4-50.6 (IC19 IO), 41.3-49.9 (IC24 NO), 41.5-49.8 (IC24 IO).
Both fixed-point values are outside all four, by 4.8 deg (36.2) and >= 3.2 deg
(53.8). The same fixed point gives theta12 = 8.8 deg
(s12^2 = 0.023) and dm_sol = 0. The paper itself reports the fitted tau as
0.0111 + 0.9946 i (Ex. 1; s23^2 = 0.651, reached by departing from i, where tau's
real and imaginary parts are free continuous fit parameters), Ex. 2 as
-0.195 + 1.0636 i (s23^2 = 0.331, "slightly below the 3 sigma range"), and
Ex. 3 as 0.008 + 0.98 i with g2/g1 = 0.029 i (s23^2 = 0.749, "clearly excluded").
So the viable-looking points are not at the fixed point; they sit at a
continuous offset in tau.

**G2 (modulus potential; Novichkov-Penedo-Petcov-Titov 2201.02020, primary TeX).**
V is built from H(tau) = (j-1728)^(m/2) j^(n/3) P(j) (eq. H), with the
simplest choice P(j) = 1 used in the paper's analysis ("we take the simplest
choice"). Reported classes: for n != 0, CP-conserving global minima on the
imaginary axis and the unit arc; for (m, 0), m != 0, CP-breaking minima near
the cusp omega. tau = i is therefore a minimum only inside a chosen (m, n, P)
class; the discrete (m, n) and the polynomial P(j) are free input, and the paper
states that stabilising tau near i "even if possible, cannot offer an
explanation of these mass hierarchies" (they are not generated from a small
departure of i). I did not re-derive the minima (reading only).

**G3 (gCP; Novichkov-Penedo-Petcov-Titov 1905.11970, primary TeX).**
- I did not find in this paper a statement that gCP at tau = i gives
  theta23 = 45 deg, delta = +/-90 deg. What the paper says (subsection
  "CP-Conserving Values of the Modulus tau") is the opposite: at tau on the imaginary
  axis or the arc boundary, M_e and M_nu are real in a symmetric basis and
  sin(delta) = sin(alpha21) = sin(alpha31) = 0. So the fixed point of a
  gCP model gives delta = 0 or pi, not +/-90 deg. The theta23 = 45 deg,
  delta = +/-90 deg pattern is the mu-tau reflection (Petcov-style
  residual CP) and I have not located it inside a modular-gCP model:
  unverified, from memory only.
- The paper's S4 gCP best fit (its Table, 1905.11970 region quoted from the TeX) is
  not at tau = i: Re tau = +/-0.09922, Im tau = 1.016,
  sin^2 theta23 = 0.4862 (3 sigma 0.484-0.488), delta/pi = +/-1.641.
  The +/- is the degenerate gCP pair (tau, -tau*), so the model returns
  delta = +295 deg (nearest the allowed 270) and -295 deg = +65 deg
  (the excluded side) as equally valid. It cannot pick D11's sign.
  Its tau is a continuous fit variable; sin^2 theta23 = 0.486 is a fit
  output of a model with several free parameters (Re tau, Im tau,
  m_mu/m_tau, mass scales), not a fixed-point prediction.

## Interpretation

- **Per the pre-registered rule: D10 closes at the gate.** G1 is met by the
  Weinberg-operator model (nothing enters theta23), G2 is not (tau = i is a
  minimum only for a chosen potential class), and the fixed-point value
  itself (36.2 / 53.8 deg) is outside every 3-sigma window. The
  phenomenologically useful versions of these models sit at a free continuous
  offset in tau, which is the orienting parameter.
- **What this does not show.** It does not show that no modular model can give
  theta23 in the window (the fitted models can, with tau and couplings
  free); it does not rule out other levels/groups (S4, A5, Gamma_N at omega,
  other Gamma_N weights) -- only A4 level 3 at tau = i was computed, and G3
  rests on the S4 gCP table only. The G2 reading is of the paper's
  statements, not a re-derivation of the minima.
- **Not a verdict:** theta23 = 0.4862 from the S4 gCP fit lands in the window; per
  the family-wise rule that is not specialness without a null.

## Independent reproduction (validator-6, item #63)

`validate-weinberg-tau-i.py` (capture `run-2026-10-23-validate.txt`) uses a different route: the A4 level-3
forms from Borwein cubic-theta lattice sums (Y1 = a^2, Y2 = -2ac, Y3 = -2c^2), not the eta log-derivatives, with
the Ex. 1 matrix re-read from the TeX of 1706.08749. Agreement: Y(i)/Y1 vs (1, 1-sqrt3, -2+sqrt3) to 4.4e-16;
the lattice forms vs the paper's q-series at tau = 0.31+0.97i to 2.1e-7 (series truncation), constraint 2.8e-17;
m_nu(i) obeys S^T m S = -m (paper's rho(S)) to 1.1e-15; eigenvalues exactly (-(3 sqrt3-3), 0, +(3 sqrt3-3)) Y1,
so |m1| = |m2|, m3 = 0, dm2_sol = 0; s13^2 = 0.04465820, s12^2 = 0.02337289 (theta12 = 8.794 deg),
s23^2 = 0.34891526 / 0.65108474 (theta23 = 36.206 / 53.794 deg), all equal to the closed forms to the 8 printed
digits. A complex rescaling of m_nu (the v_u^2/Lambda factor) leaves the angles unchanged (5 values), so no
coupling enters; both values lie outside all four NuFIT 6.0 windows (CSV rows re-read). The calculator's
script was also re-run; its output matches run-2026-10-23.txt line for line. Citations checked in the TeX:
1706.08749 matrix and footnote values, 1905.11970 sin(delta) = sin(alpha21) = sin(alpha31) = 0 at CP-conserving
tau (L1356), 2201.02020 "simplest choice P(j) = 1" (L720). Not reproduced: G2 minima (reading only, as stated);
the Ex. 2/3 sweeps and the S4 gCP table (not covered by this check).

## Canon disposition

None. No `content/` change, no version bump.

## Source ledger

Primary (TeX read in the paper crew's `files/src/`): Feruglio 1706.08749
(Y_i definitions, tau=i, Examples 1-3); NPPT 2201.02020 (V, H, minima
classes); NPPT 1905.11970 (CP-conserving tau; S4 table). Memory/unverified:
the mu-tau reflection pattern's attribution; any statement about other modular groups.

## Reproduce

```
PYTHONDONTWRITEBYTECODE=1 python3 calculations/theta23-modular-fixed-points/fixed_point_gate.py
```
(numpy only; the capture was produced with Python 3.11 / numpy 1.26.4.)
