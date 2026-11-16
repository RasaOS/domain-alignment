"""Validator's independent reproduction of DM-10 (black-hole-halo-link). Different route: own parsers (csv module for
the VizieR TSV; split-on-& for the Marasco table), a profile-likelihood fit (for fixed intrinsic scatter eps the line is the
closed-form weighted least squares; eps by bounded 1-D minimisation) instead of 3-parameter Nelder-Mead, plain OLS as a
second scatter measure, and a bootstrap with a different seed, 4000 resamples, percentile CI. Same two public data sets and
cuts as the record's Method (unflagged, log M_BH > 0, E_logM_BH < 1).
Run: python3 calculations/black-hole-halo-link/validate-bh-halo-link.py"""
import csv, io, re, tarfile, subprocess, hashlib, platform
import numpy as np, scipy
from scipy.optimize import minimize_scalar
print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
def fetch(u):
    b = subprocess.run(["curl", "-sSL", "--max-time", "120", u], capture_output=True, check=True).stdout
    print(f"# fetched {u}\n#   bytes={len(b)} sha256={hashlib.sha256(b).hexdigest()}"); return b
tsv = fetch("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJ/831/134/table2&-out.max=unlimited").decode()
rd = [r for r in csv.reader(io.StringIO("\n".join(l for l in tsv.splitlines() if l and not l.startswith("#"))), delimiter="\t")]
hdr = rd[0]; ix = {k: hdr.index(k) for k in ("Name", "f_Name", "logBHMass", "E_logBHMass", "logsigma", "logLk", "logRe")}
V = []
def fl(s):
    try: return float(s)
    except ValueError: return np.nan
for r in rd[1:]:
    if len(r) < len(hdr) or fl(r[ix["logBHMass"]]) != fl(r[ix["logBHMass"]]): continue    # skip unit/dash rows and blanks
    V.append((r[ix["Name"]].strip(), r[ix["f_Name"]].strip(), fl(r[ix["logBHMass"]]), fl(r[ix["E_logBHMass"]]), fl(r[ix["logsigma"]]), fl(r[ix["logLk"]]), fl(r[ix["logRe"]])))
ok = [v for v in V if v[1] == "" and v[2] > 0 and v[3] < 1 and np.isfinite(v[4])]
print(f"vdB rows with numeric M_BH: {len(V)}; selected with sigma: {len(ok)} (record 222)")
mb = np.array([v[2] for v in ok]); eb = np.array([v[3] for v in ok]); sg = np.array([v[4] for v in ok])

def fitline(x, y, ey):
    """profile ML: for fixed eps, GLS closed form; eps by bounded minimisation"""
    x = x-x.mean()
    def gls(eps):
        w = 1/(ey**2+eps**2); S = w.sum(); Sx = (w*x).sum(); Sxx = (w*x*x).sum(); Sy = (w*y).sum(); Sxy = (w*x*y).sum()
        D = S*Sxx-Sx**2; b = (S*Sxy-Sx*Sy)/D; a = (Sy-b*Sx)/S
        r = y-a-b*x; return a, b, 0.5*np.sum(np.log(1/w)+w*r**2), r
    o = minimize_scalar(lambda e: gls(e)[2], bounds=(1e-4, 3), method="bounded", options=dict(xatol=1e-10))
    a, b, _, r = gls(o.x); return b, o.x, np.sqrt(np.mean(r**2))
def ols(x, y):
    b, a = np.polyfit(x-x.mean(), y, 1); return b, np.sqrt(np.mean((y-a-b*(x-x.mean()))**2))
rng = np.random.default_rng(777)
def boots(preds, y, ey, nb=4000):
    n = len(y); idx = [rng.integers(0, n, n) for _ in range(nb)]
    return {k: np.array([fitline(x[i], y[i], ey[i])[2] for i in idx]) for k, x in preds.items()}
def pair(B, a, b):
    d = B[a]-B[b]; lo, hi = np.percentile(d, [2.5, 97.5]); return d.mean(), lo, hi
b, e, rms = fitline(sg-np.log10(200), mb, eb)
print(f"\n## 1 ground truth: M-sigma, N={len(mb)}: slope {b:.3f} (record 3.975), eps {e:.3f} (record 0.531), rms {rms:.3f} (record 0.556); OLS slope/rms {ols(sg, mb)[0]:.3f}/{ols(sg, mb)[1]:.3f}; Tremaine 4.02+-0.32, K&H13 4.38+-0.29")
bs = [fitline((sg-np.log10(200))[i], mb[i], eb[i])[0] for i in [rng.integers(0, len(mb), len(mb)) for _ in range(1000)]]
print(f"   slope 95% bootstrap [{np.percentile(bs, 2.5):.2f}, {np.percentile(bs, 97.5):.2f}] (record [3.52, 4.43] at 500 / [3.56,4.46] in stage 2)")

print("\n## 2 vdB sample (N=222): sigma vs L_K vs sigma^2 R_e   (record rms 0.556 / 0.767 / 0.681; eps 0.531 / 0.736 / 0.656; slopes 3.975 / 1.391 / 1.223)")
ok2 = [v for v in ok if np.isfinite(v[5]) and np.isfinite(v[6])]
y = np.array([v[2] for v in ok2]); ey = np.array([v[3] for v in ok2])
P = dict(sigma=np.array([v[4] for v in ok2]), L_K=np.array([v[5] for v in ok2]), sigma2Re=np.array([2*v[4]+v[6] for v in ok2]))
print(f"   N with all of sigma, L_K, R_e: {len(y)}")
for k, x in P.items():
    b, e, rms = fitline(x, y, ey); print(f"   {k:9s} slope {b:.3f}  eps {e:.3f}  rms {rms:.3f}  OLS rms {ols(x, y)[1]:.3f}")
B = boots(P, y, ey)
for a_, b_ in (("sigma", "L_K"), ("sigma", "sigma2Re")):
    m_, lo, hi = pair(B, a_, b_); print(f"   rms[{a_}]-rms[{b_}] = {m_:+.3f}  95% [{lo:+.3f}, {hi:+.3f}]   (record -0.212 [-0.292,-0.131]; -0.126 [-0.195,-0.060])")

print("\n## 3 Marasco+2021 (N=55): M_halo vs M_*   (record rms 0.547 / 0.724; eps 0.536 / 0.698; slopes 1.249 / 1.779; diff -0.171 [-0.289,-0.042])")
tb = tarfile.open(fileobj=io.BytesIO(fetch("https://arxiv.org/e-print/2105.10508")), mode="r:gz")
tex = tb.extractfile("main.tex").read().decode()
i = tex.index(r"\label{tab:data}"); blk = tex[i:tex.index(r"\hline\hline", tex.index("Milky Way"))]
M = []
for l in blk.splitlines():
    cells = [c.strip() for c in l.rstrip().rstrip("\\").split("&")]
    if len(cells) < 5: continue
    pm = [re.findall(r"-?\d+\.?\d*", c) for c in cells[2:5]]
    if not all(len(p) == 2 for p in pm): continue
    nm = re.sub(r"\\,|\s", "", cells[0]); (mbh, emb), (mh, emh), (fs, efs) = [tuple(map(float, p)) for p in pm]
    M.append((nm, mbh, emb, mh, mh+fs))
print(f"   rows parsed {len(M)} (expect 55)")
ym = np.array([m[1] for m in M]); eym = np.array([m[2] for m in M])
PM = dict(M_halo=np.array([m[3] for m in M]), M_star=np.array([m[4] for m in M]))
for k, x in PM.items():
    b, e, rms = fitline(x, ym, eym); print(f"   {k:7s} slope {b:.3f}  eps {e:.3f}  rms {rms:.3f}  OLS rms {ols(x, ym)[1]:.3f}")
BM = boots(PM, ym, eym); m_, lo, hi = pair(BM, "M_halo", "M_star")
print(f"   rms[M_halo]-rms[M_star] = {m_:+.3f}  95% [{lo:+.3f}, {hi:+.3f}]")
# halo vs sigma on the common subset
vd = {v[0].replace(" ", "").replace(",", ""): v for v in ok2}
com = [(m, vd[m[0]]) for m in M if m[0] in vd]
print(f"   name-matched subset (exact normalised names, no MW alias): {len(com)} (record 43 with MW<->MilkyWay alias)")
