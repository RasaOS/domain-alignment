#!/usr/bin/env python3
"""
theta23-harmonic-frame - T3b context check (item #27).
Which PART 2 theta_min / theta_joint 3-sigma spread intervals in run-2026-10-23-t3b.txt contain a
known residual-symmetry pattern angle (TBM, BM, GR, 45 deg)?  Parses the committed capture; no new
physics.  Pattern angles are closed forms evaluated here.  Context declaration: angles in degrees,
no cycle projector.  Coincidence is not a derivation; the look-elsewhere is the fraction of cells
whose interval contains ANY of the pattern angles.
"""
import math, re, sys
from pathlib import Path
import numpy as np, scipy
phi = (1 + 5 ** .5) / 2
PAT = {"TBM theta12 = asin(1/sqrt3)": math.degrees(math.asin(3 ** -.5)),
       "TBM/maximal 45": 45.0,
       "GR theta12 = atan(1/phi)": math.degrees(math.atan(1 / phi)),
       "BM theta12 = 45 (same as 45)": 45.0,
       "acos(1/sqrt3)": math.degrees(math.acos(3 ** -.5)),
       "theta13 TBM-correction asin(1/3)": math.degrees(math.asin(1 / 3))}
cap = Path(__file__).with_name("run-2026-10-23-t3b.txt").read_text().splitlines()
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
for k, v in PAT.items(): print(f"pattern {k}: {v:.4f} deg")
tot = hit = 0
for ln in cap:
    m = re.match(r"\s+(NO|IO) (IC\d\d) d=\s*(\d+) 3sig (theta_min|theta_joint)", ln)
    if not m: continue
    cell = f"{m[1]} {m[2]} d={m[3]} {m[4]}"
    for seg in ln.split("::", 1)[1].split("|") if "::" in ln else []:
        mm = re.match(r"\s*(\S+): \[([\d.]+),([\d.]+)\]", seg)
        if not mm: continue
        lo, hi = float(mm[2]), float(mm[3]); tot += 1
        names = sorted({k for k, v in PAT.items() if lo <= v <= hi})
        if names:
            hit += 1
            print(f"{cell} r={mm[1]} [{lo},{hi}] contains: {'; '.join(names)}")
print(f"intervals with any pattern angle: {hit}/{tot} = {hit/tot:.3f}")
