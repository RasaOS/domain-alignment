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
scripts: [primordial_black_hole_window.py]
runs: [run-2026-11-16.txt]
requires: [python3, numpy, scipy, curl]
ground-truth: ["Hawking T of 1 Msun = 6.1703e-8 K (textbook 6.17e-8)", "Hawking lifetime of 1 Msun = 2.095e67 yr (textbook 2.1e67)", "evaporation floor, t_evap = 13.8 Gyr: 1.730e14 g (photon-only formula; order 1e14-1e15 g)", "envelope code reproduces the repository's own Accretion and Dynamical envelope tables exactly (95th pct 0.0000 dex); Evaporation table NOT reproduced above log10 M/Msun = -16.4 (reported, not hidden)"]
verdict: "In these tables f_PBH = 1 survives only in the asteroid-mass interval 5.05e17 - 9.74e21 g (lower edge Xrayevap, upper edge HSC microlensing; 1.0e18-2.5e19 g inside it is covered by no curve), plus two regions above/below the data (1.7-3.1e14 g and above 3.4e41 g) that no curve covers; every other mass range, including the stellar 10-1000 Msun range, is excluded to f_max <~ 1e-2 or lower."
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
interior is "not excluded by these tables", not "allowed by observation" - the tables
have no curve there, and the original papers were not re-read; (e) the survey's Carr-Kuhnel
window (1e16-1e17 g, from `files/R1-literature.md`, unverified) is *not* open in
these tables: f_max there is 1e-6..1e-3, because of the 2024 evaporation updates; this
disagreement was not traced to a source.
This is DM-11 only; the "larger-scale gravity" reading is not tested by PBH abundance limits.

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
