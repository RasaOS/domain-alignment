#!/usr/bin/env python3
"""
Stress-test the selection-rule projector against KNOWN MATHEMATICS.

Three established results serve as ground truth:

  1. CAUCHY INTERLACING / min-max theorem
     Any compression P H P of a Hermitian H must have eigenvalues that
     interlace H's. If the projector machinery ever violates this, the
     formalism is broken. (Also explains why every projected level in
     the previous run shifted UP.)

  2. GALERKIN / SPECTRAL CONVERGENCE vs Mathieu characteristic values
     scipy's mathieu_a gives the exact answer for the pendulum
     -psi'' + 2q cos(2x) psi = a psi. A "good" allowed set should
     converge to it as the set grows. Compare:
        - EMERGENT set  {|n| <= N}  (the problem's own low modes)
        - HARD set      +/- D_360   (the fixed divisor table)
        - HARD set + 0  (fixed table, vacuum restored)

  3. VON NEUMANN'S CRITERION + BLOCH (mod-M momentum conservation)
     A projector is a genuine selection rule iff [P, H] = 0 — then it
     is a conserved quantity and dynamics NEVER leaks across it.
     Known instance: V ~ cos(Mx) conserves momentum mod M.
     Test which projectors commute with which contexts, including
     composed contexts (the conserved modulus = gcd of the context's
     harmonics — ratio arithmetic emerging from composition).

Units: hbar = 1, 2m = 1; ring x in [0, 2pi); e^{inx} has energy n^2.
"""

import numpy as np
from scipy.special import mathieu_a

# ---------------------------------------------------------------- basis
NMAX = 360
NS = np.arange(-NMAX, NMAX + 1)
IDX = {n: i for i, n in enumerate(NS)}

def divisors(N):
    return sorted(d for d in range(1, N + 1) if N % d == 0)

D360 = divisors(360)
SET_D360   = sorted(set(D360) | {-d for d in D360})          # 48 modes, no 0
SET_D360_0 = sorted(set(SET_D360) | {0})                     # 49 modes

def build_H(nmax, terms):
    """H for -d2/dx2 + sum_M 2*q_M cos(Mx); terms = {M: q_M}."""
    ns = np.arange(-nmax, nmax + 1)
    idx = {n: i for i, n in enumerate(ns)}
    H = np.zeros((len(ns), len(ns)))
    for n in ns:
        H[idx[n], idx[n]] = n * n
        for M, qM in terms.items():
            for m in (n + M, n - M):
                if -nmax <= m <= nmax:
                    H[idx[m], idx[n]] += qM
    return H, ns, idx

def sub_eigs(Hbig, idx, kept):
    ii = [idx[n] for n in kept]
    return np.sort(np.linalg.eigvalsh(Hbig[np.ix_(ii, ii)]))

# =====================================================================
print("=" * 72)
print("1. CAUCHY INTERLACING (theorem: projected eigenvalues must")
print("   interlace the full ones:  w_full[k] <= w_proj[k] <= w_full[k+n-m])")
print("=" * 72)

def check_interlacing(w_full, w_proj, tol=1e-9):
    n, m = len(w_full), len(w_proj)
    viol = 0
    for k in range(m):
        if not (w_full[k] - tol <= w_proj[k] <= w_full[k + n - m] + tol):
            viol += 1
    return viol

# 1a: pure math — random Hermitian, random coordinate subspace
rng = np.random.default_rng(7)
A = rng.normal(size=(40, 40)) + 1j * rng.normal(size=(40, 40))
A = (A + A.conj().T) / 2
keep = np.sort(rng.choice(40, size=17, replace=False))
wA = np.sort(np.linalg.eigvalsh(A))
wS = np.sort(np.linalg.eigvalsh(A[np.ix_(keep, keep)]))
v = check_interlacing(wA, wS)
print(f"\n 1a random Hermitian 40x40, random 17-dim compression:"
      f" violations = {v}  -> {'PASS' if v == 0 else 'FAIL'}")
assert v == 0

# 1b: the pendulum with the D360 projector (last session's case C)
q = 1.0
Hq, nsq, idxq = build_H(NMAX, {2: q})
w_full = np.sort(np.linalg.eigvalsh(Hq))
w_d360 = sub_eigs(Hq, idxq, SET_D360)
v = check_interlacing(w_full, w_d360)
print(f" 1b pendulum q=1 vs P_D360 compression (721 -> 48 dims):"
      f" violations = {v}  -> {'PASS' if v == 0 else 'FAIL'}")
assert v == 0
print("    (min-max corollary: every projected level >= true level —")
print("     the all-upward shifts in the previous run were REQUIRED.)")

# =====================================================================
print("\n" + "=" * 72)
print("2. CONVERGENCE TO KNOWN MATHIEU VALUES (ground truth: scipy)")
print("=" * 72)

for q in (1.0, 25.0):
    Hq, nsq, idxq = build_H(NMAX, {2: q})
    truth = mathieu_a(0, q)
    full = np.sort(np.linalg.eigvalsh(Hq))[0]
    assert abs(full - truth) < 1e-6
    print(f"\n  q = {q}:  exact ground state (Mathieu a_0) = {truth:.9f}"
          f"   [full-basis solver agrees to {abs(full-truth):.1e}]")
    print("    allowed set                #modes   lowest eig      abs error")
    for N in (2, 4, 8, 16, 32):
        kept = [n for n in range(-N, N + 1)]
        e = sub_eigs(Hq, idxq, kept)[0]
        print(f"    EMERGENT |n|<={N:<3}            {len(kept):>4}   "
              f"{e:>12.6f}   {abs(e-truth):.2e}")
    e = sub_eigs(Hq, idxq, SET_D360)[0]
    print(f"    HARD  +/-D360 (no 0)         {len(SET_D360):>4}   "
          f"{e:>12.6f}   {abs(e-truth):.2e}   <- error floor")
    e0 = sub_eigs(Hq, idxq, SET_D360_0)[0]
    print(f"    HARD  +/-D360 + {{0}}          {len(SET_D360_0):>4}   "
          f"{e0:>12.6f}   {abs(e0-truth):.2e}   <- error floor")

print("""
   Reading: the EMERGENT sets (the problem's own low modes) converge to
   the known answer — more context kept, more truth. The HARD table
   plateaus: no amount of extra divisors ever fixes it, because the
   modes that matter are chosen by the PROBLEM, not by 360.""")

# =====================================================================
print("=" * 72)
print("3. VON NEUMANN CRITERION: a projector is a TRUE selection rule")
print("   iff [P,H] = 0 (then it is conserved; Bloch: cos(Mx) <-> mod M)")
print("=" * 72)

NM = 48
def comm_norm(H, ns, mask):
    P = np.diag(mask.astype(float))
    return np.linalg.norm(P @ H - H @ P) / np.linalg.norm(H)

def mask_mod(ns, M, r=0):
    return np.array([(n % M) == r for n in ns])

def mask_d360(ns):
    allowed = set(SET_D360)
    return np.array([n in allowed for n in ns])

contexts = {
    "V ~ cos(2x)           ": {2: 1.0},
    "V ~ cos(3x)           ": {3: 1.0},
    "V ~ cos(2x)+cos(4x)   ": {2: 1.0, 4: 0.7},
    "V ~ cos(2x)+cos(3x)   ": {2: 1.0, 3: 0.7},
}
print(f"\n   ||[P,H]||/||H||   (0 = true selection rule for that context)\n")
print("   context               P_mod2      P_mod3      P_D360")
for label, terms in contexts.items():
    H, ns, _ = build_H(NM, terms)
    c2 = comm_norm(H, ns, mask_mod(ns, 2))
    c3 = comm_norm(H, ns, mask_mod(ns, 3))
    cd = comm_norm(H, ns, mask_d360(ns))
    fmt = lambda x: "  0 (exact)" if x == 0.0 else f"  {x:.3f}   "
    print(f"   {label}{fmt(c2)}{fmt(c3)}{fmt(cd)}")

print("""
   Reading, row by row:
     cos(2x)         -> mod-2 conserved (Bloch), mod-3 not, D360 not.
     cos(3x)         -> mod-3 conserved, mod-2 not: THE MENU FLIPPED
                        WITH THE CONTEXT. Same machinery, new rule.
     cos(2x)+cos(4x) -> conserved modulus = gcd(2,4) = 2. Composition
                        does ratio arithmetic (gcd/LCM), automatically.
     cos(2x)+cos(3x) -> gcd(2,3) = 1: nothing conserved; no projector
                        short of identity commutes. Context says: no
                        selection rule here, and the math obeys.
     P_D360 commutes with NO generic context - it is external to all
     of them. (It commutes only with the FREE ring, where H is
     diagonal and every diagonal mask trivially commutes.)""")

# =====================================================================
print("=" * 72)
print("4. THE DYNAMICAL VERDICT: evolve under exact Schrodinger dynamics,")
print("   watch each projector's population <P>(t)")
print("=" * 72)

NM = 32
H, ns, idx = build_H(NM, {2: 2.0})           # context: cos(2x), q=2
w, U = np.linalg.eigh(H)
a0 = np.zeros(len(ns), complex)
for n in (1, 2, 4):                          # all three ARE divisors of 360
    a0[idx[n]] = 1.0
a0 /= np.linalg.norm(a0)

m_even = mask_mod(ns, 2)
m_d360 = mask_d360(ns)
print("\n   start state: equal mix of n = 1, 2, 4  (ALL allowed by D360:")
print("   <P_D360>(0) = 1 exactly — if D360 were a law it would stay 1)\n")
print("     t     <P_even> (emergent)   <P_D360> (hard table)")
drift_even = 0.0
for t in (0.0, 0.5, 1.0, 2.0, 5.0, 10.0):
    at = U @ (np.exp(-1j * w * t) * (U.conj().T @ a0))
    pe = float(np.sum(np.abs(at[m_even]) ** 2))
    pd = float(np.sum(np.abs(at[m_d360]) ** 2))
    drift_even = max(drift_even, abs(pe - 2/3))
    print(f"   {t:>5.1f}      {pe:.12f}        {pd:.6f}")
assert drift_even < 1e-12
print(f"\n   <P_even> constant to {drift_even:.1e} — a conserved quantity,")
print("   exactly as [P,H]=0 demands. <P_D360> leaks immediately: standard")
print("   dynamics pushes amplitude onto 7, 11, 13, ... even though the")
print("   state began 100% inside the allowed table.")

print("\n" + "=" * 72)
print("SUMMARY")
print("=" * 72)
print("""   The projector MACHINERY passes known math everywhere it must:
     - interlacing theorem: satisfied exactly (random + physical cases),
     - Galerkin convergence: emergent mode sets converge to Mathieu truth,
     - commuting projectors are conserved to machine precision.
   What fails every test that judges the CONTENT of the allowed set is
   the fixed table D360: permanent error floor (test 2), commutes with
   no generic context (test 3), leaks under exact dynamics even from an
   all-allowed start (test 4).
   What passes is selection that EMERGES from the context's own symmetry
   - including gcd/LCM ratio arithmetic under composed contexts.""")
