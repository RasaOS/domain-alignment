---
topic: mass-defect-fission-emc2
title: "Is E=mc² false — does a nuclear reaction convert mass to energy?"
question: "Wheeler (ledger I3) denies E=mc², calling a blast "released inertia" with no mass converted. Does the measured mass defect confirm E=mc²?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [mass_defect_fission_emc2.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["masses (u): D=2.0141018, T=3.0160493, He4=4.0026033, n=1.0086649; 1u=931.494 MeV", "D+T→He4+n Q≈17.59 MeV", "U-235 fission ~200 MeV ↔ Δm/m≈0.09%"]
verdict: "Mass IS converted; E=mc² confirmed. D+T→He-4+n mass defect Δm=0.0188 u → Δm·c²=17.59 MeV, matching the measured Q to <1%; fission’s ~200 MeV/atom is a Δm/m≈0.09% real mass loss; c² is a speed² (m²/s²), not a velocity."
canon: ["content/reference/external/wheeler/CLAIMS.md (I3)"]
register: rigorous (CODATA/closed-form gated) — external-source test
---

# Is E=mc² false — does a nuclear reaction convert mass to energy?

## Question

Ken Wheeler's *Uncovering the Missing Secrets of Magnetism* (ledger row
I3) asserts that E=mc² is false: in his telling, a nuclear reaction
converts no matter into energy at all — the blast is merely "released
inertia," with mass conserved throughout. The testable content of that
claim is sharp: if no mass is converted, then the measured energy of a
nuclear reaction should have no relationship to any mass difference
between reactants and products. So we ask the numbers directly. Does the
measured mass defect of a real nuclear reaction predict its measured
energy release via E=mc²?

## Method

Four checks, all from the given ground-truth constants only (no invented
physical constant):

1. **D+T → He-4 + n mass defect.** Compute Δm = (m_D + m_T) − (m_He4 +
   m_n) in u, convert with the u→MeV/c² factor (931.49410242), and
   compare Δm·c² to the independently measured reaction energy Q ≈ 17.59
   MeV. **Gate:** agreement within 1%.
2. **Direction of conversion.** Confirm Δm > 0 — the products are
   *lighter* than the reactants — so the missing mass is what reappears
   as energy via E = Δm·c². This is the sign test that distinguishes
   "mass converted" from "mass conserved."
3. **Fission context.** From the fission ground truth (~200 MeV per
   U-235), back out the per-atom mass loss Δm = 200/931.494 u and divide
   by the U-235 mass number (A = 235, definitional) to get Δm/m,
   comparing to the ~0.09% ground-truth figure.
4. **Units of c².** Dimensional analysis: c is a speed (m/s), so c² is
   (m/s)² = m²/s² — a speed-squared, not a velocity or a "terminal
   velocity." Note that the u→MeV/c² conversion already carries the c²,
   which is exactly why Δm[u]·931.494 lands directly in MeV.

The script asserts all three ground-truth gates (Δm>0, D+T Q within 1%,
fission Δm/m ≈ 0.09%) before printing its verdict.

## Ground truth & validation

- Atomic masses (u): D = 2.01410177812, T = 3.01604928, He-4 =
  4.00260325413, n = 1.00866491588; 1 u = 931.49410242 MeV/c².
- Measured D+T → He-4 + n reaction energy: Q ≈ 17.59 MeV.
- U-235 thermal fission: ~200 MeV per atom ↔ Δm/m ≈ 0.09%.

Validation: the computed D+T energy (17.589 MeV) reproduces the
independently measured Q (17.59 MeV) to 0.004%, and the fission Δm/m
(0.0914%) reproduces the ~0.09% figure — both well inside gate. The mass
inputs and the measured Q are independent quantities; their agreement is
the test, not an assumption.

## Key results

| Quantity | Value |
|---|---|
| Δm, D+T → He-4 + n | 0.0188829 u |
| Δm·c² (predicted Q) | 17.589 MeV |
| Measured Q | 17.59 MeV |
| Relative error | 0.004% (gate <1%) |
| Δm sign | > 0 (products lighter) |
| Fission Δm per atom | 0.2147 u |
| Fission Δm/m | 0.0914% (~0.09%) |
| Units of c² | m²/s² (a speed²) |
| Gates | 3/3 passed |

## Interpretation

The measured mass defect of the D+T fusion reaction, run through E=mc²,
predicts the reaction's independently measured energy to four decimal
places of a percent. The products are genuinely lighter than the
reactants (Δm > 0); the missing mass is the energy. Fission tells the
same story on the other side of the periodic table: ~200 MeV per U-235
atom is a real ~0.09% mass loss, and that tiny fraction times
Avogadro-many atoms is the whole yield of a device — precisely because
c² is an enormous number. And c² is dimensionally a speed-squared
(m²/s²), so Wheeler's rhetorical "c² is a terminal velocity" is a
category error. Ledger claim I3 — "E=mc² is false; no matter converts,
the blast is released inertia" — is directly refuted by the mass defect.

**What this does NOT show.** It does not adjudicate anything about
Wheeler's broader dielectric/aether magnetism framework, nor about the
*mechanism* or ontology of mass-energy equivalence (what mass "is,"
whether energy has an aetheric substrate). It only shows the
quantitative core: a nuclear reaction's measured energy equals the
mass defect times c², so mass is in fact converted. It is a numerical
consistency test of standard nuclear data against E=mc², not an
experiment and not a claim about the rest of the book. It also does not
address chemical reactions, where the fractional mass defect is far too
small to weigh — the point holds in principle there too but is not
measured here.

## Canon disposition

No CKR-canon change. This is a third-party-source test: it feeds the
Wheeler claims-ledger row I3 (external source, tracked separately from
the Alignment Theory corpus), not the Alignment framework's own canon.
The parent session records the ledger disposition (I3: REFUTED); this
topic folder is the evidence it points to. Nothing here installs to
consumers or bumps the domain version.

## Reproduce

```
python3 mass_defect_fission_emc2.py
```
