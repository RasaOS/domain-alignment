"""DM-3: SPARC radial acceleration relation - (1) reproduce McGaugh+2016 baryonic RAR fit; (2) wave (soliton+NFW) model with one global m.
Data are downloaded at run time (not committed); URL + SHA-256 printed.
Run: python3 calculations/radial-acceleration-relation/rar_wave.py
"""
import os, sys, io, zipfile, hashlib, platform, datetime, subprocess
import numpy as np, scipy
from scipy.optimize import minimize_scalar
from scipy import constants as C

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "wave-dark-matter-core"))
import sp_soliton as sp     # exact S-P ground state (validated in topic wave-dark-matter-core)

BASE = "https://astroweb.case.edu/SPARC/"
KPC = 1e3*C.parsec
MSUN = 1.98841e30
G_SI = C.G
UPS_D, UPS_B = 0.5, 0.7          # McGaugh+2016 arXiv:1609.05917: Upsilon_disk=0.5, Upsilon_bulge=0.7 (3.6 micron)
KMS2_PER_KPC = 1e6/KPC          # (km/s)^2/kpc -> m/s^2


def fetch(name):
    b = subprocess.run(["curl", "-sfL", "-m", "120", BASE+name], capture_output=True, check=True).stdout   # curl: python's ssl store rejects the chain here
    print(f"  {BASE+name}  bytes={len(b)}  sha256={hashlib.sha256(b).hexdigest()}")
    return b


def load():
    zb = fetch("Rotmod_LTG.zip")
    tb = fetch("SPARC_Lelli2016c.mrt").decode("latin-1")
    meta = {}
    for ln in tb.splitlines():
        t = ln.split()
        if len(t) >= 18 and t[1].isdigit() and t[17].isdigit():      # columns: Galaxy T D e_D f_D Inc e_Inc L eL Reff SBeff Rdisk SBdisk MHI RHI Vflat eVflat Q Ref
            meta[t[0]] = dict(inc=float(t[5]), Q=int(t[17]))
    gal = {}
    z = zipfile.ZipFile(io.BytesIO(zb))
    for n in z.namelist():
        if not n.endswith("_rotmod.dat"): continue
        d = np.loadtxt(io.StringIO(z.read(n).decode()), comments="#")
        gal[n.replace("_rotmod.dat", "")] = d
    return gal, meta


def rar_fn(gbar, gd):
    return gbar/(1-np.exp(-np.sqrt(gbar/gd)))


def build(gal, meta, qmax=2, imin=30.0, relerr=0.1):
    out = {}
    for n, d in gal.items():
        if n not in meta: continue
        if meta[n]["Q"] > qmax or meta[n]["inc"] < imin: continue
        R, Vo, eV, Vg, Vd, Vb = [d[:, i] for i in range(6)]
        ok = (eV/np.maximum(Vo, 1e-9) <= relerr) & (Vo > 0) & (R > 0)
        if ok.sum() == 0: continue
        gb2 = Vg*np.abs(Vg)+UPS_D*Vd*np.abs(Vd)+UPS_B*Vb*np.abs(Vb)     # (km/s)^2 ; V_gas sign convention handled by |V|
        out[n] = dict(R=R[ok], Vo=Vo[ok], eV=eV[ok], gb2=gb2[ok])
    return out


# ---- wave model -------------------------------------------------------------
P = sp.profile_scalars(1.0)
XS, MUS, RHOS, XH = P["r"], P["mass_enc"], P["rho"], P["rh"]   # dimensionless soliton profile (rho0 = 1)
H0 = 70.0                                                          # km/s/Mpc, assumed
RHOCRIT = 3*(H0*1e3/(1e6*C.parsec))**2/(8*np.pi*G_SI)             # kg/m^3
CONC = 10.0                                                        # NFW concentration, fixed assumption
MUC = np.log(1+CONC)-CONC/(1+CONC)


def halo_mass_profile(r_kpc, logMh, m_eV):
    """Enclosed DM mass [Msun] at r [kpc]: soliton (r<r_eps) + NFW outside. Schive+2014 eq.7 (z=0): r_c = 1.6 m22^-1 (Mh/1e9)^-1/3 kpc."""
    Mh = 10**logMh
    m22 = m_eV/1e-22
    rc = 1.6/m22*(Mh/1e9)**(-1/3)                                   # kpc, half-density radius
    mk = m_eV*C.e/C.c**2
    L = rc*KPC/XH                                                   # m
    rho0 = C.hbar**2/(mk**2*4*np.pi*G_SI*L**4)                      # kg/m^3
    r200 = (3*Mh*MSUN/(4*np.pi*200*RHOCRIT))**(1/3)/KPC             # kpc
    rs = r200/CONC
    nfw_M = lambda r: Mh*(np.log(1+r/rs)-(r/rs)/(1+r/rs))/MUC
    nfw_rho = lambda r: Mh*MSUN/(4*np.pi*(rs*KPC)**3*MUC)/((r/rs)*(1+r/rs)**2)       # kg/m^3
    rr = XS*L/KPC                                                   # kpc grid of soliton
    rho_sol = rho0*RHOS
    msol = rho0*L**3*MUS/MSUN                                       # Msun (mass_enc already includes 4 pi)
    with np.errstate(divide="ignore", invalid="ignore"):
        cmp_ = rho_sol >= nfw_rho(np.maximum(rr, 1e-12))
    idx = np.where(cmp_)[0]
    if idx.size == 0:
        return nfw_M(r_kpc), None
    reps = rr[idx[-1]]
    Meps = np.interp(reps, rr, msol)
    M = np.where(r_kpc < reps, np.interp(r_kpc, rr, msol), Meps+nfw_M(r_kpc)-nfw_M(reps))
    return M, reps


def vmodel(g, logMh, m_eV):
    r = g["R"]
    Mdm, _ = halo_mass_profile(r, logMh, m_eV) if m_eV else (halo_nfw_only(r, logMh), None)
    vdm2 = 4.30091e-6*Mdm/r                                         # G in kpc (km/s)^2/Msun
    return np.sqrt(np.maximum(g["gb2"]+vdm2, 0))


def halo_nfw_only(r, logMh):
    Mh = 10**logMh
    r200 = (3*Mh*MSUN/(4*np.pi*200*RHOCRIT))**(1/3)/KPC
    rs = r200/CONC
    return Mh*(np.log(1+r/rs)-(r/rs)/(1+r/rs))/MUC


def fit_galaxy(g, m_eV, grid=np.arange(7.0, 14.01, 0.05)):
    best = (np.inf, None)
    for lm in grid:
        v = vmodel(g, lm, m_eV)
        chi = np.sum(((g["Vo"]-v)/g["eV"])**2)
        if chi < best[0]: best = (chi, lm)
    return best


def header():
    print("# calculations run capture - topic: radial-acceleration-relation")
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "?"
    print(f"# {datetime.date.today()} | corpus: v{ver} | {br}")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/radial-acceleration-relation/rar_wave.py")
    print()


if __name__ == "__main__":
    header()
    print("## 0. data (downloaded at run time, not committed)")
    gal, meta = load()
    print(f"  rotmod files = {len(gal)}; table rows = {len(meta)}")
    S = build(gal, meta)
    npts = sum(len(g["R"]) for g in S.values())
    print(f"\n## 1. GROUND TRUTH: McGaugh+2016 baryonic RAR (Upsilon_disk={UPS_D}, Upsilon_bulge={UPS_B}; Q<=2, i>=30 deg, V error <=10%)")
    print(f"  galaxies = {len(S)} (paper 153), points = {npts} (paper 2693)")
    gb = np.concatenate([g["gb2"]/g["R"] for g in S.values()])*KMS2_PER_KPC
    go = np.concatenate([g["Vo"]**2/g["R"] for g in S.values()])*KMS2_PER_KPC
    ok = gb > 0
    gb, go = gb[ok], go[ok]
    f = lambda lg: np.sum((np.log10(go)-np.log10(rar_fn(gb, 10**lg)))**2)
    r = minimize_scalar(f, bounds=(-11.5, -9.0), method="bounded", options=dict(xatol=1e-8))
    gd = 10**r.x
    res = np.log10(go)-np.log10(rar_fn(gb, gd))
    print(f"  fitted g_dagger = {gd:.4e} m/s^2   (paper 1.20 +-0.02 (rand) +-0.24 (sys) e-10)")
    print(f"  rms scatter = {np.sqrt(np.mean(res**2)):.4f} dex (paper 0.13); mean resid = {res.mean():.4f}; MAD-sigma = {1.4826*np.median(np.abs(res-np.median(res))):.4f} (paper Gaussian width 0.11)")
    print(f"  (points with g_bar<=0 dropped: {int((~ok).sum())})")
    g_dag = 1.20e-10

    print("\n## 2. wave model: soliton (global m, Schive+2014 eq.7 core size from halo mass) + NFW (c=10 fixed), per-galaxy free: M_h (1 parameter/galaxy), Upsilon fixed")
    print(f"  soliton shape: exact S-P ground state of topic wave-dark-matter-core (x_h={XH:.6f}, rho0 r_c^4 m^2 constant); transition: soliton inside the last radius where rho_sol>=rho_NFW")
    rows = []
    allg = list(S.items())
    for m_eV in [None, 1e-23, 3e-23, 1e-22, 3e-22, 1e-21, 3e-21, 1e-20]:
        chi_tot = 0; ndof = 0; lres = []; lmh = []; rar_dev = []
        for n, g in allg:
            chi, lm = fit_galaxy(g, m_eV)
            chi_tot += chi; ndof += len(g["R"])
            v = vmodel(g, lm, m_eV)
            gmod = v**2/g["R"]*KMS2_PER_KPC; gbar_ = g["gb2"]/g["R"]*KMS2_PER_KPC; gobs = g["Vo"]**2/g["R"]*KMS2_PER_KPC
            k = gbar_ > 0
            lres.append(np.log10(gobs[k]/gmod[k]))
            rar_dev.append(np.log10(gmod[k]/rar_fn(gbar_[k], g_dag)))
            lmh.append(lm)
        lres = np.concatenate(lres); rar_dev = np.concatenate(rar_dev); lmh = np.array(lmh)
        lab = "NFW only" if m_eV is None else f"m={m_eV:.0e} eV"
        rows.append((lab, chi_tot/ndof, np.sqrt(np.mean(lres**2)), np.sqrt(np.mean(rar_dev**2)), np.median(lmh), np.mean(lmh <= 7.0+1e-9), np.mean(lmh >= 14.0-1e-9)))
        print(f"  {lab:>14}: chi2/N = {rows[-1][1]:9.3f}  rms[log gobs/gmodel] = {rows[-1][2]:.4f} dex  rms[log gmodel/RAR(gbar)] = {rows[-1][3]:.4f} dex  median logMh = {rows[-1][4]:.2f}  frac at M_h grid floor {rows[-1][5]:.2f} / ceiling {rows[-1][6]:.2f}")
    print("\n  note: rms[log gobs/gmodel] is the per-galaxy fit residual (1 free parameter per galaxy); rms[log gmodel/RAR(gbar)] is the spread of the fitted model about the McGaugh RAR curve (g_dagger=1.20e-10).")
    # Mh vs baryon mass relation, best m
    print("\n## 3. fitted M_h vs baryonic mass (best-chi2 wave m)")
    bi = min(range(1, len(rows)), key=lambda i: rows[i][1])
    mbest = [None, 1e-23, 3e-23, 1e-22, 3e-22, 1e-21, 3e-21, 1e-20][bi]
    lmh = []; lmb = []
    for n, g in allg:
        chi, lm = fit_galaxy(g, mbest)
        k = np.argmax(g["R"])
        Mb = g["gb2"][k]*g["R"][k]/4.30091e-6
        lmh.append(lm); lmb.append(np.log10(max(Mb, 1)))
    cc = np.corrcoef(lmh, lmb)[0, 1]
    sl = np.polyfit(lmb, lmh, 1)
    print(f"  best global m = {mbest:.0e} eV: corr(log Mh, log Mbar(Rmax)) = {cc:.3f}; slope {sl[0]:.3f}; residual scatter of log Mh about the line = {np.std(np.array(lmh)-np.polyval(sl, lmb)):.3f} dex")
