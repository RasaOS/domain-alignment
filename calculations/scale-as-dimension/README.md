---
topic: scale-as-dimension
title: "Is a scale direction a spatial dimension? (holographic radial direction vs literal extra dimension; flat ADD vs warped RS)"
question: "Does a scale/energy direction behave as a spatial dimension - (i) in the holographic (AdS) sense, where z acts as a length scale, and (ii) as a literal extra dimension, flat (ADD) or warped (RS), consistent with the 52 um gravity test and the RS graviton mass limit?"
date: 2026-11-16
logged: 2026-11-16
session: crew/test-whether-scale-is-3305
authors: [CKR (direction), Claude calc-b (implementation)]
status: complete
version-context: "v0.27.1 (run) -> no version fed (calculations alone do not bump)"
scripts: [scale_as_dimension.py, validate-scale-as-dimension.py]
runs: [run-2026-11-16.txt, run-2026-11-16-validate.txt, run-2026-11-16-r2.txt]
requires: [python3, numpy, scipy, curl]
ground-truth: ["Gauss law F ~ 1/r^(D-1) (slopes -2,-3,-4)", "ADD landmarks M_*=1 TeV: N=1 196.6 AU, N=2 2.409 mm; N=2 52 um -> M_*=6.807 TeV (repo 6.8)", "N=1 image sum = (pi/(rL)) coth(pi r/L), rel <=1e-6", "AdS metric invariance under (z,x)->lam(z,x), 4e-16", "bulk-to-boundary kernel weight lam^-Delta and massless wave equation (resid 7e-7)", "RS1 k r_c = 11.3 for a TeV brane; KK masses from J1 zeros (3.8317, 7.0156)", "RS2 coefficient 2l^2/(3r^2): recovered from the computed mode spectrum at r=100 l to 0.2%; published value confirmed in the Garriga-Tanaka full text eq. (23) h00=(2GM/r)(1+2l^2/(3r^2)), fetched in run-2026-11-16-r2.txt (sha256 e8864f81...)"]
verdict: "Holographic reading: the AdS rescaling is an exact isometry and a source at depth z has boundary width exactly proportional to z - an identity of the AdS metric (a consistency check that cannot fail, true of any dilation-invariant system), not a test that scale is a dimension. Literal reading: a flat dimension (ADD) fails the 52 um criterion for N=1 unless M_* > 8.3e5 TeV and for N=2 unless M_* > 6.8 TeV, and passes it for N>=3 at M_* >= 1 TeV (52 um criterion only; collider limits not applied); a warped one (RS) survives the 52 um test trivially (KK Yukawa ranges ~1e-19 m, with m_1 >= 2.66 TeV) and RS2 leaves only a power-law tail 2l^2/(3r^2) (coefficient matches Garriga-Tanaka eq. 23). Neither reading bears on galaxy-scale dark matter (sub-mm to TeV scales only). The two readings are different statements and are not the same test."
canon: ["none changed; draws on content/framework/absolute-relativity.md §1,§3,§4 (interpretive: scale is relative) as the idea under test", "calculations/extra-dimensional-gravity (ADD formula reused; landmarks reproduced)", "calculations/kk-tower-selection (NULL: selection rule cannot fix R or N)"]
register: rigorous (standard-physics checks, ground truth reproduced) for what is computed; the identification of CKR's "scale is dimensionality" with either reading is interpretive and untested here
---

# Is a scale direction a spatial dimension?

## Question

CKR's idea (interpretive, not canon): dark matter is a larger-scale gravity
that is dimensionally different; scale is dimensionality. Survey item #1
(`files/R1-literature.md` §6 points 3-4) found two real physics readings and
that CKR has not ruled which is meant, so **both are run**:

1. **Holographic.** In AdS/CFT the radial coordinate z is an energy/length
   scale (RG direction). Does z behave as a dimension - is z -> lam z with
   x -> lam x an isometry, and how does a source at depth z appear on the
   boundary?
2. **Literal.** Is there an extra spatial dimension that gravity feels?
   What is the force law for flat (ADD) vs warped (RS) versions, and does
   each survive the Eot-Wash 52 um test and the RS graviton mass limit?

Refutation, written before the run: reading 1 fails if the AdS metric is not
invariant under the joint rescaling or the boundary footprint width is not
proportional to z. Reading 2 is "excluded" for a configuration if its
deviation from 1/r^2 at 52 um exceeds the stated criterion; "survives" if not.

## Method

`scale_as_dimension.py` (one script, one capture). Ground truth is run first.
(i) Poincare AdS_{d+1}, metric (L^2/z^2)(dz^2+dx^2); isometry checked by the
explicit Jacobian on random (d,z,lam). Static bulk source at (z0, x=0): the
massless-scalar (Delta=d) bulk-to-boundary kernel
P(x)=z0^Delta/(z0^2+x^2)^Delta, FWHM found by root-finding (not from the
analytic formula) over four decades of z0, d=1,2,3.
(ii-a) ADD N=1: exact image sum gives V/V_Newton = coth(pi r/L); local
effective dimension D_eff = 2 - dlnV/dlnr with V the full potential = (V/V_N)/r, i.e. D_eff = 3 - dln(V/V_N)/dlnr (the form the tabulated values use). (ii-b) ADD size R=(1/M_*)(M_Pl/M_*)^(2/N)
vs 52 um (formula as in `extra-dimensional-gravity`, re-typed in three lines,
not imported). (ii-c) RS2: graviton Schrodinger problem with volcano potential,
Bessel mode functions with the brane boundary condition, delta-normalised
continuum; V/V_N = 1 + (4/3) integral dm rho(m) e^{-mr}, rho = psi_m(0)^2/psi_0(0)^2,
the 4/3 being the massive-vs-massless static spin-2 factor. (ii-d) RS1
tower m_n = x_n m_1/x_1 (J1 zeros), Yukawa range 1/m_n. External limit text
(ATLAS 8 TeV; Eot-Wash; Garriga-Tanaka) fetched from arXiv abstract pages at
run time with URL + SHA-256 printed (nothing committed).

Assumptions: M_Pl = 1.2209e19 GeV; L = 2 pi R for the N=1 circle; "survives"
for flat ADD = R <= 52 um (the repo's criterion, not the published fit); RS2
bound is expressed as the l at which delta(52 um) equals a stated threshold
(1, 0.1, 0.01), not the published exclusion; RS1 coupling not computed.

## Ground truth & validation

All 24 gates PASS (summary at the end of the capture). Highlights: Gauss slopes
-2.000000/-3.000000/-4.000000; ADD 196.6 AU and 2.409 mm; N=2 at 52 um gives
M_*=6.807 TeV (repo 6.8); image sum vs coth closed form rel <= 9.5e-07 (truncation
of the sum); AdS isometry 4.05e-16; kernel weight exact; wave equation residual 6.8e-07;
RS1 k r_c = 11.277 (1 TeV), J1 zeros 3.8317/7.0156; RS2 small-m spectrum
rho -> m l/2 (0.99999 at ml=1e-3) and the large-r tail (V/V_N-1)/(2l^2/3r^2) = 0.9976 at r=100 l.
**RS2 coefficient (updated 2026-11-16, run-2026-11-16-r2.txt):** the first run
had the 2/3 only from memory. The r2 run fetches the Garriga-Tanaka full text
(PDF, sha256 e8864f81...) and finds eq. (23): h00 = (2GM/r)(1 + 2l^2/(3r^2)),
with h00/2 the Newtonian potential, matching the tail the mode computation
recovers. The 4/3 massive-spin-2 factor is textbook and was not fetched; it
enters the mode calculation and is checked only through this agreement.

## Independent reproduction

Validator (item #9), `validate-scale-as-dimension.py`, capture `run-2026-11-16-validate.txt`. Closed forms instead of the calculator's numerics: AdS footprint FWHM = 2 z0 sqrt(2^(1/d)-1) and integral pi^(d/2) Gamma(d/2)/Gamma(d); ADD N=1 D_eff from the analytic derivative of coth; ADD radii with hbar c typed as 1.973269804e-16 GeV m; RS2 from the closed-form continuum density rho(m) = 2/(pi^2 m l (J1^2+Y1^2)) (Bessel solution, brane boundary condition, unit-amplitude normalisation) integrated by quad, in place of the calculator's mode computation; l_max by brentq on r/l; RS1 range from scipy jn_zeros. Agreement: FWHM/z0 2.000000 / 1.287189 / 1.019649 and integrals 3.14159265 / 3.14159265 / 2.46740110 (identical; the exponent 1 is exact since FWHM is z0 times a d-only constant); coth values 3.28714 / 1.00374 and D_eff 3.999342 ... 3.000000 identical; ADD radii 2.9413e13 m (196.6 AU), 2.4092e-3 m, 1.0463e-8 m and N=2 M_* 6.8066 TeV (record 6.807) identical; rho/(m l/2) 0.999992 / 0.999478 / 0.971427 / 0.504124 identical; RS2 V/V_N at r/l = 0.05 ... 100 identical to 8 digits (9.1835271 ... 1.0000665), D_eff 3.9220 / 3.2816 / 3.0001, tail ratio 0.98215 at 30 l and 0.99763 at 100 l; l_max 150.988 / 26.725 / 6.805 um identical; RS1 range 7.418e-20 m and log10 exp(-m_1 52 um) -3.0443e14 identical. Tolerance: the printed digits (6 to 8 significant), because both routes are deterministic evaluations of the same definitions. This independently confirms the RS2 mode computation, including the unit normalisation that gives rho -> m l/2; it does not verify the two inputs the record already flags as unfetched: the Garriga-Tanaka 2/3 coefficient (the validator's tail ratio is the same self-consistency check, 0.9976 at 100 l) and the 4/3 massive-spin-2 factor, which both routes take as given. One labelling point: the Method text writes D_eff = 2 - dlnV/dlnr; the tabulated values correspond to D_eff = 3 - dln(V/V_N)/dlnr (V there being the full potential, V_N times the ratio); the validator initially followed the text literally and got every D_eff lower by exactly 1, which showed the numbers are right and the formula label is loose. Not reproduced: the gates GT1 (Gauss slopes), GT4/GT5 (the AdS isometry Jacobian and the wave-equation residual), the RS1 k r_c = 11.277 (its definition of Lambda_pi was not stated enough to rebuild), and the fetched external-limit text (ATLAS 2.66 TeV, Eot-Wash 52 um).

## Interpretation

What the numbers show.
- *Holographic reading:* z is a scale direction that behaves exactly like a
  dimension in the sense that matters for the idea - joint rescaling is an
  isometry, so moving along z is indistinguishable from changing the length unit,
  and a localized source deeper in z appears on the boundary spread over a
  width proportional to z with its integrated strength fixed. This is
  standard AdS/CFT, reproduced numerically; it is an equivalence between
  scale and a geometric direction, not a statement about extra *space*.
- *Literal reading:* the force law carries a *scale-dependent effective
  dimension*: D_eff runs 4 -> 3 across r ~ L (ADD N=1) and 4 -> 3 as a power
  tail across r ~ l (RS2). In that sense "dimensionality depends on scale" is
  concrete, and the crossover size is the model's one free scale. ADD
  fails the 52 um criterion for N=1,2 at M_*=1 TeV (boundary M_* per N below); RS1 hides its tower behind a range of
  ~1e-19 m so it cannot be seen at 52 um at all - its test is the LHC graviton
  limit, which the capture found stated on the fetched abstract (2.66 TeV).
  RS2 is constrained at 52 um only through the stated-threshold l_max.

What they do not show.
- Nothing here tests CKR's claim that dark matter is a larger-scale gravity; no
  galactic or cosmological observable is computed. The RS1 literature does
  contain "shadow matter" gravitating from the other brane (G-T abstract) - that
  is a possible bridge to a dark-matter reading, and was not computed.
- The 52 um criterion for ADD and the thresholds for RS2 are assumptions, not
  the published constraints; the 13 TeV RS limit was not verified (survey §3);
  the ATLAS 2.66 TeV is the 8 TeV result at k/Mbar_Pl=0.1 as read from the
  abstract page (the "(1.41)" is a second value on the same line, its
  condition was not read).
- Neither reading is derived from the corpus' selection rule; `kk-tower-selection`
  already found it cannot fix R or N. The holographic and literal readings
  are different physics and agreement of one does not support the other.
- RS1 coupling coefficients were not computed; only the exponential suppression
  versus a generous cap.

## Response to challenge (2026-11-16, `files/R1-challenge-scale-as-dimension.md`)

1. **Holographic pass is an identity.** Accepted. The exponent 1.0 follows from the metric
   form; the verdict now says so and does not present it as evidence that scale is a dimension.
   The Interpretation bullet on the holographic reading should be read as a statement of the
   standard AdS/CFT equivalence, not a test result.
2. **RS2 coefficient from memory.** Fixed: the Garriga-Tanaka full text was fetched in
   `run-2026-11-16-r2.txt` and eq. (23) gives the same 2l^2/(3r^2). A shared-boundary-condition
   error in the calculator and validator is therefore ruled out for the tail coefficient. The
   4/3 factor remains textbook, not fetched.
3. **ADD exclusion depends on M_*.** Fixed: `run-2026-11-16-r2.txt` section (ii-e) tabulates R(N, M_*)
   for M_* = 1..100 TeV and N = 1,2,3,4,6, and gives the M_* at which R = 52 um: N=1 8.27e8 GeV,
   N=2 6.807 TeV, N=3 6.06 GeV; N=4,6 are below 52 um at all M_* >= 0.1 GeV. The criterion is the
   repo's R <= 52 um, not a published fit, and no collider M_* limit is applied; the ATLAS 2.66 TeV
   text concerns RS1 only and is an 8 TeV result from an abstract page.
4. **D_eff label.** Fixed in Method: V is the full potential, D_eff = 3 - dln(V/V_N)/dlnr. The
   numbers were right; the validator's note (see Independent reproduction) agrees.
5. **Readings not tested against each other / no galactic bearing.** Accepted: neither reading
   computes a kpc-scale force law, and the extra-dimension limits probed (sub-mm to TeV) are
   20+ orders from galaxy scales, so DM-12 does not bear on galaxy-scale dark matter. The open
   item is CKR's reading (R1-literature §6).

## Canon disposition

None. No `content/` change, no version bump. Open points for Chazz (not
settled by this topic): which reading of "scale is dimensionality" is meant
(survey §6 pts 3-4); whether to pursue the shadow-matter bridge to a DM reading.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/scale-as-dimension/scale_as_dimension.py > calculations/scale-as-dimension/run-$(date +%F).txt
```
(requires `curl` and network for the three external-text checks; all other
sections are offline.)
