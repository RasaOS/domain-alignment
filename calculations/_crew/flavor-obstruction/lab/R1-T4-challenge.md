# R1-T4 challenge — adversary-4, item #34 (saved verbatim by the lead)

Write refused for my role: lead, please save verbatim to files/R1-T4-challenge.md. Read: theta23-fourth-direction/README.md (all, 242 lines), run-2026-10-23-t4.txt (all), R1-plan.md:154-176. Python refused: algebra below is by hand; (memory) citations unfetched.
---
Verdict: proceed with changes

The exact PART A facts stand (validated in exact rational arithmetic, README:187-213). The objections: the open eta question is already answered by the gate own identity; the (b) failure rests on a free x the gauge structure arguably fixes; PART B scores an unmeasurable label whose companion labels are excluded by data; the verdict quotes unvalidated and rescaled numbers; the whole is known non-unitarity material.

## 1. eta is not a new object in 3+1: by the gate own identity it is rank one along u4, and its E-frame is exactly the Q_act frame PART B already tested
Evidence: gate (ii) N N† = 1 − |u4><u4| (README:118, exact in validate). With N = (1 − eta/2) U_unit, eta Hermitian (minimal-unitarity-violation form, Fernandez-Martinez et al. 2007 hep-ph/0703098, memory), the polar decomposition gives 1 − eta/2 = (N N†)^(1/2) = 1 − (1 − sqrt(1 − |u4|²)) |û4><û4| (hand), so eta = 2(1 − sqrt(1 − |u4|²)) |û4><û4| ≈ |u4><u4|. Its compression on E is P_E u4 u4† P_E = Q_act/m4². README:76-79 and 177 say the eta E-frame needs Y_nu and is not built, and log is eta relational for Chazz. In 3+1 no Y_nu is needed: the eta frame = P_E u4, scored in PART B (0.57-1.03x random).
Path: state this in the record and close the eta half of the Chazz question for 3+1. eta carries extra structure only with several heavy states (seesaw, rank > 1), which is outside T4.

## 2. The (b) failure rests on x being free, but a gauge singlet has no charged partner, so the natural H_e(4) is H_e ⊕ 0, and then (b) has to come from T0, not from x
Evidence: README:41 H_e(4) = diag(m_e², m_mu², m_tau², x); README:15 and 160 (b) fails since x is undefined. H_e = M_e M_e† acts on the left-handed charged leptons. The neutrino flavor basis inherits it through the SU(2) doublet partner. The sterile state has no partner, so the only structure-given choice is x = 0, not a free parameter (my reading; Chazz can overrule, the logged x question). At x = 0, psi0 is definite and set by H_e and the sterile content of E: a functional of (H_e, H_nu) in 4D, i.e. T0 relational class, already a no-go.
Path: score (b) at x = 0 and cite T0 for the failure; keep the x-scan as a sensitivity illustration only. Verdict unchanged, argument sounder.

## 3. The verdict quotes the x-leverage at a scale the pre-registration did not use; at the registered scale it is 1e-18 deg
Evidence: pre-registration README:56 x over [0, 5] eV². Run: x in m_tau² units, 0-10 m_tau² (t4.txt:27-33). Validator README:224-230: at [0, 5] eV² median 8.6e-19 deg, max 5.1e-18; 1 deg needs x about 1.8 m_tau². Verdict README:15 still says median 4.1 deg over x = 0..10 m_tau² with no note of the change.
Path: verdict line gives both scales and calls the m_tau² scan an unregistered change; or drop the magnitude (item 2 makes it moot).

## 4. PART B null is not meaningful: theta23-prime is an unmeasurable label, and the same frame moves theta13 by +8 to +19 deg
Evidence: README:177 theta23-prime read from label-level N columns, not measurable at eps = 0. t4.txt:64-78 at option A3: median dtheta13-prime +7.6 to +19.1 deg, dtheta12-prime −2.7 to −12.5 deg. Data theta13 = 8.52-8.59 (nufit6_central.csv), known to about 0.1 deg (NuFIT, memory: not in our csv). Two horns. If the labels are physical, the picked frame is excluded by theta13 alone (tens of sigma), whatever theta23-prime does. If they are not, scoring theta23-prime against a measured window compares a label with data. Either way the 2x-random test cannot decide anything. README:69-70 reports shifts only since no theta12/13 windows were relayed: the central theta13 plus any width makes +8 deg decisive. Also A2/random = 0.57-0.63 at delta 180 in every variant (t4.txt:82-89): a structured deficit, not noise, unremarked.
Path: report the joint fraction (theta23-prime in window AND |dtheta13-prime| inside, say, 3sig) for picked and random frames, or relabel PART B as label bookkeeping with no window score.

## 5. The verdict line quotes PART B numbers no validator reproduced
Evidence: README:183-184 validator scope gate + PART A only; PART B and C4 not reproduced. README:15 quotes 2-53x and 0.57-1.03x. The lab contract wants an independent route before the adversary.
Path: mark those numbers unvalidated in the verdict, or have validator-2 reproduce B (cheap: same box, own sampler).

## 6. The two operators are not the only ones, but C5 already says any non-H_nu Hermitian operator orients E; the question is which is measured, and the record misses the measured ones
Evidence: C5 (t4.txt:52-55; validate 5000 draws, 13-76 deg): a random Hermitian eta compresses non-scalar on E with its own frame. So non-inert operators are generic; (a) is not the obstruction, (b) is. Missing measured or bounded candidates: matter NSI epsilon_ab (propagation Hamiltonian V(1 + epsilon), flavor-basis, bounded by global fits; memory), and in the non-unitary case the zero-distance terms equivalent to NSI (Blennow et al. 2017 arXiv:1609.08637, memory). Both act on propagation, not on the vacuum frame, and the epsilon_mu-tau / theta23-octant degeneracy is known (memory). Neither fixes vacuum theta23. A sterile-active off-diagonal H_e entry is excluded by item 2 (no charged partner).
Path: one paragraph: non-inert operators are generic (C5); measured ones (NSI, non-unitarity eta) act on propagation, are bounded near zero, and are degenerate with the octant rather than orienting it; cite once verified.

## 7. The literature flag is adequate for an exploratory box, but the box is a disfavoured fit and exceeds a newer bound
Evidence: README:26 relayed via a summarising tool, not primary-read: honest. But IceCube 2024 |U_tau4|² < 0.035-0.057 (README:32) sits inside the box upper edge 0.071 (README:66). PrGlo17 nonzero |U_e4|², |U_mu4|² is the appearance-driven fit in strong appearance/disappearance tension (Dentler et al. 2018, memory) and disfavoured by MicroBooNE (memory). PART A is exact and unaffected; PART B magnitudes (2-53x) depend on the box.
Path: add one line saying the box is an illustrative non-null region, disfavoured by later fits; optionally rerun B with |U_tau4|² ≤ 0.035. No verdict change.

## 8. Known: PART A is standard 3+1 non-unitarity bookkeeping
Evidence: N N† = 1 − |u4><u4|, the SBL limit and the four-column parametrization are the standard non-unitarity apparatus (Antusch et al. 2006 hep-ph/0607020; Fernandez-Martinez et al. 2007 hep-ph/0703098; memory). A1 (a projector onto a state orthogonal to E is zero on E) is one line. A2 (columns 1 and 4 fixed, labels move) is the T0 frame-label fact in 4D. The sterile/octant interplay is in the literature (Agarwalla-Chatterjee-Palazzo, arXiv:1605.04299, memory).
Path: label PART A consistency check, known, with these citations once the paper crew verifies them.

## Blast radius
T4 README wording (verdict line 15, 76-79, 177-181) and the R1 summary (files/R1-report-up.md) if it quotes 4.1 deg, 2-53x or 0.57-1.03x, or carries the eta question to Chazz. Item 1 removes half of a Chazz question. No capture or script edit; items 4/5/7 need a new small run only if B is kept. No canon.

## Assumptions
That N = (1 − eta/2)U with Hermitian eta is the intended eta (README:76): if a different eta is meant, item 1 needs that definition. That x = 0 is the natural extension (item 2) is my physics reading, not canon. The theta13 precision and every (memory) citation are unfetched.

## What would change the verdict
To proceed: item 1 stated (eta = rank one along u4, frame = Q_act); (b) argued at x = 0 via T0 (2); scale change disclosed (3); PART B rescored jointly or relabelled (4); B numbers marked unvalidated or reproduced (5); short paragraphs for 6-8. To stop (D4 alive): a measured fourth-column quantity giving a frame that lands theta23 AND keeps theta12, theta13 at data, above 2x random, validated. Nothing in the record does that.
