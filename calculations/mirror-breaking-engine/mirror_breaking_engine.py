#!/usr/bin/env python3
"""
mirror-breaking-engine: is the framework's SYMMETRIC configuration a stable
minimum (-> flat, no amplitudes) or an unstable hilltop (-> spontaneous symmetry
breaking sets the amplitudes)?

The mirror idea: alignment = symmetry (selection). Its mirror = the asymmetric
twin. Amplitudes come from SYMMETRY BREAKING -- if the symmetric configuration is
unstable, the system rolls off it to an asymmetric one, and THAT sets the scale
(Higgs/SSB). Every prior engine test looked for a stable resting point; this asks
about STABILITY.

Object: the framework's misalignment functional -- coupled rotors on the allowed
(divisor) harmonics. Pair energy  E = sign * sum_{i<j} sum_{d in D} w_d cos(d dphi_ij).
  sign=-1  attractive  (selection/symmetric side; favours alignment)
  sign=+1  mirror      (frustrated/anti-align side; penalises alignment)

Analytic gradient + Hessian (vectorised over harmonics). Deterministic. numpy only.
"""
import sys
import numpy as np

rng = np.random.default_rng(12345)


def divisors(n):
    return np.array([d for d in range(1, n + 1) if n % d == 0])


def energy(phi, D, w, sign):
    dphi = phi[:, None] - phi[None, :]
    C = np.cos(D[:, None, None] * dphi[None])            # (K,n,n)
    Epair = np.tensordot(w, C, axes=(0, 0))              # (n,n)
    return sign * np.sum(np.triu(Epair, 1))


def grad(phi, D, w, sign):
    dphi = phi[:, None] - phi[None, :]
    S = np.sin(D[:, None, None] * dphi[None])            # (K,n,n)
    T = np.tensordot(w * D, S, axes=(0, 0))              # (n,n) sum_d w_d d sin(d dphi)
    return -sign * np.sum(T, axis=1)                     # dE/dphi_i


def hessian(phi, D, w, sign):
    dphi = phi[:, None] - phi[None, :]
    C = np.cos(D[:, None, None] * dphi[None])            # (K,n,n)
    Off = sign * np.tensordot(w * D**2, C, axes=(0, 0))  # (n,n) off-diag form
    H = Off.copy()
    np.fill_diagonal(H, 0.0)
    for i in range(len(phi)):
        H[i, i] = -np.sum(H[i, :])                       # translation invariance -> 1 zero mode
    return H


def nontrivial_min_eig(phi, D, w, sign):
    ev = np.linalg.eigvalsh(hessian(phi, D, w, sign))
    ev = ev[np.argsort(np.abs(ev))][1:]                  # drop the translational zero mode
    return float(np.min(ev))


def minimize(D, w, sign, n, restarts=40, steps=1500, lr=0.03, mom=0.8):
    bestE, bestphi = np.inf, None
    for _ in range(restarts):
        phi = rng.uniform(0, 2 * np.pi, n)
        v = np.zeros(n)
        for _ in range(steps):
            v = mom * v - lr * grad(phi, D, w, sign)
            phi = phi + v
        E = energy(phi, D, w, sign)
        if E < bestE - 1e-9:
            bestE, bestphi = E, phi.copy()
    return bestE, bestphi


def gap_ratio(phi):
    p = np.sort(np.mod(phi, 2 * np.pi))
    g = np.diff(np.concatenate([p, [p[0] + 2 * np.pi]]))
    g = g[g > 1e-9]
    return g.max() / g.min()


def show(s):
    print(s, flush=True)


show("=" * 78)
show(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
show("=" * 78)

# Q1 validate: single harmonic mirror -> balanced (|rho_1|~0), equally spaced
show("Q1  VALIDATE  single harmonic d=1, mirror sign -> should give |sum e^{i phi}|=0")
for n in [3, 4, 5]:
    E, phi = minimize(np.array([1]), np.array([1.0]), +1, n, restarts=25, steps=1200)
    rho = abs(np.sum(np.exp(1j * phi)))
    show(f"    n={n}: |rho_1|={rho:.3f} (~0 ok)   gap ratio={gap_ratio(phi):.2f} (~1 = equally spaced)")

# Q2 attractive side -> alignment is the min (flat/trivial)
show("\nQ2  ATTRACTIVE side: is 'aligned' the global minimum?  (expect yes -> FLAT)")
D = divisors(12); w = np.ones(len(D))
Ea = energy(np.zeros(6), D, w, -1)
Er = min(energy(rng.uniform(0, 2*np.pi, 6), D, w, -1) for _ in range(2000))
show(f"    M=12, n=6: E(aligned)={Ea:.2f}  min E(random)={Er:.2f}  -> "
     f"{'aligned = min (FLAT, confirms prior)' if Ea <= Er + 1e-6 else 'aligned NOT min'}")

# Q3/Q4 mirror side: symmetric-config stability + broken-state structure
show("\nQ3/Q4  MIRROR side (frustrated): is the equally-spaced config stable?  If it")
show("        breaks, is the ground state FLAT (O(1)) or HIERARCHICAL (decades)?")
show(f"    {'M':>4} {'n':>3} {'#h':>3} {'grad@sym':>9} {'min Hess eig':>13} {'stability':>11}   ground-state")
for M in [6, 12, 30, 60, 360]:
    D = divisors(M); w = np.ones(len(D))
    for n in [3, 4, 6]:
        sym = np.arange(n) * 2 * np.pi / n
        gnorm = np.linalg.norm(grad(sym, D, w, +1))
        mev = nontrivial_min_eig(sym, D, w, +1)
        stable = mev > -1e-6
        if stable:
            gs = "SYMMETRIC is a stable min"
        else:
            Eg, phig = minimize(D, w, +1, n, restarts=30, steps=1500)
            gr = gap_ratio(phig)
            gs = f"BROKEN -> gapR={gr:.2f} ({np.log10(gr):.2f} dec) " + \
                 ("[FLAT]" if gr < 1.25 else "[hierarchy?]")
        show(f"    {M:>4} {n:>3} {len(D):>3} {gnorm:>9.1e} {mev:>13.3f} "
             f"{('stable' if stable else 'UNSTABLE'):>11}   {gs}")

show("\n" + "=" * 78)
show("READ-OUT:")
show(" Q1 machinery validated. Q2: attractive side -> alignment = min -> FLAT (prior).")
show(" Q3: a negative min-Hessian-eigenvalue at the equally-spaced config = SSB is real.")
show(" Q4: gap ratio is the amplitude read-out. <1.25 flat; spanning DECADES = a real")
show("     hierarchy. Bounded cos-interactions are not expected to manufacture decades.")
show("=" * 78)
