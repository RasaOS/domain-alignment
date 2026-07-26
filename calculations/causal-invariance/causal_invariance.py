#!/usr/bin/env python3
"""
causal-invariance — is the selection rule causal-invariant (Lorentz-safe)?

Question: The frame-rate / refresh-tick picture survives relativity only
if the update is "causal-invariant" — independent of a preferred frame.
Cast as an operator, that means the selection projector P must commute
with BOOSTS, not merely with the Hamiltonian. Which selections qualify?

Setup: 1+1 D, c = 1. A mode is a positive-energy on-shell 2-momentum
    (omega, k),  omega = +sqrt(k^2 + m^2).
Two dynamical operations:
  - time translation (the emergence-criterion generator H): (omega,k) is
    UNCHANGED (only a phase e^{-i omega t} evolves) -> momentum content
    fixed. Any k- or m^2-selection is conserved: [P, H] = 0.
  - boost by rapidity eta:  omega' = cosh(eta) omega - sinh(eta) k,
                            k'     = -sinh(eta) omega + cosh(eta) k.

Two candidate selection rules:
  (INV)  select by INVARIANT label m^2 (a Poincare Casimir)  -- "mode space, done right"
  (SPA)  select by SPATIAL wavenumber |k| <= cut             -- the D360 / lattice kind

A selection is causal-invariant iff its allowed set maps into itself
under boost (leakage = 0). We measure leakage of each under time
translation (should be 0 for both -> both satisfy [P,H]=0) and under
boost (the discriminator).

Ground truth: boost preserves m^2 = omega^2 - k^2 (Minkowski invariant)
and forward energy omega > 0 (orthochronous).

numpy.
"""

import numpy as np

# ---- mode batch: several mass shells, a range of spatial momenta ----
masses = np.array([0.5, 1.0, 1.5, 2.0])          # m; shells m^2 = {0.25,1,2.25,4}
ks = np.linspace(-3.0, 3.0, 61)
M, K = np.meshgrid(masses, ks)
M = M.flatten(); K = K.flatten()
W = np.sqrt(K**2 + M**2)                           # omega = +sqrt(k^2+m^2) > 0
m2 = W**2 - K**2                                    # == M**2

def boost(w, k, eta):
    return np.cosh(eta)*w - np.sinh(eta)*k, -np.sinh(eta)*w + np.cosh(eta)*k

# ---- the two selections (boolean masks over the batch) ----
ALLOWED_SHELLS = {1.0, 2.0}                         # INV: allow m in {1,2}
KCUT = 1.0                                          # SPA: allow |k| <= 1
def sel_inv(w, k):
    return np.isin(np.round(np.sqrt(np.abs(w**2 - k**2)), 6), list(ALLOWED_SHELLS))
def sel_spa(w, k):
    return np.abs(k) <= KCUT + 1e-12

print("=" * 72)
print(" GROUND TRUTH — boost preserves m^2 and forward energy")
print("=" * 72)
maxdev = 0.0; fwd_ok = True
for eta in (0.1, 0.5, 1.0, 2.0, 3.0):
    w2, k2 = boost(W, K, eta)
    maxdev = max(maxdev, np.max(np.abs((w2**2 - k2**2) - m2)))
    fwd_ok = fwd_ok and np.all(w2 > 0)
print(f"  max |m'^2 - m^2| over eta=0.1..3 = {maxdev:.2e}  "
      f"({'PASS' if maxdev < 1e-10 else 'FAIL'})")
print(f"  forward energy omega' > 0 preserved (orthochronous): {fwd_ok}  "
      f"({'PASS' if fwd_ok else 'FAIL'})")
assert maxdev < 1e-10 and fwd_ok, "ground-truth gate FAILED"

def leakage(sel, transform):
    """Fraction of modes whose allowed-status flips under `transform`."""
    before = sel(W, K)
    w2, k2 = transform(W, K)
    after = sel(w2, k2)
    return np.mean(before != after)

print()
print("=" * 72)
print(" RESULT A — leakage: does the allowed set map into itself?")
print("=" * 72)
identity = lambda w, k: (w, k)                      # time translation: momentum fixed
print(f"  {'selection':>28s} {'leak: time-transl':>18s} {'leak: boost eta=1':>18s}")
for name, sel in [("INVARIANT (by m^2 Casimir)", sel_inv),
                  ("SPATIAL (by |k| <= cut)", sel_spa)]:
    leak_time = leakage(sel, identity)
    leak_boost = leakage(sel, lambda w, k: boost(w, k, 1.0))
    print(f"  {name:>28s} {leak_time:18.4f} {leak_boost:18.4f}")

print()
print("  SPATIAL selection: leakage vs boost rapidity (grows with eta):")
print(f"  {'eta':>6s} {'beta=tanh(eta)':>14s} {'boost leakage':>14s}")
for eta in (0.1, 0.3, 0.5, 1.0, 2.0):
    lk = leakage(sel_spa, lambda w, k: boost(w, k, eta))
    print(f"  {eta:6.2f} {np.tanh(eta):14.4f} {lk:14.4f}")
print(f"  INVARIANT selection: boost leakage is EXACTLY 0 at every eta "
      f"(m^2 is a boost invariant).")

print()
print("=" * 72)
print(" RESULT B — [P,H]=0 is necessary but NOT sufficient")
print("=" * 72)
print("  H acts as multiplication by omega_k -> diagonal in (m^2, k);")
print("  so BOTH selections commute with H: their time-translation leakage")
print("  is 0 (verified above). They both PASS the emergence criterion [P,H]=0.")
print("  Under BOOST, only the INVARIANT selection survives. Therefore:")
print()
print("    [P,H]=0  does NOT imply Lorentz invariance.")
print("    Causal invariance additionally needs [P,K]=0 (boost) and [P,J]=0,")
print("    i.e. commuting with the WHOLE Poincare algebra -> by Schur, P must")
print("    be a function of the Casimirs (m^2, spin). Selection by any FRAME-")
print("    DEPENDENT label (spatial wavenumber, lattice site) cannot be it.")

print()
print("=" * 72)
print(" WHAT THIS MEANS FOR THE SELECTION RULE (honest)")
print("=" * 72)
print("  - D360 as 'harmonics that divide the SPATIAL cycle' = selection by")
print("    spatial wavenumber = the SPATIAL kind = NOT causal-invariant.")
print("    (Consistent with emergence-stress-test's D360 failure + v0.17.0.)")
print("  - The sigma(H) generalization IS causal-invariant IFF the context")
print("    operator H is Poincare-invariant, so its spectrum labels Casimirs.")
print("  - Constructive fix: strengthen the criterion [P,H]=0 -> [P, Poincare]=0")
print("    for any relativistic context. Then a microscopic tick can coexist")
print("    with Lorentz invariance (the tick becomes gauge/unobservable).")
print("  NOT shown: that the Alignment substrate actually realizes such an")
print("  invariant selection -- only the exact condition it would have to meet.")

print()
print("done.")
