"""Validator's independent reproduction of DM-11. Different algorithm: NO grid. Each curve is a polyline in
(log10 M, log10 f); the set where it excludes f=1 (log f < 0) is found exactly from the segment crossings, and the f=1
window is the covered mass range minus the union of excluded intervals (pure interval arithmetic). Hawking
quantities are computed with a separately-typed constant set. The PBHbounds Evaporation-table discrepancy is probed by
point evaluation of the members vs the table. Same 37 tables (same SHA-256), same files, scales and column choices as
stated in the record's Method (column 2 for every file; LIGO-subsolar in percent -> /100).
Run: python3 calculations/primordial-black-hole-window/validate-primordial-black-hole-window.py"""
import subprocess, hashlib, platform
import numpy as np, scipy
print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
# --- Hawking ground truth, own constants (CODATA 2018 / IAU 2015)
hbar, c, G, kB, Ms = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.380649e-23, 1.98841e30
T = hbar*c**3/(8*np.pi*G*Ms*kB)
yr = 3.15576e7
tau = 5120*np.pi*G**2*Ms**3/(hbar*c**4)/yr
Mfl = (13.8e9*yr*hbar*c**4/(5120*np.pi*G**2))**(1/3)*1e3
print(f"## Hawking GT: T(1 Msun) = {T:.4e} K (record 6.1703e-08); t_evap(1 Msun) = {tau:.3e} yr (record 2.095e+67); floor at 13.8 Gyr = {Mfl:.3e} g (record 1.730e+14)")

BASE = "https://raw.githubusercontent.com/bradkav/PBHbounds/main/bounds/"
FILES = [("511keV",1),("Voyager",1),("Xrayevap",1),("511keV-DeLaTorreLuque2024",1),("Voyager-DeLaTorreLuque2024",1),("Xrayevap-DeLaTorreLuque2024",1),
 ("Comptel",1),("INTEGRAL",1),("EGRB",1),("SuperK",1),("CMBevap",1),("AMS",1),("LyaEvap-Khan2025",1),("EDGESevap-Mittal2021",1),("LeoTevap",1),
 ("HSC",1),("EROS",1),("K",1),("M",1),("Microlensing-LongDuration",1),("OGLE",1),("OGLE-highcadence",1),("Icarus",1),("FRB-Leung2022",1),
 ("Xraylensing-NICER",1),("Radio",1),("X-ray",1),("CMB",1),("CMB-Agius2024",1),("EDGES",1),("LeoT",1),("WideBinaries",1),("UFdwarfs",1),("Leo-I",1),
 ("LIGO-SGWB-O3",1),("LIGO-subsolar-O1-O2-O3-O4a",0.01),("LIGO",1)]
def get(n):
    b = subprocess.run(["curl","-sfL","-m","60",BASE+n+".txt"],capture_output=True,check=True).stdout
    return b
def parse(b, sc=1.0):
    pts = {}
    for ln in b.decode("utf8","ignore").splitlines():
        s = ln.strip()
        if not s or s.startswith("#"): continue
        p = s.replace(",", " ").split()
        try: m, f = float(p[0]), float(p[1])*sc
        except Exception: continue
        if m > 0 and f > 0: pts.setdefault(m, f)       # first value for a repeated mass
    k = sorted(pts); return np.log10(np.array(k)), np.log10(np.array([pts[x] for x in k]))
raw = {n: get(n) for n, _ in FILES}
print(f"## {len(raw)} tables fetched; sha256 of the 5 first/last for spot comparison with the record's PROVENANCE:")
for n in ("511keV","HSC","Xrayevap","OGLE-highcadence","LIGO"): print(f"  {n:24s} {len(raw[n])} B  {hashlib.sha256(raw[n]).hexdigest()}")
curves = {n: parse(raw[n], sc) for n, sc in FILES}

def excluded(x, y, thr):
    """exact intervals of the polyline where y < thr (linear between knots)"""
    out = []
    for i in range(len(x)-1):
        x0, x1, y0, y1 = x[i], x[i+1], y[i]-thr, y[i+1]-thr
        if y0 < 0 and y1 < 0: out.append((x0, x1))
        elif y0 < 0 <= y1: out.append((x0, x0+(x1-x0)*(-y0)/(y1-y0)))
        elif y1 < 0 <= y0: out.append((x0+(x1-x0)*y0/(y0-y1), x1))
    return out
def union(iv):
    iv = sorted(iv); out = []
    for a, b in iv:
        if out and a <= out[-1][1]+1e-12: out[-1] = (out[-1][0], max(out[-1][1], b))
        else: out.append((a, b))
    return out
def subtract(A, B):
    out = []
    for a, b in A:
        cur = a
        for c0, c1 in B:
            if c1 <= cur or c0 >= b: continue
            if c0 > cur: out.append((cur, c0))
            cur = max(cur, c1)
        if cur < b: out.append((cur, b))
    return out
def window(names, thr, lo=-22, hi=10):
    cov = union([(max(curves[n][0][0], lo), min(curves[n][0][-1], hi)) for n in names])
    ex = union([iv for n in names for iv in excluded(*curves[n], thr)])
    return subtract(cov, ex), cov, ex
g = lambda lm: 10**lm*Ms*1e3 if False else 10**lm*Ms*1e3
names = [n for n, _ in FILES]
for thr, lab in ((0.0, "f=1"), (-1.0, "f=0.1")):
    w, cov, ex = window(names, thr)
    print(f"\n## exact interval arithmetic, {lab}: covered-and-not-excluded windows (g)")
    for a, b in w: print(f"   {g(a):.4e} .. {g(b):.4e} g   (log10 Msun {a:.3f} .. {b:.3f})")
    # merged view: also include uncovered gaps above the evaporation floor
    fl = np.log10(Mfl/(Ms*1e3)); lo_, hi_ = fl, 10
    allcov = union(cov); gaps = subtract([(lo_, hi_)], allcov)
    merged = union(w+gaps)
    print(f"   merged with uncovered gaps (floor {Mfl:.3e} g to 1e10 Msun):")
    for a, b in merged: print(f"   {g(a):.4e} .. {g(b):.4e} g")
    if thr == 0.0:
        print("   uncovered gaps (no curve):", "; ".join(f"{g(a):.3e}..{g(b):.3e}" for a, b in gaps))
        w1 = w
print("\n## Record: f=1 5.052e17..9.739e21 g (grid 0.005 dex = 1.2%); covered windows 5.052e17-9.966e17 and 2.503e19-9.739e21; f=0.1 2.418e17..5.111e22; gaps 1.732e14-3.115e14, 1.008e18-2.475e19, 3.416e41-1.988e43")

print("\n## edge-setting curves: where each curve crosses f=1 near the lower and upper edges")
for n in ("Xrayevap","HSC"):
    iv = excluded(*curves[n], 0.0)
    print(f"  {n}: excluded intervals (g): " + "; ".join(f"{g(a):.4e}..{g(b):.4e}" for a, b in iv))

print("\n## leave-one-family-out (covered-and-allowed windows, f=1); record: no-evap -> only 2.5e19-9.7e21; no-lensing -> 5.1e17-1.0e18 + 6.4e30-7.0e30; no GW/accretion unchanged; no dynamical adds 2.94e40-3.12e40")
fam = dict(evaporation=names[:15], lensing=names[15:25], accretion=names[25:31], dynamical=names[31:34], GW=names[34:])
for k, v in fam.items():
    w, *_ = window([n for n in names if n not in v], 0.0)
    print(f"  without {k:12s}: " + "; ".join(f"{g(a):.3e}..{g(b):.3e}" for a, b in w))

print("\n## f_max at selected masses: min over covering curves, point evaluation (np.interp on log-log)  [record: 1e16 g 2.85e-6; 1e17 1.23e-3; 1e22 0.976; 1e24 5.91e-3; 1e26 2.92e-3; 1e33 4.13e-3; 1e34 6.51e-3; 1e36 3.84e-7; 1e38 3.48e-3; 1e40 0.103]")
for Mg in (1e16, 1e17, 1e22, 1e24, 1e26, 1e28, 1e30, 1e33, 1e34, 1e36, 1e38, 1e40):
    lm = np.log10(Mg/(Ms*1e3)); best, who = None, None
    for n in names:
        x, y = curves[n]
        if x[0] <= lm <= x[-1]:
            v = np.interp(lm, x, y)
            if best is None or v < best: best, who = v, n
    print(f"  {Mg:.0e} g: f_max = {10**best:.3e}  ({who})")

print("\n## Evaporation-table discrepancy probe: repository's own Evaporation.txt vs min of its 12 listed members")
mem = ["EGRB","511keV","CMBevap","EDGESevap-Mittal2021","Voyager","INTEGRAL","LeoTevap","SuperK","Comptel","AMS","Xrayevap","LyaEvap-Khan2025"]
tx, ty = parse(get("Evaporation"))
for lm in (-17.0, -16.6, -16.4, -16.2, -16.0, -15.8, -15.6, -15.4):
    vals = {n: np.interp(lm, *curves[n]) for n in mem if curves[n][0][0] <= lm <= curves[n][0][-1]}
    n_ = min(vals, key=vals.get)
    print(f"  log10 M/Msun = {lm:6.2f}: members' min f = {10**vals[n_]:.3e} ({n_}); table f = {10**np.interp(lm, tx, ty):.3e}")
