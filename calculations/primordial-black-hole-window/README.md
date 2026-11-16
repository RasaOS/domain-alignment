---
topic: primordial-black-hole-window
title: "Which primordial-black-hole masses can still be all the dark matter?"
question: "From the published f_PBH(M) upper-limit curves (PBHbounds tables), which mass ranges still allow f_PBH = 1 (and 0.1), and which curves set the edges?"
date: 2026-11-16
logged: 2026-11-16
session: crew/test-whether-scale-is-3305
authors: [CKR (direction), Claude calc-b (implementation)]
status: complete
version-context: "v0.27.1 (run) -> no version fed (calculations alone do not bump)"
scripts: [primordial_black_hole_window.py, validate-primordial-black-hole-window.py]
runs: [run-2026-11-16.txt, run-2026-11-16-validate.txt, run-2026-11-16-r2.txt]
requires: [python3, numpy, scipy, curl]
ground-truth: ["Hawking T of 1 Msun = 6.1703e-8 K (textbook 6.17e-8)", "Hawking lifetime of 1 Msun = 2.095e67 yr (textbook 2.1e67)", "evaporation floor, t_evap = 13.8 Gyr: 1.730e14 g (photon-only formula; order 1e14-1e15 g)", "envelope code reproduces the repository's own Accretion and Dynamical envelope tables exactly (95th pct 0.0000 dex); Evaporation table NOT reproduced above log10 M/Msun = -16.4 (reported, not hidden)"]
verdict: "In these tables (monochromatic mass function, envelope of curves with differing assumptions) no limit excludes f_PBH = 1 in roughly 3.7e17-5.05e17 g (lower edge, depending on which evaporation tables are used) up to 9.74e21 g (upper edge, HSC microlensing); of that, 1.0e18-2.5e19 g is covered by NO curve, so it is UNCONSTRAINED in these tables, not shown allowed. Further ranges no curve covers (1.7-3.1e14 g, above 3.4e41 g) are likewise unconstrained, not allowed. Every other covered mass range, including stellar 10-1000 Msun, has f_max <~ 1e-2 or lower. This is a table-envelope reading, not a measurement."
canon: ["none changed; context for the interpretive idea 'galactic black holes connected to quantum black holes' (content/framework/absolute-relativity.md §3-4)"]
register: rigorous for the envelope arithmetic and the textbook checks; exploratory for the physical reading (tables are digitised published figures, monochromatic mass function)
---

# Which primordial-black-hole masses can still be all the dark matter?

## Question

DM-11 of the scale battery. CKR's idea (interpretive): galactic black holes may
connect to small quantum-scale black holes. If small black holes are to be the
dark matter, which masses survive current limits? Refutation (before the run): a
window is "closed" at a mass if any included limit curve covering it has
f_lim < 1.

## Method

`primordial_black_hole_window.py` downloads 37 limit tables from the
PBHbounds repository (https://github.com/bradkav/PBHbounds, `bounds/`) at run
time, prints URL, size and SHA-256 per file (nothing committed), interpolates each
curve log-log on a 6401-point grid of log10(M/Msun) in [-22, 10], takes the
minimum over curves (outside a curve's range it imposes no constraint), and reads
off where the envelope is >= 1 (and >= 0.1). Files: evaporation (15), lensing
(10), accretion (6), dynamical (3), gravitational-wave (3). Excluded by the
repository's own markers: projections (dagger), discredited (slashed-zero:
FL, NS, WD), and the Lyman-alpha-forest/NANOGrav/quasar-3-point files.
Assumptions: monochromatic mass function (the tables' own); the tables are
digitised from published figures; limits assume the model each paper assumes; one file
(`LIGO-subsolar-O1-O2-O3-O4a`) is in percent and is scaled by 1/100; `OGLE` uses
its column 2 ("strict"), `Xraylensing-NICER` its Einasto column.

## Ground truth & validation

Passed before any window is quoted (capture, top): T_Hawking(Msun) = 6.1703e-8 K;
t_evap(Msun) = 2.095e67 yr; the same formula equals 13.8 Gyr at M = 1.730e14 g
(photon-only; the literature floor with all particle species is a few times higher,
and the item's "~1e15 g" is the same order).
Envelope check: against the repository's precomputed envelope tables built from the
same files: **Accretion and Dynamical reproduce exactly** (median and 95th percentile
0.0000 dex). **Evaporation fails the pre-set criterion** (95th percentile 0.41 dex, max 2.4):
median 0.0000, but between log10 M/Msun = -16.38 and -15.60 our minimum is lower, set by the
`Xrayevap` file. The repository's Evaporation table appears not to include that file's
current numbers there. This matters for the lower edge, so the record gives both
(below). It is reported as a finding, not as a gate.

## Key results

| quantity | value (capture) |
|---|---|
| window f=1, files as listed | 5.052e17 .. 9.739e21 g (lower edge: Xrayevap; upper edge: HSC) |
| ... same, with the repository's Evaporation table in place of the old evaporation files | 3.703e17 .. 9.739e21 g |
| window f=0.1 (>=10% of DM allowed) | 2.418e17 .. 5.111e22 g (HSC upper) |
| inside the f=1 window, covered by no curve | 1.008e18 .. 2.475e19 g (33% of the interval) |
| f_max at 1e16 g / 1e17 g | 2.85e-6 (EDGES evap) / 1.2e-3 (511 keV 2024) |
| f_max at 1e22 g | 0.976 (HSC); 1e24 g: 5.9e-3 |
| f_max at 1e26 .. 1e30 g | 2.9e-3, 1.3e-3, 3.1e-3 (OGLE high-cadence) |
| f_max at 1e33 g (0.5 Msun), 1e34 g (5 Msun) | 4.1e-3 (LIGO subsolar O4a), 6.5e-3 (LIGO) |
| f_max at 1e36 g (500 Msun), 1e38 g | 3.8e-7 (CMB accretion, model-dependent), 3.5e-3 (LeoT) |
| high-mass end | 1e40 g: 0.103 (WideBinaries); f=1 not excluded above 3.4e41 g (no curve) |
| uncovered by any curve | 1.73e14 .. 3.12e14 g (just above the floor), 3.4e41 g and up |
| leave-one-family-out (covered-mass view) | without evaporation: only 2.5e19-9.7e21 g remains (no other family covers below 2.5e19 g); without lensing: 5.1e17-1.0e18 g plus a 6.4e30-7.0e30 g sliver; without GW or accretion: unchanged; without dynamical: adds a 2.94e40-3.12e40 g sliver; no removal reopens 1e-3 to 1e3 Msun |

Edge sensitivity: lower edge 2.4e17 / 3.7e17 / 5.1e17 g depending on threshold (0.1 vs 1)
and which evaporation tables are used, i.e. a factor ~2 spread from table choice alone.

## Independent reproduction

Validator (item #12), `validate-primordial-black-hole-window.py`, capture `run-2026-11-16-validate.txt`. Different algorithm: no mass grid. Each table is a log-log polyline; the masses where it excludes f = 1 (or 0.1) are found exactly from the segment crossings, and the window is the covered range minus the union of excluded intervals (interval arithmetic); the merged view adds the uncovered gaps. Hawking quantities use separately typed constants. Same 37 tables, same scales and columns (column 2; LIGO-subsolar /100), so the data selection is not independently checked; five SHA-256 values spot-checked equal the record's. Agreement: T(1 Msun) 6.1703e-8 K, t_evap 2.095e67 yr, floor 1.730e14 g (identical). f = 1 merged window 4.999e17 .. 9.800e21 g against the record's 5.052e17 .. 9.739e21 g; f = 0.1 window 2.400e17 .. 5.131e22 against 2.418e17 .. 5.111e22; covered pieces 5.0e17-1.0e18 and 2.5e19-9.8e21; uncovered gaps 1.73e14-3.13e14, 1.0e18-2.5e19, 3.40e41-1.99e43 (all as in the record); the 1e39-1e41 g f = 0.1 piece 2.905e39 .. 3.402e41 (record 2.907e39 ... 3.377e41). Leave-one-family-out pieces agree (without evaporation only 2.5e19-9.8e21 remains; without lensing 5.0e17-1.0e18 plus 6.29e30-6.99e30 against the record's 6.36e30-6.97e30; without dynamical adds 2.94e40-3.13e40; without GW or accretion unchanged). f_max at 1e16 ... 1e40 g agrees within 3.5% (2.88e-6, 1.27e-3, 0.971, 5.90e-3, 2.91e-3, 1.29e-3, 3.06e-3, 4.11e-3, 6.50e-3, 3.80e-7, 3.50e-3, 0.103) with the same binding curves. Tolerance: edges and f_max within the record's grid spacing (0.005 dex, 1.2% in mass; 3.5% in f where the curve is steep), because the record snaps edges to a 6401-point grid and the validator does not; the validator's exact edges are the better numbers, and the record's quoted edges are 1.1% and 0.6% inside them. Evaporation-table finding: point evaluation shows the repository's Evaporation.txt and the minimum of its twelve listed members agree for log10 M/Msun <= -16.6 and part at -16.4 (table 3.0e-3 against 2.8e-3), then diverge, at -16.0 (0.105 against 0.052), -15.8 (0.58 against 0.25) and -15.6 (231 against 0.92), the members being lower (set by Xrayevap), so the discrepancy the record reports is in the data, not in its envelope code. Not reproduced: the Accretion and Dynamical envelope-table gates (GT4), and the repository-table variant window 3.7e17 g.

## Interpretation

Shows (rigorous for these tables): the surviving f=1 range is the asteroid-mass
interval, roughly 5e17 to 1e22 g, closed below by gamma/X-ray evaporation limits
and above by microlensing (HSC; OGLE high-cadence at 1e26 g and beyond). Everything
heavier, to 1e38 g, is limited at the 1e-3 level or tighter by lensing, GW
mergers or accretion.

Does not show: (a) that PBHs in the window *are* dark matter, or that they exist;
(b) anything about quantum or Planck-mass black holes (below the floor, evaporated
by now unless relics, which no table here covers); (c) robustness to non-monochromatic
mass functions, to the model assumptions inside each limit, or to the digitisation
of figures (edges are good to the table spacing, not to better); (d) the 1.0e18-2.5e19 g
interior is UNCONSTRAINED in these tables (no curve), not "allowed by observation"; the same holds for 1.7-3.1e14 g and above 3.4e41 g; the original papers were not re-read; (e) the Carr-Kuhnel 2020 window 1e16-1e17 g (abstract text fetched in `run-2026-11-16-r2.txt`,
arXiv 2006.02838) is NOT open in these tables. Trace (r2 run): at 1e16 g every evaporation curve covering it
gives f_lim well below 1 (3.8e-6 511keV-2024, 8.1e-6 AMS, 2.85e-6 EDGES-evap, 7e-5 Comptel, 1e-3 EGRB); at 1e17 g
Xrayevap 4.6e-3, 511keV-2024 1.2e-3, EDGES-evap 1.1e-2, Lya 4.1e-2 (Voyager-2024 and Xrayevap-2024 reach ~1). Several of these
curves (EDGES-evap 2021, AMS 2024, 511keV/Voyager/X-ray 2024, Lya 2025) postdate that review; whether its older
window rested on weaker or differently-assumed limits was not checked (full text not read), so the contradiction is
traced to curves in the tables but not resolved against the review's own argument. Treat the two as disagreeing.
(f) PBHs are an ordinary-4D dark-matter candidate here; nothing in this topic links PBH abundance limits to CKR's scale-as-dimension idea.
This is DM-11 only; the "larger-scale gravity" reading is not tested by PBH abundance limits.

## Response to challenge (2026-11-16, `files/R1-challenge-primordial-black-hole-window.md`)

1. **Headline is a gridded envelope; Evaporation criterion failed.** Accepted. Verdict now quotes the lower edge as
   3.7e17-5.05e17 g by table choice (Key results has both); the failed Evaporation check stays reported, not gated.
2. **No-curve gaps counted as surviving.** Fixed: verdict and Interpretation (d) call 1.0e18-2.5e19 g, 1.7-3.1e14 g and
   >3.4e41 g UNCONSTRAINED in these tables, not allowed.
3. **Combined envelope of differing assumptions.** Accepted: Method states monochromatic mass function and digitised curves;
   the verdict now says "table-envelope reading, not a measurement". Extended mass functions, clustering and accretion-model
   dependence were not varied.
4. **Carr-Kuhnel discrepancy untraced.** Traced to the curves in `run-2026-11-16-r2.txt` (new "TRACE" section; Interpretation (e));
   not resolved against the review's own argument (full text not read).
5. **Validator used same tables, edges snapped.** Accepted; the validator checks arithmetic on the same inputs, not the inputs,
   and edges are good to the grid/table spacing only (see Independent reproduction).
6. **No link to scale-as-dimension.** Accepted; stated in Interpretation (f).

## Canon disposition

None. No `content/` change, no version bump. For the lead: the one place this touches
CKR's idea is the window numbers; whichever way he reads the idea, they are context
only.

## Reproduce

```
pip install -r calculations/requirements.txt
python3 calculations/primordial-black-hole-window/primordial_black_hole_window.py > calculations/primordial-black-hole-window/run-$(date +%F).txt
```
(needs `curl` and network; the repository files at `main` may change - compare the
per-file SHA-256 in the capture.)
