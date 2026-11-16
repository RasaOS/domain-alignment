"""Does M_BH track a halo proxy more tightly than stellar mass? (DM-10)

Data downloaded at run time (not committed), URL + SHA-256 printed:
  * van den Bosch 2016 catalogue, VizieR J/ApJ/831/134/table2 (M_BH, sigma_e, L_K, R_e)
  * Marasco+2021 (arXiv:2105.10508) Table 1 parsed from the arXiv source (M_BH, M_halo, f_*)
Stages: (1) ground truth M-sigma slope, (2) vdB sample: sigma vs L_K vs sigma^2 R_e,
(3) Marasco 55: M_h vs M_*, (4) cross-match subset: sigma, L_K, M_h, M_* on common rows.
Scatter = rms residual (dex) of log M_BH about a straight-line fit; also ML intrinsic scatter.
"""
import hashlib, io, re, subprocess, sys, tarfile
import numpy as np
from scipy.optimize import minimize
from scipy.stats import spearmanr

VDB_URL = ("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJ/831/134/table2"
           "&-out.max=unlimited")
MAR_URL = "https://arxiv.org/e-print/2105.10508"
NBOOT = 2000
rng = np.random.default_rng(20261116)


def fetch(url):
    b = subprocess.run(["curl", "-sSL", "--max-time", "120", url], capture_output=True, check=True).stdout
    print(f"# fetched {url}\n#   bytes={len(b)} sha256={hashlib.sha256(b).hexdigest()}")
    return b


def load_vdb():
    txt = fetch(VDB_URL).decode()
    lines = [l for l in txt.splitlines() if l and not l.startswith("#")]
    hdr = lines[0].split("\t")
    rows = []
    for l in lines[3:]:
        c = l.split("\t")
        if len(c) < len(hdr):
            continue
        d = dict(zip(hdr, c))
        def f(k):
            try: return float(d[k])
            except ValueError: return np.nan
        rows.append(dict(name=d["Name"].strip(), flag=d["f_Name"].strip(), m=f("logBHMass"),
                         em=f("E_logBHMass"), s=f("logsigma"), lk=f("logLk"), re=f("logRe")))
    return rows


def load_marasco():
    b = fetch(MAR_URL)
    tf = tarfile.open(fileobj=io.BytesIO(b), mode="r:gz")
    tex = tf.extractfile("main.tex").read().decode()
    i = tex.index(r"\label{tab:data}")
    blk = tex[i:tex.index(r"\hline\hline", tex.index("Milky Way"))]
    out = []
    pm = r"\$(-?[\d.]+)\\pm([\d.]+)\$"
    for l in blk.splitlines():
        m = re.match(r"\s*([A-Za-z0-9\\, ]+?)\s*&\s*(-?[\d.]+)\s*&\s*" + pm + r"\s*&\s*" + pm + r"\s*&\s*" + pm + r"\s*&\s*[^&]+?\s*&\s*([^&]+?)\s*&", l)
        if not m:
            continue
        g = m.groups()
        name = re.sub(r"\\,|\s", "", g[0])
        mbh, emb, mh, emh, fs, efs = map(float, g[2:8])
        meth = re.sub(r"\$.*|\\\\.*|\s+", "", g[8])
        out.append(dict(name=name, mbh=mbh, emb=emb, mh=mh, emh=emh, ms=mh + fs,
                        ems=float(np.sqrt(max(efs**2 - emh**2, 0.0))), meth=meth))
    return out


def fit(x, y, ey, ex=None, x0=None):
    """ML line y=a+b(x-x0) with intrinsic scatter eps; returns dict (rms, a, b, eps, errs)."""
    x, y, ey = map(np.asarray, (x, y, ey))
    ex = np.zeros_like(x) if ex is None else np.asarray(ex)
    x0 = np.mean(x) if x0 is None else x0
    xc = x - x0
    b0, a0 = np.polyfit(xc, y, 1)

    def nll(p):
        a, b, le = p
        v = ey**2 + (b * ex)**2 + np.exp(2 * le)
        r = y - a - b * xc
        return 0.5 * np.sum(np.log(v) + r**2 / v)
    res = minimize(nll, [a0, b0, np.log(0.3)], method="Nelder-Mead",
                   options=dict(xatol=1e-6, fatol=1e-9, maxiter=4000))
    a, b, le = res.x
    rms = float(np.sqrt(np.mean((y - a - b * xc)**2)))
    return dict(a=a, b=b, eps=float(np.exp(le)), rms=rms, n=len(x))


def boot(x, y, ey, ex=None, nb=NBOOT):
    n = len(x); bs = []
    ex_ = np.zeros(n) if ex is None else np.asarray(ex)
    for _ in range(nb):
        k = rng.integers(0, n, n)
        bs.append(fit(np.asarray(x)[k], np.asarray(y)[k], np.asarray(ey)[k], ex_[k]))
    return bs


def ci(v):
    return np.percentile(v, [2.5, 97.5])


def compare(label, y, ey, preds, nb=NBOOT):
    """preds: dict name -> (x, ex). Print fit, rms, eps, slope, rank corr, and pairwise rms differences
    (paired bootstrap on the same rows)."""
    n = len(y); print(f"\n## {label}  (N={n}, common rows)")
    boots = {k: [] for k in preds}
    idx = [rng.integers(0, n, n) for _ in range(nb)]
    for k, (x, ex) in preds.items():
        x = np.asarray(x); ex = np.zeros(n) if ex is None else np.asarray(ex)
        f = fit(x, y, ey, ex)
        rho = spearmanr(x, y)[0]
        bs = [fit(x[i], np.asarray(y)[i], np.asarray(ey)[i], ex[i]) for i in idx]
        boots[k] = bs
        lo, hi = ci([b["rms"] for b in bs]); elo, ehi = ci([b["eps"] for b in bs]); slo, shi = ci([b["b"] for b in bs])
        print(f"  {k:<22s} slope={f['b']:.3f} [{slo:.2f},{shi:.2f}]  rms={f['rms']:.3f} dex [{lo:.3f},{hi:.3f}]  "
              f"eps={f['eps']:.3f} [{elo:.3f},{ehi:.3f}]  spearman={rho:.3f}")
    ks = list(preds)
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            d = np.array([a["rms"] - b["rms"] for a, b in zip(boots[ks[i]], boots[ks[j]])])
            lo, hi = ci(d); verdict = "A tighter" if hi < 0 else ("B tighter" if lo > 0 else "indistinguishable")
            print(f"  rms[{ks[i]}] - rms[{ks[j]}] = {np.mean(d):+.3f} dex  95% [{lo:+.3f},{hi:+.3f}]  -> {verdict} (A={ks[i]})")


def stage5(mar, vmap, com):
    """Response to challenge (R1 #16): common rows only, sigma matched; x-errors; M_BH source; halo-method split."""
    print("\n== STAGE 5 (r2): common rows only, sigma matched to the Marasco rows ==")
    y = np.array([a["mbh"] for a, b in com]); ey = np.array([a["emb"] for a, b in com])
    mh = np.array([a["mh"] for a, b in com]); ms = np.array([a["ms"] for a, b in com])
    emh = np.array([a["emh"] for a, b in com]); ems = np.array([a["ems"] for a, b in com])
    sg = np.array([b["s"] for a, b in com])
    compare("5a common 43, x-errors in ML eps", y, ey, {"M_halo": (mh, emh), "M_*": (ms, ems), "sigma": (sg, None)})
    yv = np.array([b["m"] for a, b in com]); eyv = np.array([b["em"] for a, b in com])
    compare("5b common 43, M_BH taken from vdB instead of Marasco", yv, eyv,
            {"M_halo": (mh, None), "M_*": (ms, None), "sigma": (sg, None)})
    meths = np.array([a["meth"] for a, b in com])
    print("halo-mass methods in common rows:", {m: int((meths == m).sum()) for m in sorted(set(meths))})
    for lab, sel in (("5c halo from dynamics (RC/Schw/X-ray; not GCs)", ~np.char.startswith(meths, "GCs")),
                     ("5d halo from globular clusters", np.char.startswith(meths, "GCs"))):
        if sel.sum() >= 10:
            compare(lab, y[sel], ey[sel], {"M_halo": (mh[sel], None), "M_*": (ms[sel], None), "sigma": (sg[sel], None)})
        else:
            print(lab, "N too small:", int(sel.sum()))
    # f_* and M_halo share M_*: partial relation check
    print("\ncorr(M_halo, M_*) on common rows (shared-information check): spearman=%.3f" % spearmanr(mh, ms)[0])


def main():
    print("== STAGE 0: data ==")
    vdb = load_vdb(); mar = load_marasco()
    print(f"vdB table2 rows parsed: {len(vdb)};  Marasco rows parsed: {len(mar)} (expect 55)")

    # ---------- STAGE 1: ground truth M-sigma ----------
    print("\n== STAGE 1: GROUND TRUTH M-sigma (pre-registered pass: slope in [3.5,5.5], eps in [0.2,0.7] dex) ==")
    ok = [r for r in vdb if r["flag"] == "" and r["m"] > 0 and r["em"] < 1.0 and np.isfinite(r["m"]) and np.isfinite(r["s"]) and np.isfinite(r["em"])]
    s = np.array([r["s"] for r in ok]); m = np.array([r["m"] for r in ok]); em = np.array([r["em"] for r in ok])
    x = s - np.log10(200.0)
    f = fit(x, m, em, x0=0.0)
    bs = boot(x, m, em, nb=500)
    blo, bhi = ci([b["b"] for b in bs])
    print(f"detections (unflagged, logM>0 i.e. not an upper limit, E_logM<1) with M_BH & sigma: N={len(ok)}")
    print(f"log M = {f['a']:.3f} + {f['b']:.3f} log(sigma/200)  eps={f['eps']:.3f} dex  rms={f['rms']:.3f}  slope 95% boot [{blo:.2f},{bhi:.2f}]")
    print("refs: Tremaine+2002 slope 4.02+-0.32; Kormendy&Ho 2013 4.38+-0.29 (ellipticals+classical bulges); vdB 2016 ~5.3 (full sample)")
    gt = 3.5 <= f["b"] <= 5.5 and 0.2 <= f["eps"] <= 0.7
    print(f"GROUND-TRUTH GATE: {'PASS' if gt else 'FAIL'}")
    if not gt:
        sys.exit(1)
    # ---------- STAGE 2: vdB sample, sigma vs L_K vs sigma^2 R_e ----------
    print("\n== STAGE 2: van den Bosch sample, stellar (L_K) vs dynamical (sigma, sigma^2 Re) proxies ==")
    full = [r for r in ok if np.isfinite(r["lk"]) and np.isfinite(r["re"])]
    y = np.array([r["m"] for r in full]); ey = np.array([r["em"] for r in full])
    sig = np.array([r["s"] for r in full]); lk = np.array([r["lk"] for r in full]); re_ = np.array([r["re"] for r in full])
    compare("vdB: sigma (v_c proxy) vs L_K (stellar-mass proxy) vs sigma^2 Re (dynamical-mass proxy)", y, ey,
            {"sigma": (sig, None), "L_K(stellar)": (lk, None), "sigma2*Re(dyn)": (2 * sig + re_, None)})

    # ---------- STAGE 3: Marasco 55, halo vs stellar ----------
    print("\n== STAGE 3: Marasco+2021 sample, halo mass vs stellar mass ==")
    y = np.array([r["mbh"] for r in mar]); ey = np.array([r["emb"] for r in mar])
    mh = np.array([r["mh"] for r in mar]); emh = np.array([r["emh"] for r in mar])
    ms = np.array([r["ms"] for r in mar]); ems = np.array([r["ems"] for r in mar])
    for tag, ex1, ex2 in (("x-errors ignored (rms is the measure)", None, None), ("x-errors included in ML eps", emh, ems)):
        compare("Marasco 55: M_halo vs M_* -- " + tag, y, ey, {"M_halo": (mh, ex1), "M_*": (ms, ex2)})
    # ---------- STAGE 4: common subset ----------
    print("\n== STAGE 4: cross-match (names normalised: spaces/commas removed, MW<->MilkyWay) ==")
    vmap = {r["name"].replace(" ", ""): r for r in full}
    vmap["MilkyWay"] = vmap.get("MW", None)
    com = [(r, vmap[r["name"]]) for r in mar if vmap.get(r["name"]) is not None]
    print(f"matched with sigma+L_K+Re in vdB: {len(com)} of {len(mar)}")
    if len(com) >= 15:
        y = np.array([a["mbh"] for a, b in com]); ey = np.array([a["emb"] for a, b in com])
        P = {"M_halo": (np.array([a["mh"] for a, b in com]), None),
             "M_*(Marasco)": (np.array([a["ms"] for a, b in com]), None),
             "sigma": (np.array([b["s"] for a, b in com]), None),
             "L_K": (np.array([b["lk"] for a, b in com]), None)}
        if all(np.isfinite(v[0]).all() for v in P.values()):
            compare("common subset: halo, stellar, sigma, L_K", y, ey, P)
        else:
            print("non-finite values in common subset")
        # MW sigma flag fine; also M_BH used from Marasco table (not vdB) -- note in record
    if "r2" in sys.argv[1:]:
        stage5(mar, vmap, com)
    print("\n== done ==")


if __name__ == "__main__":
    main()
