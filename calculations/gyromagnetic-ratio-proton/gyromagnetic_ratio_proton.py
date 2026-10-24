#!/usr/bin/env python3
"""
Wheeler ledger D1: is the proton gyromagnetic ratio 42.4923 MHz/T
(Wheeler, "fixed by a 1:φ golden ratio, 21.246×2"), or the measured
42.5775 MHz/T?

Tests:
  1. Ground truth: reproduce the CODATA proton γ/2π two ways — the
     recommended value, and an independent build from g_p, μ_N, h.
  2. Offset: how far is Wheeler's 42.4923 from measurement?
  3. What proton g-factor would 42.4923 require, vs the measured g_p?
  4. φ-justification: does 42.4923 (or 21.246 = half of it) match any
     simple golden-ratio expression to 4 significant figures?
"""
import math

# ---- CODATA 2018 ----
GAMMA_CODATA = 42.577478518   # MHz/T  (proton γ/2π, recommended)
g_p   = 5.5856946893          # proton g-factor
mu_N  = 5.0507837461e-27      # J/T  (nuclear magneton)
h     = 6.62607015e-34        # J*s
phi   = (1 + 5**0.5) / 2      # 1.6180339887...

W = 42.4923                   # Wheeler's value

def approx(a, b, tol=1e-4):
    return abs(a - b) <= tol * abs(b)

# ---- Test 1: independent build of γ/2π = g_p · μ_N / h ----
gamma_built = g_p * mu_N / h / 1e6   # MHz/T
print("=" * 68)
print(" GROUND TRUTH — proton γ/2π")
print("=" * 68)
print(f"  CODATA recommended         : {GAMMA_CODATA:.6f} MHz/T")
print(f"  built g_p·μ_N/h            : {gamma_built:.6f} MHz/T   "
      f"[{'PASS' if approx(gamma_built, GAMMA_CODATA, 1e-4) else 'FAIL'}]")

# ---- Test 2: Wheeler offset ----
off_pct = (GAMMA_CODATA - W) / GAMMA_CODATA * 100
print()
print("=" * 68)
print(" TEST — Wheeler's 42.4923 vs measurement")
print("=" * 68)
print(f"  Wheeler                    : {W:.4f} MHz/T")
print(f"  offset from CODATA         : {off_pct:+.3f} %  "
      f"({GAMMA_CODATA - W:+.4f} MHz/T)")

# ---- Test 3: implied g-factor ----
gp_needed = W / GAMMA_CODATA * g_p
print(f"  g_p Wheeler's value needs  : {gp_needed:.5f}")
print(f"  measured g_p               : {g_p:.5f}   -> discrepancy "
      f"{(g_p - gp_needed)/g_p*100:+.3f} % (measured to ~1e-8)")

# ---- Test 4: golden-ratio justification ----
print()
print("=" * 68)
print(" TEST — does 42.4923 (or 21.246) match a simple φ expression?")
print("=" * 68)
targets = {"42.4923": W, "21.246 (=W/2)": W / 2}
# small library of simple golden-ratio expressions
forms = {}
for k in range(-6, 8):
    forms[f"phi^{k}"] = phi**k
    for n in (1, 2, 3, 4, 5, 6, 10, 12, 18, 24, 36):
        forms[f"{n}*phi^{k}"] = n * phi**k
        forms[f"{n}/phi^{k}"] = n / phi**k
for label, tval in targets.items():
    best_lbl, best_val, best_err = None, None, 1e9
    for fl, fv in forms.items():
        err = abs(fv - tval) / tval
        if err < best_err:
            best_lbl, best_val, best_err = fl, fv, err
    hit = best_err < 1e-3
    print(f"  {label:16s}: closest φ-form = {best_lbl:10s} = {best_val:.4f}"
          f"  (err {best_err*100:.3f} %)  {'≈MATCH' if hit else 'no clean match'}")

# gates
assert approx(gamma_built, GAMMA_CODATA, 1e-4), "ground-truth build failed"
print()
print("=" * 68)
print(" VERDICT")
print("=" * 68)
print(f"  The measured proton γ/2π = 42.5775 MHz/T is fixed by g_p, μ_N, h")
print(f"  (built independently to 1e-4). Wheeler's 42.4923 is {off_pct:+.2f}%")
print(f"  off and would require g_p = {gp_needed:.4f} vs the measured")
print(f"  {g_p:.4f} (known to ~1e-8). No simple φ-expression reproduces")
print(f"  42.4923 or 21.246 to 4 sig figs — the '1:φ' justification is a")
print(f"  post-hoc label, not a derivation. A precisely measured constant")
print(f"  is discarded for a number that is neither measured nor cleanly φ.")
print("done.")
