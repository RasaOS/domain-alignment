# Valencia 2020 chi^2 profiles - provenance of the files used by `sum_rules_d7_scored.py`

**Label for every number derived from these files: "Valencia 2020 2D chi^2, not NuFIT 6.0".**

- Source: Zenodo record 4726908 (same concept as 4593330 / 4593329), "Chi2 profiles from Valencia neutrino global fit",
  published 2021-02-09. Companion paper: de Salas, Forero, Gariazzo, Martinez-Mirave, Tortola, Valle, "2020 global
  reassessment of the neutrino oscillation picture", JHEP 02 (2021) 071, arXiv:2006.11237 (attribution being
  confirmed by the manager session; not verified here).
- Retrieved 2026-10-23 by the manager session through the Zenodo API; this topic copied the 12 files below from the
  manager's download without modification (`cp`). The manager's own note is `PROVENANCE-manager.md`; the tarball
  checksums it lists are in `SHA256SUMS-tarballs.txt` (that file keeps the manager's original, non-repo paths).
- Tarball checksums were re-verified by hand on 2026-10-23 (`shasum -a 256 <tarball>` on the manager's two
  downloads -> `087d704d...4153` for rec_4726908 and `5a0889d9...ed7d4` for rec_4593330, both equal to
  `SHA256SUMS-tarballs.txt`). That check is not part of the script (the tarballs are outside the repo).
- File checksums: `SHA256SUMS-files.txt`, verified by the script on every run (Gate 1).
- Files used: `1-dim/{sq12,sq13,sq23,del}-{NO,IO}.dat` (two columns: parameter, Delta chi^2); `2-dim/sq23-del-{NO,IO}.dat`
  (sin^2 theta23, delta/pi, Delta chi^2; 101 x 51) and `2-dim/sq12-sq13-{NO,IO}.dat` (sin^2 theta12, sin^2 theta13,
  Delta chi^2; 101 x 101). Delta chi^2 is relative to the minimum of the same ordering (each file's minimum is 0);
  the NO-vs-IO offset is not in these files.
- Data epoch 2020: older than NuFIT 6.0 (Sept 2024); no SK-atm 2024 data. NuFIT's own grids were not obtained.
