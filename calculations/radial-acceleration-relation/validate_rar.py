"""Validator for DM-3 (baryonic-RAR ground truth part): independent fit of g_dagger and scatter on the same SPARC files.

Differences from rar_wave.py: own loader (MRT tokens taken from the row ends rather than by index from the left; zip read via unzip into a temp dir); fit by scipy.optimize.least_squares on log g_dagger AND by a
brute-force grid scan AND by a fit to binned medians; galaxy bootstrap for the uncertainty; cut variants.
Inputs: Upsilon_disk 0.5, Upsilon_bulge 0.7, Q<=2, i>=30 deg, eV/V<=10% (as the record states).
Scope: this checks the record's ground-truth section (g_dagger, scatter, counts). It does not
re-fit the wave model (NFW+soliton, per-galaxy M_h).
"""
import sys, os, glob, hashlib, subprocess, tempfile, platform, datetime
import numpy as np, scipy
from scipy.optimize import least_squares

BASE = "https://astroweb.case.edu/SPARC/"
KPC_M = 3.0856775814913673e19
CONV = 1e6/KPC_M      # (km/s)^2/kpc -> m/s^2
tmp = tempfile.mkdtemp()
def get(n):
    p = os.path.join(tmp, n); subprocess.run(["curl", "-sfL", "-m", "120", "-o", p, BASE+n], check=True)
    h = hashlib.sha256(open(p, "rb").read()).hexdigest(); print(f"  {BASE+n} sha256={h}"); return p, h

def rar(gb, gd): return gb/(1-np.exp(-np.sqrt(gb/gd)))

def collect(rot, mrt, qmax=2, imin=30.0, relerr=0.1, ud=0.5, ub=0.7):
    meta = {}
    for ln in open(mrt, encoding="latin-1").read().splitlines():
        t = ln.split()
        # the file's data rows do not sit on the documented byte columns (checked: Inc is at index 31, not 26-29),
        # so parse from the row ends: Inc = 6th token, Q = second-from-last token (last is the reference code)
        if len(t) == 19 and t[1].isdigit() and t[-2].isdigit():
            meta[t[0]] = (float(t[5]), int(t[-2]))
    gb, go, gid = [], [], []
    for f in sorted(glob.glob(os.path.join(rot, "*_rotmod.dat"))):
        name = os.path.basename(f)[:-11]
        if name not in meta: continue
        inc, Q = meta[name]
        if Q > qmax or inc < imin: continue
        d = np.loadtxt(f, comments="#")
        R, Vo, eV, Vg, Vd, Vb = d[:, 0], d[:, 1], d[:, 2], d[:, 3], d[:, 4], d[:, 5]
        m = (R > 0) & (Vo > 0) & (eV <= relerr*Vo)
        g2 = np.sign(Vg)*Vg**2 + ud*Vd*np.abs(Vd) + ub*Vb*np.abs(Vb)
        gb.append(g2[m]/R[m]*CONV); go.append(Vo[m]**2/R[m]*CONV); gid += [name]*int(m.sum())
    gb, go = np.concatenate(gb), np.concatenate(go); gid = np.array(gid)
    k = gb > 0
    return gb[k], go[k], gid[k], int(len(gb)-k.sum())

def fit_lsq(gb, go):
    r = lambda p: np.log10(go)-np.log10(rar(gb, 10**p[0]))
    s = least_squares(r, [-9.9]); return 10**s.x[0], s
def fit_grid(gb, go):
    g = np.linspace(-10.4, -9.4, 100001)
    c = [np.sum((np.log10(go)-np.log10(rar(gb, 10**x)))**2) for x in g[::50]]
    i = int(np.argmin(c))*50; gg = np.linspace(g[max(i-50, 0)], g[min(i+50, len(g)-1)], 2001)
    c2 = [np.sum((np.log10(go)-np.log10(rar(gb, 10**x)))**2) for x in gg]; return 10**gg[int(np.argmin(c2))]
def fit_binned(gb, go, nb=20):
    e = np.quantile(np.log10(gb), np.linspace(0, 1, nb+1)); ix = np.clip(np.digitize(np.log10(gb), e[1:-1]), 0, nb-1)
    xb = np.array([np.median(gb[ix == b]) for b in range(nb)]); yb = np.array([np.median(go[ix == b]) for b in range(nb)])
    s = least_squares(lambda p: np.log10(yb)-np.log10(rar(xb, 10**p[0])), [-9.9]); return 10**s.x[0], xb, yb

if __name__ == "__main__":
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "0.27.1"
    print("# calculations run capture - topic: radial-acceleration-relation (validator, independent fit)")
    print(f"# {datetime.date.today()} | corpus: v{ver} | crew/test-the-dark-sector-d0d1")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/radial-acceleration-relation/validate_rar.py   (needs curl + unzip)\n")
    print("## 0. data")
    z, hz = get("Rotmod_LTG.zip"); m, hm = get("SPARC_Lelli2016c.mrt")
    assert hz == "0a80cc90714828cc28b7dd57923576714d209f2490328c087c4a4ad607faf588" and hm == "5aa0501f6b0d881fa579030e315e7b5b6ef561a5bd3a07472f9929c7e5728243", "different data than the calculator's"
    print("  hashes equal the calculator's (same files)")
    rot = os.path.join(tmp, "rot"); subprocess.run(["unzip", "-q", "-o", z, "-d", rot], check=True)
    print("\n## 1. record cuts (Q<=2, i>=30, eV/V<=10%), Upsilon 0.5/0.7")
    gb, go, gid, drop = collect(rot, m)
    print(f"  galaxies = {len(set(gid))}, points = {len(gb)}, dropped g_bar<=0: {drop}   (calculator: 149, 2700; paper 153, 2693)")
    gl, s = fit_lsq(gb, go)
    res = np.log10(go)-np.log10(rar(gb, gl))
    mad = 1.4826*np.median(np.abs(res-np.median(res)))
    print(f"  least_squares g_dagger = {gl:.4e} m/s^2 ; rms = {res.std():.4f} dex (mean {res.mean():.4f}) ; MAD-sigma = {mad:.4f}   (calculator 1.1603e-10, 0.1327, 0.1159)")
    print(f"  grid-scan g_dagger     = {fit_grid(gb, go):.4e}")
    gbn, xb, yb = fit_binned(gb, go)
    print(f"  fit to 20 binned medians g_dagger = {gbn:.4e}")
    rng = np.random.default_rng(0); names = np.array(sorted(set(gid))); idx = {n: np.where(gid == n)[0] for n in names}
    bs = []
    for _ in range(400):
        pick = rng.choice(names, len(names)); ii = np.concatenate([idx[n] for n in pick]); bs.append(fit_lsq(gb[ii], go[ii])[0])
    print(f"  galaxy bootstrap (400): g_dagger = {np.mean(bs):.4e} +- {np.std(bs):.2e}")
    # numerical sanity: the least-squares cost is minimal at the found value
    c0 = np.sum(res**2); cs = [np.sum((np.log10(go)-np.log10(rar(gb, gl*f)))**2) for f in (0.97, 1.03)]
    print(f"  cost at g*0.97, g, g*1.03 = {cs[0]:.3f}, {c0:.3f}, {cs[1]:.3f}  (minimum check)")
    print("\n## 2. cut variants (to localise the 1.16 vs 1.20 gap; exploratory)")
    for lab, kw in [("Q<=2, i>=30, no velocity-error cut", dict(relerr=1e9)),
                    ("Q<=2, i>=30, eV/V<=10%", dict()),
                    ("Q<=2, no inclination cut", dict(imin=0)),
                    ("Q<=1, i>=30", dict(qmax=1)),
                    ("Q<=2, i>=30, eV/V<=5%", dict(relerr=0.05)),
                    ("Upsilon_disk 0.45 / bulge 0.65", dict(ud=0.45, ub=0.65)),
                    ("Upsilon_disk 0.55 / bulge 0.75", dict(ud=0.55, ub=0.75))]:
        a, b, g_, _ = collect(rot, m, **kw); r_ = np.log10(b)-np.log10(rar(a, fit_lsq(a, b)[0]))
        print(f"  {lab:38s} N_gal={len(set(g_)):3d} N={len(a):4d} g_dagger = {fit_lsq(a, b)[0]:.4e} rms = {r_.std():.4f}")
    print("\n## 3. check at calculator's g_dagger=1.20e-10 (paper): rms about that curve")
    r120 = np.log10(go)-np.log10(rar(gb, 1.20e-10)); print(f"  rms = {r120.std():.4f}, mean = {r120.mean():.4f}")
