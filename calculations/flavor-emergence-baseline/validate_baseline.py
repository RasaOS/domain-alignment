"""
Validator's independent reproduction of flavor-emergence-baseline (crew flavor-fit-emergence-of-b5a3, item #5).

Written from the topic record (README.md) only; emergence_baseline.py was not read. Different routes:

  A  model outputs in closed form, not from the pipeline's eigh basis:
       mass ratios  F_g = exp(-alpha*lam_g^2 - q_g)  from the triad eigenvalues (scipy eigvalsh, not numpy eigh)
       CKM          U_geom_u == U_geom_d  =>  V = C_12 = rot12(2pi/28) exactly  =>  angles (2pi/28, 0, 0)
       PMNS         angles read with atan2 from the |U| printed in the code's own trailer capture
     data parsed from the topic's data/ CSVs + the reused NuFIT 6.0 CSV; angle sigmas from the sines by
     asin(s +- ds) - asin(s) (exact, not linearised); mass sigma on log10 of the ratio, relative errors in quadrature.
  B  degeneracy of lambda = 2 by EXACT integer elimination on L_int - 2I (L_int is an integer matrix),
     then the captured |U_PMNS| re-reached by a least-squares fit over the eigenspace (scipy least_squares),
     and the spread of the code's own selection over random eigenspace vectors (own sampler, own seed).
  C  the 13-choice tally counted from the code's literals, q_nu inertness by direct perturbation,
     grid checks L1 (charged-lepton / down charges), L2 (Cabibbo denominator), and the L4 trial factor.
"""
import csv
import hashlib
import itertools
import math
import os
import sys
import types
from fractions import Fraction

import numpy as np
import scipy
import scipy.linalg
from scipy.optimize import least_squares
from scipy.special import gammaincc

HERE = os.path.dirname(os.path.abspath(__file__))
sys.modules.setdefault("matplotlib", types.ModuleType("matplotlib"))
_plt = types.ModuleType("matplotlib.pyplot")
sys.modules.setdefault("matplotlib.pyplot", _plt)
sys.modules["matplotlib"].pyplot = _plt
sys.path.insert(0, os.path.join(HERE, "vendored"))
import main_emergance_2 as em  # noqa: E402  (the pipeline under test, imported unedited)

D = math.degrees
R = math.radians


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}  {detail}")
    return ok


# --------------------------------------------------------------------------- data
def read_csv(path):
    with open(path) as f:
        rows = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(rows))


masses = {}
for r in read_csv(os.path.join(HERE, "data", "running_masses_hz2020.csv")):
    scale = 1e-3 if r["unit"] == "MeV" else 1.0
    masses[(r["scale"], r["name"])] = (float(r["value"]) * scale, float(r["sigma"]) * scale)

ckm_rows = {r["name"]: r for r in read_csv(os.path.join(HERE, "data", "ckm_pdg2024.csv"))}
nufit = read_csv(os.path.join(HERE, "..", "theta23-littlest-seesaw", "data", "nufit6", "nufit6_ranges.csv"))

RATIO_PAIRS = [("mu/mt", "mu", "mt"), ("mc/mt", "mc", "mt"), ("md/mb", "md", "mb"),
               ("ms/mb", "ms", "mb"), ("me/mtau", "me", "mtau"), ("mmu/mtau", "mmu", "mtau")]


def mass_data(scale):
    out = {}
    for key, a, b in RATIO_PAIRS:
        (va, sa), (vb, sb) = masses[(scale, a)], masses[(scale, b)]
        sl = math.hypot(sa / va, sb / vb) / math.log(10)
        out[key] = (math.log10(va / vb), sl, sl)
    return out


def ckm_data():
    out = {}
    for key, nm in [("theta12_q", "s12"), ("theta23_q", "s23"), ("theta13_q", "s13")]:
        s, sp, sm = (float(ckm_rows[nm][c]) for c in ("value", "sigma_plus", "sigma_minus"))
        t = math.asin(s)
        out[key] = (t, math.asin(s + sp) - t, t - math.asin(s - sm))
    return out


def pmns_data(variant, ordering):
    row = next(r for r in nufit if r["variant"] == variant and r["ordering"] == ordering)
    out = {}
    for key, col in [("theta12_l", "theta12"), ("theta23_l", "theta23"), ("theta13_l", "theta13")]:
        out[key] = (R(float(row[col + "_bfp"])), R(abs(float(row[col + "_p1s"]))), R(abs(float(row[col + "_m1s"]))))
    return out


def pull(model_val, datum):
    c, sp, sm = datum
    return (model_val - c) / (sp if model_val >= c else sm)


def log10_sf(chi2, k):
    p = gammaincc(k / 2, chi2 / 2)
    if p > 0:
        return math.log10(p)
    # leading asymptotic of Gamma(a, x)/Gamma(a): x^(a-1) e^-x / Gamma(a)
    a, x = k / 2, chi2 / 2
    return ((a - 1) * math.log(x) - x - math.lgamma(a)) / math.log(10)


# --------------------------------------------------------------------------- pipeline graph (code's own builders)
theta = em.relax_phases(N=200, n_steps=600, eta=0.01, w6=1.0, w5=1.0, random_seed=42)[0]
A_full = em.build_emergent_adjacency(theta, w6=1.0, w5=1.0, keep_fraction=0.05)
A_int, nodes = em.largest_connected_component(A_full)
L_int = em.laplacian_from_adjacency(A_int)
regions = em.build_geometric_regions(theta[nodes], n_regions=3)
CH = em.build_sector_charges()

print("# validate flavor-emergence-baseline (validator, item #5)")
sha = hashlib.sha256(open(os.path.join(HERE, "vendored", "main_emergance_2.py"), "rb").read()).hexdigest()
print(f"vendored sha256 {sha}  (record G0: 7f18d95e6fa86885...)")
print(f"L_int: {L_int.shape[0]} sites, integer-valued: {bool(np.all(L_int == np.round(L_int)))}")

# ---------------------------------------------------------------------------- B1 exact multiplicity
print("\nB  DEGENERACY (exact arithmetic)")


def exact_rank(M):
    M = [[Fraction(int(x)) for x in row] for row in M]
    n, m = len(M), len(M[0])
    rank, col = 0, 0
    for col in range(m):
        piv = next((i for i in range(rank, n) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        for i in range(n):
            if i != rank and M[i][col] != 0:
                f = M[i][col] / M[rank][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rank])]
        rank += 1
    return rank


n_sites = L_int.shape[0]
mult2 = n_sites - exact_rank(np.round(L_int - 2 * np.eye(n_sites)))
mult0 = n_sites - exact_rank(np.round(L_int))
lam_all = scipy.linalg.eigvalsh(L_int, driver="ev")
print(f"  scipy eigvalsh (driver ev), first 10: {np.array2string(lam_all[:10], precision=9)}")
check("B1 nullity(L_int - 2I) over Q", mult2 == 5, f"= {mult2} (record G8a: 5)")
check("B1 nullity(L_int) over Q (connected => 1)", mult0 == 1, f"= {mult0}")
lam = lam_all[lam_all > 1e-10][:3]
check("B1 triad = lowest three nonzero eigenvalues", np.allclose(lam, [0.98095129, 1.81564639, 2.0], atol=5e-9),
      f"{np.array2string(lam, precision=9)}")

# ---------------------------------------------------------------------------- A closed-form model outputs
print("\nA  MODEL OUTPUTS (closed form)")
alphas = {"paper": 3.0, "current": 1.0 / (np.var(np.log(lam)) + 1e-6)}


def ratios(alpha, ch=CH):
    out = {}
    for s, (k1, k2) in [("u", ("mu/mt", "mc/mt")), ("d", ("md/mb", "ms/mb")), ("e", ("me/mtau", "mmu/mtau"))]:
        F = np.sort(np.exp(-alpha * lam ** 2 - ch[s]))
        out[k1], out[k2] = F[0] / F[2], F[1] / F[2]
    return out


for cfg, a in alphas.items():
    r = ratios(a)
    print(f"  {cfg:7s} alpha={a:.6g}: " + ", ".join(f"{k}={v:.4e}" for k, v in r.items()))
check("A1 paper ratios = paper capture lines 758-760 (4 s.f.)",
      np.allclose(list(ratios(3.0).values()), [1.665e-05, 6.017e-03, 9.092e-04, 1.636e-02, 2.996e-04, 4.964e-02],
                  rtol=6e-4))
check("A1 current ratios = trailer capture (4 s.f.)",
      np.allclose(list(ratios(alphas["current"]).values()),
                  [1.199e-12, 3.049e-12, 8.287e-12, 6.544e-11, 1.518e-13, 3.573e-09], rtol=6e-4))

ckm_model = {"theta12_q": 2 * math.pi / 28, "theta23_q": 0.0, "theta13_q": 0.0}
Ug = em.build_geometric_unitary(np.linalg.eigh(L_int)[1][:, 1:4], list(regions))
P12, P23, C12, _, _ = em.build_generation_operators(phi_order=5, cab_denom=28)
V = (Ug @ P12).conj().T @ (Ug @ P12 @ C12)
check("A2 V_ckm = rot12(2pi/28) (U_u = U_d by construction)", np.abs(V - C12).max() < 1e-14,
      f"max|V - C12| = {np.abs(V - C12).max():.1e}")

U_CAP = np.array([[0.82852367, 0.20511282, 0.52103481],
                  [0.55830005, 0.23112818, 0.79679409],
                  [0.04300685, 0.95105652, 0.30600966]])  # |U_pmns| printed in the code's trailer capture


def angles_atan2(Uabs):
    t13 = math.asin(Uabs[0, 2])
    t12 = math.atan2(Uabs[0, 1], Uabs[0, 0])
    t23 = math.atan2(Uabs[1, 2], Uabs[2, 2])
    return t12, t23, t13


t12, t23, t13 = angles_atan2(U_CAP)
pmns_model = {"theta12_l": t12, "theta23_l": t23, "theta13_l": t13}
print(f"  PMNS from captured |U| (atan2 route): {D(t12):.3f} / {D(t23):.3f} / {D(t13):.3f} deg")
print(f"  row/col unitarity of captured |U|: max|sum|U|^2 - 1| = "
      f"{max(np.abs((U_CAP**2).sum(0) - 1).max(), np.abs((U_CAP**2).sum(1) - 1).max()):.1e}")
check("A3 atan2 angles = code's asin angles 0.2427/1.204/0.5481 rad (capture rounding)",
      np.allclose([t12, t23, t13], [0.2427, 1.204, 0.5481], atol=6e-4))

# ---------------------------------------------------------------------------- S honest score
print("\nS  HONEST SCORE")
REC_PULL = {"mu/mt": 4.8, "mc/mt": 17.7, "md/mb": -0.47, "ms/mb": -1.55, "me/mtau": 73.4, "mmu/mtau": -613,
            "theta12_q": -3.66, "theta23_q": -60.6, "theta13_q": -43.9,
            "theta12_l": -28.3, "theta23_l": 25.7, "theta13_l": 207.7}


def score(alpha, scale, variant="IC24 with SK-atm", ordering="NO", verbose=False):
    data = {**mass_data(scale), **ckm_data(), **pmns_data(variant, ordering)}
    mdl = {**{k: math.log10(v) for k, v in ratios(alpha).items()}, **ckm_model, **pmns_model}
    pulls = {k: pull(mdl[k], data[k]) for k in data}
    if verbose:
        for k, p in pulls.items():
            print(f"    {k:10s} pull {p:+10.3f}   record {REC_PULL[k]:+8.2f}")
    return pulls


def chi(pulls, keys=None):
    return sum(p * p for k, p in pulls.items() if keys is None or k in keys)


print("  paper alpha=3, mu=M_Z, NuFIT 6.0 IC24 NO:")
pp = score(3.0, "MZ", verbose=True)
pull_ok = all(abs(pp[k] - REC_PULL[k]) <= max(0.01 * abs(REC_PULL[k]), 0.006 + 0.5 * 10 ** -len(str(REC_PULL[k]).split(".")[-1]))
              for k in pp)
check("S1 all 12 pulls = record table (to the record's printed digits / 1%)", pull_ok)

CKM_K = ["theta12_q", "theta23_q", "theta13_q"]
PMNS_K = ["theta12_l", "theta23_l", "theta13_l"]
results = [
    ("paper alpha=3, mu=M_Z", chi(pp), 432124, 12),
    ("paper alpha=3, mu=1e12", chi(score(3.0, "1e12")), 52836, 12),
    ("current, mu=M_Z", chi(score(alphas["current"], "MZ")), 4.08e9, 12),
    ("CKM block", chi(pp, CKM_K), 5612, 3),
    ("PMNS block", chi(pp, PMNS_K), 44577, 3),
]
for name, val, rec, k in results:
    rel = abs(val - rec) / rec
    check(f"S2 {name}: chi2 = {val:.6g} (dof {k}, log10 p = {log10_sf(val, k):.6g})", rel < 5e-3,
          f"record {rec:g}, rel diff {rel:.1e}")
print(f"  record log10 p: paper M_Z -93810, current -8.86e8, CKM -1217, PMNS -9678")
for var, ordr in [(v, o) for v in ("IC19 w/o SK-atm", "IC24 with SK-atm") for o in ("NO", "IO")]:
    print(f"    NuFIT {var} {ordr}: paper M_Z total chi2 {chi(score(3.0, 'MZ', var, ordr)):.6g}, "
          f"PMNS block {chi(score(3.0, 'MZ', var, ordr), PMNS_K):.6g}")

# ---------------------------------------------------------------------------- B2/B3 eigenspace
print("\nB  EIGENSPACE AMBIGUITY")
w, Vec = scipy.linalg.eigh(L_int, driver="evr")
i2 = np.where(np.abs(w - 2) < 1e-8)[0]
E2 = Vec[:, i2]                       # orthonormal basis of the 5-dim lambda=2 eigenspace (scipy evr)
v1, v2 = Vec[:, 1], Vec[:, 2]          # non-degenerate triad modes, fixed up to sign


def pmns_for(gv, pe, pn):
    reg = list(regions)
    Ue = em.build_geometric_unitary(gv, [reg[i] for i in pe])
    Un = em.build_geometric_unitary(gv, [reg[i] for i in pn])
    U = em.mixing_matrix(Ue, Un @ em.rot12(2 * math.pi / 36) @ P23 @ em.rot13(2 * math.pi / 45))
    return np.abs(U)


def gv_from(x, s2):
    c = x / np.linalg.norm(x)
    return np.column_stack([v1, s2 * v2, E2 @ c])


CAP = {"paper": ((1, 2, 0), (2, 0, 1)), "current": ((1, 0, 2), (2, 0, 1))}
rng = np.random.default_rng(20261024)
best = {}
for s2 in (+1, -1):
    for start in range(30):
        x0 = rng.normal(size=5)
        sol = least_squares(lambda x: (pmns_for(gv_from(x, s2), *CAP["paper"]) - U_CAP).ravel(), x0)
        r = np.abs(pmns_for(gv_from(sol.x, s2), *CAP["paper"]) - U_CAP).max()
        if s2 not in best or r < best[s2][0]:
            best[s2] = (r, sol.x)
    print(f"  relative sign v2 -> {s2:+d}v2: best max| |U| - captured | over 30 LSQ starts = {best[s2][0]:.2e}")
check("B2 some eigenspace vector reproduces captured |U| (printed 8 digits)",
      min(best[s][0] for s in best) < 1e-7, "(record G8b: 4.65e-9, needs relative sign flip; same-sign >= 0.363)")
check("B2 only one sign class reaches it", max(best[s][0] for s in best) > 0.1,
      f"other class floor {max(best[s][0] for s in best):.3f}")

s_good = min(best, key=lambda s: best[s][0])
gv_cap = gv_from(best[s_good][1], s_good)


def code_selection(gv, alpha):
    Fb = np.exp(-alpha * lam ** 2)
    Fs = {s: em.sector_weights(Fb, CH[s]) for s in CH}
    Uu = em.build_geometric_unitary(gv, list(regions))
    return em.search_best_lepton_regions(gv, list(regions), Uu, Uu, Fs["u"], Fs["d"], Fs["e"], Fs["nu"],
                                         P12, P23, C12, N_SOLAR=36, N_REACTOR=45)


for cfg, rec in [("paper", 11.90), ("current", 4654.37)]:
    pe, pn, c2, dat = code_selection(gv_cap, alphas[cfg])
    check(f"B2 {cfg}: code's selection on the fitted basis -> chi2 {c2:.4f}, pe={pe} pn={pn}",
          round(c2, 2) == rec and (pe, pn) == CAP[cfg], f"(capture {rec}, {CAP[cfg]})")

ang = []
c2s = []
for _ in range(300):
    s2 = rng.choice([1, -1])
    pe, pn, c2, dat = code_selection(gv_from(rng.normal(size=5), s2), 3.0)
    ang.append([D(a) for a in dat["angles_l"]])
    c2s.append(c2)
ang = np.array(ang)
print(f"  300 random eigenspace vectors (both sign classes), code's selection, alpha=3:")
print(f"    theta12_l {ang[:,0].min():.1f}-{ang[:,0].max():.1f}, theta23_l {ang[:,1].min():.1f}-{ang[:,1].max():.1f},"
      f" theta13_l {ang[:,2].min():.1f}-{ang[:,2].max():.1f} deg; code chi2 {min(c2s):.2f}-{max(c2s):.2f}")
print("    record B (400/sign class, other seed): 8.0-14.2 / 68.8-71.4 / 16.4-32.1 deg; chi2 11.34-11.99")
check("B3 theta13_l spread > 10 deg (output basis-dependent)", np.ptp(ang[:, 2]) > 10, f"ptp {np.ptp(ang[:,2]):.1f} deg")

# ---------------------------------------------------------------------------- C tally
print("\nC  DISCRETE-CHOICE TALLY")
n_charges = sum(len(v) for v in CH.values())
outs0 = None
inert = True
for _ in range(20):
    ch2 = dict(CH)
    ch2["nu"] = rng.integers(0, 11, size=3).astype(float)
    o = list(ratios(3.0, ch2).values())   # masses: nu charges enter no ratio
    # angles: F_s never enter the mixing matrices; selection uses only chi2 of masses+angles
    Fb = np.exp(-3.0 * lam ** 2)
    Fs = {s: em.sector_weights(Fb, ch2[s]) for s in ch2}
    Uu = em.build_geometric_unitary(gv_cap, list(regions))
    res = em.search_best_lepton_regions(gv_cap, list(regions), Uu, Uu, Fs["u"], Fs["d"], Fs["e"], Fs["nu"],
                                        P12, P23, C12)
    sig = o + list(res[3]["angles_q"]) + list(res[3]["angles_l"])
    inert &= outs0 is None or sig == outs0
    outs0 = outs0 or sig
check("C1 q_nu inert: 20 random q_nu leave all 12 outputs bit-identical", inert)
n_scored_charges = n_charges - len(CH["nu"])
import inspect  # noqa: E402
src = inspect.getsource(em.main)
denoms = [("cab_denom", "cab_denom=28" in src), ("N_SOLAR", "N_SOLAR=36" in src), ("N_REACTOR", "N_REACTOR=45" in src)]
print(f"  charges in build_sector_charges: {n_charges}; scored (q_nu inert): {n_scored_charges}")
print(f"  2pi/n denominators set in main(): {[d for d, ok in denoms if ok]}; phi_order=5 also literal (golden, not tuned)")
print(f"  permutation pair (pe, pn) chosen by chi2 over 36: 1")
tally = n_scored_charges + sum(ok for _, ok in denoms) + 1
check("C2 tally = 13 data-selected choices vs 12 observables", tally == 13, f"= {tally}")

md = mass_data("MZ")


def mass_chi(sector, q):
    ch2 = dict(CH)
    ch2[sector] = np.array(q, float)
    r = ratios(3.0, ch2)
    keys = {"u": ["mu/mt", "mc/mt"], "d": ["md/mb", "ms/mb"], "e": ["me/mtau", "mmu/mtau"]}[sector]
    return sum(pull(math.log10(r[k]), md[k]) ** 2 for k in keys)


L1 = {}
for sector, rec in [("e", "1/729 (grid best)"), ("d", "4/729 at least as good"), ("u", "top 23/729")]:
    grid = {q: mass_chi(sector, q) for q in itertools.product(range(9), repeat=3)}
    q0 = tuple(int(x) for x in CH[sector])
    mine = grid[q0]
    le = [q for q, g in grid.items() if g <= mine * (1 + 1e-9)]   # relative tie tolerance (fp noise at chi2 ~ 4e5)
    shifts = [q for q in le if len(set(np.subtract(q, q0))) == 1]  # q0 + (k,k,k): ratios exactly invariant
    L1[sector] = (mine, min(grid.values()), le, shifts)
    print(f"  L1 {sector}: chosen {q0} chi2 {mine:.4g}; {len(le)}/729 at least as good "
          f"({len(shifts)} of them uniform shifts q0+(k,k,k)); grid best {min(grid.values()):.4g}   (record: {rec})")
check("L1 e: chosen charges attain the grid minimum; every tie is a uniform shift",
      L1["e"][0] <= L1["e"][1] * (1 + 1e-9) and len(L1["e"][2]) == len(L1["e"][3]),
      f"ties {len(L1['e'][2])}/729 (record says '1 of 729': counts shift-classes, or strict-better rank)")
check("L1 d: chosen ties the grid best, 4/729", L1["d"][0] <= L1["d"][1] * (1 + 1e-9) and len(L1["d"][2]) == 4)
check("L1 u: chosen in top 23/729, best 209.5 vs 334.8", len(L1["u"][2]) == 23 and
      abs(L1["u"][1] - 209.5) < 0.05 and abs(L1["u"][0] - 334.8) < 0.05)

cd = ckm_data()["theta12_q"]
p2 = {n: pull(2 * math.pi / n, cd) for n in range(2, 61)}
nb = min(p2, key=lambda n: abs(p2[n]))
check("L2 n=28 best Cabibbo denominator in 2..60", nb == 28,
      f"pull(28) = {p2[28]:+.3f}, pull(27) = {p2[27]:+.3f}  (record -3.66 / +8.25)")

N_lo = 9 * math.log10(9) + 3 * math.log10(59) + math.log10(36)
N_hi = 9 * math.log10(11) + 3 * math.log10(99) + math.log10(36)
check("L4 trial factor log10 N = 9 charges x 3 denominators x 36 perms",
      abs(N_lo - 15.457) < 5e-4 and abs(N_hi - 16.916) < 5e-4,
      f"{N_lo:.3f} (q 0..8, n 2..60) / {N_hi:.3f} (q 0..10, n 2..100); record 15.457 / 16.916")
print(f"  log10(N p) best case = {N_hi + log10_sf(chi(pp), 12):.6g}  (record -93794)")
print(f"\npython {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")
