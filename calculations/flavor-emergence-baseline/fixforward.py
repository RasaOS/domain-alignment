"""flavor-emergence-baseline, fix-forward (crew item #9): answers adversary objections 1-5 (files/R1-adversary.md).

Imports emergence_baseline.py (which re-runs its own stages G..L and checks, stdout suppressed) and adds:
  V  ground truth for the new machinery (shift invariance, vectorized angle extractor, L3 reproduced, code-score
     decomposition re-adds to the captured 11.8969, fast gen-vector builder == eb.build)
  T  tally: shift classes and distinct ratio pairs per sector (objection 1)
  C  L1/L2/L3 re-run under the code's own em.chi2 with its TARGETS and sigma (objection 2); declared 5% rule
  F  corrected trial factors + fraction of the discrete space reaching code chi^2 <= 11.8969 (objection 3)
  J  joint scan: degenerate eigenspace x 4 sign classes x 36 perms x (N_SOLAR, N_REACTOR) in [2..60]^2,
     honest PMNS chi^2 (NuFIT 6.0 IC24 NO) and smallest theta13_l (objection 5)
"""
import contextlib, io, itertools, math, sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf):
    import emergence_baseline as eb  # noqa: E402  (runs the baseline's stages and checks)
em = eb.em
D2R = eb.D2R
FAILS = []


def check(name, ok, info=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({info})" if info else ""))
    if not ok:
        FAILS.append(name)


PAPER = "paper (alpha=3)"
CUR = "current (alpha=1/Var log lam)"
CFG = {PAPER: 3.0, CUR: None}
RT = eb.ratio_targets("MZ")
CT = eb.ckm_targets()
PT = eb.pmns_targets()["IC24 NO"]
LKEYS = ("theta12_l", "theta23_l", "theta13_l")
SECT = {"u": ("mu/mt", "mc/mt"), "d": ("md/mb", "ms/mb"), "e": ("me/mtau", "mmu/mtau")}
Q_GRID = list(itertools.product(range(9), repeat=3))
CLASSES = [q for q in Q_GRID if min(q) == 0]          # one representative per shift class q + (k,k,k)
NGRID = [(ns, nr) for ns in range(2, 61) for nr in range(2, 61)]
PERMS = list(itertools.permutations(range(3)))
PAIRS = [(pe, pn) for pe in PERMS for pn in PERMS]
TARGET_LEP = np.array([em.TARGETS[k] for k in LKEYS])

print("# flavor-emergence-baseline: fix-forward (item #9, adversary objections 1-5)")

# ---------------------------------------------------------------- vectorized machinery
_, P23, _, _, _ = em.build_generation_operators(phi_order=5, cab_denom=28)
DRESS = np.array([em.rot12(2 * math.pi / ns) @ P23 @ em.rot13(2 * math.pi / nr) for ns, nr in NGRID])  # (3481,3,3)


def angles_vec(U):
    """Vectorized em.mixing_angles_from_U over leading axes; returns (..., 3) = theta12, theta23, theta13."""
    A = np.abs(U)
    s13 = A[..., 0, 2]
    c13 = np.sqrt(np.maximum(0.0, 1.0 - s13 ** 2))
    small = c13 < 1e-12
    cs = np.where(small, 1.0, c13)
    t12 = np.where(small, 0.0, np.arcsin(np.clip(A[..., 0, 1] / cs, -1, 1)))
    t23 = np.where(small, 0.0, np.arcsin(np.clip(A[..., 1, 2] / cs, -1, 1)))
    t13 = np.where(small, math.pi / 2, np.arcsin(np.minimum(s13, 1.0)))
    return np.stack([t12, t23, t13], axis=-1)


PT_T = np.array([PT[k][0] for k in LKEYS])
PT_P = np.array([PT[k][1] for k in LKEYS])
PT_M = np.array([PT[k][2] for k in LKEYS])


def honest_lep(ang):
    """Honest PMNS chi^2 (IC24 NO, sigma on the model's side), vectorized over leading axes."""
    d = ang - PT_T
    return np.sum((d / np.where(d > 0, PT_P, PT_M)) ** 2, axis=-1)


def code_lep(ang):
    """The code's em.chi2 lepton-angle terms: sigma = 0.2 rad, code TARGETS."""
    return np.sum(((ang - TARGET_LEP) / 0.2) ** 2, axis=-1)


B0 = eb.build(3.0)                       # this machine's eigh pick; cols 0,1 as eigh returns them
REG = list(B0["regions"])


def gen_vecs_for(c, sg):
    g = B0["gen_vecs"].copy()
    v = B0["deg_basis"] @ np.asarray(c, float)
    g[:, 2] = v / np.linalg.norm(v)
    g[:, 0] *= sg[0]
    g[:, 1] *= sg[1]
    return g


def perm_unitaries(gv):
    return {p: em.build_geometric_unitary(gv, [REG[i] for i in p]) for p in PERMS}


def scan_angles(gv):
    """Angles for all 36 perm pairs x 3481 N cells: shape (36, 3481, 3)."""
    Q = perm_unitaries(gv)
    M = np.array([Q[pe].conj().T @ Q[pn] for pe, pn in PAIRS])     # (36,3,3)
    U = np.einsum("aij,njk->anik", M, DRESS)
    return angles_vec(U)


# ================================================================= V
print("\nV  GROUND TRUTH")
npass = _buf.getvalue().count("[PASS]")
nfail = _buf.getvalue().count("[FAIL]")
check("V1 imported emergence_baseline: all its checks pass again", nfail == 0 and not eb.FAILS and npass == 20,
      f"{npass} PASS, {nfail} FAIL")

mx = 0.0
rng = np.random.default_rng(11)
for s in SECT:
    for af in CFG.values():
        Fb = eb.build(af)["F_base"] if af is None else B0["F_base"]
        for q in [tuple(em.build_sector_charges()[s])] + [tuple(rng.integers(0, 9, 3)) for _ in range(50)]:
            r0 = np.array(em.mass_ratios(em.sector_weights(Fb, np.array(q, float))))
            for k in range(-3, 4):
                rk = np.array(em.mass_ratios(em.sector_weights(Fb, np.array(q, float) + k)))
                mx = max(mx, np.max(np.abs(rk / r0 - 1)))
check("V2 mass ratios invariant under q -> q + (k,k,k), k in -3..3 (3 sectors, 2 alphas, chosen + 50 random q)",
      mx < 1e-12, f"max rel dev {mx:.1e}")

mx = 0.0
for _ in range(1000):
    Z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    Uq, _ = np.linalg.qr(Z)
    mx = max(mx, np.max(np.abs(angles_vec(Uq) - np.array(em.mixing_angles_from_U(Uq)))))
R_P = eb.BUILT[PAPER]
mx2 = np.max(np.abs(angles_vec(R_P["U"]) - np.array(em.mixing_angles_from_U(R_P["U"]))))
check("V3 vectorized angle extractor == em.mixing_angles_from_U (1000 random unitaries + captured U_PMNS)",
      max(mx, mx2) < 1e-13, f"{mx:.1e}, {mx2:.1e}")

gv_cap = gen_vecs_for(eb.C_THIRD, eb.C_SIGNS)
dg = np.max(np.abs(gv_cap - eb.build(3.0, third=eb.C_THIRD, signs=eb.C_SIGNS)["gen_vecs"]))
check("V6 fast gen-vector builder == eb.build(third, signs) gen_vecs", dg < 1e-14, f"{dg:.1e}")

ANG_CAP = scan_angles(gv_cap)                         # (36, 3481, 3) at the captured basis
H_CAP = honest_lep(ANG_CAP)
C_CAP = code_lep(ANG_CAP)
hgrid = H_CAP.min(axis=0)
i3645 = NGRID.index((36, 45))
ib = int(np.argmin(hgrid))
frac = np.mean(hgrid <= hgrid[i3645] + 1e-12)
check("V4 vectorized scan reproduces baseline L3 (chosen 3834.32, fraction 0.5587, best (18,8) 1883.89)",
      abs(hgrid[i3645] - 3834.32) < 0.01 and abs(frac - 0.5587) < 5e-5 and NGRID[ib] == (18, 8)
      and abs(hgrid[ib] - 1883.89) < 0.01, f"{hgrid[i3645]:.6g}, {frac:.4g}, {NGRID[ib]} {hgrid[ib]:.6g}")


# code-score decomposition at the code's choices (paper alpha=3, captured basis)
def sector_code(Fb, s, q):
    r = em.mass_ratios(em.sector_weights(Fb, np.array(q, float)))
    return sum(((math.log10(x) - math.log10(em.TARGETS[k])) / 0.3) ** 2 for x, k in zip(r, SECT[s]))


def sector_honest(Fb, s, q):
    r = em.mass_ratios(em.sector_weights(Fb, np.array(q, float)))
    return sum(((math.log10(x) - math.log10(RT[k][0])) / RT[k][1]) ** 2 for x, k in zip(r, SECT[s]))


Bcap = R_P["B"]


def ckm_code(n):
    ao, _, _ = eb.angle_obs(Bcap, R_P["pe"], R_P["pn"], cab_denom=n)
    return sum(((ao[k] - em.TARGETS[k]) / 0.2) ** 2 for k in ("theta12_q", "theta23_q", "theta13_q"))


qc = em.build_sector_charges()
parts = {s: sector_code(B0["F_base"], s, qc[s]) for s in SECT}
ck28 = ckm_code(28)
pmns_code_min = C_CAP[:, i3645].min()
tot = sum(parts.values()) + ck28 + pmns_code_min
check("V5 code-score decomposition (u + d + e + CKM + perm-min PMNS) re-adds to captured 11.8969", abs(tot - 11.8969) < 5e-4,
      f"{tot:.6f} = u {parts['u']:.4f} + d {parts['d']:.4f} + e {parts['e']:.4f} + CKM {ck28:.4f} + PMNS {pmns_code_min:.4f}")

if FAILS:
    print("\nGROUND TRUTH FAILED; no new number is quoted.", FAILS)
    sys.exit(1)

# ================================================================= T
print("\nT  TALLY (objection 1)")
print(f"  shift classes in {{0..8}}^3: {len(CLASSES)} of {len(Q_GRID)} (= 9^3 - 8^3, reps with min q = 0)")
for name, af in CFG.items():
    Fb = B0["F_base"] if af == 3.0 else eb.build(None)["F_base"]
    for s in SECT:
        allr = {tuple(np.round(np.log10(em.mass_ratios(em.sector_weights(Fb, np.array(q, float)))), 10)) for q in Q_GRID}
        clr = {tuple(np.round(np.log10(em.mass_ratios(em.sector_weights(Fb, np.array(q, float)))), 10)) for q in CLASSES}
        print(f"  {name} {s}: distinct (m1/m3, m2/m3) pairs over 729 triples {len(allr)}, over 217 classes {len(clr)}")
print("  independent charge parameters: 2 per sector (differences), 6 for u,d,e; q_nu inert (baseline stage D)")

# honest L1 recount with a tie tolerance, on both footings (729 triples / 217 classes)
print("  honest L1 recount (paper alpha=3, M_Z), ties at relative tolerance 1e-9:")
for s in SECT:
    chosen = sector_honest(B0["F_base"], s, qc[s])
    v729 = np.array([sector_honest(B0["F_base"], s, q) for q in Q_GRID])
    v217 = np.array([sector_honest(B0["F_base"], s, q) for q in CLASSES])
    tol = 1e-9 * chosen
    print(f"    {s}: chosen chi2 {chosen:.6g}; at least as good: {int(np.sum(v729 <= chosen + tol))}/729 triples, "
          f"{int(np.sum(v217 <= chosen + tol))}/217 classes; class-grid best {v217.min():.6g}")

# ================================================================= C
print("\nC  TUNING UNDER THE AUTHOR'S OWN OBJECTIVE (em.chi2: code TARGETS, sigma_log 0.3, sigma 0.2 rad); rule: best 5%")
SEL = {}
for name, af in CFG.items():
    Fb = B0["F_base"] if af == 3.0 else eb.build(None)["F_base"]
    print(f"  L1c {name}: charges by shift class (217 per sector)")
    for s in SECT:
        chosen = sector_code(Fb, s, qc[s])
        v = np.array([sector_code(Fb, s, q) for q in CLASSES])
        f = np.mean(v <= chosen * (1 + 1e-9) + 1e-12)
        rank = int(np.sum(v < chosen * (1 - 1e-9) - 1e-12)) + 1
        bq = CLASSES[int(np.argmin(v))]
        SEL[(name, s)] = f <= 0.05
        print(f"     {s}: chosen q={tuple(int(x) for x in qc[s])} code chi2 {chosen:.6g}; rank {rank}/217; "
              f"fraction at least as good {f:.4g} ({int(round(f * 217))}/217); class best q={bq} {v.min():.6g}; "
              f"median {np.median(v):.6g} -> {'SELECTED' if f <= 0.05 else 'not selected'}")
ck = {n: ckm_code(n) for n in range(2, 61)}
f2 = np.mean([ck[n] <= ck[28] + 1e-12 for n in ck])
r2 = sorted(ck, key=ck.get)
SEL["cab"] = f2 <= 0.05
print(f"  L2c cab_denom n in 2..60: code CKM chi2 at n=28 {ck[28]:.6g}; rank {r2.index(28) + 1}/59; fraction at least as "
      f"good {f2:.4g}; best n={r2[0]} {ck[r2[0]]:.6g}; next n={r2[1]} {ck[r2[1]]:.6g} -> "
      f"{'SELECTED' if SEL['cab'] else 'not selected'}")
cgrid = C_CAP.min(axis=0)
f3 = np.mean(cgrid <= cgrid[i3645] + 1e-12)
kb = int(np.argmin(cgrid))
SEL["N"] = f3 <= 0.05
print(f"  L3c (N_SOLAR, N_REACTOR) in [2..60]^2, perm-minimized code PMNS chi2 (captured basis): chosen (36,45) "
      f"{cgrid[i3645]:.6g}; rank {int(np.sum(cgrid < cgrid[i3645] - 1e-12)) + 1}/3481; fraction at least as good {f3:.4g}; "
      f"best {NGRID[kb]} {cgrid[kb]:.6g}; median {np.median(cgrid):.6g} -> {'SELECTED' if SEL['N'] else 'not selected'}")
for name in CFG:
    nsec = sum(SEL[(name, s)] for s in SECT)
    tally = 2 * nsec + int(SEL["cab"]) + 2 * int(SEL["N"]) + 1
    print(f"  fair tally {name}: 2 x {nsec} selected sectors + cab {int(SEL['cab'])} + N pair {2 * int(SEL['N'])} + perm pair 1 "
          f"= {tally} data-selected choices vs 12 scored observables -> refutation clause "
          f"{'TRIPS (fewer than 12)' if tally < 12 else 'does not trip'}; ledger maximum 6 + 1 + 2 + 1 = 10")

# ================================================================= F
print("\nF  LOOK-ELSEWHERE (objection 3)")
for lab, nq, nN, npm in (("217^3 classes x 59 denominators x 36 perms (N not counted)", 217, 0, 36),
                         ("217^3 x 59 x 7 distinct perm outcomes (N not counted)", 217, 0, 7),
                         ("217^3 x 59^3 x 36 (N counted)", 217, 2, 36),
                         ("record's original: 9^9 x 59^3 x 36", None, 2, 36)):
    l10 = (9 * math.log10(9) if nq is None else 3 * math.log10(nq)) + (1 + nN) * math.log10(59) + math.log10(npm)
    print(f"  trial factor {lab}: 10^{l10:.3f}")
Fb = B0["F_base"]
cu = np.array([sector_code(Fb, "u", q) for q in CLASSES])
cd = np.array([sector_code(Fb, "d", q) for q in CLASSES])
ce = np.array([sector_code(Fb, "e", q) for q in CLASSES])
ckv = np.array([ck[n] for n in range(2, 61)])
T0 = tot + 1e-9
A = np.sort((cu[:, None] + cd[None, :]).ravel())
Bv = (ce[:, None] + ckv[None, :]).ravel()


def count_le(pm_vals):
    return sum(int(np.sum(np.searchsorted(A, T0 - p - Bv, side="right"))) for p in pm_vals)


space_full = len(CLASSES) ** 3 * 59 * len(NGRID)
n_full = count_le(cgrid)
space_fixN = len(CLASSES) ** 3 * 59
n_fixN = count_le([cgrid[i3645]])
print(f"  configurations with code chi2 <= {tot:.4f} (paper alpha=3, captured basis, perm = code argmin):")
print(f"    full space 217^3 x 59 x 3481 = {space_full:.4e}: {n_full} ({n_full / space_full:.3e})")
print(f"    N fixed at (36,45), 217^3 x 59 = {space_fixN:.4e}: {n_fixN} ({n_fixN / space_fixN:.3e})")
print(f"    medians of the parts: u {np.median(cu):.4g}, d {np.median(cd):.4g}, e {np.median(ce):.4g}, "
      f"CKM {np.median(ckv):.4g}, PMNS {np.median(cgrid):.4g}")

# ================================================================= J
print("\nJ  JOINT SCAN (objection 5): eigenspace x sign class x 36 perms x N in [2..60]^2, honest PMNS chi2 IC24 NO")
mult = B0["deg_basis"].shape[1]
rngj = np.random.default_rng(2026)
SIGNS = list(itertools.product((1, -1), repeat=2))
cands = []          # (chi2, c, sg, pair index, N index)
t13min = (9.0, None)
t13_fixN = (9.0, None)
t13_fixN_code = (9.0, None)
nsamp = 0
for sg in SIGNS:
    loc = []
    for _ in range(300):
        c = rngj.normal(size=mult)
        ang = scan_angles(gen_vecs_for(c, sg))
        H = honest_lep(ang)
        nsamp += 1
        a, n = np.unravel_index(int(np.argmin(H)), H.shape)
        loc.append((float(H[a, n]), c, sg, int(a), int(n)))
        a3, n3 = np.unravel_index(int(np.argmin(ang[..., 2])), H.shape)
        if ang[a3, n3, 2] < t13min[0]:
            t13min = (float(ang[a3, n3, 2]), (c, sg, int(a3), int(n3), float(H[a3, n3])))
        af = int(np.argmin(ang[:, i3645, 2]))
        if ang[af, i3645, 2] < t13_fixN[0]:
            t13_fixN = (float(ang[af, i3645, 2]), (c, sg, af))
        ac = int(np.argmin(code_lep(ang[:, i3645])))
        if ang[ac, i3645, 2] < t13_fixN_code[0]:
            t13_fixN_code = (float(ang[ac, i3645, 2]), (c, sg, ac))
    loc.sort(key=lambda r: r[0])
    print(f"  sign class {sg}: 300 random vectors; best honest PMNS chi2 {loc[0][0]:.6g} at pair "
          f"{PAIRS[loc[0][3]]}, N {NGRID[loc[0][4]]}; median of per-vector minima {np.median([r[0] for r in loc]):.6g}")
    cands += loc[:5]


def single_U(c, sg, a, n):
    gv = gen_vecs_for(c, sg)
    pe, pn = PAIRS[a]
    Qe = em.build_geometric_unitary(gv, [REG[i] for i in pe])
    Qn = em.build_geometric_unitary(gv, [REG[i] for i in pn])
    return em.mixing_matrix(Qe, Qn @ DRESS[n])


def pulls_fixed(c, sg, a, n):
    d = angles_vec(single_U(c, sg, a, n)) - PT_T
    return d / np.where(d > 0, PT_P, PT_M)


best = min(cands, key=lambda r: r[0])
for r in cands:
    chi, c, sg, a, n = r
    for _ in range(3):
        sol = least_squares(pulls_fixed, c, args=(sg, a, n), xtol=1e-12, ftol=1e-12, gtol=1e-12)
        c = sol.x
        H = honest_lep(scan_angles(gen_vecs_for(c, sg)))
        a, n = np.unravel_index(int(np.argmin(H)), H.shape)
        a, n = int(a), int(n)
        chi = float(H[a, n])
    if chi < best[0]:
        best = (chi, c, sg, a, n)
angb = angles_vec(single_U(best[1], best[2], best[3], best[4])) / D2R
print(f"  refined ({len(cands)} candidates x 3 rounds of least_squares at fixed perm/N + full rescan):")
print(f"    joint minimum honest PMNS chi2 {best[0]:.6g} (3 dof) at sign {best[2]}, pair {PAIRS[best[3]]}, "
      f"N {NGRID[best[4]]}; angles {angb[0]:.2f} / {angb[1]:.2f} / {angb[2]:.2f} deg "
      f"(NuFIT IC24 NO {PT_T[0] / D2R:.2f} / {PT_T[1] / D2R:.2f} / {PT_T[2] / D2R:.2f})")
print(f"    pulls {np.array2string(pulls_fixed(best[1], best[2], best[3], best[4]), precision=4)}; "
      f"reaches chi2 <= 11.34 (p = 0.01, 3 dof): {best[0] <= 11.34}")
for lab, d in eb.pmns_targets().items():
    o = {k: x for k, x in zip(LKEYS, angb * D2R)}
    c2 = sum(((o[k] - t) / (sp if o[k] > t else sm)) ** 2 for k, (t, sp, sm) in d.items())
    print(f"    same point vs NuFIT 6.0 {lab}: chi2 {c2:.6g}")


# smallest theta13: sampled minimum, then descent on s13 from it
def s13_res(c, sg, a, n):
    return np.array([np.abs(single_U(c, sg, a, n))[0, 2]])


c, sg, a, n, h = t13min[1]
sol = least_squares(s13_res, c, args=(sg, a, n), xtol=1e-14, ftol=1e-14, gtol=1e-14)
t13_desc = math.asin(min(1.0, abs(s13_res(sol.x, sg, a, n)[0])))
print(f"  smallest theta13_l: sampled {t13min[0] / D2R:.4f} deg ({nsamp} vectors x 36 perms x 3481 N; honest chi2 there "
      f"{h:.6g}, pair {PAIRS[a]}, N {NGRID[n]}); after descent at that perm/N {t13_desc / D2R:.4g} deg")
print(f"  smallest theta13_l at N = (36,45): any perm {t13_fixN[0] / D2R:.4f} deg; code-selected perm (em.chi2 argmin) "
      f"{t13_fixN_code[0] / D2R:.4f} deg (stage B reported 16.4 deg for 2 sign classes x 400 vectors)")

print("\nDONE" + (" with failures: " + str(FAILS) if FAILS else ""))
