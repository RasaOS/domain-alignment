#!/usr/bin/env python3
"""
Test the Alignment-Theory "selection-rule" refinement of Schrodinger's
equation against a KNOWN problem: a quantum particle on a ring.

The refinement (EQUATIONS.md / selection-rule.md):
    i d/dt |psi> = P_D H P_D |psi>
where P_D projects onto the allowed harmonics n in +/- D_360 (divisors of
360). It is a spectral (Galerkin) truncation to a specific mode set.

We do four things:
  A. VALIDATE the standard-QM solver against a closed-form benchmark
     (free ring: E_n = n^2) and a special-function benchmark
     (quantum pendulum -> Mathieu characteristic values from scipy).
  B. Apply P_D to the FREE ring and read off the two headline
     consequences (ground state lifts 0 -> 1; forbidden momenta removed).
  C. Apply P_D to the PENDULUM and quantify how the known Mathieu
     levels shift under the selection rule.
  D. Dynamics: seed a FORBIDDEN mode and show it persists under standard
     QM but decays under the soft (context-damped) selection rule
     -- the binary signature selection-rule.md sec.9 proposes.

Units: hbar = 1, 2m = 1, ring radius R = 1, so kinetic energy of e^{inx}
is exactly n^2.
"""

import numpy as np
from scipy.special import mathieu_a, mathieu_b

# ---------------------------------------------------------------------------
# The allowed set: divisors of 360, taken as +/- n (mask chi_360).
# ---------------------------------------------------------------------------
def divisors(N):
    return sorted(d for d in range(1, N + 1) if N % d == 0)

D360 = divisors(360)                      # 24 positive divisors
ALLOWED = set(D360) | set(-d for d in D360)   # +/- , note: 0 NOT allowed

def is_allowed(n):
    return n in ALLOWED

# ---------------------------------------------------------------------------
# Build the ring Hamiltonian in the plane-wave basis {e^{inx}}, |n| <= NMAX.
# Potential V(x) = 2q cos(2x)  (couples n <-> n+/-2), so it maps EXACTLY to
# the Mathieu equation  -psi'' + 2q cos(2x) psi = a psi.
# ---------------------------------------------------------------------------
NMAX = 360                                 # include the largest divisor
NS = np.arange(-NMAX, NMAX + 1)            # basis indices
IDX = {n: i for i, n in enumerate(NS)}
DIM = len(NS)

def build_H(q):
    H = np.zeros((DIM, DIM))
    for n in NS:
        H[IDX[n], IDX[n]] = n * n           # kinetic
        if q != 0.0:
            for dn in (-2, +2):             # 2q cos(2x) -> coeff q on n+/-2
                m = n + dn
                if -NMAX <= m <= NMAX:
                    H[IDX[m], IDX[n]] += q
    return H

def project(H):
    """P_D H P_D : zero every row/col whose index n is forbidden."""
    keep = np.array([is_allowed(n) for n in NS])
    P = np.diag(keep.astype(float))
    return P @ H @ P, keep

def spectrum(H, k=8, keep_mask=None):
    """Lowest k eigenvalues. If keep_mask given, restrict to that subspace
    (drops the null space the projector introduces)."""
    if keep_mask is not None:
        sub = H[np.ix_(keep_mask, keep_mask)]
        w = np.linalg.eigvalsh(sub)
    else:
        w = np.linalg.eigvalsh(H)
    return np.sort(w)[:k]

# ---------------------------------------------------------------------------
# A. VALIDATION
# ---------------------------------------------------------------------------
print("=" * 72)
print("A. VALIDATE THE STANDARD-QM SOLVER (must reproduce known answers)")
print("=" * 72)

# A1: free ring, closed form E_n = n^2 (each |n|>0 doubly degenerate).
Hf = build_H(0.0)
w = np.sort(np.linalg.eigvalsh(Hf))[:9]
print("\nA1 free ring, lowest 9 eigenvalues:")
print("   numeric :", np.round(w, 6))
print("   exact   :", [0, 1, 1, 4, 4, 9, 9, 16, 16], " (n^2, n=0,+/-1,+/-2..)")
assert np.allclose(w, [0, 1, 1, 4, 4, 9, 9, 16, 16]); print("   -> PASS")

# A2: quantum pendulum vs scipy Mathieu characteristic values.
q = 1.0
Hp = build_H(q)
num = np.sort(np.linalg.eigvalsh(Hp))[:6]
# Known periodic eigenvalues of -psi'' + 2q cos(2x) psi = a psi:
known = np.sort(np.concatenate([
    [mathieu_a(m, q) for m in range(0, 6)],
    [mathieu_b(m, q) for m in range(1, 6)],
]))[:6]
print(f"\nA2 quantum pendulum V=2q cos(2x), q={q}, lowest 6 eigenvalues:")
print("   numeric :", np.round(num, 6))
print("   scipy   :", np.round(known, 6), " (Mathieu a_m / b_m)")
print(f"   max abs diff = {np.max(np.abs(num - known)):.2e}")
assert np.allclose(num, known, atol=1e-6); print("   -> PASS (solver trusted)")

# ---------------------------------------------------------------------------
# B. SELECTION RULE on the FREE ring
# ---------------------------------------------------------------------------
print("\n" + "=" * 72)
print("B. APPLY P_D TO THE FREE RING  (i dpsi/dt = P_D H P_D psi)")
print("=" * 72)
Hf_proj, keep = project(Hf)
w_std = np.sort(np.linalg.eigvalsh(Hf))[:6]
w_sel = spectrum(Hf_proj, k=6, keep_mask=keep)
print("\n   standard ground state :", round(w_std[0], 6), " (n=0, uniform)")
print("   selection-rule ground :", round(w_sel[0], 6), " (n=0 forbidden -> n=+/-1)")
print("   => the selection rule LIFTS the ground state 0.0 -> 1.0")
forb_low = [n for n in range(0, 16) if not is_allowed(n)]
print("   forbidden low momenta removed from spectrum:", forb_low)
print("   allowed low momenta (survive):", [n for n in range(1, 16) if is_allowed(n)])

# ---------------------------------------------------------------------------
# C. SELECTION RULE on the PENDULUM (known levels -> shifted levels)
# ---------------------------------------------------------------------------
print("\n" + "=" * 72)
print("C. APPLY P_D TO THE PENDULUM  (how the KNOWN Mathieu levels move)")
print("=" * 72)
Hp_proj, keepp = project(Hp)
w_full = np.sort(np.linalg.eigvalsh(Hp))[:6]
w_proj = spectrum(Hp_proj, k=6, keep_mask=keepp)
print(f"\n   q={q}.  level | standard(Mathieu) | selection-rule | shift")
for i in range(6):
    print(f"      {i:>2}  |   {w_full[i]:>12.6f}  |  {w_proj[i]:>12.6f}  | {w_proj[i]-w_full[i]:+.6f}")
print("   (the n=0 vacuum is gone, so every level is pushed up / reshuffled)")

# ---------------------------------------------------------------------------
# D. DYNAMICS: does a forbidden mode survive?  (selection-rule.md sec.9)
# ---------------------------------------------------------------------------
print("\n" + "=" * 72)
print("D. DYNAMICS: seed forbidden mode n=7, evolve, watch its amplitude")
print("=" * 72)
# Free ring is diagonal, so standard QM keeps every |a_n| CONSTANT forever.
# Soft selection rule (sec.12): add context damping  -i*gamma  on forbidden
# modes  =>  a_7(t) = a_7(0) e^{-gamma t}.
gamma = 0.5
T, dt = 8.0, 0.02
n_test = 7
a = np.zeros(DIM, complex); a[IDX[n_test]] = 1.0     # pure forbidden mode
# diagonal energies; standard vs soft-damped
E = np.array([n * n for n in NS], float)
damp = np.array([0.0 if is_allowed(n) else gamma for n in NS])
amp_std, amp_sel, ts = [], [], []
t = 0.0
while t <= T + 1e-9:
    ts.append(t)
    amp_std.append(abs(np.exp(-1j * E[IDX[n_test]] * t)))                 # |a_7| standard
    amp_sel.append(abs(np.exp((-1j * E[IDX[n_test]] - damp[IDX[n_test]]) * t)))  # soft rule
    t += dt
print(f"\n   |a_7(t)|   (gamma={gamma} on forbidden modes)")
print("     t    standard   selection-rule")
for tt in [0, 1, 2, 4, 6, 8]:
    i = int(round(tt / dt))
    print(f"    {tt:>2}    {amp_std[i]:.4f}      {amp_sel[i]:.4f}")
print("   standard QM: forbidden mode PERSISTS (|a_7| = 1 forever).")
print(f"   selection rule: forbidden mode DECAYS  (|a_7| -> {amp_sel[-1]:.4f} by t={T}).")
print("   -> the crisp binary signature selection-rule.md sec.9 predicts.")

print("\n" + "=" * 72)
print("SUMMARY")
print("=" * 72)
print("""   - Solver validated against closed form (n^2) AND scipy Mathieu.
   - The projector is a well-defined truncation of Schrodinger's eq.
   - Concrete, quantified consequences of the selection rule:
       * free-ring ground state lifts 0 -> 1 (no uniform mode),
       * forbidden momenta {0,7,11,13,14,...} deleted from the spectrum,
       * known pendulum (Mathieu) levels shift by definite amounts,
       * a seeded forbidden mode decays instead of persisting.
   NOTE: this validates the MATH and shows what the rule DOES; it does not
   confirm nature obeys D_360.  That needs the physical 12-site-ring
   experiment (sec.9), where standard QM is the null hypothesis this code
   just reproduced.""")
