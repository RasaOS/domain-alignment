# R1-T1 challenge (adversary-2, item #11) — saved verbatim by the lead

Write refused for my role: lead, please save this verbatim to files/R1-T1-challenge.md. Read: theta23-rg-running/README.md (post-49fa1c6, sign wording already fixed), rg_running.py:246-253, 513-540, R1-plan.md:57-106, R1-T1-formulas.md. Items marked (memory) were not opened this session.
---
Verdict: proceed with changes

The headline (D1 fails as a data-fixed theta23 mechanism) survives every objection; they are about which reasons carry it and what the record claims.

## 1. "The SM/MSSM choice is free" is the weakest refutation leg and is overstated
Evidence: verdict line and Interpretation 1 rest the sign failure on "the octant follows the SM/MSSM choice, which is free". SM-only is the minimal content consistent with collider data; in it the sign IS fixed (NO -> lower octant) by C=-3/2 and sign(dm2atm), inputs other than mixing angles, so criterion (b) passes for SM. SM fails on size alone (|d23| <= 0.0026 deg; validator 0.00259). The only window-reaching point (MSSM tan b=50, M_SUSY=1 TeV, Sum=0.12) is the corner most pressed by LHC H/A->tautau searches (memory, not fetched). The record itself says the octant target is unsettled (IC19 48.5 vs IC24 43.3), so a sign cannot be scored as wrong either.
Path: split the verdict into two legs. SM: sign fixed by data, size 3 orders too small. MSSM: sign fixed given the model, size reaches the 1 sigma window only at the most collider-constrained tan b with the loosest cosmology bound. Replace "which is free" with "a model input, not mixing-angle data". Verdict unchanged.

## 2. The SM size bound is scoped too wide: seesaw thresholds are not bounded by it and reintroduce free orientation
Evidence: README "What the numbers do NOT show" concedes no running between seesaw thresholds, yet the verdict line states "SM gives |Delta theta23| <= 0.0026 deg" unscoped. Above the lightest heavy singlet, Y_nu^dag Y_nu enters the kappa RGE with O(1) couplings and is not diagonal in the charged-lepton basis (Antusch-Kersten-Lindner-Ratz-Schmidt hep-ph/0501272, memory); tan b-enhanced SUSY threshold corrections can dominate for quasi-degenerate spectra (Chun-Pokorski hep-ph/9912210, memory). Both can change size and sign.
Path: scope the verdict to "one-loop running below the lightest seesaw scale". Add: threshold effects act through Y_nu, whose orientation is unmeasured, so they fail criterion (b) by construction. No run needed. Do not quote 0.0026 deg as an SM bound in the R1 summary.

## 3. The theta13 joint failure belongs to the permutation seed, not to D1, and is already known
Evidence: verdict line ends "the mu-tau seed plus running fails jointly on theta13" (<= 1.78 vs 8.5). The seed has theta13=0 by construction (README Method, Seed). That exact mu-tau permutation at a high scale is excluded by measured theta13 unless running is large is prior literature: AKLR Eq. 9 is radiative theta13 from zero; Xing-Zhao review arXiv:1512.04207 (memory). The Harrison-Scott reflection seed (theta23=45, delta=+-90, theta13 free) is the data-compatible mu-tau start and is the T2 gate object (R1-plan.md:99-101); radiative breaking of mu-tau reflection incl. octant from the RG sign is published (Zhou arXiv:1409.8600, memory).
Path: label leg 3 "consistency check, known", with citations, as done for T0. Either scope the verdict to "permutation seed" or add a reflection-seed row (theta13=8.5, delta=+-90 at M1). Expectation, not computed: the theta23 size moves only at O(theta13) (Eq. 10 remainder), so the theta23 leg likely stands and the theta13 leg disappears.

## 4. The code calls the permutation "mu-tau reflection"; T2 uses that word for a different symmetry
Evidence: rg_running.py:246-253 names P23 (swap with tau -> -tau rephasing) "mu-tau reflection"; README Method/Nulls repeats it. Harrison-Scott reflection is swap combined with complex conjugation (R1-plan.md:99-101). The PART 4 null is permutation-odd, not reflection-odd.
Path: rename in the README record to "mu-tau permutation (PDG rephasing)"; captures untouched. Stops T2 citing the T1 null as a reflection test.

## 5. The null does not meet criterion (d) and scores theta23 alone
Evidence: R1-plan.md:74-75 requires a null with "same masses, random tilts/phases, matched functional class". PART 4 (rg_running.py:527-536) adds a random odd A to the M1 seed without re-shooting, so null draws do not have the data masses, dm2 or theta12 at M_Z; it runs at phase point (0,0) only while the RG window count is 23 of 64 phase points; it scores only |d23-3.5| (line 538), not theta13, though random A generically gives theta13 != 0 where the RG fails. The 10.3 pct "closer" figure is neither mass-matched nor joint. P(d23>0)~0.5 vs a fixed RG sign is automatic for any fixed-direction operator, so "(d) passes on sign" (Interpretation 4) carries no information.
Path: no new run needed since the verdict already fails. Relabel PART 4 as "unmatched norm-null, theta23 only, phases (0,0)"; strike "(d) passes on sign". If D1 is revisited: re-shoot each draw to data masses and score (theta23, theta13) jointly.

## 6. The refutation clause was written against the 3 sigma width; the record scores 1 sigma
Evidence: R1-plan.md:94-95 "far below the 3 sigma width at allowed Sum m_nu". README: NuFIT 6.0 3 sigma theta23 range "not relayed and not fetched. The window is the relayed 1 sigma only." MSSM tan b >= 30 rows (+0.27 ... +1.18 deg at Sum 0.12) are not "far below" a several-degree 3 sigma width, so on the plan clause MSSM is refuted by model input and theta13, not size.
Path: fetch the NuFIT 6.0 3 sigma theta23 range (one lookup) or state per row which clause refutes it. SM is refuted by size under any width.

## Blast radius
T1 record wording and the R1 summary only; no canon change made or implied (flavor-alignment.md section 4 makes no RG claim). T2 inherits 3 (reflection seed is its gate object) and 4 (naming): if T2 cites the T1 null or seed as "reflection" the error propagates. Chazz sees it only via the R1 summary: "SM bounds the shift to 0.0026 deg" or "mu-tau running fails on theta13" as new findings would both be overstated.

## Assumptions
SM/MSSM choice carries no data weight (1). One-loop below-threshold running is all of D1 (2). Permutation, not reflection, is the right seed (3). M_Z couplings, NuFIT 1 sigma window and cosmology bounds transcribed/relayed, not fetched (unchanged since T0). My (memory) citations unverified.

## What would change the verdict
To proceed: verdict line split into SM/MSSM legs scoped below the seesaw scale, theta13 leg labelled known and scoped to the permutation seed, PART 4 relabelled, reflection naming fixed. To stop (D1 alive): a reflection-seed run at theta13=8.5, delta=+-90 landing in the window at DESI-allowed Sum with SM content, or a mass-matched joint null the RG beats at >95 pct. Neither is expected: Eq. 10 size scales as y_tau^2 (1+tan^2 b).
