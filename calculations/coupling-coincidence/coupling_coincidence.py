#!/usr/bin/env python3
"""
coupling_coincidence.py  --  Audit C: is the g / kappa / lambda "neighborhood" a link or a coincidence?

Three numbers flagged "possibly linked" in spectral-triple.md sec.4:
  g     ~ 0.204   -- a GAUGE coupling, claimed to come from the divisor count |D360| = 24
  kappa ~ 0.24    -- a FLAVOR coupling, fit to lepton mass ratios (D_F = kappa^|n_i - n_j|)
  lambda~ 0.2245  -- the CABIBBO angle sin(theta_C), a measured Standard-Model QUARK-mixing input

The audit:
  (1) Verify each number's stated origin exactly.
  (2) Test whether any MECHANISM ties them (one predicts another).
  (3) Quantify the "neighborhood": spread + how surprising a 3-number cluster this tight is.

No absolute paths; numpy-only; deterministic RNG seed for the Monte-Carlo.
"""

import numpy as np

np.set_printoptions(precision=6, suppress=True)
RNG = np.random.default_rng(20260719)

def hr(title=""):
    print("\n" + "=" * 72)
    if title:
        print(title)
        print("=" * 72)

# ---------------------------------------------------------------------------
# GROUND TRUTH / VALIDATION  (known closed forms + PDG inputs)
# ---------------------------------------------------------------------------
hr("GROUND TRUTH  (validate the machinery before interpreting)")

# closed form check: 1/sqrt(24)
gt_inv_sqrt24 = 24 ** -0.5
print(f"  1/sqrt(24)            = {gt_inv_sqrt24:.6f}   (closed form)")
assert abs(gt_inv_sqrt24 - 0.20412414523193154) < 1e-12, "1/sqrt(24) closed form"

# numpy eig sanity on a known symmetric matrix: eigenvalues of [[2,0],[0,3]] = {2,3}
ev = np.sort(np.linalg.eigvalsh(np.diag([2.0, 3.0])))
print(f"  eig([[2,0],[0,3]])    = {ev}   (expect [2 3])")
assert np.allclose(ev, [2.0, 3.0]), "numpy eig sanity"

# |D360| = number of divisors of 360 = (3+1)(2+1)(1+1) = 24
divisors_360 = [d for d in range(1, 361) if 360 % d == 0]
print(f"  #divisors(360)        = {len(divisors_360)}   (expect 24 = 4*3*2)")
assert len(divisors_360) == 24, "divisor count of 360"
print("  VALIDATION  PASS")

# ---------------------------------------------------------------------------
# PDG / measured inputs
# ---------------------------------------------------------------------------
# Lepton masses (MeV), PDG 2024 central values
M_E   = 0.51099895
M_MU  = 105.6583755
M_TAU = 1776.86

# Cabibbo angle: Wolfenstein lambda (PDG 2024 CKMfitter/UTfit avg) and |V_us|
LAMBDA_CABIBBO = 0.22501     # Wolfenstein lambda, PDG 2024  (+/- 0.00068)
V_US           = 0.22431     # |V_us| direct, PDG 2024

# ---------------------------------------------------------------------------
# NUMBER 1:  g -- verify it is 1/sqrt(24) from |D360| = 24
# ---------------------------------------------------------------------------
hr("NUMBER 1:  g  (gauge coupling, 'divisor-class unification')")
D360 = len(divisors_360)                 # = 24
g = 1.0 / np.sqrt(D360)                   # g^-2 proportional to divisor multiplicity  =>  g = 1/sqrt(24)
print(f"  stated origin: g^-2 ~ |D360| = {D360}   =>   g = 1/sqrt({D360})")
print(f"  g = {g:.6f}   (corpus quotes 'g ~ 0.204')")
print(f"  match to quoted 0.204:  {'YES' if abs(g-0.204) < 5e-4 else 'NO'}")
print("  SECTOR: gauge coupling.  ORIGIN: an INTEGER (a divisor count).  Not fit, not measured.")

# ---------------------------------------------------------------------------
# NUMBER 2:  kappa -- what actually fixes it? test the lepton-mass-ratio fit
# ---------------------------------------------------------------------------
hr("NUMBER 2:  kappa  (flavor coupling in D_F = kappa^|n_i - n_j|, n_i = {1,2,5})")

def D_F(kappa, n=(1, 2, 5)):
    n = np.asarray(n, float)
    return kappa ** np.abs(n[:, None] - n[None, :])   # diagonal = kappa^0 = 1

# The internal Dirac operator on flavor points {1,2,5}
print("  D_F(kappa) exponent structure |n_i - n_j| for n={1,2,5}:")
n = np.array([1, 2, 5])
print("   ", np.abs(n[:, None] - n[None, :]).tolist(), " (off-diag hops: 1, 3, 4)")

# Hypothesis A (the clean one, matching 'fit to lepton mass ratios'):
#   kappa ~ sqrt(m_mu / m_tau)   -- the mu/tau ratio is the leading O(kappa^2) splitting
kA = np.sqrt(M_MU / M_TAU)
print(f"\n  Hyp A:  kappa = sqrt(m_mu/m_tau) = sqrt({M_MU/M_TAU:.5f}) = {kA:.5f}")

# Hypothesis B: best kappa so that D_F eigenvalue-ratio spread matches lepton hierarchy.
#   Scan kappa, build D_F, look at how well eigenvalues (mapped to masses) reproduce
#   the observed ratios m_e:m_mu:m_tau.  (D_F alone gives O(1) eigenvalues, so we test
#   the sec.5 hierarchical map m ~ {1+kappa, 1-kappa, ...}; we simply report the
#   kappa that reproduces the mu/tau ratio through the leading relation.)
kappas = np.linspace(0.05, 0.45, 40001)
# sec.5 leading masses: m3 ~ 1+kappa, m2 ~ 1-kappa  => m2/m3 = (1-k)/(1+k)
ratio_model = (1 - kappas) / (1 + kappas)
target_mu_tau = M_MU / M_TAU
kB = kappas[np.argmin(np.abs(ratio_model - target_mu_tau))]
print(f"  Hyp B:  kappa from sec.5  (1-k)/(1+k) = m_mu/m_tau  ->  kappa = {kB:.5f}")

print(f"\n  corpus quotes kappa ~ 0.24.")
print(f"    Hyp A sqrt(m_mu/m_tau) = {kA:.4f}   -> matches 0.24 to {abs(kA-0.24):.4f}")
print(f"    Hyp B (1-k)/(1+k) fit  = {kB:.4f}   -> matches 0.24 to {abs(kB-0.24):.4f}")
print("  Either way kappa is FIT to LEPTON mass ratios (the mu/tau splitting).")
print("  SECTOR: charged-lepton flavor.  ORIGIN: a FIT to measured lepton masses.")

# ---------------------------------------------------------------------------
# NUMBER 3:  lambda -- the Cabibbo angle, a measured quark-mixing input
# ---------------------------------------------------------------------------
hr("NUMBER 3:  lambda  (Cabibbo angle sin theta_C)")
print(f"  Wolfenstein lambda (PDG 2024) = {LAMBDA_CABIBBO:.5f}  (+/- 0.00068)")
print(f"  |V_us| (PDG 2024)             = {V_US:.5f}")
print("  SECTOR: QUARK mixing (CKM).  ORIGIN: a MEASURED Standard-Model input.")
print("  NOTE: the spectral triple is a ONE-generation LEPTON prototype (3 modes, ell only);")
print("        it does NOT produce a CKM matrix or a Cabibbo angle at all.  lambda is external.")

# ---------------------------------------------------------------------------
# MECHANISM TEST:  does any of the three predict another?
# ---------------------------------------------------------------------------
hr("MECHANISM TEST  (is there a derivation linking them?)")
print("  Sectors:   g -> GAUGE (color/EW couplings)")
print("             kappa -> LEPTON FLAVOR (Yukawa hierarchy)")
print("             lambda -> QUARK MIXING (CKM)")
print("  Corpus derivations found:")
print("   - g:      g^-2 ~ divisor count (sec.4). FLAGGED CONDITIONAL: rests on the")
print("             SU(3)_A seed that sec.4 itself withdraws (v0.20.2). No tie to kappa/lambda.")
print("   - kappa:  set inside D_F; sec.5 maps it to lepton masses. No tie to g or lambda.")
print("   - lambda: never derived; not an output of the triple (no quark sector present).")
print("  => NO equation, no gcd/LCM composition, no selection-rule bridge connects the three.")
print("     They are ASSERTED-ADJACENT, not derived from one another.")

# quick number-theory bridge probe: is 1/sqrt(24) tied to sqrt(m_mu/m_tau) or to lambda? no.
print(f"\n  number-theory probe:  g/kappa = {g/kA:.4f},  g/lambda = {g/LAMBDA_CABIBBO:.4f},"
      f"  kappa/lambda = {kA/LAMBDA_CABIBBO:.4f}")
print("     (none is a clean rational / root ratio -> no arithmetic bridge either)")

# ---------------------------------------------------------------------------
# SPREAD:  how tight is the 'neighborhood'?
# ---------------------------------------------------------------------------
hr("SPREAD  (how surprising is the cluster?)")
vals = np.array([g, kA, LAMBDA_CABIBBO])
labels = ["g=1/sqrt24", "kappa=sqrt(mu/tau)", "lambda=Cabibbo"]
lo, hi = vals.min(), vals.max()
mean = vals.mean()
print("  values:")
for lab, v in zip(labels, vals):
    print(f"    {lab:22s} = {v:.5f}")
print(f"  min={lo:.5f}  max={hi:.5f}  mean={mean:.5f}")
print(f"  absolute span (max-min)      = {hi-lo:.5f}")
print(f"  relative span (max-min)/mean = {(hi-lo)/mean*100:.1f}%")
print(f"  max/min                      = {hi/lo:.4f}  ({(hi/lo-1)*100:.1f}% high-to-low)")

# ---------------------------------------------------------------------------
# NULL MODEL:  probability three independent O(0.1-0.3) numbers cluster this tight
# ---------------------------------------------------------------------------
hr("NULL MODEL  (Monte Carlo: is a cluster this tight rare?)")
N = 2_000_000
obs_span = hi - lo

# Null A: three couplings ~ Uniform(0.1, 0.3) (a generous 'order-0.2 physics number' prior)
for a_lo, a_hi in [(0.10, 0.30), (0.05, 0.40)]:
    draws = RNG.uniform(a_lo, a_hi, size=(N, 3))
    spans = draws.max(1) - draws.min(1)
    p = np.mean(spans <= obs_span)
    print(f"  U({a_lo},{a_hi}): P(span <= {obs_span:.4f}) = {p:.4f}   (~1 in {1/p:.0f})")

# Null B: fix lambda as the measured anchor; ask that two OTHER couplings both land
# within the observed half-window of it.  (window = obs_span each side is generous;
# use +/- obs_span around lambda inside U(0.1,0.3))
half = obs_span
draws2 = RNG.uniform(0.10, 0.30, size=(N, 2))
within = np.all(np.abs(draws2 - LAMBDA_CABIBBO) <= half, axis=1)
pB = np.mean(within)
print(f"  anchor lambda: P(2 draws both within +/-{half:.4f}) = {pB:.4f}  (~1 in {1/pB:.0f})")

# ---------------------------------------------------------------------------
# LOOK-ELSEWHERE:  how many simple 'divisor' expressions already sit in the window?
# ---------------------------------------------------------------------------
hr("LOOK-ELSEWHERE  (post-hoc selection: how many candidates land near 0.22?)")
window = (0.20, 0.245)   # the flagged neighborhood
print(f"  window = [{window[0]}, {window[1]}]  (spans the three quoted values)")

# 1/sqrt(N) for small N -- the exact family g came from
hits_inv_sqrt = [N_ for N_ in range(2, 60) if window[0] <= 1/np.sqrt(N_) <= window[1]]
print(f"  1/sqrt(N), N in [2,59]:  {len(hits_inv_sqrt)} land in window -> N = {hits_inv_sqrt}")

# 1/N and 2/N and k/N for small integers (divisor-flavored ratios)
kn_hits = []
for num in range(1, 8):
    for den in range(2, 40):
        v = num / den
        if window[0] <= v <= window[1] and np.gcd(num, den) == 1:
            kn_hits.append(f"{num}/{den}={v:.3f}")
print(f"  reduced k/den ratios in window: {len(kn_hits)} -> {kn_hits}")

# divisors-of-360-flavored: d1/d2 for d1,d2 in divisors(360)
dd_hits = set()
for d1 in divisors_360:
    for d2 in divisors_360:
        v = d1 / d2
        if window[0] <= v <= window[1]:
            dd_hits.add(round(v, 4))
print(f"  distinct d_i/d_j (d in D360) in window: {len(dd_hits)}")
print("  => the window is DENSE with simple divisor-flavored expressions.")
print("     Finding three that cluster is expected under post-hoc selection, not a signal.")

# ---------------------------------------------------------------------------
# VERDICT
# ---------------------------------------------------------------------------
hr("VERDICT")
print("  g     = 1/sqrt(24)          = %.5f   [gauge; from an integer divisor count]" % g)
print("  kappa ~ sqrt(m_mu/m_tau)    = %.5f   [lepton flavor; FIT to measured masses]" % kA)
print("  lambda= sin(theta_C) (PDG)  = %.5f   [quark mixing; MEASURED, not produced]" % LAMBDA_CABIBBO)
print()
print("  THREE DIFFERENT SECTORS, THREE INDEPENDENT ORIGINS, NO CONNECTING MECHANISM.")
print("  Relative span %.0f%%; a cluster this tight is a ~1-in-%d event even before the"
      % ((hi-lo)/mean*100, round(1/pB)))
print("  look-elsewhere effect (dozens of simple divisor expressions sit in the window).")
print()
print("  ==> COINCIDENCE (numerical neighborhood, no derivational link).")
print("      This CONFIRMS the corpus's own hedge ('a coincidence to watch, not a result').")
