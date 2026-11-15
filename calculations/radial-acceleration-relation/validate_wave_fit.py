"""Validator for DM-3 (objection 1): independent re-implementation of the soliton+NFW rotation-curve fit.

Independent of rar_wave.py / rar_controls.py in: data loading and cuts (validate_rar.py), soliton profile
(self-consistent-field eigensolve, validate_sp_scf.py in wave-dark-matter-core, not shooting), model code
written from the record's stated method, hand-typed CODATA constants, and the optimizer (per-galaxy
vectorized chi2 on the record's 0.05-dex M_h grid, then a bounded Brent refinement; the grid-only chi2 is
the like-for-like comparison, the refined chi2 shows the grid-resolution effect).
Model (record): NFW c fixed, M200 about rho_crit (H0 = 70), Mh free per galaxy on 7..14; soliton
r_c = 1.6 m22^-1 (Mh/1e9)^(-1/3) kpc (half-density radius, Schive+2014 Eq.7), soliton inside the last radius
where rho_sol >= rho_NFW, NFW (+ offset to the soliton mass) outside; profile cut where rho/rho_0 < 1e-8.
"""
import os, sys, platform, datetime, numpy as np, scipy
from scipy.optimize import minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "wave-dark-matter-core"))
import validate_rar as vr
import validate_sp_scf as scf

hbar, G, c_, eV, Msun, pc = 1.054571817e-34, 6.67430e-11, 299792458.0, 1.602176634e-19, 1.98841e30, 3.0856775814913673e16
KPC = 1e3*pc; GK = 4.30091e-6          # G in kpc (km/s)^2 / Msun
RHOC = 3*(70e3/(1e6*pc))**2/(8*np.pi*G)

# ---- soliton profile from the SCF solver, rescaled to rho(0) = 1 (A = 1 units: hbar = m = 4 pi G = 1)
P = scf.scf(1.0, 400.0, 8000)
r_, f_, m_ = P["r"], P["f"], P["m_enc"]
rho0 = f_[0]**2
rho_s = f_**2/rho0
x_s = r_*rho0**0.25
mu_s = m_*rho0**-0.25
keep = rho_s >= 1e-8
x_s, rho_s, mu_s = x_s[keep], rho_s[keep], mu_s[keep]
XH = float(np.interp(0.5, rho_s[::-1], x_s[::-1]))
print_profile = f"SCF soliton (A=1 units): x_h = {XH:.6f} (calculator 1.299271), M(<x_h)x_h = {np.interp(XH, x_s, mu_s)*XH:.5f} (7.957985), profile end x = {x_s[-1]:.2f}"

def nfw(Mh, c):
    r200 = (3*Mh*Msun/(4*np.pi*200*RHOC))**(1/3)/KPC; rs = r200/c; muc = np.log(1+c)-c/(1+c)
    M = lambda r: Mh*(np.log(1+r/rs)-(r/rs)/(1+r/rs))/muc
    rho = lambda r: Mh*Msun/(4*np.pi*(rs*KPC)**3*muc)/((r/rs)*(1+r/rs)**2)
    return M, rho

def halo_M(r, logMh, m_eV, c):
    Mh = 10**logMh; M, rho = nfw(Mh, c)
    if m_eV is None: return M(r)
    m22 = m_eV/1e-22; rc = 1.6/m22*(Mh/1e9)**(-1/3)            # kpc
    mk = m_eV*eV/c_**2; L = rc*KPC/XH
    r0 = hbar**2/(mk**2*4*np.pi*G*L**4)                          # kg/m^3
    rr = x_s*L/KPC; rhos = r0*rho_s; ms = r0*L**3*mu_s/Msun
    with np.errstate(divide="ignore", invalid="ignore"):
        ok = np.where(rhos >= rho(np.maximum(rr, 1e-12)))[0]
    if ok.size == 0: return M(r)
    re = rr[ok[-1]]; Me = np.interp(re, rr, ms)
    return np.where(r < re, np.interp(r, rr, ms), Me+M(r)-M(re))

def vmod(g, lm, m_eV, c):
    return np.sqrt(np.maximum(g["gb2"]+GK*halo_M(g["R"], lm, m_eV, c)/g["R"], 0))

def chi(g, lm, m_eV, c):
    return np.sum(((g["Vo"]-vmod(g, lm, m_eV, c))/g["eV"])**2)

GRID = np.round(np.linspace(7.0, 14.0, 141), 2)

def fit(g, m_eV, c, refine=False):
    ch = np.array([chi(g, l, m_eV, c) for l in GRID]); i = int(np.argmin(ch)); best = (ch[i], GRID[i])
    if refine:
        lo, hi = GRID[max(i-1, 0)], GRID[min(i+1, len(GRID)-1)]
        r = minimize_scalar(lambda l: chi(g, l, m_eV, c), bounds=(lo, hi), method="bounded", options=dict(xatol=1e-6))
        if r.fun < best[0]: best = (r.fun, r.x)
    return best

def stats(S, vfun, gd=1.20e-10):
    tot = n = 0; a = []; b = []
    for nm, g in S.items():
        v = vfun(nm, g); tot += np.sum(((g["Vo"]-v)/g["eV"])**2); n += len(g["R"])
        gm = v**2/g["R"]*vr.CONV; go = g["Vo"]**2/g["R"]*vr.CONV; gb = g["gb2"]/g["R"]*vr.CONV
        k = (gb > 0) & (gm > 0); a.append(np.log10(go[k]/gm[k])); b.append(np.log10(gm[k]/vr.rar(gb[k], gd)))
    a, b = np.concatenate(a), np.concatenate(b)
    return tot/n, np.sqrt(np.mean(a**2)), np.sqrt(np.mean(b**2))

def collect_S(rot, m):
    """per-galaxy dict with R, Vo, eV, gb2 [(km/s)^2] using the same cuts as validate_rar.collect, own implementation."""
    import glob
    meta = {}
    for ln in open(m, encoding="latin-1").read().splitlines():
        t = ln.split()
        if len(t) == 19 and t[1].isdigit() and t[-2].isdigit(): meta[t[0]] = (float(t[5]), int(t[-2]))
    S = {}
    for f in sorted(glob.glob(os.path.join(rot, "*_rotmod.dat"))):
        nm = os.path.basename(f)[:-11]
        if nm not in meta or meta[nm][1] > 2 or meta[nm][0] < 30: continue
        d = np.loadtxt(f, comments="#"); R, Vo, eV_, Vg, Vd, Vb = d[:, :6].T
        ok = (R > 0) & (Vo > 0) & (eV_ <= 0.1*Vo)
        if not ok.any(): continue
        S[nm] = dict(R=R[ok], Vo=Vo[ok], eV=eV_[ok], gb2=(np.sign(Vg)*Vg**2+0.5*Vd*np.abs(Vd)+0.7*Vb*np.abs(Vb))[ok])
    return S

if __name__ == "__main__":
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "0.27.1"
    print("# calculations run capture - topic: radial-acceleration-relation (validator, independent wave-model fit)")
    print(f"# {datetime.date.today()} | corpus: v{ver} | crew/test-the-dark-sector-d0d1")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/radial-acceleration-relation/validate_wave_fit.py   (needs curl + unzip, ~minutes)\n")
    z, hz = vr.get("Rotmod_LTG.zip"); mm, hm = vr.get("SPARC_Lelli2016c.mrt")
    assert hz == "0a80cc90714828cc28b7dd57923576714d209f2490328c087c4a4ad607faf588" and hm == "5aa0501f6b0d881fa579030e315e7b5b6ef561a5bd3a07472f9929c7e5728243"
    import subprocess, tempfile
    rot = os.path.join(vr.tmp, "rot"); subprocess.run(["unzip", "-q", "-o", z, "-d", rot], check=True)
    S = collect_S(rot, mm); print(f"galaxies = {len(S)}, points = {sum(len(g['R']) for g in S.values())} (calculator 149, 2700)")
    print(print_profile)
    print("\n## A. reference rows (record: baryons only 721.24 / 0.5145 / 0.5049; empirical RAR 58.98 / 0.1328 / 0)")
    r = stats(S, lambda n, g: np.sqrt(np.maximum(g["gb2"], 0))); print(f"  baryons only: chi2/N = {r[0]:.2f}  rms gobs/gmod = {r[1]:.4f}  rms gmod/RAR = {r[2]:.4f}")
    def rarv(n, g):
        gb = g["gb2"]/g["R"]*vr.CONV; return np.sqrt(np.maximum(vr.rar(np.maximum(gb, 1e-30), 1.20e-10)*g["R"]/vr.CONV, 0))
    r = stats(S, rarv); print(f"  empirical RAR 1.20e-10: chi2/N = {r[0]:.2f}  rms gobs/gmod = {r[1]:.4f}  rms gmod/RAR = {r[2]:.4f}")
    rec = {(10, None): (14.565, .0851, .1142), (10, 1e-22): (18.520, .1032, .1333), (10, 3e-22): (17.446, .1010, .1302), (10, 1e-21): (15.631, .0914, .1211), (10, 1e-20): (14.678, .0857, .1147),
           (5, None): (20.906, .0893, .1090), (5, 1e-22): (32.293, .1283, .1503), (5, 1e-20): (20.956, .0896, .1095),
           (15, None): (19.035, .0982, .1315), (15, 1e-22): (21.332, .1049, .1398), (15, 1e-20): (19.157, .0988, .1317)}
    print("\n## B. per-galaxy free M_h: grid-only chi2/N (like-for-like with the record) and refined (Brent) chi2/N")
    best10 = {}
    for c in (10, 5, 15):
        print(f"  c = {c}")
        res = {}
        for m_eV in ([None, 1e-22, 3e-22, 1e-21, 1e-20] if c == 10 else [None, 1e-22, 1e-20]):
            lm = {}
            def vf(n, g, m_eV=m_eV):
                chi_, l = fit(g, m_eV, c); lm[n] = l; return vmod(g, l, m_eV, c)
            r = stats(S, vf); res[m_eV] = r
            if c == 10: best10[m_eV] = dict(lm)
            def vf2(n, g, m_eV=m_eV): return vmod(g, fit(g, m_eV, c, refine=True)[1], m_eV, c)
            r2 = stats(S, vf2)
            R = rec[(c, m_eV)]; lab = "NFW only" if m_eV is None else f"m={m_eV:.0e}"
            print(f"    {lab:>9}: grid chi2/N = {r[0]:8.3f} (record {R[0]:.3f}, rel {r[0]/R[0]-1:+.1e}) rms gobs/gmod {r[1]:.4f} ({R[1]:.4f}) rms gmod/RAR {r[2]:.4f} ({R[2]:.4f}) | refined chi2/N = {r2[0]:.3f}", flush=True)
        order = sorted([k for k in res if k], key=lambda k: res[k][0])
        print(f"    ranking (best first): {[f'{k:.0e}' for k in order]}; any wave m beating NFW-only: {[f'{k:.0e}' for k in order if res[k][0] < res[None][0]]}")
    print("\n## C. controls (c = 10; record: NFW fixed 275.78/0.2314/0.1881, shuffled 441.72+-93.15/0.2882/0.2566; m=1e-22 fixed 331.72/0.2580/0.2212, shuffled 503.47+-97.07/0.3175/0.2890)")
    names = list(S)
    for m_eV in (None, 1e-22):
        lab = "NFW only" if m_eV is None else "m=1e-22"
        gridc = np.round(np.arange(8.0, 13.51, 0.1), 2)
        tot = [stats(S, lambda n, g, l=l: vmod(g, l, m_eV, 10))[0] for l in gridc]
        lb = gridc[int(np.argmin(tot))]; r = stats(S, lambda n, g: vmod(g, lb, m_eV, 10))
        print(f"  {lab:>8} fixed global M_h (best log M_h = {lb}): chi2/N = {r[0]:.2f}  {r[1]:.4f}  {r[2]:.4f}")
        vals = np.array([best10[m_eV][n] for n in names]); rng = np.random.default_rng(99); out = []
        for _ in range(20):
            d = dict(zip(names, rng.permutation(vals))); out.append(stats(S, lambda n, g, d=d: vmod(g, d[n], m_eV, 10)))
        out = np.array(out); print(f"  {lab:>8} shuffled best-fit M_h (20): chi2/N = {out[:,0].mean():.2f} +- {out[:,0].std():.2f}  {out[:,1].mean():.4f}  {out[:,2].mean():.4f} +- {out[:,2].std():.4f}", flush=True)
