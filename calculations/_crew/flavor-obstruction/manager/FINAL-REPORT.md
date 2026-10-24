# flavor-obstruction — final report (manager), 2026-10-23

Question (Chazz): solve the theta23 flavor problem — review the paper (v1 docx, v2 no-go) and all lab work;
test "orientation beyond 3-4 dimensions / frequency as dimension"; then (R2) any route, nothing has to be used;
survey the field; and verify whether the obstruction is authentic or already known.

## Answer in four lines
1. The obstruction is real but not new: it is known structure restated in spectral-triple language (see §3).
2. Every candidate mechanism tested, in the paper's own criterion (b) "oriented by data other than theta23", fails:
   R1 T0-T4 (scale, Majorana/mu-tau reflection, harmonic labels, harmonic frame, fourth direction) and
   R2 D7-D12 (sum rules, QLC, Haar typicality, modular fixed points, J-extremum, Littlest Seesaw).
3. Nothing in the data demands an orientation mechanism: near-maximal theta23 is Haar-typical at 6-13 % and every
   NuFIT 6.0 3-sigma window contains 45 deg.
4. Canon needs one correction: v1 Theorem 2 is false as stated (A = He^2). Four canon items wait on Chazz (§5).

## 1. R1 — the battery on the paper's own terms (lab branch crew/flavor-obstruction-lab)
Criterion: E = the nu2-nu3 pair lifted to data; a candidate Q must be (a) non-inert on E and (b) oriented by data
other than theta23. Each topic: record + script + env-stamped capture + independent reproduction + adversary challenge.
- T0 premise (`theta23-premise-check`): data-fed H_nu violates exact mu-tau degeneracy; the near-flat pair is the
  solar pair, whose free rotation is theta12. The no-go's single-cosine form holds for functionals restricted to E;
  the full 3x3 commutator norm carries a second orientation (the electron row).
- T1 RG running (`theta23-rg-running`): fails (b) — SM sign data-fixed but ~3 orders too small; MSSM sign is input.
- T2 Majorana / mu-tau reflection (`theta23-majorana-phase`): fails (b) — the reflection is imposed; eta = J_tau;
  delta = 270 inside all four 3-sigma delta ranges, 90 outside.
- T3 harmonic labels (`theta23-harmonic-label`): fails — r* = 1 + U_e2 U_e3/(U_tau2 U_tau3) is a unitarity identity;
  theta13 is the only lever; CP-odd channel closed by det[Phi,H_nu] = 2iJ x Vandermonde (Jarlskog special case);
  flavor-diagonal labels = charged-lepton residual Z_N generator; one ratio cannot align both pairs.
- T3b external frame (`theta23-harmonic-frame`): fails (b) — joint alignment iff nu2 is a Q-eigenvector
  (the residual-symmetry one-column theorem, Lam / Fonseca-Grimus); tilt 47.2-52.2 deg, label-independent.
- T4 fourth direction, 3+1 (`theta23-fourth-direction`): fails (a) exactly for anything built from states outside E
  (dimension-independent for the compression class) and (b) via the free x; eta in 3+1 is rank one along u4 and its
  E-frame is the one already scored, so the 3+1 half of the eta question is closed.
Canon proposals: lab files/CANON-PROPOSALS.md (45f3bae). Report: lab files/R1-report-up.md.

## 2. R2 — the open mandate (other data or no continuous input)
Scoring per the adversary's plan check (11 points adopted): per-variant bands, 2D chi^2, Haar-conditioned nulls,
family-wise p x N_trials; "landed in the window" is never a verdict. nu-fit.org was unreachable from every session;
theta23(delta) scoring used the Valencia 2020 2D chi^2 grids (Zenodo 4726908), labelled on every line.
- D7 sum rules (`theta23-sum-rules`, 868211e / e471d2a): no rule special on theta23(delta) under the curve control;
  TM1's solar hit was a Valencia artifact (sin^2 theta12 0.318 vs NuFIT 0.307). Standard phenomenology, no novelty.
- D8 QLC: theta23 is the bimaximal input by ansatz; order 2 excluded, order 1 not special.
- D9 Haar typicality (`theta23-anarchy`, 25112ca / 40d0591): Haar not disfavoured (p 0.35-0.49 over the 3-sigma box);
  the statistic is blind to closeness to 45; P_Haar(this close) = 0.06-0.13 (information, post hoc); dGM12 reproduced.
- D11 J-extremum: J exactly even in theta23 - 45 for every delta — octant-blind at all orders.
- D12 Littlest Seesaw (`theta23-littlest-seesaw`): n = 3 fits and gives ~45.4 deg, but models of its plane do so
  36-47 % of the time — no specialness beyond the chosen vacuum alignment.
- D10 modular fixed points (`theta23-modular-fixed-points`, c94252c / e25408b), gate only by pre-registered rule:
  the one model with nothing entering theta23 (Weinberg operator at tau = i, Feruglio 1706.08749 Ex. 1) fixes it at
  36.2 or 53.8 deg, outside every NuFIT 6.0 3-sigma window, with theta12 = 8.8 deg and a degenerate pair; tau = i is a
  minimum of the NPPT 2201.02020 potential only for a chosen (m, n, P) class (the published minima are near omega and
  CP-breaking; the flux landscape clusters at omega, IKO 2011.09154 Tables 2-3); gCP at a CP-conserving tau gives
  delta = 0 or pi, not +-90; no model with gCP evaluated exactly at a fixed point was found, and theta23 is not fixed
  by the residual symmetry in any model read (paper files/R2-D10-literature.md); the S4 gCP fit's tau is a continuous
  fit variable. D10 closes at the gate.
Octant: every NuFIT 6.0 3-sigma window contains 45; best fits within 3.6 deg; octant depends on dataset and ordering.
Report: lab files/R1-report-up.md "R2 — where it stands".

## 3. Novelty (Chazz: "authentic or already found?") — paper crew files/R2-novelty-audit.md, -sources.md, -gaps-*.md
REFORMULATION, not new mathematics: (i) mixing inside a degenerate eigenspace is undefined (BRSM hep-ph/9810328 p.5;
Jarlskog 1985 p.1040); (ii) the single-invariant theorem is Sibirskii's d = 2 generating set (Drensky math/0506614
Thm 2.10); (iii) the external-operator corollary is the residual-symmetry one-column statement (Lam PLB 656 (2007) 193;
Fonseca-Grimus 1405.3678), with two Z2 / gCP fixing theta23 (FHZ JHEP 07 (2013) 027). Not found anywhere: the no-go
stated over ALL relational functionals on E with a mass-independent stationary set — "not found" is not "new".
Five elementary identities (r*, D4, stationary set, D11) are unpublished one-liners. v2 now carries a
"Relation to known results" paragraph and claims no novelty.

## 4. Paper (branch crew/flavor-paper, not pushed; no LaTeX toolchain — static checks only)
v2 theta23_obstruction_paper.tex: stationary-set wording fixed; constructive_section (D1-D4, D3b), r2_section (R2)
and relation_known_results input before the Discussion; the Discussion records that v1 Thm 2 is false (A = He^2);
bibliography verified (Lam PLB 2007; FHZ JHEP 2013; Sibirskii/Procesi "as cited in" Drensky). Static check: every
ref has one label, every cite a bibitem, braces balance. R2 verdicts folded in d1c0a5c, D10 in e5c27d0 (final paper
commit). NuFIT 6.0 Table 1 transcriptions: analysis/data/nufit6_central.csv, nufit6_ranges.csv (2a25254, 5cd2c19). main.tex (v1 submission source) left untouched by ruling;
its uniqueness overclaims are listed in the paper crew's report-up for Chazz.

## 5. For Chazz — canon rulings (none taken; nothing in content/ changed)
1. Register paper v2 as a source.
2. Candidate canon entries 2a-2c (CANON-PROPOSALS.md) — note 2a's wording ends with a cosmology clause the corpus
   keeps out of canon text.
3. Open canon questions: harmonic labels of e, mu, tau; a harmonic frame relative to flavor; H_e on a sterile
   direction; whether a rank > 1 seesaw eta is relational.
4. v1 Theorem 2 is false as stated; flavor-alignment.md §3 should restate the linear pencil as the defined class
   (Theorem 1 intact). This is the one mandatory item.

## 6. Process record
Crews: flavor-obstruction (manager), flavor-obstruction-lab (Domain.Alignment, ended), flavor-obstruction-paper
(Flavor repo worktree). Rules that held: fix forward only; every number with a capture; read-only roles' results saved
verbatim; Valencia substitution labelled everywhere; no push. Manager errors corrected by the crews: Haar median
(120 -> 132.35 deg), Lam journal ref, the gCP "FHZ at tau = i" claim, a 3.9-sigma line in the brief.
