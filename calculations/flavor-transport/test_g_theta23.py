#!/usr/bin/env python3
"""
TEST G - does "degenerate neutrino + alignment" PREDICT near-maximal theta_23,
or merely PERMIT any value?

Bridge under test (HYPOTHESIS; the job is to BREAK it, not confirm it):
  transport layer = triad-OPEN = free-orientation / DEGENERATE fiber = neutrinos;
  "oscillation = flavor transport"  =>  theta_23 near-maximal (~45-49 deg).

The author's own registered flavor construction (flavor-alignment.md +
spectral-triple.md), treated as the MODEL SPEC (not as truth):
  - Sector Hermitians H_f = Y_f Y_f^dag; eigenvalues = mass^2 spectra;
    U_PMNS = U_e^dag U_nu  (relative eigenbasis orientation).
  - Thm 1: H_nu has a 2D degenerate eigenspace E (mu-tau plane, H_nu|_E ~ I);
    a free SO(2) rotation R(theta) in E leaves H_nu + all NCG axioms invariant
    but shifts theta_23 (theta_12, theta_13 fixed).
  - Thm 2-3: unique linear relational operator A = a*H_e + b*H_nu; misalignment
    functional  E(theta) = || [H_e, R(theta) H_nu R(theta)^dag] ||_F^2  has a
    "unique global minimum theta*" that "fixes theta_23", claimed numerically to
    sit at near-maximal atmospheric mixing.

TEST G implements the mechanism EXACTLY and asks the honest question: what does
argmin E(theta) actually DO to theta_23?

Two faithful facts drive everything:
  (A) With the premise TAKEN LITERALLY (H_nu|_E proportional to I, exactly
      degenerate), R(theta) H_nu R(theta)^dag = H_nu on E, so E(theta) is FLAT
      (constant) -> the functional selects NOTHING. Pure PERMIT.
  (B) With a small non-degeneracy eps (>0) that gives the functional a slope,
      argmin makes H_e and H_nu CO-DIAGONAL on E (they commute) -> the PMNS
      mu-tau block becomes trivial -> theta_23 -> 0 (or the mu<->tau swap 90),
      i.e. MINIMAL mixing, the OPPOSITE of maximal. And theta* just tracks H_e's
      own orientation phi_e (the value is inherited from the charged leptons).

Neither branch predicts 45 deg. The observed ~49 deg is an INPUT.

Deterministic (all RNG seeded). numpy/scipy only. No absolute paths.
Run from repo root:  python3 calculations/flavor-transport/test_g_theta23.py
"""

import numpy as np
from scipy.optimize import minimize_scalar

SEED = 20260719

# ----------------------------------------------------------------------
# GROUND TRUTH (hardcoded anchors)
# ----------------------------------------------------------------------
M_E, M_MU, M_TAU = 0.51099895, 105.6583755, 1776.86     # MeV
MMU2, MTAU2 = M_MU**2, M_TAU**2                          # H_e eigenvalues on E
# NuFIT-5.2 normal ordering (deg) -- the observed target we try to PREDICT
TH23_OBS = 49.0                                          # near-maximal


# ======================================================================
# 2D (mu-tau block E) -- the exact, interpretable core of the mechanism
# ======================================================================
def r2(t):
    c, s = np.cos(t), np.sin(t)
    return np.array([[c, -s], [s, c]])

def He2(phi):
    """Charged-lepton Hermitian on E: nondegenerate (m_mu^2 != m_tau^2),
    eigen-orientation phi (H_e's OWN mu-tau angle)."""
    return r2(phi) @ np.diag([MMU2, MTAU2]) @ r2(phi).T

def Hnu2(lam, eps):
    """Neutrino Hermitian on E: degenerate block, eps = non-degeneracy.
    eps == 0  ->  lam*I  (the literal premise H_nu|_E ~ I)."""
    return np.diag([lam, lam + eps])

def Emis2(t, H_e, H_nu):
    Rt = r2(t)
    Hn = Rt @ H_nu @ Rt.T
    C = H_e @ Hn - Hn @ H_e
    return float(np.sum(C * C))

def fold_theta23(psi_rad):
    """Physical atmospheric angle from a 2x2 PMNS-block rotation by psi.
    Reduce mod the mu<->tau swap (period 90 deg) and fold into [0,45]:
    0 = no mixing (minimal), 45 = maximal."""
    g = np.degrees(psi_rad) % 90.0
    return min(g, 90.0 - g)

def argmin2(H_e, H_nu, ngrid=1441):
    ts = np.linspace(0.0, np.pi, ngrid, endpoint=False)
    vs = np.array([Emis2(t, H_e, H_nu) for t in ts])
    k = int(np.argmin(vs))
    lo, hi = ts[(k - 1) % ngrid], ts[(k + 1) % ngrid]
    if hi < lo:
        hi += np.pi
    res = minimize_scalar(Emis2, bounds=(lo, hi), args=(H_e, H_nu),
                          method="bounded", options={"xatol": 1e-13})
    return res.x % np.pi, res.fun, ts, vs

def count_minima(vs, rtol=1e-6):
    n = len(vs)
    thr = vs.min() + rtol * (vs.max() - vs.min() + 1e-300)
    idx = [i for i in range(n)
           if vs[i] <= vs[(i - 1) % n] and vs[i] <= vs[(i + 1) % n] and vs[i] <= thr]
    # collapse adjacent plateau indices
    merged = []
    for i in idx:
        if not merged or (i - merged[-1]) > 3:
            merged.append(i)
    return len(merged), idx


# ======================================================================
# GATE  (must PASS): reproduce the Thm-3 mechanism's well-posedness
# ======================================================================
print("=" * 72)
print("GATE: reproduce Thm-3 -- real-analytic, pi-periodic, unique min on the")
print("      fundamental domain, E(theta*)->0, theta* = H_e's orientation phi_e")
print("=" * 72)

phi_e = 0.7139                       # H_e's own mu-tau eigen-orientation (rad)
lam, eps = 3.0, 1e-3 * MMU2          # small non-degeneracy so functional has slope
H_e = He2(phi_e)
H_nu = Hnu2(lam, eps)
t_star, E_min, ts, vs = argmin2(H_e, H_nu)
scale = vs.max()                     # ~ (m_mu^2 m_tau^2) magnitude

# (i) real-analytic: E(theta) is a finite trig polynomial -> low-order Fourier
c = np.fft.rfft(vs) / len(vs)
tail = np.sum(np.abs(c[5:]))
analytic_ok = tail < 1e-8 * abs(c[0])

# (ii) pi-periodic (relative to scale)
per_err = max(abs(Emis2(t, H_e, H_nu) - Emis2(t + np.pi, H_e, H_nu))
              for t in [0.1, 0.7, 1.3]) / scale

# (iii) minima: 2 on [0,pi) (the mu<->tau swap), UNIQUE on fundamental [0,pi/2)
nmin_full, _ = count_minima(vs)
half = vs[: len(vs) // 2]
nmin_half, _ = count_minima(half)

# (iv) E(theta*)->0 relative to scale
Emin_rel = E_min / scale

# (v) theta* == phi_e (mod pi/2 swap)
dphi = min(abs((t_star - phi_e) % (np.pi / 2)),
           (np.pi / 2) - abs((t_star - phi_e) % (np.pi / 2)))

print(f"  (i)   real-analytic (Fourier tail/DC = {tail/abs(c[0]):.2e})      -> {analytic_ok}")
print(f"  (ii)  pi-periodic  (rel |E(t)-E(t+pi)| = {per_err:.2e})")
print(f"  (iii) minima on [0,pi) = {nmin_full}  (= the mu<->tau swap);  "
      f"minima on fundamental [0,pi/2) = {nmin_half}  (UNIQUE)")
print(f"  (iv)  E(theta*)/scale = {Emin_rel:.2e}   (-> 0: sectors co-diagonalize)")
print(f"  (v)   theta* = {t_star:.4f} rad ,  phi_e = {phi_e:.4f} ,  |match mod pi/2| = {dphi:.2e}")

gate_pass = (analytic_ok and per_err < 1e-9 and nmin_half == 1
             and Emin_rel < 1e-6 and dphi < 1e-5)
print(f"  GATE: {'PASS' if gate_pass else 'FAIL'}")

# The load-bearing consequence of the gate itself:
psi_at_min = (t_star - phi_e)        # PMNS mu-tau block = r2(theta*-phi_e)
th23_at_min = fold_theta23(psi_at_min)
print(f"  >> AT THE MINIMUM: PMNS mu-tau mixing psi = theta*-phi_e = {psi_at_min:+.2e} rad")
print(f"     => folded theta_23 = {th23_at_min:.3f} deg  (0 = MINIMAL, not 45).")
print(f"     The alignment functional co-diagonalizes the sectors -> NO genuine")
print(f"     mu-tau mixing.  'Near-maximal' is NOT where argmin lives.")

# ----------------------------------------------------------------------
# CLAIM 0 (the sharpest PERMIT result): exact degeneracy -> FLAT functional
# ----------------------------------------------------------------------
print()
print("=" * 72)
print("CLAIM 0: take the premise LITERALLY -- H_nu|_E proportional to I (eps=0).")
print("=" * 72)
H_nu_exact = Hnu2(lam, 0.0)           # = lam * I exactly
vs0 = np.array([Emis2(t, H_e, H_nu_exact) for t in ts])
flat_spread = (vs0.max() - vs0.min())
# reference: the eps-broken functional's own range (the slope eps buys you)
ref_range = vs.max() - vs.min()
flat_rel = flat_spread / ref_range
print(f"  range of E(theta) with exact degeneracy = {flat_spread:.3e}")
print(f"  range of E(theta) with eps-broken degen. = {ref_range:.3e}")
print(f"  ratio (flat range / broken range) = {flat_rel:.2e}  (machine zero => FLAT)")
print(f"  => E(theta) is FLAT: every theta is an equal minimizer.")
flat_ok = flat_rel < 1e-12
print(f"  VERDICT claim-0: the mechanism, on its own stated premise, PREDICTS")
print(f"  NOTHING about theta_23 -- it PERMITS all values equally. "
      f"{'PASS(flat)' if flat_ok else 'FAIL'}")

# ----------------------------------------------------------------------
# CLAIM 1: ENSEMBLE -- is the predicted theta_23 clustered near 45 deg?
# ----------------------------------------------------------------------
print()
print("=" * 72)
print("CLAIM 1: ENSEMBLE (>=2000 draws) -- distribution of predicted theta_23")
print("=" * 72)
rng = np.random.default_rng(SEED)
N = 4000
th23 = np.empty(N)
tstar_minus_phi = np.empty(N)
for i in range(N):
    phi = rng.uniform(0.0, np.pi)                  # H_e orientation (uniform)
    lm = rng.uniform(1.0, 5.0)                     # a/b via neutrino scale
    ep = rng.uniform(1e-4, 1e-1) * lm              # small non-degeneracy
    He = He2(phi)
    Hn = Hnu2(lm, ep)
    ts_i, _, _, _ = argmin2(He, Hn, ngrid=721)
    # residual mod the mu<->tau swap period pi/2 (theta* = phi_e <=> residual 0)
    tstar_minus_phi[i] = ((ts_i - phi + np.pi/4) % (np.pi/2)) - np.pi/4
    th23[i] = fold_theta23(ts_i - phi)

mean23, std23 = th23.mean(), th23.std()
frac45 = np.mean(np.abs(th23 - 45.0) <= 10.0)      # 45 +/- 10
frac_min = np.mean(th23 <= 5.0)                     # near-minimal corner
print(f"  N = {N} draws of (H_e orientation phi, neutrino scale, eps)")
print(f"  folded theta_23:  mean = {mean23:.3f} deg , std = {std23:.3f} deg , "
      f"max = {th23.max():.3f} deg")
print(f"  fraction within 45 +/- 10 deg (near-maximal) = {frac45:.4f}")
print(f"  fraction within 0..5 deg     (near-MINIMAL)  = {frac_min:.4f}")
print(f"  |theta* - phi_e| mod swap (should be ~0 if theta* is set by H_e): "
      f"mean = {np.abs(tstar_minus_phi).mean():.2e} rad")
hist, edges = np.histogram(th23, bins=9, range=(0, 45))
print(f"  histogram of folded theta_23 (deg, 0..45):")
for h, e0, e1 in zip(hist, edges[:-1], edges[1:]):
    print(f"    [{e0:4.1f},{e1:4.1f})  {h:5d}  {'#'*int(60*h/max(hist.max(),1))}")
clustered45 = frac45 > 0.5 and std23 < 8.0
print(f"  CLUSTERED near 45? {clustered45}")
print(f"  VERDICT claim-1: {'PASS (predicts maximal)' if clustered45 else 'FAIL -- theta_23 is driven to the MINIMAL corner (theta*=phi_e => mixing~0), never 45; the degeneracy does NOT predict maximal'}")

# ----------------------------------------------------------------------
# CLAIM 2: vary ONLY H_e's mu-tau orientation -- does theta* track it 1:1,
#          and is theta_23 thereby inherited from H_e (not from degeneracy)?
# ----------------------------------------------------------------------
print()
print("=" * 72)
print("CLAIM 2: sweep H_e's orientation phi_e -- theta* tracking & theta_23 origin")
print("=" * 72)
phis = np.linspace(0.05, np.pi/2 - 0.05, 19)
resid_arr, th23_arr = [], []
Hn_fixed = Hnu2(3.0, 1e-2 * MMU2)                   # neutrino sector held FIXED
for phi in phis:
    tstar, _, _, _ = argmin2(He2(phi), Hn_fixed, ngrid=721)
    # residual of theta* relative to phi, mod the swap period pi/2, folded to
    # (-pi/4, pi/4].  ~0  <=>  theta* = phi  <=>  theta* tracks H_e exactly 1:1.
    resid = ((tstar - phi + np.pi/4) % (np.pi/2)) - np.pi/4
    resid_arr.append(resid)
    th23_arr.append(fold_theta23(tstar - phi))
resid_arr = np.array(resid_arr); th23_arr = np.array(th23_arr)
slope_th23 = np.polyfit(np.degrees(phis), th23_arr, 1)[0]
max_resid = np.abs(resid_arr).max()
print(f"  neutrino sector FIXED; only H_e orientation phi_e varies over [0,pi/2).")
print(f"  residual |theta* - phi_e| (mod swap pi/2): max = {max_resid:.2e} rad")
print(f"    => theta* = phi_e to machine precision: theta* TRACKS H_e exactly 1:1.")
print(f"  physical theta_23 across sweep: mean = {th23_arr.mean():.3e} deg , "
      f"max = {th23_arr.max():.3e} deg   (pinned ~0)")
print(f"  d(theta_23)/d(phi_e)   = {slope_th23:+.3e} deg/deg  (flat at 0)")
tracks = max_resid < 1e-6
print(f"  theta* tracks H_e 1:1? {tracks}   theta_23 pinned at minimal? "
      f"{th23_arr.max() < 1e-3}")
print(f"  VERDICT claim-2: {'PASS' if tracks else 'PARTIAL'} -- the free angle theta* is")
print(f"  INHERITED from the charged-lepton orientation (tracks phi_e 1:1);")
print(f"  the degeneracy contributes only the EXISTENCE of the freedom, and")
print(f"  alignment pins the physical mixing to ~0, never to 45.")

# ----------------------------------------------------------------------
# CLAIM 3: honest overall verdict
# ----------------------------------------------------------------------
print()
print("=" * 72)
print("CLAIM 3: HONEST VERDICT")
print("=" * 72)
print("  * Premise taken literally (H_nu|_E ~ I): E(theta) is FLAT -> theta_23")
print("    is completely UNCONSTRAINED. The mechanism only PERMITS.")
print("  * With any non-degeneracy eps>0 that gives the functional a slope,")
print("    argmin CO-DIAGONALIZES the sectors -> PMNS mu-tau block trivial ->")
print(f"    theta_23 -> ~0 (folded mean {mean23:.2e} deg over {N} draws), i.e.")
print("    MINIMAL mixing, the OPPOSITE of the observed near-maximal ~49 deg.")
print("  * theta* is set 1:1 by H_e's orientation (Claim 2); the degeneracy")
print("    supplies only the free angle, never its value.")
print("  * The observed theta_23~49 deg can be reproduced ONLY by feeding in a")
print("    specific relative H_e/H_nu orientation at ~45 deg -- an INPUT, a")
print("    consistency re-statement, not a prediction.")
print()
print("  FINAL: the transport/degeneracy reading does NOT PREDICT near-maximal")
print("  theta_23. It PERMITS any value (flat), and the alignment functional, when")
print("  it selects at all, drives theta_23 to the MINIMAL corner. theta_23 is")
print("  inherited from the charged-lepton sector. BRIDGE CLAIM BROKEN.")
print(f"  VERDICT overall: FAIL (does not predict maximal; permits-only, and")
print(f"  argmin points at minimal). value INHERITED from H_e.")
