"""DM-9: is the SPARC mass discrepancy set by acceleration (g_bar), not radius or mass?
Parts: 0 data, 1 ground truth (baryonic RAR), 2 ordering variable (binned scatter, conditional residual,
2-D binning, per-galaxy crossing dispersion), 3 sharpness, 4 per-galaxy a0 (Rodrigues-style) vs pooled,
5 g_dagger vs c H0 / 2 pi at H0 = 67, 70, 73.
Data downloaded at run time (curl; python's ssl store rejects the server chain), not committed; URL + SHA-256 printed.
Run: python3 calculations/acceleration-threshold/acceleration_threshold.py   (needs network + curl)
"""
import os, io, zipfile, hashlib, platform, datetime, subprocess
import numpy as np, scipy
from scipy import constants as C
from scipy.optimize import least_squares, minimize_scalar
from scipy.stats import spearmanr, chi2 as chi2dist

BASE = "https://astroweb.case.edu/SPARC/"
KPC = 1e3*C.parsec
KMS2_PER_KPC = 1e6/KPC            # (km/s)^2/kpc -> m/s^2
G_KPC = 4.30091e-6                # kpc (km/s)^2 / Msun
UPS_D, UPS_B = 0.5, 0.7           # McGaugh+2016 arXiv:1609.05917, 3.6 micron
RNG = np.random.default_rng(20261116)
NBOOT = 300


def fetch(name):
    b = subprocess.run(["curl", "-sfL", "-m", "120", BASE+name], capture_output=True, check=True).stdout
    print(f"  {BASE+name}  bytes={len(b)}  sha256={hashlib.sha256(b).hexdigest()}")
    return b


def load():
    zb = fetch("Rotmod_LTG.zip")
    tb = fetch("SPARC_Lelli2016c.mrt").decode("latin-1")
    meta = {}
    for ln in tb.splitlines():
        t = ln.split()
        # rows do not sit on the documented byte columns: parse from the row ends (19 tokens, Q second from last)
        if len(t) == 19 and t[1].isdigit() and t[-2].isdigit():
            meta[t[0]] = dict(inc=float(t[5]), Rdisk=float(t[11]), Q=int(t[-2]))
    gal = {}
    z = zipfile.ZipFile(io.BytesIO(zb))
    for n in z.namelist():
        if n.endswith("_rotmod.dat"):
            gal[n[:-11]] = np.loadtxt(io.StringIO(z.read(n).decode()), comments="#")
    return gal, meta


def build(gal, meta, qmax=2, imin=30.0, relerr=0.1, ud=UPS_D, ub=UPS_B):
    """per-galaxy dict of arrays; g in m/s^2, R kpc, Menc in Msun (= gbar R^2 / G)"""
    out = {}
    for n, d in gal.items():
        if n not in meta or meta[n]["Q"] > qmax or meta[n]["inc"] < imin:
            continue
        R, Vo, eV, Vg, Vd, Vb = [d[:, i] for i in range(6)]
        ok = (R > 0) & (Vo > 0) & (eV <= relerr*Vo)
        gb2 = np.sign(Vg)*Vg**2 + ud*Vd*np.abs(Vd) + ub*Vb*np.abs(Vb)
        ok &= gb2 > 0
        if ok.sum() == 0:
            continue
        R, Vo, eV, gb2 = R[ok], Vo[ok], eV[ok], gb2[ok]
        out[n] = dict(R=R, gb=gb2/R*KMS2_PER_KPC, go=Vo**2/R*KMS2_PER_KPC,
                      slog=2*eV/Vo/np.log(10), Menc=gb2*R/G_KPC, Rdisk=meta[n]["Rdisk"])
    return out


def rar(gb, gd, beta=0.5):
    return gb/(1-np.exp(-(gb/gd)**beta))


def stack(S, names=None):
    names = list(S) if names is None else names
    cat = lambda k: np.concatenate([S[n][k] for n in names])
    gid = np.concatenate([[i]*len(S[n]["R"]) for i, n in enumerate(names)])
    return dict(gb=cat("gb"), go=cat("go"), R=cat("R"), Menc=cat("Menc"), slog=cat("slog"),
                Rdisk=np.concatenate([[S[n]["Rdisk"]]*len(S[n]["R"]) for n in names]), gid=gid,
                Mtot=np.concatenate([[S[n]["Menc"][-1]]*len(S[n]["R"]) for n in names]))   # Menc at last radius = galaxy label


def fit_gd(gb, go, beta=0.5):
    r = lambda p: np.log10(go)-np.log10(rar(gb, 10**p[0], beta))
    return 10**least_squares(r, [-9.9]).x[0]


def eqbin_r2(x, y, nb):
    """equal-count bins in x; returns (R^2, adjusted R^2, mean within-bin rms) of y"""
    e = np.quantile(x, np.linspace(0, 1, nb+1)); ix = np.clip(np.digitize(x, e[1:-1]), 0, nb-1)
    return cellstat(ix, y, nb)


def cellstat(ix, y, ncell):
    N = len(y); sst = np.sum((y-y.mean())**2); ssw = 0.0; k = 0
    for c in np.unique(ix):
        s = y[ix == c]; ssw += np.sum((s-s.mean())**2); k += 1
    r2 = 1-ssw/sst
    adj = 1-(ssw/(N-k))/(sst/(N-1))
    return r2, adj, np.sqrt(ssw/N)


def boot_names(names):
    return [names[i] for i in RNG.integers(0, len(names), len(names))]


def header():
    print("# calculations run capture - topic: acceleration-threshold")
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "?"
    print(f"# {datetime.date.today()} | corpus: v{ver} | {br}")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/acceleration-threshold/acceleration_threshold.py")
    print()


def per_galaxy_fit(d, floor=0.0):
    """profile chi2 over log10 g_dagger grid for one galaxy; stat errors (+ optional per-point floor in dex)"""
    s2 = d["slog"]**2+floor**2
    x = np.log10(d["go"]); lg = np.linspace(-12.0, -8.0, 801)
    chi = np.array([np.sum((x-np.log10(rar(d["gb"], 10**g)))**2/s2) for g in lg])
    i = int(np.argmin(chi)); cmin = chi[i]
    inside = lg[chi <= cmin+1.0]
    lo = lg[0] if inside.min() <= lg[0]+1e-9 else inside.min()
    hi = lg[-1] if inside.max() >= lg[-1]-1e-9 else inside.max()
    edge = (inside.min() <= lg[0]+1e-9) or (inside.max() >= lg[-1]-1e-9)
    # refine minimum parabola-free: use grid value; sigma = half-width of dchi2<=1
    return lg[i], (hi-lo)/2, cmin, len(x), edge


def ml_common(mu, sg):
    """ML mean and intrinsic scatter of mu_i ~ N(m, sg_i^2 + s^2)"""
    def nll(p):
        m, ls = p; v = sg**2+np.exp(2*ls)
        return 0.5*np.sum((mu-m)**2/v+np.log(v))
    from scipy.optimize import minimize
    res = minimize(nll, [np.median(mu), np.log(0.1)], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-10, maxiter=4000))
    return res.x[0], np.exp(res.x[1])


if __name__ == "__main__":
    header()
    print("## 0. data (downloaded at run time, not committed)")
    gal, meta = load()
    print(f"  rotmod files = {len(gal)}; table rows = {len(meta)}")
    S = build(gal, meta)
    names = list(S)
    A = stack(S)
    N = len(A["gb"])
    print(f"  cuts: Q<=2, i>=30 deg, eV/V<=10%, g_bar>0; Upsilon_disk {UPS_D}, Upsilon_bulge {UPS_B}")

    # ---------------- 1. ground truth
    print("\n## 1. GROUND TRUTH: McGaugh+2016 baryonic RAR (paper: g_dagger 1.20 +-0.02 +-0.24 e-10, 0.13 dex, 153 gal / 2693 pts)")
    gd = fit_gd(A["gb"], A["go"])
    rms = np.sqrt(np.mean((np.log10(A["go"])-np.log10(rar(A["gb"], gd)))**2))
    print(f"  galaxies = {len(S)}, points = {N}")
    print(f"  pooled g_dagger = {gd:.4e} m/s^2; rms = {rms:.4f} dex")
    print("  (the prior battery's reproduction on the same data: g_dagger 1.1603e-10, rms 0.1327, 149 gal, 2700 pts)")
    GD = gd
    y = np.log10(A["go"]/A["gb"])             # discrepancy, log gobs/gbar
    res = np.log10(A["go"])-np.log10(rar(A["gb"], GD))   # RAR residual

    # ---------------- 2. ordering variable
    print("\n## 2. what orders the discrepancy y = log10(g_obs/g_bar)?")
    print("### 2a. equal-count binning: variance of y explained by bins of each variable (same bin number)")
    vars_ = {"g_bar": np.log10(A["gb"]), "R (kpc)": np.log10(A["R"]), "M_bar(<R)": np.log10(A["Menc"]),
             "R/R_disk": np.log10(A["R"]/A["Rdisk"]), "M_bar,galaxy (label)": np.log10(A["Mtot"])}
    for nb in (10, 20, 40):
        print(f"  nbins = {nb}")
        for k, x in vars_.items():
            r2, adj, w = eqbin_r2(x, y, nb)
            bs = []
            for _ in range(NBOOT):
                nm = boot_names(names); B = stack(S, nm)
                xb = {"g_bar": np.log10(B["gb"]), "R (kpc)": np.log10(B["R"]), "M_bar(<R)": np.log10(B["Menc"]),
                      "R/R_disk": np.log10(B["R"]/B["Rdisk"]), "M_bar,galaxy (label)": np.log10(B["Mtot"])}[k]
                bs.append(eqbin_r2(xb, np.log10(B["go"]/B["gb"]), nb)[1])
            print(f"    {k:>22}: R^2 = {r2:.4f}  adj R^2 = {adj:.4f} (galaxy-bootstrap sd {np.std(bs):.4f})  within-bin rms = {w:.4f} dex")
    print(f"  total sd of y = {y.std():.4f} dex")

    print("### 2b. RAR residual (about the pooled fit) vs R, M_bar: does anything remain once g_bar is fixed?")
    for k in ("R (kpc)", "M_bar(<R)", "R/R_disk", "M_bar,galaxy (label)"):
        x = vars_[k]
        rho = spearmanr(x, res)[0]
        sl = np.polyfit(x, res, 1)[0]
        bsl, brho = [], []
        for _ in range(NBOOT):
            nm = boot_names(names); B = stack(S, nm)
            xb = {"R (kpc)": np.log10(B["R"]), "M_bar(<R)": np.log10(B["Menc"]), "R/R_disk": np.log10(B["R"]/B["Rdisk"]),
                  "M_bar,galaxy (label)": np.log10(B["Mtot"])}[k]
            rb = np.log10(B["go"])-np.log10(rar(B["gb"], GD))
            bsl.append(np.polyfit(xb, rb, 1)[0]); brho.append(spearmanr(xb, rb)[0])
        print(f"    resid vs log {k:>22}: Spearman {rho:+.3f} (boot sd {np.std(brho):.3f}); OLS slope {sl:+.4f} dex/dex (boot sd {np.std(bsl):.4f})")
    # multi-linear residual model
    X = np.column_stack([np.ones(N), vars_["R (kpc)"], vars_["M_bar,galaxy (label)"]])
    coef, *_ = np.linalg.lstsq(X, res, rcond=None)
    print(f"    resid ~ a + b log R + c log M_bar,gal: b = {coef[1]:+.4f}, c = {coef[2]:+.4f}; rms {np.sqrt(np.mean((res-X@coef)**2)):.4f} vs {res.std():.4f} dex before")

    print("### 2c. 2-D cells: does a second variable add information beyond g_bar? (10 g_bar bins x tertiles of the second variable; permutation null within g_bar bins, 500 perms)")
    e = np.quantile(vars_["g_bar"], np.linspace(0, 1, 11)); gix = np.clip(np.digitize(vars_["g_bar"], e[1:-1]), 0, 9)
    base_r2, base_adj, _ = cellstat(gix, y, 10)
    print(f"    g_bar only (10 bins): R^2 {base_r2:.4f} adj {base_adj:.4f}")
    for k in ("R (kpc)", "M_bar(<R)", "M_bar,galaxy (label)"):
        x = vars_[k]; t = np.zeros(N, int)
        for b in range(10):
            m = gix == b
            q = np.quantile(x[m], [1/3, 2/3]); t[m] = np.digitize(x[m], q)
        r2, adj, _ = cellstat(gix*3+t, y, 30)
        nulls = []
        for _ in range(500):
            tt = t.copy()
            for b in range(10):
                m = np.where(gix == b)[0]; tt[m] = RNG.permutation(t[m])
            nulls.append(cellstat(gix*3+tt, y, 30)[1])
        nulls = np.array(nulls)
        print(f"    + {k:>22} tertiles: R^2 {r2:.4f} adj {adj:.4f}; gain in adj R^2 {adj-base_adj:+.4f}; permutation null {nulls.mean()-base_adj:+.4f} +- {nulls.std():.4f}; (points, not galaxies, are exchanged)")

    print("### 2d. per-galaxy crossing: radius at which g_obs/g_bar first reaches a ratio, dispersion across galaxies of each coordinate at the crossing")
    for ratio in (1.5, 2.0, 3.0):
        rows = []
        for n in names:
            d = S[n]; q = d["go"]/d["gb"]
            idx = np.where((q[:-1] < ratio) & (q[1:] >= ratio))[0]
            if len(idx) == 0 or q[0] >= ratio: continue
            i = idx[0]; f = (np.log10(ratio)-np.log10(q[i]))/(np.log10(q[i+1])-np.log10(q[i]))
            ip = lambda a: 10**(np.log10(a[i])+f*(np.log10(a[i+1])-np.log10(a[i])))
            rows.append([ip(d["gb"]), ip(d["R"]), ip(d["Menc"]), ip(d["R"])/d["Rdisk"], d["Menc"][-1]])
        rows = np.log10(np.array(rows))
        sd = rows.std(axis=0, ddof=1)
        bs = np.array([rows[RNG.integers(0, len(rows), len(rows))].std(axis=0, ddof=1) for _ in range(NBOOT)]).std(axis=0)
        print(f"    ratio {ratio}: {len(rows)} galaxies; sd(log10) at crossing: g_bar {sd[0]:.3f}+-{bs[0]:.3f}, R {sd[1]:.3f}+-{bs[1]:.3f}, M_bar(<R) {sd[2]:.3f}+-{bs[2]:.3f}, R/R_disk {sd[3]:.3f}+-{bs[3]:.3f}; mean log g_bar {rows[:,0].mean():.3f} ({10**rows[:,0].mean():.3e} m/s^2); galaxy M_bar spans sd {sd[4]:.3f}")

    # ---------------- 3. sharpness
    print("\n## 3. how sharp is the transition?")
    def rms_of(model): return np.sqrt(np.mean((np.log10(A["go"])-np.log10(model))**2))
    r = lambda p: np.log10(A["go"])-np.log10(rar(A["gb"], 10**p[0], p[1]))
    s = least_squares(r, [-9.9, 0.5]); gdb, beta = 10**s.x[0], s.x[1]
    bb = []
    for _ in range(NBOOT):
        B = stack(S, boot_names(names))
        rr = lambda p: np.log10(B["go"])-np.log10(rar(B["gb"], 10**p[0], p[1]))
        bb.append(least_squares(rr, [-9.9, 0.5]).x)
    bb = np.array(bb)
    print(f"  free-exponent RAR  g_obs = g_bar/(1-exp(-(g_bar/g_dag)^beta)): g_dag = {gdb:.4e}, beta = {beta:.3f} (boot sd {bb[:,1].std():.3f}; beta 0.5 = McGaugh form); rms {rms_of(rar(A['gb'], gdb, beta)):.4f} vs {rms:.4f} dex at beta 0.5")
    def broken(a):
        return np.where(A["gb"] > a, A["gb"], np.sqrt(a*A["gb"]))
    ra = minimize_scalar(lambda la: rms_of(broken(10**la)), bounds=(-11.5, -9), method="bounded")
    print(f"  sharp broken power law (g_obs = g_bar above a, sqrt(a g_bar) below; zero transition width): a = {10**ra.x:.4e}, rms {ra.fun:.4f} dex")
    print(f"  Newtonian (g_obs = g_bar) rms {rms_of(A['gb']):.4f}; deep-MOND-only sqrt(a g_bar) at best a: ", end="")
    rd = minimize_scalar(lambda la: rms_of(np.sqrt(10**la*A["gb"])), bounds=(-11.5, -9), method="bounded")
    print(f"a = {10**rd.x:.4e}, rms {rd.fun:.4f} dex")
    print("  binned medians (20 equal-count g_bar bins): g_bar, median log10(g_obs/g_bar), rms within bin, local slope of log g_obs vs log g_bar between neighbours")
    e = np.quantile(np.log10(A["gb"]), np.linspace(0, 1, 21)); ix = np.clip(np.digitize(np.log10(A["gb"]), e[1:-1]), 0, 19)
    xm = np.array([np.median(np.log10(A["gb"][ix == b])) for b in range(20)]); ym = np.array([np.median(np.log10(A["go"][ix == b])) for b in range(20)])
    sl = np.gradient(ym, xm)
    for b in range(20):
        print(f"    {10**xm[b]:.3e}  {ym[b]-xm[b]:+.3f}  {y[ix == b].std():.3f}  {sl[b]:.3f}")

    # ---------------- 4. per-galaxy a0
    print("\n## 4. one a0 or many? per-galaxy g_dagger fits (profile chi2, stat errors from V errors, Upsilon fixed) vs pooled")
    for floor in (0.0, 0.05):
        rows = []
        for n in names:
            d = S[n]
            if len(d["R"]) < 5: continue
            m, s_, c, npt, edge = per_galaxy_fit(d, floor)
            rows.append((n, m, s_, c, npt, edge, d["R"].max(), d["Menc"][-1], d["gb"].min(), d["gb"].max()))
        rows_all = rows
        ok = [r_ for r_ in rows if not r_[5]]                    # profile closes inside the grid on both sides
        mu = np.array([r_[1] for r_ in ok]); sg = np.maximum(np.array([r_[2] for r_ in ok]), 0.005)
        print(f"  per-point error floor {floor} dex: galaxies with >=5 points {len(rows_all)}; profile closed (g_dagger bounded both sides) {len(ok)}; unbounded {len(rows_all)-len(ok)}")
        wm = np.sum(mu/sg**2)/np.sum(1/sg**2)
        chi_c = np.sum(((mu-wm)/sg)**2); dof = len(mu)-1
        print(f"    weighted-mean log10 g_dagger = {wm:.3f} ({10**wm:.3e}); chi2 about common value = {chi_c:.1f} for {dof} dof (p = {chi2dist.sf(chi_c, dof):.2e})")
        m_ml, s_int = ml_common(mu, sg)
        print(f"    ML (common mean + intrinsic scatter): log10 g_dagger = {m_ml:.3f} ({10**m_ml:.3e}), intrinsic scatter {s_int:.3f} dex; median per-galaxy error {np.median(sg):.3f} dex; sd of fitted values {mu.std():.3f}")
        print(f"    chi2 of the points about the pooled RAR with per-galaxy errors: {np.sum([np.sum((np.log10(S[n]['go'])-np.log10(rar(S[n]['gb'], GD)))**2/(S[n]['slog']**2+floor**2)) for n in names]):.1f} for {N} points")
        if floor == 0.0:
            lm = np.array([np.log10(r_[7]) for r_ in ok]); lr = np.array([np.log10(r_[6]) for r_ in ok]); lg = np.array([np.log10(r_[8]) for r_ in ok])
            for lab, v in (("M_bar,gal", lm), ("R_max", lr), ("min g_bar", lg)):
                rho, p = spearmanr(v, mu)
                print(f"    per-galaxy log g_dagger vs log {lab}: Spearman {rho:+.3f} (p = {p:.2e}); OLS slope {np.polyfit(v, mu, 1)[0]:+.3f}")
            lo = [r_ for r_ in ok if np.log10(r_[8]) < -10.3]
            print(f"    subset whose data reach g_bar < 10^-10.3 (the regime that constrains g_dagger): {len(lo)} galaxies; "
                  f"mean {np.mean([r_[1] for r_ in lo]):.3f}, sd {np.std([r_[1] for r_ in lo]):.3f}, median error {np.median([r_[2] for r_ in lo]):.3f}")
            hi = [r_ for r_ in ok if np.log10(r_[8]) >= -10.3]
            print(f"    subset not reaching it: {len(hi)} galaxies; mean {np.mean([r_[1] for r_ in hi]):.3f}, sd {np.std([r_[1] for r_ in hi]):.3f}, median error {np.median([r_[2] for r_ in hi]):.3f}")

    print("  4b. null mocks: every galaxy has the SAME g_dagger (pooled value); real g_bar kept; g_obs regenerated with noise; same per-galaxy fit + ML. 20 mocks each.")
    def mock(sig_pt, sig_gal):
        out = []
        for _ in range(20):
            rows = []
            for n in names:
                d = S[n]
                if len(d["R"]) < 5: continue
                shift = RNG.normal(0, sig_gal)           # per-galaxy offset of log g_bar (stand-in for Upsilon / distance / inclination)
                lgo = np.log10(rar(d["gb"]*10**shift, GD))+ RNG.normal(0, sig_pt, len(d["R"]))
                dm = dict(d); dm["go"] = 10**lgo
                m, s_, c, npt, edge = per_galaxy_fit(dm, 0.0)
                rows.append((m, max(s_, 0.005), edge))
            mu = np.array([r_[0] for r_ in rows if not r_[2]]); sg = np.array([r_[1] for r_ in rows if not r_[2]])
            out.append(ml_common(mu, sg)[1])
        return np.mean(out), np.std(out)
    for sp_, sg_ in ((0.13, 0.0), (0.10, 0.10), (0.05, 0.15)):
        mn, sd = mock(sp_, sg_)
        print(f"    mock: point noise {sp_} dex, per-galaxy log g_bar offset sd {sg_} dex -> recovered intrinsic a0 scatter {mn:.3f} +- {sd:.3f} dex (real data: see 4 above)")

    # ---------------- 5. cH0/2pi
    print("\n## 5. g_dagger vs c H0 / (2 pi)")
    bsd = []
    for _ in range(NBOOT):
        B = stack(S, boot_names(names)); bsd.append(fit_gd(B["gb"], B["go"]))
    bsd = np.array(bsd)
    print(f"  pooled g_dagger = {GD:.4e}; galaxy-bootstrap sd {bsd.std():.3e} ({np.log10(bsd).std():.4f} dex)")
    s_up = []
    for ud, ub in ((0.45, 0.63), (0.55, 0.77)):
        B = stack(build(gal, meta, ud=ud, ub=ub)); s_up.append(fit_gd(B["gb"], B["go"]))
    print(f"  Upsilon -10% / +10% (disk and bulge together): g_dagger = {s_up[0]:.4e} / {s_up[1]:.4e}")
    for H0 in (67.0, 70.0, 73.0):
        a = C.c*H0*1e3/(1e6*C.parsec)/(2*np.pi)
        print(f"  H0 = {H0:.0f}: c H0/2pi = {a:.4e} m/s^2; g_dagger / (c H0/2pi) = {GD/a:.3f}; log10 offset = {np.log10(GD/a):+.3f} dex; "
              f"in bootstrap sd: {(GD-a)/bsd.std():+.2f}; Upsilon band covers it: {min(s_up) <= a <= max(s_up)}")
        print(f"          paper g_dagger 1.20e-10 / (c H0/2pi) = {1.20e-10/a:.3f}; a_0 = 1.2e-10 vs c H0/2pi: ratio {1.2e-10/a:.3f}")
    print("  note: g_dagger (McGaugh interpolating function) and Milgrom's a_0 are defined through different interpolating functions; the ratio is a comparison of two numbers, not a derivation.")
