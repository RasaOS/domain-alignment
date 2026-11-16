"""DM-13: the mass-size plane. Black-hole line r_s = 2GM/c^2, quantum line hbar/(Mc), acceleration line r = sqrt(GM/a0):
crossings, where real systems sit, and whether the a0 line separates dark-matter-dominated from baryon-dominated systems.
Parts: 1 ground truth (refresh-rate-ladder crossings), 2 line crossings (closed form + root-finding), 3 systems,
4 SPARC test of the a0 line as a separator (real rotation-curve points), 5 Hubble-scale comparison.
Fetched at run time (not committed): NASA fact sheets, SPARC. Typed literature inputs are marked TYPED and carry no fetch hash.
Run: python3 calculations/mass-size-plane/mass_size_plane.py   (needs network + curl)
"""
import os, io, re, zipfile, hashlib, platform, datetime, subprocess
import numpy as np, scipy
from scipy import constants as C
from scipy.optimize import brentq

G, c, hbar = C.G, C.c, C.hbar
MSUN, PC, KPC, MPC, AU = 1.98841e30, C.parsec, 1e3*C.parsec, 1e6*C.parsec, C.au
A0 = 1.2e-10          # McGaugh+2016 arXiv:1609.05917 (1.20e-10 m/s^2); the topic acceleration-threshold fits 1.1603e-10 on SPARC


def fetch(url):
    b = subprocess.run(["curl", "-sfL", "-m", "120", url], capture_output=True, check=True).stdout
    print(f"  {url}  bytes={len(b)}  sha256={hashlib.sha256(b).hexdigest()}")
    return b


# lines (SI)
r_bh = lambda M: 2*G*M/c**2
r_q = lambda M: hbar/(M*c)
r_a = lambda M, a0=A0: np.sqrt(G*M/a0)


def cross(f1, f2, lo=-45, hi=60):
    """mass (kg) where f1(M) = f2(M), by root finding in log10 M"""
    g = lambda lm: np.log10(f1(10**lm))-np.log10(f2(10**lm))
    xs = np.linspace(lo, hi, 4001); v = [g(x) for x in xs]
    roots = [brentq(g, xs[i], xs[i+1], xtol=1e-14) for i in range(len(xs)-1) if v[i]*v[i+1] < 0]
    return [10**r for r in roots]


def header():
    print("# calculations run capture - topic: mass-size-plane")
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "?"
    print(f"# {datetime.date.today()} | corpus: v{ver} | {br}")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/mass-size-plane/mass_size_plane.py")
    print()


def nasa(t, col):
    """t = text of the NASA Sun fact sheet, which lists Sun (col 0) and Earth (col 1) side by side"""
    out = {}
    for key, lab in (("M", "Mass (10<sup>24</sup> kg)"), ("R", "Volumetric mean radius (km)")):
        i = t.index(lab); tds = re.findall(r'<td[^>]*>\s*([^<\s][^<]*?)\s*</td>', t[i:i+400])
        out[key] = float(tds[col].replace(",", "").rstrip("."))
    return out["M"]*1e24, out["R"]*1e3


if __name__ == "__main__":
    header()
    # ---------------- 1. ground truth
    mP = np.sqrt(hbar*c/G); lP = np.sqrt(hbar*G/c**3)
    print("## 1. GROUND TRUTH: refresh-rate-ladder (run-2026-07-25.txt): at m_P, lambda_C = l_P and r_s = 2 l_P; lambda_C = r_s at m_P/sqrt2")
    print(f"  constants: scipy.constants G = {G:.5e}, hbar = {hbar:.6e} (ladder used CODATA-2018 G = 6.67430e-11, same)")
    print(f"  m_P = {mP:.4e} kg (ladder 2.1764e-08), l_P = {lP:.6e} m (ladder 1.616255e-35)")
    print(f"  hbar/(m_P c) / l_P = {r_q(mP)/lP:.12f};  r_s(m_P) / l_P = {r_bh(mP)/lP:.12f}")
    Mx = cross(r_bh, r_q)
    print(f"  root-found crossing r_s = hbar/(Mc): M = {Mx[0]:.6e} kg  vs m_P/sqrt2 = {mP/np.sqrt(2):.6e} kg (ladder 1.5390e-08); rel diff {abs(Mx[0]/(mP/np.sqrt(2))-1):.2e}; number of crossings found: {len(Mx)}")
    assert len(Mx) == 1 and abs(Mx[0]/(mP/np.sqrt(2))-1) < 1e-9 and abs(r_q(mP)/lP-1) < 1e-12 and abs(r_bh(mP)/lP-2) < 1e-12
    print("  ground truth PASSES (asserted: crossing to 1e-9, ratios to 1e-12)")

    # ---------------- 2. crossings
    print(f"\n## 2. crossings of the three lines (a0 = {A0:.3e} m/s^2; also a0 = c H0/2pi variants)")
    for a0, lab in ((A0, "a0 = 1.20e-10"), (1.1603e-10, "a0 = 1.1603e-10 (acceleration-threshold fit)")):
        ra = lambda M, a0=a0: r_a(M, a0)
        M_ab = cross(r_bh, ra); M_aq = cross(r_q, ra)
        print(f"  {lab}")
        print(f"    quantum x BH   : M = {Mx[0]:.4e} kg ({Mx[0]/MSUN:.3e} Msun), r = {r_bh(Mx[0]):.4e} m")
        print(f"    a0 x BH        : M = {M_ab[0]:.4e} kg ({M_ab[0]/MSUN:.3e} Msun), r = {r_bh(M_ab[0]):.4e} m = {r_bh(M_ab[0])/MPC:.4e} Mpc; closed form c^4/(4 G a0) = {c**4/(4*G*a0):.4e} kg (rel {abs(M_ab[0]/(c**4/(4*G*a0))-1):.1e}), r = c^2/(2 a0) = {c**2/(2*a0):.4e} m")
        print(f"    a0 x quantum   : M = {M_aq[0]:.4e} kg, r = {r_q(M_aq[0]):.4e} m; closed form (hbar^2 a0/(c^2 G))^(1/3) = {(hbar**2*a0/(c**2*G))**(1/3):.4e} kg (rel {abs(M_aq[0]/(hbar**2*a0/(c**2*G))**(1/3)-1):.1e})")
        print(f"    crossings found: a0xBH {len(M_ab)}, a0xquantum {len(M_aq)}; the three lines do not meet at one point (the three pair crossings are at different M)")
        if a0 == A0:
            Mab0, Maq0 = M_ab[0], M_aq[0]
    print(f"  ordering of the pair crossings in M: a0 x quantum {Maq0:.2e} kg < quantum x BH {Mx[0]:.2e} kg < a0 x BH {Mab0:.2e} kg: {Maq0 < Mx[0] < Mab0}")

    # ---------------- 5 (computed early, printed below with 5) Hubble-scale comparison
    # ---------------- 3. systems
    print("\n## 3. where real systems sit (mass M, size R; acceleration g = G M/R^2; R/r_s; R/lambda_C; R/r_a, r_a = sqrt(GM/a0))")
    print("  inputs: FETCHED (hash above) or TYPED = typed from the cited paper, not re-fetched in this run, order-of-magnitude trust only")
    print("  fetching NASA fact sheets and SPARC ...")
    sunpage = fetch("https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html").decode("latin-1")
    MS, RS = nasa(sunpage, 0); ME, RE = nasa(sunpage, 1)
    print(f"  NASA Sun fact sheet: Sun M = {MS:.4e} kg, R = {RS:.4e} m; Earth M = {ME:.4e} kg, R = {RE:.4e} m")
    zb = fetch("https://astroweb.case.edu/SPARC/Rotmod_LTG.zip"); tb = fetch("https://astroweb.case.edu/SPARC/SPARC_Lelli2016c.mrt").decode("latin-1")
    meta = {}
    for ln in tb.splitlines():
        t = ln.split()
        if len(t) == 19 and t[1].isdigit() and t[-2].isdigit():
            meta[t[0]] = dict(inc=float(t[5]), Q=int(t[-2]))
    z = zipfile.ZipFile(io.BytesIO(zb)); gal = {}
    for n in z.namelist():
        if n.endswith("_rotmod.dat"): gal[n[:-11]] = np.loadtxt(io.StringIO(z.read(n).decode()), comments="#")
    # SPARC galaxies by rule: Q<=2, i>=30, eV/V<=10% as in acceleration-threshold; M_bar(<R) at the last accepted point
    sp = {}
    for n, d in gal.items():
        if n not in meta or meta[n]["Q"] > 2 or meta[n]["inc"] < 30: continue
        R, Vo, eV, Vg, Vd, Vb = [d[:, i] for i in range(6)]
        ok = (R > 0) & (Vo > 0) & (eV <= 0.1*Vo)
        gb2 = np.sign(Vg)*Vg**2+0.5*Vd*np.abs(Vd)+0.7*Vb*np.abs(Vb); ok &= gb2 > 0
        if ok.sum() == 0: continue
        R, Vo, gb2 = R[ok], Vo[ok], gb2[ok]
        sp[n] = dict(R=R, Vo=Vo, gb2=gb2, Mb=gb2*R/4.30091e-6, gobs=Vo**2/R*1e6/KPC)
    last = {n: d["Mb"][-1] for n, d in sp.items()}
    order = sorted(last, key=last.get)
    pick = [order[0], order[len(order)//2], order[-1]]
    # TYPED systems: (name, M [kg], R [m], size meaning, source, expected: 'B' baryon-dominated / 'D' dark-matter-dominated / '-' n/a)
    S = [
        ("electron", C.m_e, r_q(C.m_e), "reduced Compton wavelength (point-like; on the quantum line by construction)", "scipy.constants CODATA", "-"),
        ("proton", C.m_p, 0.8414e-15, "rms charge radius, TYPED CODATA-2018 (Tiesinga+ 2021, RMP 93, 025010)", "-", "-"),
        ("208Pb nucleus", 207.9766525*C.atomic_mass, 5.5012e-15, "rms charge radius, TYPED (Angeli & Marinova 2013, ADNDT 99, 69)", "-", "-"),
        ("Earth", ME, RE, "volumetric mean radius, FETCHED NASA Sun fact sheet", "-", "B"),
        ("Sun", MS, RS, "volumetric mean radius, FETCHED NASA Sun fact sheet", "-", "B"),
        ("white dwarf (Sirius B)", 1.018*MSUN, 0.0084*6.957e8, "TYPED Bond+2017 ApJ 840, 70: M 1.018 Msun, R 0.0084 Rsun", "-", "B"),
        ("neutron star (PSR J0030+0451)", 1.44*MSUN, 13.02e3, "TYPED Miller+2019 ApJL 887, L24 (NICER): M 1.44 Msun, R 13.02 km", "-", "B"),
        ("globular cluster (47 Tuc)", 9.0e5*MSUN, 6.3*PC, "TYPED order of magnitude: M ~ 9e5 Msun, r_h ~ 6 pc (Baumgardt & Hilker 2018 MNRAS 478, 1520)", "-", "B"),
        ("Milky Way at the Sun", 6e10*MSUN, 8.2*KPC, "TYPED order of magnitude: M_bar ~ 6e10 Msun, R_0 ~ 8.2 kpc (Bland-Hawthorn & Gerhard 2016 ARA&A 54, 529)", "-", "?"),
        ("galaxy cluster (Coma baryons)", 1.5e14*MSUN, 2.0*MPC, "TYPED order of magnitude: M_bar ~ 1.5e14 Msun within ~2 Mpc (Lokas & Mamon 2003 MNRAS 343, 401; gas fraction ~ 0.1)", "-", "D"),
        ("Sgr A*", 4.1e6*MSUN, None, "on the BH line by definition (GRAVITY 2019 A&A 625, L10: 4.1e6 Msun, TYPED)", "-", "-"),
        ("M87*", 6.5e9*MSUN, None, "on the BH line by definition (EHT 2019 ApJL 875, L1: 6.5e9 Msun, TYPED)", "-", "-"),
    ]
    for n in pick:
        d = sp[n]
        S.append((f"SPARC {n} at last point", d["Mb"][-1]*MSUN, d["R"][-1]*KPC, "FETCHED SPARC: M_bar(<R) (Upsilon 0.5/0.7), R of the last accepted point; "+{order[0]: "smallest", order[len(order)//2]: "median", order[-1]: "largest"}[n]+" M_bar of the sample", "-",
                  "D" if d["gobs"][-1] > 2*(d["gb2"][-1]/d["R"][-1]*1e6/KPC) else "B"))
    print(f"  {'system':<36}{'M [kg]':>11}{'R [m]':>11}{'g [m/s2]':>11}{'g/a0':>10}{'R/r_s':>11}{'R/lam_C':>11}{'R/r_a':>9}  side of a0 line | expected")
    rows = []
    for nm, M, R, note, _, exp in S:
        if R is None:
            Rn = r_bh(M); tag = "BH line"
        else:
            Rn = R; tag = ""
        g = G*M/Rn**2
        side = "g > a0 (Newtonian side)" if g > A0 else "g < a0 (low-acceleration side)"
        rows.append((nm, M, Rn, g, exp))
        print(f"  {nm:<36}{M:11.3e}{Rn:11.3e}{g:11.3e}{g/A0:10.2e}{Rn/r_bh(M):11.3e}{Rn/r_q(M):11.3e}{Rn/r_a(M):9.2e}  {side}{' ['+tag+']' if tag else ''} | {exp}")
    print("  expected column: B = baryon-dominated, D = dark-matter-dominated, ? = contested/mixed, - = not applicable. For the SPARC rows it is computed from the data (D if V_obs^2/V_bar^2 > 2 at the last point), for the others it is a literature classification typed here.")
    print("  robustness: does a factor-3 error in M or in R (typed rows) change the side of the a0 line?")
    for nm, M, R, g, exp in rows:
        if exp in ("B", "D", "?"):
            # g ~ M/R^2: a factor 3 in M and in R moves g by up to 3*3^2 = 27
            gmin, gmax = g/27, g*27
            flips = (gmin < A0 < gmax)
            print(f"    {nm:<36} g/a0 = {g/A0:9.2e}; range under x3 in M and R = [{gmin/A0:.1e}, {gmax/A0:.1e}]  side could change: {flips}")

    # ---------------- 4. SPARC separator test
    print("\n## 4. does a variable separate dark-matter-dominated from baryon-dominated points? SPARC, every accepted point")
    print("  label: DM-dominated if V_obs^2 > 2 V_bar^2 (V_bar^2 = V_gas|V_gas| + 0.5 V_disk|V_disk| + 0.7 V_bul|V_bul|). AUC = P(score of a DM-dominated point > score of a baryon-dominated point), 0.5 = no separation, 1 = perfect, sign chosen so AUC >= 0.5")
    gb = np.concatenate([d["gb2"]/d["R"]*1e6/KPC for d in sp.values()]); go = np.concatenate([d["gobs"] for d in sp.values()])
    Rall = np.concatenate([d["R"] for d in sp.values()]); Mall = np.concatenate([d["Mb"] for d in sp.values()])
    gid = np.concatenate([[i]*len(d["R"]) for i, d in enumerate(sp.values())])
    Mgal = np.concatenate([[d["Mb"][-1]]*len(d["R"]) for d in sp.values()])
    lab = go > 2*gb
    print(f"  points {len(gb)}, DM-dominated {lab.sum()}, baryon-dominated {(~lab).sum()}")

    def auc(score):
        from scipy.stats import rankdata
        r = rankdata(score); n1 = lab.sum(); n0 = (~lab).sum()
        a = (r[lab].sum()-n1*(n1+1)/2)/(n1*n0)
        return max(a, 1-a)
    def best_acc(score):
        xs = np.sort(np.unique(score)); acc = 0; thr = None
        for t in xs[::max(1, len(xs)//400)]:
            pred = score < t; a1 = np.mean(pred == lab); a2 = np.mean((~pred) == lab)
            if max(a1, a2) > acc: acc, thr = max(a1, a2), t
        return acc, thr
    for nm, sc in (("g_bar", np.log10(gb)), ("R", np.log10(Rall)), ("M_bar(<R)", np.log10(Mall)), ("galaxy M_bar", np.log10(Mgal))):
        a = auc(sc); acc, thr = best_acc(sc)
        print(f"    {nm:>14}: AUC {a:.3f}; best single threshold accuracy {acc:.3f} (at {nm} = {10**thr:.3e})")
    pred = gb < A0
    print(f"    fixed a0 line (no fit): g_bar < {A0:.2e} predicts DM-dominated: accuracy {np.mean(pred == lab):.3f}; of {lab.sum()} DM-dominated points {np.sum(pred & lab)} below the line; of {(~lab).sum()} baryon-dominated {np.sum(~pred & ~lab)} above")
    for f in (1.5, 3.0):
        l2 = go > f*gb; print(f"    with label V_obs^2 > {f} V_bar^2: accuracy of the fixed a0 line {np.mean(pred == l2):.3f} ({l2.sum()} DM-dominated points)")

    # ---------------- 5. Hubble-scale comparison
    print("\n## 5. the a0 x black-hole crossing against the Hubble scale (this is a numerical comparison; a0 = c H0/2pi is the DM-9 coincidence)")
    for H0 in (67.0, 70.0, 73.0):
        H = H0*1e3/MPC
        a_h = c*H/(2*np.pi)
        M_h = c**3/(2*G*H)             # Schwarzschild mass of the Hubble radius c/H0: r_s = c/H
        M_ab = c**4/(4*G*A0); r_ab = c**2/(2*A0)
        print(f"  H0 = {H0:.0f}: c/H0 = {c/H:.4e} m; Hubble-radius black-hole mass c^3/(2 G H0) = {M_h:.3e} kg; a0 x BH mass {M_ab:.3e} kg (ratio {M_ab/M_h:.3f}); r_s there {r_ab:.3e} m = {r_ab/(c/H):.3f} c/H0; c H0/2pi = {a_h:.4e}, a0/that = {A0/a_h:.3f}")
    print("  closed form check: with a0 = c H0/(2 pi) the a0 x BH mass is pi times the Hubble-radius black-hole mass, r_s = pi c/H0.")
    H = 70e3/MPC; a_h = c*H/(2*np.pi)
    print(f"  at H0 = 70 with a0 = c H0/2pi exactly: M_ab/M_h = {(c**4/(4*G*a_h))/(c**3/(2*G*H)):.6f} (pi = {np.pi:.6f})")
