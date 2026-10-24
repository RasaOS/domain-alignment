#!/usr/bin/env python3
"""
garage-ring-spec-fix: two corrections forced by three independent garage designs
(workflow wf_1d96efd0: LC / acoustic / mechanical), both of which change the
experiment rather than the hardware.

CORRECTION 1 — MY SPEC WAS IMPOSSIBLE, AND DIDN'T NEED TO BE MET.
I required "all 12 modes individually resolvable". All three designers independently
reported this is unachievable on ANY platform: a ring with exact C_N symmetry has
w_k = w_{N-k} EXACTLY, so 12 modes carry only SEVEN distinct frequencies (five
doublets + two singlets). No Q resolves a degeneracy.
BUT the test never needed 12. garage-ring-disorder already proved degenerate
partners SHARE allowed/forbidden status (m | N => [m | k <=> m | N-k]). So each
doublet is uniformly allowed or uniformly forbidden, and the 7 distinct lines carry
the full pattern. Verified here for every sector m | 12.

CORRECTION 2 — THE UNANIMOUS RISK, AND THE CONTROL THAT KILLS IT.
All three designs named the SAME biggest risk, independently: DRIVE-DEPENDENT
FREQUENCY PULLING (core nonlinearity / Duffing). It is "perfectly degenerate with
the signal" because the protocol compares one mode across two DRIVE settings, so
any drive->frequency coupling forges the signature exactly.
The control: lambda is AMPLITUDE-INDEPENDENT (it is a mass term); Duffing pulling
scales as A^2. Sweep drive amplitude and extrapolate to A -> 0: the intercept is
lambda, the slope is the artifact. Validated here on synthetic data.

Deterministic. numpy only.
"""
import sys, math
import numpy as np

N = 12
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]

print("=" * 78)
print(f"env: python {sys.version.split()[0]} | numpy {np.__version__}")
print("date 2026-08-01 | corpus v0.27.0 | cmd: python3 garage_ring_spec_fix.py")
print("garage-ring-spec-fix — 7 lines is enough, and how to kill the drive artifact")
print("=" * 78)

# ======================================================================
# A. THE DEGENERACY IS REAL — and it is not a problem
# ======================================================================
print("\n(A) THE C12 DEGENERACY: 12 modes, 7 distinct frequencies")
KAP, W0 = 0.5, 1.0
w2 = np.array([W0 + 4*KAP*np.sin(np.pi*k/N)**2 for k in range(N)])
uniq = sorted(set(np.round(w2, 12)))
gA1 = len(uniq) == 7 and all(abs(w2[k]-w2[N-k]) < 1e-15 for k in range(1, N))
print(f"    distinct eigenfrequencies: {len(uniq)} (doublets k<->12-k, singlets k=0,6)")
print(f"    w_k = w_(12-k) exactly for k=1..5: {'PASS' if gA1 else 'FAIL'}")
print(f"    -> 'all 12 individually resolvable' is impossible on ANY platform.")
print(f"       It is a C_N symmetry theorem, not an engineering shortfall.")
print(f"       MY SPEC WAS WRONG. All three designers caught it independently.")

# ======================================================================
# B. SEVEN LINES CARRY THE FULL PATTERN
# ======================================================================
print("\n(B) BUT SEVEN LINES SUFFICE: each doublet is uniformly allowed/forbidden")
ok_all = True
for m in divisors(N):
    lines = []
    for k in range(0, N//2 + 1):                      # the 7 distinct lines
        partners = {k, (N-k) % N}
        stats = {(p % m == 0) for p in partners}
        ok_all &= (len(stats) == 1)                   # partners share status
        lines.append("A" if (k % m == 0) else "F")
    print(f"    m={m:2d}: lines k=0..6 -> {' '.join(lines)}"
          f"   ({lines.count('A')} allowed / {lines.count('F')} forbidden)")
gB = ok_all
print(f"    every doublet is uniformly allowed or forbidden, for every m | 12: "
      f"{'PASS' if gB else 'FAIL'}")
print(f"    -> the 7 distinct lines carry the ENTIRE two-level pattern. For m=2 they")
print(f"       even ALTERNATE (A F A F A F A) — the cleanest possible signature.")
print(f"    REVISED SPEC: resolve the 7 DISTINCT lines, not 12. All three designs")
print(f"       pass that comfortably (worst-pair margins: LC 4.2x, mechanical 34x).")

# ======================================================================
# C. THE UNANIMOUS RISK — drive-dependent pulling
# ======================================================================
print("\n(C) THE RISK ALL THREE DESIGNS NAMED INDEPENDENTLY")
print("    'Drive-dependent frequency pulling ... perfectly degenerate with the")
print("     signal' (mechanical); 'a false positive with precisely the right")
print("     symmetry, and no amount of averaging removes it' (LC).")
print("    WHY IT IS SO DANGEROUS: the protocol compares ONE mode across TWO drive")
print("    settings. Any drive -> site-frequency coupling (core nonlinearity,")
print("    Duffing, heating) forges exactly the signature we are looking for.")

# ======================================================================
# D. THE CONTROL THAT KILLS IT — amplitude extrapolation
# ======================================================================
print("\n(D) THE CONTROL: lambda is AMPLITUDE-INDEPENDENT; the artifact is not")
print("    lambda is a MASS term -> shift is constant in drive amplitude A.")
print("    Duffing/core pulling -> shift proportional to A^2.")
print("    So sweep A and fit  shift(A) = lambda + c*A^2 ; the INTERCEPT is physics,")
print("    the SLOPE is the artifact. They are orthogonal, not degenerate.")
LAM_TRUE, C_DUFF, NOISE = 2.0e-3, 8.0e-3, 4e-5
rng = np.random.default_rng(5)
amps = np.array([0.2, 0.4, 0.6, 0.8, 1.0])
meas = LAM_TRUE + C_DUFF*amps**2 + NOISE*rng.standard_normal(len(amps))
Amat = np.vstack([np.ones_like(amps), amps**2]).T
(lam_hat, c_hat), *_ = np.linalg.lstsq(Amat, meas, rcond=None)
print(f"    {'drive A':>9s} {'measured shift':>16s}")
for a, mm in zip(amps, meas):
    print(f"    {a:9.2f} {mm:16.5f}")
print(f"    fit: lambda_hat = {lam_hat:.5f} (true {LAM_TRUE:.5f}, err "
      f"{abs(lam_hat-LAM_TRUE)/LAM_TRUE:.1%});  c_hat = {c_hat:.5f} (true {C_DUFF:.5f})")
gD1 = abs(lam_hat-LAM_TRUE)/LAM_TRUE < 0.10
print(f"    -> lambda recovered despite an artifact 4x LARGER than the signal at")
print(f"       full drive: {'PASS' if gD1 else 'FAIL'}")
# the null: pure artifact, no lambda
meas0 = 0.0 + C_DUFF*amps**2 + NOISE*rng.standard_normal(len(amps))
(lam0, c0), *_ = np.linalg.lstsq(Amat, meas0, rcond=None)
gD2 = abs(lam0) < 0.05*LAM_TRUE
print(f"    NULL (artifact only, lambda=0): lambda_hat = {lam0:+.2e} "
      f"({abs(lam0)/LAM_TRUE:.1%} of lambda) -> {'PASS' if gD2 else 'FAIL'}")
print(f"       the extrapolation does NOT convert a pure drive artifact into a")
print(f"       false detection. This is the control that makes the test honest.")

# ======================================================================
# E. THE THREE DESIGNS, COMPARED
# ======================================================================
print("\n(E) THE THREE GARAGE DESIGNS (workflow wf_1d96efd0)")
print(f"    {'platform':12s} {'cost':>6s} {'Q':>7s} {'days':>5s} {'gap/FWHM':>9s} "
      f"{'tempco ppm/C':>13s}")
rows = [("LC", 466, 130, 7, 4.2, 32), ("acoustic", 466, 110, 9, None, 1652),
        ("mechanical", 491, 1700, 16, 34.0, 141)]
for nm, c, q, d, g, tc in rows:
    gs = f"{g:.1f}x" if g else "n/a"
    print(f"    {nm:12s} ${c:5d} {q:7d} {d:5d} {gs:>9s} {tc:13d}")
print("    ACOUSTIC: superb readout (soundcard, df/f ~ 1e-9 in 10 s) and exact")
print("      12-phase drive — but tempco 1652 ppm/C is ~50x the LC route, and its")
print("      own designer flagged the thermal enclosure as a SHARED ACOUSTIC VOLUME")
print("      that breaks nearest-neighbour-only coupling. Confirms the prior")
print("      garage-ring-disorder prediction that acoustic cannot reach the floor.")
print("    MECHANICAL: best physics margin by far — 34x gap/linewidth, surviving")
print("      even total vacuum loss (5.1x in air), because the coupling can be made")
print("      STRONG (4*kappa/w0^2 = 1, 41% fractional bandwidth). That directly")
print("      exploits garage-ring-disorder's finding that disorder must bridge the")
print("      DISPERSION. Costs 16 days and needs a vacuum jar.")
print("    LC: cheapest path to a working rig (7 days), exact digital phase control,")
print("      per-site trimmers, best tempco (C0G + iron-powder partly cancel), and")
print("      the whole comb sits in an octave the ADALM2000 digitizes directly.")

allpass = gA1 and gB and gD1 and gD2
print("\n" + "=" * 78)
print("VERDICT:", "gates PASS." if allpass else "GATE FAILURE.")
print("TWO CORRECTIONS, BOTH TO THE EXPERIMENT RATHER THAN THE HARDWARE:")
print("  1. MY '12 RESOLVABLE MODES' SPEC WAS IMPOSSIBLE AND UNNECESSARY. A ring")
print("     with C_N symmetry has w_k = w_{N-k} exactly, so 12 modes give only SEVEN")
print("     distinct frequencies. All three designers caught this independently and")
print("     were right to call it a spec error. It does NOT hurt the test: degenerate")
print("     partners always share allowed/forbidden status, so each doublet is")
print("     uniformly one or the other and the 7 lines carry the whole pattern —")
print("     for m=2 they alternate A F A F A F A, the cleanest signature available.")
print("     REVISED REQUIREMENT: resolve 7 distinct lines. LC clears it 4.2x,")
print("     mechanical 34x.")
print("  2. THE REAL ENEMY IS DRIVE-DEPENDENT FREQUENCY PULLING, named independently")
print("     by all three as the biggest risk because it is perfectly degenerate with")
print("     the signal — the protocol compares one mode across two DRIVE settings, so")
print("     any drive->frequency coupling forges the signature and averaging cannot")
print("     remove it. THE CONTROL THAT KILLS IT: lambda is a mass term and therefore")
print("     AMPLITUDE-INDEPENDENT, while Duffing/core pulling goes as A^2. Sweep the")
print("     drive amplitude and fit shift(A) = lambda + c*A^2 — the intercept is")
print("     physics, the slope is the artifact, and they are orthogonal. Validated:")
print(f"     lambda recovered to {abs(lam_hat-LAM_TRUE)/LAM_TRUE:.0%} even with an artifact 4x LARGER than the")
print(f"     signal at full drive, and the null returns {abs(lam0)/LAM_TRUE:.0%} of lambda on a")
print("     pure-artifact dataset. AMPLITUDE EXTRAPOLATION IS NOW A MANDATORY")
print("     PROTOCOL STEP, not an optional check.")
print("RECOMMENDATION: build LC first ($466, 7 days, best tempco, exact digital")
print("phase control, 4.2x margin) as the fastest route to a working rig; treat")
print("MECHANICAL ($491, 16 days, 34x margin, strong coupling) as the precision")
print("follow-up if LC's drive-pulling control proves marginal. ACOUSTIC is a fine")
print("teaching rig but its 1652 ppm/C medium and shared-enclosure coupling rule it")
print("out as the measurement instrument.")
print("=" * 78)
