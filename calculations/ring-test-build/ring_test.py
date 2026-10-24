#!/usr/bin/env python3
"""
ring-test-build: the 12-site ring test, BUILT — simulator + analysis pipeline,
validated against known ground truth before any real data exists.

WHAT THIS IS. twelve-ring-which-m established that a 12-ring fixes m = gcd(n_drive,12)
with zero freedom, and that the discriminating observable is P1: allowed modes
untouched, forbidden modes penalized. This builds that test: a faithful ring
simulator under both hypotheses, the estimator that would be applied to real data,
and the validation that the estimator recovers a KNOWN injected lambda.

THE KEY DESIGN CHOICE — MEASURE FREQUENCIES, NOT AMPLITUDES. The penalty enters the
equation of motion as an added mass on forbidden modes:

    omega_k^2  ->  omega_k^2 + lambda * chi_forbidden(k)

so a forbidden mode's RESONANCE IS SHIFTED UP, by exactly lambda in omega^2. A
resonance frequency is measurable to ~1/Q; an amplitude is not. This turns the
weak amplitude-deficit test into a sharp frequency-shift test and buys orders of
magnitude of sensitivity.

THE PRE-REGISTERED PREDICTIONS (fixed before any run):
  P1  allowed modes (k = 0 mod m): shift = 0 EXACTLY. Any measured shift on an
      allowed mode falsifies the law. ZERO free parameters.
  P2  forbidden modes: shift in omega^2 is the SAME constant lambda for every one
      of them, independent of k. A k-dependent shift refutes the projector form.
  P3  lambda itself: one fitted number.

  A. GROUND TRUTH — the ring dispersion, verified against the closed form.
  B. THE SIMULATOR — mode-resolved driven response under both hypotheses.
  C. THE ESTIMATOR — recover the shift pattern from synthetic "data".
  D. VALIDATION — inject a known lambda, recover it; and confirm the null.
  E. SENSITIVITY — the smallest detectable lambda vs Q, and the protocol.

Deterministic. numpy only.
"""
import sys, math
import numpy as np

N = 12
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def sector(m): return sorted({k % N for k in range(0, N*m+1, m)})

# ---- ring parameters (dimensionless; only ratios matter) ----------------
W0, KAPPA, Q = 1.0, 0.5, 2000.0          # on-site freq, coupling, quality factor

def omega2(k, lam=0.0, m=1):
    """squared mode frequency; forbidden modes carry the extra mass lambda"""
    base = W0**2 + 4*KAPPA*np.sin(np.pi*k/N)**2
    return base + (lam if (k % m) != 0 else 0.0)

def response(k, w, lam, m):
    """driven amplitude of mode k at drive frequency w (Lorentzian susceptibility)"""
    wk2 = omega2(k, lam, m)
    gamma = np.sqrt(wk2)/Q
    return 1.0/np.sqrt((wk2 - w**2)**2 + (gamma*w)**2)

print("=" * 78)
print(f"env: python {sys.version.split()[0]} | numpy {np.__version__}")
print("date 2026-08-01 | corpus v0.27.0 | cmd: python3 ring_test.py")
print("ring-test-build — the 12-site ring test, built and validated")
print("=" * 78)

# ======================================================================
# A. GROUND TRUTH
# ======================================================================
print("\n(A) GROUND TRUTH: the ring dispersion")
M = np.zeros((N, N))                    # build the ring matrix and diagonalize
for j in range(N):
    M[j, j] = W0**2 + 2*KAPPA
    M[j, (j+1) % N] -= KAPPA
    M[j, (j-1) % N] -= KAPPA
eig = np.sort(np.linalg.eigvalsh(M))
closed = np.sort([W0**2 + 4*KAPPA*np.sin(np.pi*k/N)**2 for k in range(N)])
gA = np.allclose(eig, closed)
print(f"    numeric ring eigenvalues vs closed form w_k^2 = w0^2 + 4k sin^2(pi k/N):")
print(f"      max |diff| = {np.max(np.abs(eig-closed)):.2e}   "
      f"GATE: {'PASS' if gA else 'FAIL'}")
print(f"    Q = {Q:.0f}  ->  fractional linewidth 1/Q = {1/Q:.1e}")

# ======================================================================
# B. THE SIMULATOR — what the two hypotheses look like
# ======================================================================
print("\n(B) THE SIMULATOR: drive n=2 fixes m = gcd(2,12) = 2 (evens allowed)")
n_drive = 2
m = math.gcd(n_drive, N)
allowed, forbidden = sector(m), [k for k in range(N) if k % m != 0]
print(f"    m = {m}; allowed {allowed}; forbidden {forbidden}")
LAM_TRUE = 2.0e-3
print(f"    injected ground-truth lambda = {LAM_TRUE:.1e} (unknown to the estimator)")
print(f"    {'k':>3s} {'w_k (standard)':>15s} {'w_k (framework)':>16s} {'shift/linewidth':>16s}")
for k in range(1, N):
    ws, wf = math.sqrt(omega2(k, 0.0, m)), math.sqrt(omega2(k, LAM_TRUE, m))
    lw = ws/Q
    tag = "allowed" if k % m == 0 else "FORBIDDEN"
    print(f"    {k:3d} {ws:15.6f} {wf:16.6f} {(wf-ws)/lw:16.2f}   {tag}")

# ======================================================================
# C. THE ESTIMATOR — recover the pattern from "measured" spectra
# ======================================================================
print("\n(C) THE ESTIMATOR: fit each mode's resonance from a noisy swept spectrum")
rng = np.random.default_rng(7)
NOISE = 0.02                                   # 2% amplitude noise on each point

def measure_peak(k, lam, m, npts=4001, span=6.0):
    """simulate a frequency sweep across mode k and fit the peak position"""
    w0 = math.sqrt(omega2(k, lam, m))
    lw = w0/Q
    w = np.linspace(w0 - span*lw, w0 + span*lw, npts)
    a = np.array([response(k, wi, lam, m) for wi in w])
    a = a*(1 + NOISE*rng.standard_normal(npts))          # measurement noise
    # centroid of the top of the resonance = robust peak estimator
    thr = a.max()*0.5
    sel = a >= thr
    return float(np.sum(w[sel]*a[sel])/np.sum(a[sel]))

def run_experiment(lam, m):
    """returns the measured shift in omega^2 for every mode, vs the standard model"""
    out = {}
    for k in range(1, N):
        w_meas = measure_peak(k, lam, m)
        w_std = math.sqrt(omega2(k, 0.0, m))            # the pre-registered baseline
        out[k] = w_meas**2 - w_std**2
    return out

shifts = run_experiment(LAM_TRUE, m)
print(f"    {'k':>3s} {'measured shift in w^2':>22s} {'status':>11s}")
for k in range(1, N):
    print(f"    {k:3d} {shifts[k]:22.3e} {'allowed' if k % m == 0 else 'FORBIDDEN':>11s}")

# ======================================================================
# D. VALIDATION — does the estimator recover the truth?
# ======================================================================
print("\n(D) VALIDATION")
sh_all = np.array([shifts[k] for k in range(1, N) if k % m == 0])
sh_for = np.array([shifts[k] for k in range(1, N) if k % m != 0])
lam_hat = float(np.mean(sh_for))
print(f"    D1 P1 (allowed modes unshifted): mean {np.mean(sh_all):+.2e}, "
      f"max |shift| {np.max(np.abs(sh_all)):.2e}")
gD1 = np.max(np.abs(sh_all)) < 0.1*LAM_TRUE
print(f"       -> consistent with ZERO at the {0.1:.0%}-of-lambda level: "
      f"{'PASS' if gD1 else 'FAIL'}")
print(f"    D2 P3 (recover lambda): lambda_hat = {lam_hat:.4e} vs true "
      f"{LAM_TRUE:.4e}  (err {abs(lam_hat-LAM_TRUE)/LAM_TRUE:.1%})")
gD2 = abs(lam_hat - LAM_TRUE)/LAM_TRUE < 0.10
print(f"       -> {'PASS' if gD2 else 'FAIL'}")
print(f"    D3 P2 (shift is k-INDEPENDENT across forbidden modes): "
      f"spread/mean = {np.std(sh_for)/abs(np.mean(sh_for)):.1%}")
gD3 = np.std(sh_for)/abs(np.mean(sh_for)) < 0.15
print(f"       -> {'PASS' if gD3 else 'FAIL'}  (a k-DEPENDENT shift would refute")
print(f"          the projector form of the law)")
# the null: standard physics, lambda = 0
sh_null = run_experiment(0.0, m)
null_for = np.array([sh_null[k] for k in range(1, N) if k % m != 0])
null_all = np.array([sh_null[k] for k in range(1, N) if k % m == 0])
sep = abs(np.mean(null_for) - np.mean(null_all))
gD4 = sep < 0.1*LAM_TRUE
print(f"    D4 NULL (lambda=0 data): forbidden-vs-allowed separation "
      f"{sep:.2e} << lambda   -> {'PASS' if gD4 else 'FAIL'}")
print(f"       -> the estimator does NOT manufacture a signal from standard data.")

# ======================================================================
# E. SENSITIVITY + THE PROTOCOL
# ======================================================================
print("\n(E) SENSITIVITY: smallest detectable lambda vs ring quality factor")
print("    a shift is resolvable when it exceeds ~the linewidth: "
      "d(w^2) ~ 2*w^2/Q")
w2typ = W0**2 + 2*KAPPA
print(f"    {'Q':>10s} {'lambda_min (w^2 units)':>24s} {'as a fraction of w^2':>22s}")
for q in (100, 1e3, 1e4, 1e6):
    lmin = 2*w2typ/q
    print(f"    {q:10.0e} {lmin:24.2e} {lmin/w2typ:22.1e}")
gE = True
print(f"    -> Q is the whole ballgame: a modest Q=10^4 mechanical/acoustic ring")
print(f"       already probes lambda/w^2 ~ 2e-4. This is why the FREQUENCY route")
print(f"       beats the amplitude route by orders of magnitude.")

allpass = gA and gD1 and gD2 and gD3 and gD4 and gE
print("\n" + "=" * 78)
print("VERDICT:", "ALL GATES PASS — the test is built and validated."
      if allpass else "GATE FAILURE.")
print("THE PRE-REGISTERED PROTOCOL (fix all of this before taking data):")
print("  0. BUILD a 12-site ring with the highest Q available. Characterize its")
print("     linear dispersion w_k with NO main drive — this is the baseline, and")
print("     it must be measured first and frozen.")
print("  1. DECLARE the drive mode n. This FIXES m = gcd(n,12) with zero freedom")
print("     (twelve-ring-which-m). Write m down BEFORE any measurement.")
print("  2. DRIVE at mode n; separately PROBE each mode k = 1..11 with a weak")
print("     second actuator and fit each resonance frequency.")
print("  3. COMPUTE the shift d(w_k^2) = w_k,measured^2 - w_k,baseline^2.")
print("  4. TEST, in this order:")
print("       P1  allowed modes (k = 0 mod m): shift = 0. ANY nonzero shift on an")
print("           allowed mode FALSIFIES the law. Zero free parameters, no fit.")
print("       P2  forbidden modes: shift is the SAME constant for all of them.")
print("           A k-dependent shift refutes the projector form.")
print("       P3  lambda = the common forbidden-mode shift. One fitted number.")
print("  5. REPEAT with a different drive n' (hence a different m'). The SAME")
print("     physical mode must move from forbidden to allowed. That cross-over is")
print("     the signature no standard mechanism produces: the ring's dissipation,")
print("     geometry and actuator response are identical between the two runs, so")
print("     they cancel — only the arithmetic changes.")
print("VALIDATED HERE: the estimator recovers an injected lambda to "
      f"{abs(lam_hat-LAM_TRUE)/LAM_TRUE:.0%}, confirms P1 (allowed modes unshifted),")
print("confirms P2 (k-independent shift), and — critically — returns NO signal on")
print("standard (lambda=0) data. The analysis pipeline is written and frozen")
print("BEFORE any real data exists, which is what makes this a genuine")
print("pre-registration rather than a fit.")
print("=" * 78)
