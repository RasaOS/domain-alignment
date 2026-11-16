"""Validator's independent reproduction of DM-9 (acceleration-threshold). Written from the stated method, not from
acceleration_threshold.py. Differences of route: own parser (zip via python, table via regex), g_bar built in
SI from first principles (kpc->m, km/s->m/s), RAR fit by Nelder-Mead on a linear-space-free log chi2 (not least_squares),
FIXED-WIDTH log bins (not equal-count) for the ordering test, per-galaxy g_dagger by bounded scalar minimisation
with an analytic interpolation of the profile (not a grid), cH0/2pi by closed form with astropy-free constants.
Run: python3 calculations/acceleration-threshold/validate-acceleration-threshold.py"""
import io, re, zipfile, subprocess, hashlib, sys, platform, datetime
import numpy as np, scipy
from scipy.optimize import minimize, minimize_scalar

B = "https://astroweb.case.edu/SPARC/"
def get(n):
    b = subprocess.run(["curl", "-sfL", "-m", "120", B+n], capture_output=True, check=True).stdout
    print(f"  {B+n} bytes={len(b)} sha256={hashlib.sha256(b).hexdigest()}"); return b
print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
zb = get("Rotmod_LTG.zip"); tb = get("SPARC_Lelli2016c.mrt").decode("latin-1")
PC = 3.0856775814913673e16; KPC = 1e3*PC; KMS = 1e3
meta = {}
for ln in tb.splitlines():
    t = ln.split()
    if len(t) == 19 and re.fullmatch(r"\d+", t[1]) and re.fullmatch(r"\d", t[-2]):
        meta[t[0]] = (float(t[5]), int(t[-2]), float(t[11]))      # inc, Q, Rdisk
zf = zipfile.ZipFile(io.BytesIO(zb))
G = {}
for n in zf.namelist():
    if not n.endswith("_rotmod.dat"): continue
    nm = n.split("/")[-1][:-11]
    rows = [l.split() for l in zf.read(n).decode().splitlines() if l.strip() and not l.startswith("#")]
    a = np.array(rows, float)
    inc, Q, Rd = meta[nm]
    if Q > 2 or inc < 30: continue
    R, Vo, eV, Vg, Vd, Vb = a[:, :6].T
    gb2 = Vg*np.abs(Vg) + 0.5*Vd*np.abs(Vd) + 0.7*Vb*np.abs(Vb)      # (km/s)^2
    m = (R > 0) & (Vo > 0) & (eV/Vo <= 0.1) & (gb2 > 0)
    if not m.any(): continue
    Rm = R[m]*KPC
    G[nm] = dict(R=R[m], gb=gb2[m]*KMS**2/Rm, go=(Vo[m]*KMS)**2/Rm, s=2*eV[m]/Vo[m]/np.log(10), Rd=Rd)
names = sorted(G)
gb = np.concatenate([G[n]["gb"] for n in names]); go = np.concatenate([G[n]["go"] for n in names])
R = np.concatenate([G[n]["R"] for n in names]); gid = np.concatenate([[i]*len(G[n]["R"]) for i, n in enumerate(names)])
Rd = np.concatenate([[G[n]["Rd"]]*len(G[n]["R"]) for n in names])
Gn = 6.67430e-11; Msun = 1.98847e30
Mb = gb*(R*KPC)**2/Gn/Msun
y = np.log10(go/gb)
print(f"\n## 1 ground truth: galaxies {len(names)}, points {len(gb)}   (record: 149 / 2700; paper 153 / 2693)")
def model_y(lgd, g=gb): x = np.sqrt(g/10**lgd); return -np.log10(1-np.exp(-x))
chi = lambda p: np.sum((y-model_y(p[0]))**2)
r = minimize(chi, [-9.9], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-14))
gd = 10**r.x[0]; rms = np.sqrt(r.fun/len(y))
print(f"  g_dagger = {gd:.4e} m/s^2 (record 1.1603e-10); rms = {rms:.4f} dex (record 0.1327; paper 0.13)")
print("  paper g_dagger 1.20 +-0.24 (syst) e-10 -> inside band:", abs(gd-1.2e-10) < 0.24e-10)

print("\n## 2 ordering, FIXED-WIDTH log bins (0.25 dex), R^2 of y by bin means; record used equal-count bins (g_bar .765, R .092, M_bar(<R) .257)")
def r2(v, w=0.25):
    k = np.floor(np.log10(v)/w).astype(int); ss = 0.0
    for u in np.unique(k):
        s = k == u; ss += s.sum()*(y[s].mean()-y.mean())**2
    return ss/np.sum((y-y.mean())**2), len(np.unique(k))
for nm_, v in [("g_bar", gb), ("R", R), ("M_bar(<R)", Mb), ("R/R_disk", R/Rd)]:
    q, nb = r2(v); print(f"  {nm_:>10}: R^2 = {q:.4f}  ({nb} occupied bins)")
res = y-model_y(r.x[0])
print("  RAR residual vs log10 R and log10 M_bar(<R): OLS slope +- se, Pearson r")
for nm_, v in [("log R", np.log10(R)), ("log M_bar", np.log10(Mb))]:
    A = np.vstack([v-v.mean(), np.ones_like(v)]).T; co, *_ = np.linalg.lstsq(A, res, rcond=None)
    s = np.sqrt(np.sum((res-A@co)**2)/(len(v)-2)/np.sum((v-v.mean())**2))
    print(f"  {nm_:>10}: slope {co[0]:+.4f} +- {s:.4f} (point se; record gives galaxy-bootstrap se 0.013-0.017), r = {np.corrcoef(v,res)[0,1]:+.3f}")

print("\n## 3 free exponent: y = -log10(1-exp(-(g/gd)^beta)), Nelder-Mead; record beta 0.479 +-0.021, gd 1.272e-10, rms 0.1324")
def my(p, g=gb): return -np.log10(1-np.exp(-(g/10**p[0])**p[1]))
rf = minimize(lambda p: np.sum((y-my(p))**2), [-9.9, 0.5], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-14))
print(f"  gd = {10**rf.x[0]:.4e}, beta = {rf.x[1]:.4f}, rms = {np.sqrt(rf.fun/len(y)):.4f}")

print("\n## 4 per-galaxy g_dagger, bounded Brent per galaxy, >=5 pts, errors s from V errors; ML common mean + intrinsic scatter")
L, S = [], []
for n in names:
    d = G[n]
    if len(d["R"]) < 5: continue
    yy = np.log10(d["go"]/d["gb"])
    f = lambda p: np.sum(((yy+np.log10(1-np.exp(-np.sqrt(d["gb"]/10**p))))/d["s"])**2)
    o = minimize_scalar(f, bounds=(-12, -8), method="bounded", options=dict(xatol=1e-7))
    # 1-sigma from delta chi2=1 by curvature of profile
    h = 1e-3; c2 = (f(o.x+h)-2*o.fun+f(o.x-h))/h**2
    L.append(o.x); S.append(np.sqrt(2/c2) if c2 > 0 else np.nan)
L, S = np.array(L), np.array(S); ok = np.isfinite(S) & (S > 0)
L, S = L[ok], S[ok]
nll = lambda p: 0.5*np.sum(np.log(S**2+p[1]**2)+(L-p[0])**2/(S**2+p[1]**2))
ro = minimize(nll, [-10, 0.2], method="Nelder-Mead")
print(f"  galaxies = {len(L)} (record 132); ML mean g_dagger = {10**ro.x[0]:.3e} (record 1.08e-10); intrinsic scatter = {abs(ro.x[1]):.3f} dex (record 0.291); median err = {np.median(S):.3f} dex (record 0.020)")

print("\n## 5 c H0/(2 pi), closed form, c = 299792458 m/s, Mpc = 3.0856775814913673e22 m")
c = 299792458.0
for H0 in (67, 70, 73):
    a = c*H0*1e3/(3.0856775814913673e22)/(2*np.pi)
    print(f"  H0 = {H0}: c H0/2pi = {a:.4e}  ratio g_dagger/(cH0/2pi) = {gd/a:.3f}")
