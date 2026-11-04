# Run record: crew flavor-obstruction-paper, item #6 (R1) — D1 RG scale check

Date: 2026-10-23
Command: `/opt/homebrew/bin/python3 analysis/d1_rg_scale.py` (default m_lightest scan 0, 0.01, 0.05, 0.1, 0.3 eV)
Inputs: `analysis/data/nufit6_central.csv` (NuFIT 6.0 Table 1, IC19 w/o SK-atm and IC24 with SK-atm, NO and IO; copied from flavor-paper-wt 2026-10-23); seed theta23=45 deg, theta13=0, Majorana phases 0; |eps|=1e-4 (sign test), 1e-8 (first-order test).
Output (exactly as printed, env-stamped): `analysis/runs/flavor-obstruction-paper-6-output.txt`

Result: exit 0, "D1 CHECKS PASS" (all gates, 4 variant/ordering blocks x 5 masses).
- (1) eps=0 gives theta23=45 deg (to 1e-12), theta13<=6e-14 deg, mass residual <=1.1e-16, seed invariant under the mu-tau reflection; first-order pair rotation matches exact diagonalisation to <=1.2e-4 relative.
- (2) Derived: sign(theta23-45) = -sign(eps)*sign(Dm2_atm) in all 40 rows x both eps signs. With eps=-C*J, J>0: = +sign(C)*sign(Dm2_atm), the record's rule. NO+SM lower, NO+MSSM upper (both variants); IO reversed.
- (3) Solar-pair rotation > atmospheric-pair rotation for eps fixed: ratio 12-16 (NO, m>=0.05 eV), 17-73 (IO, all m). Exception: NO at small m_lightest, crossover at 4.41 meV (IC19) / 4.42 meV (IC24); NO m=0 ratio 0.39, so below ~4.4 meV the atmospheric pair rotates more.

Not shown: this is the pure tau-Yukawa leading-log map with a free eps, not the lab's full RG run (no gauge/top running, no thresholds, no Majorana phases other than 0). The crossover mass was found by bisection on [0,10 meV]; above-crossover behaviour is checked only at the scan points up to 0.3 eV. The sign result holds for the scanned masses and phases 0 only.
Placement: the item asked for a section inside `verify_theta23_obstruction.py` in flavor-paper-wt; this crew cannot claim or commit there, so the check is a standalone script here, written to be lifted in as a section.
