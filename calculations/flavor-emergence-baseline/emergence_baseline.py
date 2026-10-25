"""flavor-emergence-baseline: rescore Yukawa-Emergence main_emergance_2.py with measured uncertainties
and count its discrete choices (look-elsewhere).

The pipeline under test is vendored byte-identical (sha256 checked) from the Yukawa-Emergence repo
(git@github.com:ChazzCoin/Yukawa-Emergence.git, file main_emergance_2.py, last commit 25a59d3).
It is imported, never edited; its one unused `from matplotlib import pyplot` is satisfied by a stub module.

Data (all transcribed with provenance in data/):
  running masses   data/running_masses_hz2020.csv   Huang & Zhou arXiv:2009.04851 Tables 2-3 (PDG 2020 inputs)
  CKM sines        data/ckm_pdg2024.csv             PDG 2024 ch.12 Eq. (12.28)
  PMNS angles      ../theta23-littlest-seesaw/data/nufit6/nufit6_ranges.csv   NuFIT 6.0 Table 1 (reused, not copied)

Stages: G (ground truth: reproduce the code's own captures), S (honest score), P (permutation selection under the
honest score), D (dead / structurally inert inputs), L (discrete-choice ledger and look-elsewhere scans).
"""
import contextlib, csv, hashlib, io, itertools, math, re, sys, types
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
VEND = HERE / "vendored" / "main_emergance_2.py"
VEND_SHA256 = "7f18d95e6fa86885c5ddbab842210df7ffd558b2e5050985ae14472dda439357"
NUFIT = HERE.parent / "theta23-littlest-seesaw" / "data" / "nufit6" / "nufit6_ranges.csv"
D2R = math.pi / 180.0

FAILS = []


def check(name, ok, info=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({info})" if info else ""))
    if not ok:
        FAILS.append(name)


def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


# ---------------------------------------------------------------- import the pipeline as-is
sha = hashlib.sha256(VEND.read_bytes()).hexdigest()
_mpl = types.ModuleType("matplotlib")
_mpl.pyplot = types.ModuleType("matplotlib.pyplot")
sys.modules.setdefault("matplotlib", _mpl)
sys.modules.setdefault("matplotlib.pyplot", _mpl.pyplot)
sys.path.insert(0, str(VEND.parent))
import main_emergance_2 as em  # noqa: E402

KEYS = ["mu/mt", "mc/mt", "md/mb", "ms/mb", "me/mtau", "mmu/mtau",
        "theta12_q", "theta23_q", "theta13_q", "theta12_l", "theta23_l", "theta13_l"]
RATIO_KEYS, ANGLE_KEYS = KEYS[:6], KEYS[6:]
ORIG_ALPHA = em.emergent_alpha


def run_main_stdout(alpha_fixed=None):
    """Run em.main() exactly; alpha_fixed=3.0 reproduces the paper version (F_base = exp(-3 lambda^2))."""
    em.emergent_alpha = (lambda lam, eps=1e-6: alpha_fixed) if alpha_fixed is not None else ORIG_ALPHA
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        em.main()
    em.emergent_alpha = ORIG_ALPHA
    return buf.getvalue()


_GRAPH = {}


def graph():
    """The deterministic part of em.main(): relaxed phases -> emergent graph -> Laplacian (computed once, cached)."""
    if not _GRAPH:
        theta, _ = em.relax_phases(N=200, n_steps=600, eta=0.01, w6=1.0, w5=1.0, random_seed=42)
        A_full = em.build_emergent_adjacency(theta, w6=1.0, w5=1.0, keep_fraction=0.05)
        A, nodes = em.largest_connected_component(A_full)
        _GRAPH.update(theta=theta, nodes=nodes, L=em.laplacian_from_adjacency(A))
    return _GRAPH["theta"], _GRAPH["nodes"], _GRAPH["L"]


def build(alpha_fixed=None, charges=None, third=None, signs=(1, 1)):
    """Reconstruct em.main() up to the permutation search, from the module's own functions, same order and args.
    third: optional coefficient vector; replaces the 3rd triad eigenvector by deg_basis @ third (unit-normalized),
    i.e. another equally valid eigenvector of the degenerate triad eigenvalue (eigh's pick there is arbitrary).
    signs: signs applied to the two non-degenerate triad eigenvectors (eigh's sign is arbitrary too)."""
    theta, nodes, L = graph()
    lam_gen, gen_idx, _ = em.spectral_triad(L)
    alpha = alpha_fixed if alpha_fixed is not None else em.emergent_alpha(lam_gen)
    F_base = np.exp(-alpha * lam_gen ** 2)
    evals, vecs = np.linalg.eigh(L)
    gen_vecs = vecs[:, gen_idx].copy()
    deg = np.where(np.abs(evals - lam_gen[2]) < 1e-9)[0]
    deg_basis = vecs[:, deg]
    if third is not None:
        v = deg_basis @ np.asarray(third, float)
        gen_vecs[:, 2] = v / np.linalg.norm(v)
    gen_vecs[:, 0] *= signs[0]
    gen_vecs[:, 1] *= signs[1]
    regions = em.build_geometric_regions(theta[nodes], n_regions=3)
    q = charges if charges is not None else em.build_sector_charges()
    F = {s: em.sector_weights(F_base, q[s], beta=1.0) for s in ("u", "d", "e", "nu")}
    Ug = em.build_geometric_unitary(gen_vecs, list(regions))
    return dict(alpha=alpha, lam_gen=lam_gen, F_base=F_base, gen_vecs=gen_vecs, regions=regions, F=F, Ug=Ug,
                evals=evals, deg=deg, deg_basis=deg_basis)


def mass_obs(F):
    mu_mt, mc_mt = em.mass_ratios(F["u"])
    md_mb, ms_mb = em.mass_ratios(F["d"])
    me_mt, mmu_mt = em.mass_ratios(F["e"])
    return {"mu/mt": mu_mt, "mc/mt": mc_mt, "md/mb": md_mb, "ms/mb": ms_mb, "me/mtau": me_mt, "mmu/mtau": mmu_mt}


def angle_obs(B, pe, pn, phi_order=5, cab_denom=28, N_SOLAR=36, N_REACTOR=45):
    R = list(B["regions"])
    Ue = em.build_geometric_unitary(B["gen_vecs"], [R[i] for i in pe])
    Un = em.build_geometric_unitary(B["gen_vecs"], [R[i] for i in pn])
    P12, P23, C12, _, _ = em.build_generation_operators(phi_order=phi_order, cab_denom=cab_denom)
    sb = em.build_sector_bases(P12, P23, C12, {"u": B["Ug"], "d": B["Ug"], "e": Ue, "nu": Un},
                               use_neutrino_dressing=True, N_SOLAR=N_SOLAR, N_REACTOR=N_REACTOR)
    V = em.mixing_matrix(sb["u"][0], sb["d"][0])
    U = em.mixing_matrix(sb["e"][0], sb["nu"][0])
    q = em.mixing_angles_from_U(V)
    l = em.mixing_angles_from_U(U)
    return {"theta12_q": q[0], "theta23_q": q[1], "theta13_q": q[2],
            "theta12_l": l[0], "theta23_l": l[1], "theta13_l": l[2]}, V, U


def code_best_perm(B):
    """The code's own selection rule: strict-< first minimum of em.chi2 over the 36 (pe, pn) pairs."""
    best = None
    mo = mass_obs(B["F"])
    for pe in itertools.permutations(range(3)):
        for pn in itertools.permutations(range(3)):
            ao, _, _ = angle_obs(B, pe, pn)
            c, _ = em.chi2({**mo, **ao}, em.TARGETS)
            if best is None or c < best[0]:
                best = (c, pe, pn)
    return best


# ---------------------------------------------------------------- data -> targets with 1-sigma
def ratio_targets(scale):
    m = {r["name"]: (float(r["value"]) * (1e-3 if r["unit"] == "MeV" else 1.0),
                     float(r["sigma"]) * (1e-3 if r["unit"] == "MeV" else 1.0))
         for r in read_csv(HERE / "data" / "running_masses_hz2020.csv") if r["scale"] == scale}
    out = {}
    for k, (a, b) in {"mu/mt": ("mu", "mt"), "mc/mt": ("mc", "mt"), "md/mb": ("md", "mb"), "ms/mb": ("ms", "mb"),
                      "me/mtau": ("me", "mtau"), "mmu/mtau": ("mmu", "mtau")}.items():
        (va, sa), (vb, sb) = m[a], m[b]
        # log10 ratio, uncorrelated relative errors in quadrature (HZ Table 8 correlations not used)
        out[k] = (va / vb, math.hypot(sa / va, sb / vb) / math.log(10))
    return out


def ckm_targets():
    out = {}
    for r in read_csv(HERE / "data" / "ckm_pdg2024.csv"):
        s, sp, sm = float(r["value"]), float(r["sigma_plus"]), float(r["sigma_minus"])
        t = math.asin(s)
        out["theta" + r["name"][1:] + "_q"] = (t, math.asin(s + sp) - t, t - math.asin(s - sm))
    return out


def pmns_targets():
    out = {}
    for r in read_csv(NUFIT):
        lab = f"{r['variant'].split()[0]} {r['ordering']}"
        d = {}
        for ij in ("12", "13", "23"):
            b = float(r[f"theta{ij}_bfp"])
            d[f"theta{ij}_l"] = (b * D2R, float(r[f"theta{ij}_p1s"]) * D2R, -float(r[f"theta{ij}_m1s"]) * D2R)
        out[lab] = d
    return out


def honest_pulls(obs, rt, ct, pt):
    """Pull per observable: log10 for ratios (symmetric sigma), angle in rad for angles (sigma on the side of the model)."""
    pulls = {}
    for k in RATIO_KEYS:
        v, sl = rt[k]
        pulls[k] = (math.log10(obs[k]) - math.log10(v)) / sl
    for k, (t, sp, sm) in {**ct, **pt}.items():
        pulls[k] = (obs[k] - t) / (sp if obs[k] > t else sm)
    return pulls


def general_chi2(obs, targets, sig_log, sig_ang):
    """Same arithmetic as em.chi2 with the sigmas as arguments (validated in G5)."""
    c = sum(((math.log10(obs[k]) - math.log10(targets[k])) / sig_log) ** 2 for k in RATIO_KEYS
            if obs[k] > 0 and targets[k] > 0)
    return c + sum(((obs[k] - targets[k]) / sig_ang) ** 2 for k in ANGLE_KEYS)


def pdg_matrix(t12, t13, t23, d):
    s12, c12, s13, c13, s23, c23 = (math.sin(t12), math.cos(t12), math.sin(t13), math.cos(t13),
                                    math.sin(t23), math.cos(t23))
    e = np.exp(1j * d)
    R23 = np.array([[1, 0, 0], [0, c23, s23], [0, -s23, c23]], dtype=complex)
    U13 = np.array([[c13, 0, s13 / e], [0, 1, 0], [-s13 * e, 0, c13]], dtype=complex)
    R12 = np.array([[c12, s12, 0], [-s12, c12, 0], [0, 0, 1]], dtype=complex)
    return R23 @ U13 @ R12


print("# flavor-emergence-baseline")
print(f"vendored main_emergance_2.py sha256 {sha}")
CONFIGS = {"paper (alpha=3)": 3.0, "current (alpha=1/Var log lam)": None}

# ================================================================= G
print("\nG  GROUND TRUTH: the code reproduces its own captures")
check("G0 vendored file is byte-identical to Yukawa-Emergence main_emergance_2.py @25a59d3", sha == VEND_SHA256, sha[:16])
# captured values, as printed: paper = research-development/v5/Paper-emergent-4-x11.txt:740-790,
# current = trailer of main_emergance_2.py:762-873
CAPTURED = {
    "paper (alpha=3)": dict(chi2=11.90, pe=(1, 2, 0), pn=(2, 0, 1),
                            ratios=[1.665e-05, 6.017e-03, 9.092e-04, 1.636e-02, 2.996e-04, 4.964e-02]),
    "current (alpha=1/Var log lam)": dict(chi2=4654.37, pe=(1, 0, 2), pn=(2, 0, 1),
                                          ratios=[1.199e-12, 3.049e-12, 8.287e-12, 6.544e-11, 1.518e-13, 3.573e-09]),
}
CAP_LAM = [0.98095129, 1.81564639, 2.0]
CAP_PMNS = np.array([[-0.82852367, 0.20511282, 0.52103481],
                     [-0.55830005, -0.23112818, -0.79679409],
                     [-0.04300685, -0.95105652, 0.30600966]])   # identical in both captures
BUILT = {}
for name, af in CONFIGS.items():
    cap = CAPTURED[name]
    out = run_main_stdout(af)
    tot = float(re.search(r"Total chi\^2 ≈ ([0-9.]+)", out).group(1))
    perm = re.search(r"pe \(e sectors\)  = (\(.*?\)).*?pn \(nu sectors\) = (\(.*?\))", out, re.S).groups()
    B = build(af)
    c, pe, pn = code_best_perm(B)
    ao, V, U = angle_obs(B, pe, pn)
    obs = {**mass_obs(B["F"]), **ao}
    print(f"  {name}: em.main() on this machine: total chi^2 = {tot:.2f}, pe={perm[0]} pn={perm[1]} "
          f"(captured {cap['chi2']}, pe={cap['pe']} pn={cap['pn']})")
    check(f"G4 {name}: reconstruction from module functions == em.main() stdout (chi^2, perms)",
          abs(c - tot) < 0.005 and str(pe) == perm[0] and str(pn) == perm[1], f"{c:.4f}, pe={pe}, pn={pn}")
    check(f"G1 {name}: triad eigenvalues reproduce captured {CAP_LAM}", np.allclose(B["lam_gen"], CAP_LAM, atol=6e-9),
          np.array2string(B["lam_gen"], precision=9))
    mr = [obs[k] for k in RATIO_KEYS]
    check(f"G1 {name}: six mass ratios reproduce the capture (4 sig. fig.)",
          all(abs(m - r) <= 0.0005 * r * 1.0001 + 1e-300 for m, r in zip(mr, cap["ratios"])),
          ", ".join(f"{m:.4e}" for m in mr))
    check(f"G3 {name}: CKM theta23_q, theta13_q are zero", max(obs["theta23_q"], obs["theta13_q"]) < 1e-15,
          f"{obs['theta23_q']:.2e}, {obs['theta13_q']:.2e}")
    check(f"G5 {name}: general_chi2(code targets, 0.3, 0.2) == em.chi2",
          abs(general_chi2(obs, em.TARGETS, 0.3, 0.2) - em.chi2(obs, em.TARGETS)[0]) < 1e-9)
    lep = [obs[k] for k in ("theta12_l", "theta23_l", "theta13_l")]
    print(f"     this machine's eigh pick: lepton angles " + " / ".join(f"{x:.4f} rad = {x / D2R:.2f} deg" for x in lep)
          + "  (captured 0.2427 / 1.204 / 0.5481 rad): NOT reproduced -> G8")
    BUILT[name] = dict(B=B, af=af, machine=dict(obs=obs, pe=pe, pn=pn, chi2=c))

# G8: diagnosis. The 3rd triad eigenvalue is degenerate; eigh's eigenvector there is an arbitrary element of the
# eigenspace, so PMNS (which uses that vector) is basis-dependent. Test: is the captured |U_pmns| (8 digits) reached by
# some unit vector in the eigenspace, with the captured perms? Then re-run the code's own perm selection on it.
from scipy.optimize import least_squares  # noqa: E402
B0 = BUILT["paper (alpha=3)"]["B"]
mult = len(B0["deg"])
print(f"  G8 multiplicity of the 3rd triad eigenvalue {B0['lam_gen'][2]:.12g}: {mult} "
      f"(eigenvalues {np.array2string(B0['evals'][B0['deg']], precision=12)})")
check("G8a the 3rd triad eigenvalue is degenerate (multiplicity > 1)", mult > 1, f"{mult}")


def pmns_abs_resid(cvec, sg, pe, pn):
    Bt = build(3.0, third=cvec, signs=sg)
    _, _, U = angle_obs(Bt, pe, pn)
    return (np.abs(U) - np.abs(CAP_PMNS)).ravel()


rng = np.random.default_rng(1)
best = None
for sg in itertools.product((1, -1), repeat=2):
    bs = None
    for start in range(20):
        r = least_squares(pmns_abs_resid, rng.normal(size=mult),
                          args=(sg, CAPTURED["paper (alpha=3)"]["pe"], CAPTURED["paper (alpha=3)"]["pn"]),
                          xtol=1e-15, ftol=1e-15, gtol=1e-15)
        m = np.max(np.abs(r.fun))
        bs = m if bs is None else min(bs, m)
        if best is None or m < best[0]:
            best = (m, r.x / np.linalg.norm(B0["deg_basis"] @ r.x), sg)
    print(f"  G8 signs of triad vectors 1,2 = {sg}: best max ||U| - |U_captured|| over 20 starts = {bs:.2e}")
print(f"  G8 overall best: {best[0]:.2e} at signs {best[2]}; eigenspace coefficients {np.array2string(best[1], precision=6)}")
check("G8b captured |U_pmns| is reached by a sign/eigenspace choice of the triad eigenvectors (to 2e-8; printed 8 digits)",
      best[0] < 2e-8, f"{best[0]:.2e}")
C_THIRD, C_SIGNS = best[1], best[2]
for name, R in BUILT.items():
    cap = CAPTURED[name]
    B = build(R["af"], third=C_THIRD, signs=C_SIGNS)
    c, pe, pn = code_best_perm(B)
    ao, V, U = angle_obs(B, pe, pn)
    obs = {**mass_obs(B["F"]), **ao}
    lep = [obs[k] for k in ("theta12_l", "theta23_l", "theta13_l")]
    print(f"  {name}, captured basis: code selection chi^2 {c:.4f}, pe={pe}, pn={pn}; lepton angles "
          + " / ".join(f"{x:.4f} rad = {x / D2R:.2f} deg" for x in lep))
    check(f"G8c {name}: with the captured basis, the code's own selection reproduces captured chi^2 {cap['chi2']}",
          abs(round(c, 2) - cap["chi2"]) < 0.0051, f"{c:.4f}")
    check(f"G8c {name}: lepton angles 0.2427/1.204/0.5481 rad", np.allclose(lep, [0.2427, 1.204, 0.5481], atol=6e-4))
    tied = [(p1, p2) for p1 in itertools.permutations(range(3)) for p2 in itertools.permutations(range(3))
            if abs(em.chi2({**mass_obs(B["F"]), **angle_obs(B, p1, p2)[0]}, em.TARGETS)[0] - c) < 1e-9]
    print(f"     perms tied at the minimum: {tied} (captured pe={cap['pe']} pn={cap['pn']} "
          f"{'is' if (cap['pe'], cap['pn']) in tied else 'is NOT'} among them)")
    R.update(B=B, obs=obs, pe=pe, pn=pn, V=V, U=U)
# G6 angle extractor on NuFIT centrals
PT = pmns_targets()
mx = 0.0
for lab, d in PT.items():
    t = [d[k][0] for k in ("theta12_l", "theta23_l", "theta13_l")]
    a = em.mixing_angles_from_U(pdg_matrix(t[0], t[2], t[1], 1.2))
    mx = max(mx, max(abs(a[0] - t[0]), abs(a[1] - t[1]), abs(a[2] - t[2])))
check("G6 em.mixing_angles_from_U returns the angles of a PDG-parametrized matrix (4 NuFIT centrals, delta=1.2)", mx < 1e-12,
      f"max dev {mx:.1e}")
# structural identity: V_ckm = C_12 exactly (U_geom_u = U_geom_d and P_phi_12 cancels)
for name, R in BUILT.items():
    dv = np.max(np.abs(R["V"] - em.rot12(2 * math.pi / 28)))
    check(f"G7 {name}: V_ckm == rot12(2pi/28) (U_geom_u = U_geom_d, P_phi12 cancels)", dv < 1e-14, f"max |dV| {dv:.1e}")

if FAILS:
    print("\nGROUND TRUTH FAILED; no rescored number is quoted.", FAILS)
    sys.exit(1)
print("  all ground-truth checks pass; stages S-L use the captured basis (G8) unless marked")

# ================================================================= B
print("\nB  BASIS AMBIGUITY: 400 random unit vectors in the degenerate eigenspace per sign class, code's perm selection each")
rngb = np.random.default_rng(7)
for sg in ((1, 1), C_SIGNS):
    FAM = []
    for _ in range(400):
        Bt = build(3.0, third=rngb.normal(size=mult), signs=sg)
        c, pe, pn = code_best_perm(Bt)
        ao, _, _ = angle_obs(Bt, pe, pn)
        FAM.append([ao["theta12_l"] / D2R, ao["theta23_l"] / D2R, ao["theta13_l"] / D2R, c])
    FAM = np.array(FAM)
    print(f"  sign class {sg}{' (captured)' if sg == C_SIGNS else ' (this machine)'}:")
    for j, k in enumerate(("theta12_l", "theta23_l", "theta13_l")):
        print(f"    {k}: min {FAM[:, j].min():.2f}  5% {np.percentile(FAM[:, j], 5):.2f}  median {np.median(FAM[:, j]):.2f}  "
              f"95% {np.percentile(FAM[:, j], 95):.2f}  max {FAM[:, j].max():.2f} deg")
    print(f"    code chi^2 (paper alpha=3): min {FAM[:, 3].min():.3f} median {np.median(FAM[:, 3]):.3f} max {FAM[:, 3].max():.3f}")

# ================================================================= S
CT = ckm_targets()
print("\nS  HONEST SCORE (12 observables, 0 continuous parameters fitted -> 12 dof)")
print("  targets: ratios = Huang-Zhou running masses (log10, sigma from mass errors in quadrature);")
print("           CKM = PDG 2024 sines -> angles (asymmetric sigma); PMNS = NuFIT 6.0 bfp, sigma on the model's side")
for scale in ("MZ", "1e12"):
    RT = ratio_targets(scale)
    print(f"\n  ratio targets at mu = {scale}: " + ", ".join(f"{k}={v:.4e} (sig_log10 {s:.4f})" for k, (v, s) in RT.items()))
print("  CKM targets: " + ", ".join(f"{k}={t:.6f} rad (+{sp:.6f}/-{sm:.6f})" for k, (t, sp, sm) in CT.items()))
for lab, d in PT.items():
    print(f"  NuFIT 6.0 {lab}: " + ", ".join(f"{k}={t / D2R:.2f} deg (+{sp / D2R:.2f}/-{sm / D2R:.2f})" for k, (t, sp, sm) in d.items()))

RT_MZ = ratio_targets("MZ")
print("\n  code's own TARGETS against the data (pull of the code's target, M_Z, NuFIT IC24 NO):")
tp = honest_pulls(em.TARGETS, RT_MZ, CT, PT["IC24 NO"])
print("    " + ", ".join(f"{k} {em.TARGETS[k]:.3g} -> {tp[k]:+.1f}" for k in KEYS))

SUMMARY = {}
for name, R in BUILT.items():
    obs = R["obs"]
    print(f"\n  --- {name}, code-selected perms pe={R['pe']} pn={R['pn']} ---")
    for scale in ("MZ", "1e12"):
        RT = ratio_targets(scale)
        for lab, pt in PT.items():
            p = honest_pulls(obs, RT, CT, pt)
            c2 = sum(v * v for v in p.values())
            sf = stats.chi2.sf(c2, 12)
            SUMMARY[(name, scale, lab)] = (c2, sf)
            if scale == "MZ" and lab == "IC24 NO":
                print("    per observable (mu = M_Z, NuFIT IC24 NO):")
                for k in KEYS:
                    print(f"      {k:10s} model {obs[k]:.4e}  pull {p[k]:+.4g}  chi2 {p[k] ** 2:.4g}")
                cm = sum(p[k] ** 2 for k in RATIO_KEYS)
                cq = sum(p[k] ** 2 for k in ("theta12_q", "theta23_q", "theta13_q"))
                cl = sum(p[k] ** 2 for k in ("theta12_l", "theta23_l", "theta13_l"))
                print(f"    blocks: masses {cm:.4g} | CKM {cq:.4g} | PMNS {cl:.4g}")
            print(f"    mu={scale:4s} NuFIT {lab}: honest chi^2 = {c2:.6g} (12 dof), p = {sf:.3g};  "
                  f"code chi^2 = {em.chi2(obs, em.TARGETS)[0]:.2f}")

# ================================================================= P
print("\nP  PERMUTATION SELECTION under the honest score (mu = M_Z; masses do not depend on the perm)")
for name, R in BUILT.items():
    B = R["B"]
    mo = mass_obs(B["F"])
    rows = []
    for pe in itertools.permutations(range(3)):
        for pn in itertools.permutations(range(3)):
            ao, _, _ = angle_obs(B, pe, pn)
            hp = honest_pulls({**mo, **ao}, RT_MZ, CT, PT["IC24 NO"])
            rows.append((sum(hp[k] ** 2 for k in ("theta12_l", "theta23_l", "theta13_l")), pe, pn,
                         tuple(round(ao[k] / D2R, 2) for k in ("theta12_l", "theta23_l", "theta13_l"))))
    rows.sort()
    distinct = sorted(set(r[3] for r in rows))
    code_row = [r for r in rows if r[1] == R["pe"] and r[2] == R["pn"]][0]
    rank = rows.index(code_row) + 1
    print(f"  {name}: {len(distinct)} distinct PMNS angle triples over 36 perms")
    print(f"    honest-best PMNS chi^2 (IC24 NO) {rows[0][0]:.6g} at pe={rows[0][1]} pn={rows[0][2]} angles {rows[0][3]} deg")
    print(f"    code-selected perm: PMNS chi^2 {code_row[0]:.6g}, rank {rank}/36, angles {code_row[3]} deg")
    print(f"    worst: {rows[-1][0]:.6g}; all triples (deg): {distinct}")

# ================================================================= D
print("\nD  INERT INPUTS")
for name, af in CONFIGS.items():
    R = BUILT[name]
    base = {**mass_obs(R["B"]["F"]), **R["obs"]}
    rng = np.random.default_rng(0)
    same = True
    for _ in range(20):
        q = em.build_sector_charges()
        q["nu"] = rng.integers(0, 9, size=3).astype(float)
        B2 = build(af, charges=q, third=C_THIRD, signs=C_SIGNS)
        o2 = {**mass_obs(B2["F"]), **angle_obs(B2, R["pe"], R["pn"])[0]}
        same &= all(o2[k] == base[k] for k in KEYS)
    print(f"  {name}: 20 random nu-charge triples in {{0..8}}^3 leave all 12 observables bit-identical: {same}")
    dv = max(np.max(np.abs(angle_obs(R["B"], R["pe"], R["pn"], phi_order=po)[1] - em.rot12(2 * math.pi / 28)))
             for po in range(2, 13))
    print(f"  {name}: V_ckm independent of phi_order 2..12 (max |V - rot12(2pi/28)| = {dv:.1e})")

# ================================================================= L
print("\nL  DISCRETE-CHOICE LEDGER AND LOOK-ELSEWHERE SCANS (mu = M_Z, NuFIT IC24 NO)")
print("  ledger (source lines in vendored/main_emergance_2.py):")
LEDGER = [
    ("q_u, q_d, q_e: 9 integers", "selected against data", "docstring :346-348 'chosen so that ... approximate the observed SM hierarchies'"),
    ("q_nu: 3 integers", "inert", "F_n enters no scored observable (stage D)"),
    ("cab_denom = 28", "selected against data", "output theta12_q = 2pi/28 = input (G7)"),
    ("N_SOLAR = 36, N_REACTOR = 45", "selected against data", "named for the solar/reactor angles, :408-424"),
    ("(pe, pn) region permutations: 36", "selected against data", "argmin chi2 in search_best_lepton_regions"),
    ("phi_order = 5", "structural choice", "no effect on CKM (stage D); enters PMNS"),
    ("harmonics (6,5), w6 = w5 = 1, beta = 1", "structural choice", ":149-169, :326-332"),
    ("alpha = 3 (paper) or 1/Var(log lam) (current)", "structural choice", "paper :573 vs current :632-634"),
    ("N = 200, seed 42, n_steps 600, eta 0.01, keep_fraction 0.05", "structural choice", "main()"),
    ("triad = 3 lowest nonzero eigenvalues; 3 phase-ordered regions; QR orthonormalization", "structural choice", ""),
]
for a, b, c in LEDGER:
    print(f"    {a:78s} | {b:22s} | {c}")

# L1: charges per sector over {0..8}^3 (8 = largest charge the code uses), honest mass chi^2 per sector
from_names = {"u": ("mu/mt", "mc/mt"), "d": ("md/mb", "ms/mb"), "e": ("me/mtau", "mmu/mtau")}
Q_GRID = list(itertools.product(range(9), repeat=3))
for name, af in CONFIGS.items():
    Fb = BUILT[name]["B"]["F_base"]
    print(f"  L1 {name}: charge triples q in {{0..8}}^3 per sector ({len(Q_GRID)} each), honest mass chi^2 of that sector")
    for s, (k1, k2) in from_names.items():
        def sc(q):
            r1, r2 = em.mass_ratios(em.sector_weights(Fb, np.array(q, float), beta=1.0))
            return ((math.log10(r1) - math.log10(RT_MZ[k1][0])) / RT_MZ[k1][1]) ** 2 + \
                   ((math.log10(r2) - math.log10(RT_MZ[k2][0])) / RT_MZ[k2][1]) ** 2
        vals = np.array([sc(q) for q in Q_GRID])
        chosen = sc(tuple(int(x) for x in em.build_sector_charges()[s]))
        frac = np.mean(vals <= chosen + 1e-12)
        ib = int(np.argmin(vals))
        print(f"     {s}: chosen q={tuple(int(x) for x in em.build_sector_charges()[s])} chi2 {chosen:.6g}; "
              f"fraction of grid at least as good {frac:.4g} ({int(round(frac * len(Q_GRID)))}/{len(Q_GRID)}); "
              f"grid best q={Q_GRID[ib]} chi2 {vals[ib]:.6g}; grid median {np.median(vals):.6g}")

# L2: Cabibbo denominator n in 2..60 under the honest theta12_q score
t12, sp, sm = CT["theta12_q"]
pulls = {n: ((2 * math.pi / n) - t12) / (sp if 2 * math.pi / n > t12 else sm) for n in range(2, 61)}
order = sorted(pulls, key=lambda n: abs(pulls[n]))
print(f"  L2 cab_denom n in 2..60: honest theta12_q pull at n=28 {pulls[28]:+.4g}; rank of 28 by |pull| "
      f"{order.index(28) + 1}/59; next best n={order[1]} pull {pulls[order[1]]:+.4g}; "
      f"code-sigma pull at n=28 {((2 * math.pi / 28) - em.TARGETS['theta12_q']) / 0.2:+.4g}")

# L3: (N_SOLAR, N_REACTOR) in 2..60 x 2..60, perm minimized as the code does, honest PMNS chi^2
for name in CONFIGS:
    B = BUILT[name]["B"]
    grid = {}
    perms = list(itertools.permutations(range(3)))
    pre = {}
    R_ = list(B["regions"])
    for p in perms:
        pre[p] = em.build_geometric_unitary(B["gen_vecs"], [R_[i] for i in p])
    _, P23, _, _, _ = em.build_generation_operators(phi_order=5, cab_denom=28)
    for ns in range(2, 61):
        for nr in range(2, 61):
            dress = em.rot12(2 * math.pi / ns) @ P23 @ em.rot13(2 * math.pi / nr)
            best = None
            for pe in perms:
                for pn in perms:
                    a = em.mixing_angles_from_U(em.mixing_matrix(pre[pe], pre[pn] @ dress))
                    o = {"theta12_l": a[0], "theta23_l": a[1], "theta13_l": a[2]}
                    c = sum(((o[k] - t) / (sp_ if o[k] > t else sm_)) ** 2 for k, (t, sp_, sm_) in PT["IC24 NO"].items())
                    best = c if best is None else min(best, c)
            grid[(ns, nr)] = best
    vals = np.array(list(grid.values()))
    chosen = grid[(36, 45)]
    kb = min(grid, key=grid.get)
    print(f"  L3 {name}: (N_SOLAR, N_REACTOR) in [2..60]^2 ({len(grid)}), perm-minimized honest PMNS chi^2: "
          f"chosen (36,45) {chosen:.6g}; fraction at least as good {np.mean(vals <= chosen + 1e-12):.4g}; "
          f"grid best {kb} chi2 {grid[kb]:.6g}; grid median {np.median(vals):.6g}; "
          f"cells with chi2 <= 11.34 (3 dof, p=0.01): {int(np.sum(vals <= 11.34))}")

# L4: trial-factor bookkeeping for the data-selected choices (ranges are declared assumptions)
print("  L4 trial factor of data-selected choices (declared ranges; Bonferroni on the honest p):")
for lab, qn, dn in (("narrow: q in 0..8, denominators 2..60", 9, 59), ("wide: q in 0..10, denominators 2..100", 11, 99)):
    log10N = 9 * math.log10(qn) + 3 * math.log10(dn) + math.log10(36)
    print(f"    {lab}: N_trials = {qn}^9 * {dn}^3 * 36 = 10^{log10N:.3f}")
LOG10N = {"narrow": 9 * math.log10(9) + 3 * math.log10(59) + math.log10(36),
          "wide": 9 * math.log10(11) + 3 * math.log10(99) + math.log10(36)}


def log10_chi2_sf(x, k):
    """log10 of the chi^2 survival function; scipy where finite, else the leading asymptotic of the upper incomplete
    gamma, Q(a, y) ~ y^(a-1) e^(-y) / Gamma(a), a = k/2, y = x/2 (validated against scipy below)."""
    v = stats.chi2.logsf(x, k)
    if np.isfinite(v):
        return v / math.log(10)
    a, y = k / 2, x / 2
    return ((a - 1) * math.log(y) - y - math.lgamma(a)) / math.log(10)


for x in (300.0, 600.0, 1200.0):
    a, y = 6.0, x / 2
    asym = ((a - 1) * math.log(y) - y - math.lgamma(a)) / math.log(10)
    print(f"    asymptotic log10 sf check at chi^2 {x:g}, 12 dof: scipy {stats.chi2.logsf(x, 12) / math.log(10):.6f}, "
          f"asymptotic {asym:.6f}")
for name in CONFIGS:
    c2, sf = SUMMARY[(name, "MZ", "IC24 NO")]
    lp = log10_chi2_sf(c2, 12)
    print(f"    {name}: honest chi^2 {c2:.6g}, log10 p = {lp:.6g}; log10(N p) narrow {lp + LOG10N['narrow']:.6g}, "
          f"wide {lp + LOG10N['wide']:.6g} (adjusted p = min(1, N p))")
    for blk, ks in (("CKM only (3 dof)", ("theta12_q", "theta23_q", "theta13_q")),
                    ("PMNS only (3 dof)", ("theta12_l", "theta23_l", "theta13_l"))):
        p_ = honest_pulls(BUILT[name]["obs"], RT_MZ, CT, PT["IC24 NO"])
        cb = sum(p_[k] ** 2 for k in ks)
        print(f"      {blk}: chi^2 {cb:.6g}, log10 p = {log10_chi2_sf(cb, 3):.6g}")
print("    data-selected discrete choices: 9 charges + 3 denominators + 1 perm pair = 13 vs 12 scored observables")

print("\nDONE" + (" with failures: " + str(FAILS) if FAILS else ""))
