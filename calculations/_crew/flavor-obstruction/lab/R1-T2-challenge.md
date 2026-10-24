# R1-T2 challenge — adversary-3, item #17 (saved verbatim by the lead)

Write refused for my role: lead, please save the text below verbatim to files/R1-T2-challenge.md. Read: theta23-majorana-phase/README.md (all), t2_question.py:160-309, R1-plan.md:40-113, theta23-rg-running/run-2026-10-23.txt:52-56 and 176-186, R1-literature.md:40-61. WebSearch and python refused for my role; citations marked (memory) are unfetched.
---
Verdict: proceed with changes

The headline (D2 fails as a data-fixed theta23 mechanism on criterion (b)) survives. The objections are that two legs carry no information, one leg can be made much sharper from T1 numbers already captured, and the one positive is a known theorem.

## 1. The rigorous positive (m_nu cuts u(2) to o(2); theta23 stationary at opposite CP parity) is a known theorem, not a finding
Evidence: README:305-308 and the #15 note to the lead (opposite-CP-parity stationarity is a structural fact). The 4 -> 1 count is the closed form sum n_k^2 vs sum n_k(n_k-1)/2 (README:235-238, validator README:347), i.e. Hermitian vs complex-symmetric invariance of a degenerate block. That a degenerate Majorana pair has its mixing angle unphysical (rotatable) at same CP parity and physical at opposite CP parity is Branco-Rebelo-Silva-Marcos, PRL 82 (1999) 683, hep-ph/9810328 (memory), and is already inside the gate: CEIN text p.8 and p.25-26, Eq.91/116 Re(U*3i U3j)=0 (README:14, 155-160). The cos(psi/2) law is the first-order form of that statement. Also it lives only at eps->0 for nu2-nu3, which T0 showed costs Sum m_nu >= 0.33 eV (NO, eps 0.1) and min eps23 0.61-1.37 under the LCDM bounds (#7 note); at the lifted data point m_nu adds 0 orientation directions (README:308).
Path: label Part 1 consistency check, known, cite Branco et al. and CEIN; add one line that it applies only in the cosmology-excluded degenerate limit for the atmospheric pair. Do not hand it to Chazz as a new structural fact.

## 2. The data do not need breaking at 3 sigma in theta23; rho is distance to the central value, not a requirement
Evidence: verdict line (README:15) says the measured deviations need rho 0.02-0.13. rho_min is fit to the NuFIT central (theta23, delta) (t2_question.py:257). All four relayed 3 sigma theta23 ranges contain 45 (41.0-50.5, 41.3-49.9, 41.4-50.6, 41.5-49.8; T1 README per #14 note), and the null itself puts 96-100 pct of draws in 3 sigma (README:283). Whether exact reflection (theta23=45, delta=+-90) is excluded then hinges on delta, and README:330 says no delta ranges were relayed.
Path: replace need with to reach the central values. Fetch the NuFIT 6.0 delta 3 sigma ranges or the Delta chi^2 at (45, +-90) per variant (one lookup) and say per variant whether exact reflection is allowed. If allowed in IO (delta 4-15 deg from -90), state that plainly: the reflection is then data-consistent but still an input, so (b) still fails.

## 3. The null cannot fail: P(octant)=0.5 is forced by the symmetric distribution, so (d) not beaten carries no information
Evidence: README:333 concedes P(octant)~0.5 is forced to first order by dm -> -dm; validator alt null gives the same (README:375-379), confirming independence of the distribution, i.e. of anything physical. Reflection predicts no octant, so there is nothing for the null to be beaten by. The null also adds O of norm rho_req ||m|| without re-fitting masses, Dm2 or theta12 (t2_question.py:296-299), and rho_req is itself fit to data theta23/delta (README:322). Same defect as T1 challenge item 5, which led #14 to strike (d) passes on sign.
Path: relabel Part 3a unmatched norm-null, automatic 0.5 by symmetry; write (d): not applicable, no octant prediction to test. No rerun.

## 4. The tau probe leg leaves eta free when T1 already fixes it: map eta to J_tau and the leg becomes a size refutation
Evidence: verdict says sign(eta) is the model choice, as in T1, and |eta| to reach data is 0.018-0.378 (README:292-294). T1 capture gives J_tau = int C y_tau^2 dt/16pi^2: SM -2.80e-5, MSSM tb 5/10/30/50 = +3.3e-4/+1.31e-3/+1.28e-2/+4.55e-2 (theta23-rg-running/run-2026-10-23.txt:52-56; tb50 sensitivity 4.33e-2 to 4.85e-2, lines 181-186). If |eta| = |J_tau| (gate B: E = exp(-P t), P = kappa_tau diag(0,0,1), README:88), then SM is 3-4 orders short in every row with its sign fixed by data (C=-3/2), and MSSM reaches only rows with |eta| <= ~0.046, i.e. tb near 50; the IO and NO IC19 upper ends (0.38) are out of reach for any tan b. T2 repeats the T1 wording that #14 already corrected (SM sign is data-fixed, not a model choice; T1 challenge item 1).
Path: state the eta <-> J_tau mapping and sign (check that eta>0 corresponds to C>0 so that the T2 rule sign(eta) sign(dm2atm) equals the T1 rule +sign(C) sign(dm2atm)); add a column: fraction of rows reachable at J_tau <= 0.0455; split the leg SM/MSSM as T1 now does. No new run needed if the mapping is exact; otherwise one short run.

## 5. The rest is textbook; label it known so the R1 summary does not present it as new
Evidence: theta23=45, delta=+-90, trivial Majorana phases under mu-tau reflection (Harrison-Scott, Grimus-Lavoura, gated); breaking of the reflection, its required size, theta23-delta correlations and radiative (tau-Yukawa) breaking with the octant set by sign of the running coefficient and mass ordering are reviewed in Xing-Zhao, Rep. Prog. Phys. 79 (2016) 076201, arXiv:1512.04207 (cited web-verified in paper v2 bib, R1-literature.md:43; sections not opened by me) and Zhou arXiv:1409.8600 (memory). IO Dm2_21 inflation under tau running (README:315, x2.9-23.6) is the known instability of the quasi-degenerate IO nu1-nu2 pair (AKLR hep-ph/0305273 Eq.15-type m_i running, memory) and is a consequence of choosing the probe, not a new constraint. delta near -90 in IO is the global-fit statement itself, not a test of D2.
Path: label Parts 2, 3b and 4 consistency checks, known, with these citations, as done for T0 and T1. Keep the numbers.

## 6. Verdict line wording overreaches on (e): IO 15/4 deg reads as support
Evidence: README:15 ends Scorable without theta23 input (e): reflection gives delta=+-90. IO data sit 15/4 away, NO 87/58. Without ranges (README:330) and with the sign of delta free (gate, README:151), this is two allowed values with unscored distances.
Path: in the verdict line say (e): delta=+-90 with free sign; not scored, no delta ranges relayed (or score it after item 2 lookup).

## Blast radius
T2 README verdict line, Interpretation (a)-(e) and the R1 summary only; no capture, script or canon change (flavor-alignment.md section 4 untouched). If the item 4 mapping shows eta sign opposite to J_tau sign, the T1 and T2 octant rules disagree and one record has a sign error: whoever checks must reopen the right one. Chazz sees it only through the R1 summary: rigorous positive and data need rho 0.02-0.13 would both be overstated there.

## Assumptions
That eta and J_tau are the same quantity up to sign (item 4, unverified). That NuFIT 6.0 3 sigma theta23 ranges as relayed by the paper crew are right (unchanged since T1). That a breaking confined to m_nu is the relevant class: charged-lepton-sector reflection breaking was not built (README:336), so the null and Part 2 cover one class only. My (memory) citations are unfetched.

## What would change the verdict
To proceed: items 1, 3, 5 relabelled, item 2 need -> central values (plus delta lookup), item 4 eta mapped to J_tau with SM/MSSM split, verdict line (e) wording fixed. To stop (D2 alive): a data-fixed reflection-odd direction other than the tau Yukawa whose sign and size are set by measured inputs and land in the octant at physical size, or a charged-lepton reflection model fixing the breaking orientation. Neither is in this record.
