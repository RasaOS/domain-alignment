"""Validator's independent reproduction of DM-13 (mass-size-plane). Differences of route: CODATA-2018 constants typed
as literals (not scipy.constants); crossings found by brentq in log M of a difference of logs, with the closed forms
derived on paper in the comments; the Planck-mass ground truth is the ratio test l_P = sqrt(hbar G/c^3); AUC by
rank-sum (scipy.stats.rankdata / Mann-Whitney U), best threshold by a sort + cumulative-sum scan; SPARC parsed
independently. Run: python3 calculations/mass-size-plane/validate-mass-size-plane.py"""
import io, re, zipfile, subprocess, hashlib, platform
import numpy as np, scipy
from scipy.optimize import brentq
from scipy.stats import rankdata

print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
c = 299792458.0; Gn = 6.67430e-11; hb = 1.054571817e-34      # CODATA 2018 literals
mP = np.sqrt(hb*c/Gn); lP = np.sqrt(hb*Gn/c**3)
print("## 1 ground truth (refresh-rate-ladder: l_P = 1.616255e-35, m_P = 2.1764e-08, crossing m_P/sqrt2 = 1.5390e-08)")
print(f"  m_P = {mP:.4e} kg, l_P = {lP:.6e} m; hbar/(m_P c)/l_P = {hb/(mP*c)/lP:.12f}; 2 G m_P/c^2 / l_P = {2*Gn*mP/c**2/lP:.12f}")
lrs = lambda lm: np.log10(2*Gn*10**lm/c**2); lq = lambda lm: np.log10(hb/(10**lm*c))
Mqb = 10**brentq(lambda lm: lrs(lm)-lq(lm), -20, 5, xtol=1e-15)
print(f"  brentq quantum x BH: M = {Mqb:.6e} kg; m_P/sqrt2 = {mP/np.sqrt(2):.6e}; rel diff {abs(Mqb/(mP/np.sqrt(2))-1):.1e}")
for a0 in (1.20e-10, 1.1603e-10):
    la = lambda lm: 0.5*np.log10(Gn*10**lm/a0)
    Mab = 10**brentq(lambda lm: lrs(lm)-la(lm), 30, 70, xtol=1e-15)     # 2GM/c^2 = sqrt(GM/a0) -> M = c^4/(4 G a0)
    Maq = 10**brentq(lambda lm: lq(lm)-la(lm), -40, -10, xtol=1e-15)    # hbar/(Mc) = sqrt(GM/a0) -> M^3 = hbar^2 a0/(c^2 G)
    print(f"  a0 = {a0:.4e}: a0xBH M = {Mab:.4e} kg, r = {2*Gn*Mab/c**2:.4e} m; a0xquantum M = {Maq:.4e} kg, r = {hb/(Maq*c):.4e} m")
    print(f"      closed-form check: c^4/(4Ga0) = {c**4/(4*Gn*a0):.4e}, (hb^2 a0/(c^2 G))^(1/3) = {(hb**2*a0/(c**2*Gn))**(1/3):.4e}")
Mpc = 3.0856775814913673e22
a0 = 1.20e-10
rs = c**2/(2*a0)
print("  a0 x BH r_s in units of c/H0:", ", ".join(f"H0={H}: {rs/(c/(H*1e3/Mpc)):.3f}" for H in (67, 70, 73)), "  (record 2.712 / 2.834 / 2.955)")
print(f"  a0 = cH0/2pi at H0=70 -> r_s/(c/H0) = {c**2/(2*(c*70e3/Mpc/(2*np.pi)))/(c/(70e3/Mpc)):.6f}  (pi = {np.pi:.6f})")

print("\n## 3 system table spot check (g = GM/R^2, g/a0), fetched-free: Earth, Sun from standard values; record: Earth 8.18e10, Sun 2.28e12")
for nm, M, Rr in [("Earth", 5.9722e24, 6.371e6), ("Sun", 1.98847e30, 6.957e8)]:
    print(f"  {nm}: g/a0 = {Gn*M/Rr**2/a0:.3e}")
Mp, Rp = 1.67262192e-27, 8.414e-16
print(f"  proton R/lambda_C with lambda_C = hbar/(m c): {Rp/(hb/(Mp*c)):.3f} (record 4.001)")

print("\n## 4 SPARC separator, rank-sum AUC")
B = "https://astroweb.case.edu/SPARC/"
def get(n):
    b = subprocess.run(["curl", "-sfL", "-m", "120", B+n], capture_output=True, check=True).stdout
    print(f"  {B+n} bytes={len(b)} sha256={hashlib.sha256(b).hexdigest()}"); return b
zb = get("Rotmod_LTG.zip"); tb = get("SPARC_Lelli2016c.mrt").decode("latin-1")
meta = {}
for ln in tb.splitlines():
    t = ln.split()
    if len(t) == 19 and re.fullmatch(r"\d+", t[1]) and re.fullmatch(r"\d", t[-2]): meta[t[0]] = (float(t[5]), int(t[-2]))
KPC = 3.0856775814913673e19; Ms = 1.98847e30
rows = []
for n in zipfile.ZipFile(io.BytesIO(zb)).namelist():
    if not n.endswith("_rotmod.dat"): continue
    nm = n.split("/")[-1][:-11]; inc, Q = meta[nm]
    if Q > 2 or inc < 30: continue
    a = np.array([l.split() for l in zipfile.ZipFile(io.BytesIO(zb)).read(n).decode().splitlines() if l.strip() and not l.startswith("#")], float)
    R, Vo, eV, Vg, Vd, Vb = a[:, :6].T
    v2 = Vg*np.abs(Vg)+0.5*Vd*np.abs(Vd)+0.7*Vb*np.abs(Vb)
    m = (R > 0) & (Vo > 0) & (eV/Vo <= 0.1) & (v2 > 0)
    if not m.any(): continue
    gb = v2[m]*1e6/(R[m]*KPC); Mb = gb*(R[m]*KPC)**2/Gn/Ms
    rows.append(np.column_stack([gb, R[m], Mb, (Vo[m]**2)/v2[m], np.full(m.sum(), Mb[-1])]))
X = np.vstack(rows); gbv, Rv, Mv, ratio, Mgal = X.T
lab = ratio > 2
print(f"  points {len(X)}, DM-dominated {lab.sum()}, baryon-dominated {(~lab).sum()} (record 2700 / 1736 / 964)")
def auc(s):
    r = rankdata(s); n1, n0 = lab.sum(), (~lab).sum()
    u = r[lab].sum()-n1*(n1+1)/2; a = u/(n1*n0); return max(a, 1-a)
def bestacc(s):
    o = np.argsort(s); l = lab[o]; n = len(l)
    # predict DM for s <= threshold: acc = (#DM in left + #bar in right)/n, scan all cut positions, also reversed sign
    left_dm = np.cumsum(l); left_n = np.arange(1, n+1); bar_total = (~l).sum(); bar_left = left_n-left_dm
    acc = (left_dm+(bar_total-bar_left))/n
    return max(acc.max(), 1-acc.min())
for nm_, s in [("g_bar", gbv), ("R", Rv), ("M_bar(<R)", Mv), ("galaxy M_bar", Mgal)]:
    print(f"  {nm_:>13}: AUC {auc(s):.3f}  best single-threshold accuracy {bestacc(s):.3f}")
print("  record: AUC 0.957 / 0.708 / 0.644 / 0.741; accuracy 0.896 / 0.676 / 0.643 / 0.706")
for f, rec in [(2, 0.849), (1.5, 0.899), (3, 0.674)]:
    l = ratio > f; p = gbv < 1.20e-10
    print(f"  fixed a0 line, label {f}: accuracy {np.mean(p == l):.3f} (record {rec}); DM below line {np.sum(p & l)} of {l.sum()}" + (f", baryon above {np.sum(~p & ~l)} of {(~l).sum()}" if f == 2 else ""))
