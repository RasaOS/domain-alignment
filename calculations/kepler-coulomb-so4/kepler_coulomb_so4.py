"""kepler-coulomb-so4: Kepler/Coulomb closure checks (crew item #7, R1).

Units m = k = 1. Attractive central force of magnitude f(r) = r**nu,
nu = -(2 + eps); potential V(r) = r**(nu+1)/(nu+1)  (ln r at nu = -1).
Context: classical central-force orbits and the hydrogen atom. No Z_N
projector is used here; the sector reading of r(phi) is the Fourier
series on the orbit's own angle cycle (proposal 1.8, exploratory).

Gates G1-G8 as pre-registered in README.md. Runs as-is:
    python3 calculations/kepler-coulomb-so4/kepler_coulomb_so4.py
"""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.linalg import eigh_tridiagonal

TWO_PI = 2.0 * np.pi
results = {}


def V(r, nu):
    return np.log(r) if nu == -1 else r ** (nu + 1) / (nu + 1)


def orbit(nu, e, a=1.0):
    """Bound orbit with r_min = a(1-e), r_max = a(1+e): returns r1, r2, L, E."""
    r1, r2 = a * (1 - e), a * (1 + e)
    L2 = 2 * (V(r2, nu) - V(r1, nu)) / (1 / r1**2 - 1 / r2**2)
    E = V(r1, nu) + L2 / (2 * r1**2)
    return r1, r2, np.sqrt(L2), E


GL_X, GL_W = np.polynomial.legendre.leggauss(24)
GL_X, GL_W = (GL_X + 1) / 2, GL_W / 2  # nodes/weights on [0, 1]


def psi_quad(nu, e):
    """Apsidal angle psi = int_{r1}^{r2} L/r^2 dr / sqrt(2(E-V) - L^2/r^2).

    Substitution r = c - h cos(theta) removes the endpoint singularities.
    With W(r) = 2V(r) + L^2/r^2, 2(E-V) - L^2/r^2 = W(r1) - W(r) = W(r2) - W(r);
    each difference is written as (r - r_i) times the mean of W' on [r_i, r]
    (24-point Gauss-Legendre), so no difference of nearly equal W values is
    ever formed (the naive form loses all digits at e = 0.01)."""
    r1, r2, L, E = orbit(nu, e)
    c, h = (r1 + r2) / 2, (r2 - r1) / 2

    def dW(r):
        return 2 * r**nu - 2 * L**2 / r**3

    def integrand(th):
        r = c - h * np.cos(th)
        if th < np.pi / 2:
            mean = np.dot(GL_W, dW(r1 + GL_X * (r - r1)))   # (W(r)-W(r1))/(r-r1)
            Q = -mean / (r2 - r)                             # G/((r-r1)(r2-r))
        else:
            mean = np.dot(GL_W, dW(r2 + GL_X * (r - r2)))   # (W(r)-W(r2))/(r-r2)
            Q = mean / (r - r1)
        return (L / r**2) / np.sqrt(Q)

    val, err = quad(integrand, 0.0, np.pi, epsabs=1e-14, epsrel=1e-13, limit=400)
    return val


def rhs(nu):
    def f(t, s):
        x, y, vx, vy, _ = s
        r2 = x * x + y * y
        r = np.sqrt(r2)
        g = -(r ** (nu - 1))
        return [vx, vy, g * x, g * y, (x * vy - y * vx) / r2]
    return f


def peri_event(t, s):
    return s[0] * s[2] + s[1] * s[3]


peri_event.direction = 1.0


def lrl(s):
    x, y, vx, vy = s[0], s[1], s[2], s[3]
    r = np.hypot(x, y)
    L = x * vy - y * vx
    return np.array([vy * L - x / r, -vx * L - y / r])


def energy(s, nu):
    return 0.5 * (s[2] ** 2 + s[3] ** 2) + V(np.hypot(s[0], s[1]), nu)


def gate(name, ok):
    results[name] = ok
    print(f"{name} {'PASS' if ok else 'FAIL'}\n")


# ---------------------------------------------------------------- G1
print("== G1: eps = 0, LRL conservation and apsidal drift over 1000 orbits ==")
nu = -2.0
n_orb = 1000
g1 = True
for e in (0.1, 0.5, 0.9):
    r1, r2, L, E = orbit(nu, e)
    s0 = [r1, 0.0, 0.0, L / r1, 0.0]
    A0 = lrl(s0)
    drifts = []
    for rtol in (1e-9, 1e-12):
        sol = solve_ivp(rhs(nu), (0, n_orb * TWO_PI), s0, method="DOP853",
                        rtol=rtol, atol=rtol * 1e-2, events=peri_event,
                        t_eval=np.arange(n_orb + 1) * TWO_PI)
        A = np.array([lrl(sol.y[:, k]) for k in range(sol.y.shape[1])])
        dA = np.max(np.linalg.norm(A - A0, axis=1)) / np.linalg.norm(A0)
        dE = np.max(np.abs([energy(sol.y[:, k], nu) - E for k in range(sol.y.shape[1])])) / abs(E)
        ph = sol.y_events[0][sol.t_events[0] > 1e-6, 4]  # drop the start point
        k = len(ph)
        drift = (ph[-1] - k * TWO_PI) / k  # periapsis advance per orbit
        drifts.append((dA, abs(drift)))
        print(f"e={e} rtol={rtol:.0e}: max|A-A0|/|A0| = {dA:.3e}, max|dE/E| = {dE:.3e}, "
              f"periapses = {k}, periapsis advance/orbit = {drift:.3e} rad")
    shrink = drifts[1][0] < drifts[0][0] and drifts[1][1] < drifts[0][1]
    small = drifts[1][0] < 1e-6 and drifts[1][1] < 1e-6
    print(f"e={e}: drift shrinks with tolerance: {shrink}; tight drift < 1e-6: {small}")
    g1 &= shrink and small
gate("G1", g1)

# ---------------------------------------------------------------- G2
print("== G2: periapsis advance per radial period, ODE vs quadrature vs near-circular ==")
g2 = True
K = 20
print(f"{'eps':>8} {'e':>5} {'ODE':>16} {'quadrature':>16} {'|ODE-quad|':>11} "
      f"{'2pi(1/sqrt(1-eps)-1)':>21} {'quad-formula':>13}")
for eps in (-1e-3, 1e-3, -1e-2, 1e-2, 0.1):
    nu = -(2 + eps)
    for e in (0.01, 0.5):
        r1, r2, L, E = orbit(nu, e)
        s0 = [r1, 0.0, 0.0, L / r1, 0.0]
        peri_event.terminal = K + 1  # the start point can register as an event
        sol = solve_ivp(rhs(nu), (0, 1e5), s0, method="DOP853", rtol=1e-12,
                        atol=1e-14, events=peri_event)
        peri_event.terminal = False
        ph = sol.y_events[0][sol.t_events[0] > 1e-6, 4]  # drop the start point
        d_ode = ph[K - 1] / K - TWO_PI
        d_quad = 2 * psi_quad(nu, e) - TWO_PI
        d_form = TWO_PI * (1 / np.sqrt(1 - eps) - 1)
        print(f"{eps:>8.0e} {e:>5} {d_ode:>16.10e} {d_quad:>16.10e} {abs(d_ode - d_quad):>11.2e} "
              f"{d_form:>21.10e} {d_quad - d_form:>13.3e}")
        g2 &= abs(d_ode - d_quad) < 1e-7
        if e == 0.01:
            # O(e^2) correction: allow |quad - formula| <= 10 * e^2 * |formula|
            g2 &= abs(d_quad - d_form) <= 10 * e**2 * abs(d_form)
gate("G2", g2)

# ---------------------------------------------------------------- G3
print("== G3: Bertrand scan, apsidal angle psi(e) by quadrature ==")
g3 = True
print(f"{'nu':>6} {'psi(0.01)':>14} {'psi(0.3)':>14} {'psi(0.6)':>14} "
      f"{'spread':>10} {'pi/sqrt(3+nu)':>14}")
for nu in (-2.75, -2.5, -2.0, -1.0, 0.0, 1.0, 2.0):
    ps = [psi_quad(nu, e) for e in (0.01, 0.3, 0.6)]
    spread = max(ps) - min(ps)
    print(f"{nu:>6} {ps[0]:>14.10f} {ps[1]:>14.10f} {ps[2]:>14.10f} {spread:>10.2e} "
          f"{np.pi / np.sqrt(3 + nu):>14.10f}")
    if nu in (-2.0, 1.0):
        g3 &= spread < 1e-9
    else:
        g3 &= spread > 1e-4
gate("G3", g3)

# ---------------------------------------------------------------- G4
print("== G4: Fourier content of r(phi) over one revolution (Binet equation) ==")
g4 = True
M = 256
phis = np.arange(M) * TWO_PI / M
for label, nu in (("Kepler nu=-2", -2.0), ("spring nu=+1", 1.0)):
    for e in (0.3, 0.6):
        r1, r2, L, E = orbit(nu, e)

        def binet(p, s):
            u, du = s
            return [du, -u + u ** (-nu - 2) / L**2]

        sol = solve_ivp(binet, (0, TWO_PI), [1 / r1, 0.0], method="DOP853",
                        rtol=1e-13, atol=1e-15, t_eval=np.append(phis, TWO_PI),
                        dense_output=True)
        u = sol.y[0]
        close2pi = abs(u[-1] - u[0]) / u[0]
        r = 1 / u[:-1]
        c = np.fft.rfft(r) / M
        mag = np.abs(c)
        if nu == -2.0:
            beta = (1 - np.sqrt(1 - e**2)) / e
            ratios = mag[2:11] / mag[1:10]
            dev = np.max(np.abs(ratios - beta))
            print(f"{label} e={e}: closure |u(2pi)-u(0)|/u0 = {close2pi:.2e}; "
                  f"|c_n|/|c_0| n=1..6 = {np.array2string(mag[1:7] / mag[0], precision=4)}; "
                  f"beta = {beta:.10f}; max|c_(n+1)/c_n - beta| n=1..9 = {dev:.2e}")
            g4 &= dev < 1e-6 and close2pi < 1e-10
        else:
            closepi = abs(sol.sol(np.pi)[0] - u[0]) / u[0]
            odd = np.max(mag[1::2]) / mag[0]
            even = mag[2:9:2] / mag[0]
            print(f"{label} e={e}: closure 2pi {close2pi:.2e}, closure pi {closepi:.2e}; "
                  f"max odd |c_n|/|c_0| = {odd:.2e}; even |c_n|/|c_0| n=2,4,6,8 = "
                  f"{np.array2string(even, precision=4)}")
            g4 &= odd < 1e-10 and close2pi < 1e-10
gate("G4", g4)

# ---------------------------------------------------------------- G5
print("== G5: d-scan, Gauss-law force 1/r^(d-1): Omega/kappa = psi/pi vs 1/sqrt(4-d) ==")
g5 = True
for d in (2.5, 3.0, 3.5, 3.9):
    nu = 1 - d
    ratio = psi_quad(nu, 0.01) / np.pi
    pred = 1 / np.sqrt(4 - d)
    rel = abs(ratio - pred) / pred
    print(f"d={d}: Omega/kappa (quadrature, e=0.01) = {ratio:.8f}; 1/sqrt(4-d) = {pred:.8f}; rel diff = {rel:.2e}")
    g5 &= rel < 1e-3
gate("G5", g5)

# ---------------------------------------------------------------- G6
print("== G6: stability of the circular orbit r=1 under a radial kick delta = 1e-3 ==")
g6 = True
delta = 1e-3
T_end = 20 * TWO_PI


def escape(t, s):
    r = np.hypot(s[0], s[1])
    return (r - 0.1) * (10 - r)


escape.terminal = True
for d in (3.9, 4.0, 4.5):
    nu = 1 - d
    s0 = [1.0, 0.0, delta, 1.0, 0.0]  # L = 1 is circular at r = 1 for every nu
    t_eval = np.linspace(0, T_end, 20001)
    sol = solve_ivp(rhs(nu), (0, T_end), s0, method="DOP853", rtol=1e-11,
                    atol=1e-13, events=escape, t_eval=t_eval)
    r = np.hypot(sol.y[0], sol.y[1])
    exc = np.max(np.abs(r - 1)) / delta
    left = sol.t_events[0].size > 0
    kappa = np.sqrt(3 + nu) if 3 + nu > 0 else float("nan")
    print(f"d={d}: 3+nu = {3 + nu:+.2f}; max|r-1|/delta over t<={sol.t[-1]:.1f} = {exc:.3e}; "
          f"left [0.1,10]: {left}; 1/kappa = {1 / kappa:.4f}")
    if d < 4:
        g6 &= exc < 2 / kappa
    else:
        g6 &= exc > 100
gate("G6", g6)

# ---------------------------------------------------------------- G7
print("== G7: so(4) = su(2)+su(2), L = J+K, A' = J-K on j = k ==")


def spin(j):
    m = np.arange(j, -j - 1, -1)
    dim = len(m)
    jp = np.zeros((dim, dim))
    for i in range(1, dim):
        jp[i - 1, i] = np.sqrt(j * (j + 1) - m[i] * (m[i] + 1))
    jx = (jp + jp.T) / 2
    jy = (jp - jp.T) / 2j
    jz = np.diag(m).astype(complex)
    return [jx.astype(complex), jy, jz]


def comm(a, b):
    return a @ b - b @ a


g7 = True
eps3 = {(0, 1): 2, (1, 2): 0, (2, 0): 1}
for twoj in range(0, 7):
    j = twoj / 2
    S = spin(j)
    I = np.eye(len(S[0]))
    J = [np.kron(s, I) for s in S]
    Kk = [np.kron(I, s) for s in S]
    Lv = [J[i] + Kk[i] for i in range(3)]
    Av = [J[i] - Kk[i] for i in range(3)]
    res = 0.0
    for (a, b), c in eps3.items():
        res = max(res, np.abs(comm(Lv[a], Lv[b]) - 1j * Lv[c]).max(),
                  np.abs(comm(Lv[a], Av[b]) - 1j * Av[c]).max(),
                  np.abs(comm(Av[a], Av[b]) - 1j * Lv[c]).max())
    LA = sum(Lv[i] @ Av[i] for i in range(3))
    C = sum(Lv[i] @ Lv[i] + Av[i] @ Av[i] for i in range(3))
    n = twoj + 1
    dimrep = C.shape[0]
    cas = np.abs(C - (n * n - 1) * np.eye(dimrep)).max()
    Ep = -1 / (2 * (np.linalg.eigvalsh(C).mean() + 1))
    print(f"j={j}: n={n}, dim = {dimrep} (n^2 = {n * n}), bracket residue = {res:.1e}, "
          f"max|L.A'| = {np.abs(LA).max():.1e}, max|C-(n^2-1)| = {cas:.1e}, "
          f"Pauli E = {Ep:.12f}, -1/(2n^2) = {-1 / (2 * n * n):.12f}")
    g7 &= res < 1e-12 and np.abs(LA).max() < 1e-12 and cas < 1e-12 and dimrep == n * n
gate("G7", g7)

# ---------------------------------------------------------------- G8
print("== G8: hydrogen radial Schrodinger (finite differences), l = 0..5 ==")
h, R = 0.005, 150.0
rgrid = np.arange(1, int(R / h)) * h
levels = []
for l in range(6):
    diag = 1 / h**2 + l * (l + 1) / (2 * rgrid**2) - 1 / rgrid
    off = -0.5 / h**2 * np.ones(len(rgrid) - 1)
    w = eigh_tridiagonal(diag, off, select="i", select_range=(0, 4), eigvals_only=True)
    for k, Ek in enumerate(w):
        levels.append((l, k + l + 1, Ek))
    print(f"l={l}: lowest 5 E = {np.array2string(w, precision=7)}")
g8 = True
for n in range(1, 5):
    En = -1 / (2 * n * n)
    hits = [(l, Ek) for (l, nn, Ek) in levels if abs(Ek - En) / abs(En) < 1e-3]
    count = sum(2 * l + 1 for l, _ in hits)
    worst = max(abs(Ek - En) / abs(En) for _, Ek in hits)
    ls = sorted(l for l, _ in hits)
    print(f"n={n}: E_n = {En:.6f}; levels within 1e-3: l = {ls}; states = {count} "
          f"(n^2 = {n * n}); worst rel err = {worst:.2e}")
    g8 &= count == n * n and ls == list(range(n))
gate("G8", g8)

print("== SUMMARY ==")
for k, v in results.items():
    print(f"{k}: {'PASS' if v else 'FAIL'}")
print("ALL GATES PASS" if all(results.values()) else "SOME GATES FAIL")
