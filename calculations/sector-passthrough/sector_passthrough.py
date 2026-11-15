"""DM-7: sector passthrough -- no exchange without matching, intensity coupling still lenses.

Ground truth first (G1 Rabi, G3 XPM/SPM = 2, G4 round-off conservation + dt^2 energy
scaling, ring four-wave sinc^2), then reading (a) one field on the ring Z_N with sectors
V_m = m Z_N, then reading (b) two fields coupled by intensity only (2D thin-disk
Newton-Schroedinger, kernel 1/r so a point lump gives alpha = 2GM/(b v^2)).
Model assumption (interpretive, not canon): dark sector = modes/fields with no mixing vertex.
Context for every sector: the ring Z_N with N stated at each use.
"""
import numpy as np
from scipy.integrate import solve_ivp

np.set_printoptions(linewidth=140)
rng = np.random.default_rng(0)


# ------------------------------------------------------------------ G1: Rabi
def rabi_gt(c=0.3, delta=1.0, T=12.0):
    def f(t, y):
        a1, a2 = y[0] + 1j * y[1], y[2] + 1j * y[3]
        d1 = -1j * c * a2
        d2 = -1j * (c * a1 + delta * a2)
        return [d1.real, d1.imag, d2.real, d2.imag]
    ts = np.linspace(0, T, 25)
    s = solve_ivp(f, (0, T), [1, 0, 0, 0], t_eval=ts, rtol=1e-12, atol=1e-14)
    P_num = s.y[2] ** 2 + s.y[3] ** 2
    Om2 = delta**2 + 4 * c**2
    P_formula = 4 * c**2 / Om2 * np.sin(np.sqrt(Om2) * ts / 2) ** 2
    return np.max(np.abs(P_num - P_formula)), np.max(P_formula)


print("=== G1: two-mode Rabi, ODE vs (4c^2/Om^2) sin^2(Om t/2) ===")
err, pk = rabi_gt()
print(f"max |P_ode - P_formula| = {err:.2e}  (peak P = {pk:.4f})")
assert err < 1e-9


# ---------------------------------------------- 1D two-field split-step (G3, G4, Rabi via c)
def run_1d(psi1, psi2, L, g11, g22, g12, c, delta, dt, nsteps):
    n = psi1.size
    k = 2 * np.pi * np.fft.fftfreq(n, L / n)
    half = np.exp(-0.25j * k**2 * dt)  # Strang: half kinetic, full interaction, half kinetic
    for _ in range(nsteps):
        psi1, psi2 = np.fft.ifft(half * np.fft.fft(psi1)), np.fft.ifft(half * np.fft.fft(psi2))
        r1, r2 = np.abs(psi1) ** 2, np.abs(psi2) ** 2
        psi1 = psi1 * np.exp(-1j * (g11 * r1 + g12 * r2) * dt)
        psi2 = psi2 * np.exp(-1j * (g22 * r2 + g12 * r1 + delta) * dt)
        if c != 0:  # exchange step i d/dt (a1,a2) = c sigma_x (a1,a2)
            co, si = np.cos(c * dt), np.sin(c * dt)
            psi1, psi2 = co * psi1 - 1j * si * psi2, co * psi2 - 1j * si * psi1
        psi1, psi2 = np.fft.ifft(half * np.fft.fft(psi1)), np.fft.ifft(half * np.fft.fft(psi2))
    return psi1, psi2


def energy_1d(p1, p2, L, g11, g22, g12):
    n = p1.size
    k = 2 * np.pi * np.fft.fftfreq(n, L / n)
    dx = L / n
    kin = 0.5 * np.sum(k**2 * (np.abs(np.fft.fft(p1)) ** 2 + np.abs(np.fft.fft(p2)) ** 2)) * dx / n
    r1, r2 = np.abs(p1) ** 2, np.abs(p2) ** 2
    return kin + np.sum(0.5 * g11 * r1**2 + 0.5 * g22 * r2**2 + g12 * r1 * r2) * dx


print("\n=== G1b: split-step exchange term c reproduces Rabi (g=0) ===")
n1d, L1d = 64, 20.0
x1d = np.arange(n1d) * L1d / n1d
cc, dl, T = 0.3, 1.0, 6.0
dt = 0.01
p1, p2 = run_1d(np.ones(n1d, complex), np.zeros(n1d, complex), L1d, 0, 0, 0, cc, dl, dt, int(T / dt))
Om2 = dl**2 + 4 * cc**2
Pf = 4 * cc**2 / Om2 * np.sin(np.sqrt(Om2) * T / 2) ** 2
print(f"N2(T)/N = {np.mean(np.abs(p2)**2):.10f} ; Rabi formula {Pf:.10f} ; diff {abs(np.mean(np.abs(p2)**2)-Pf):.2e}")
print("(delta and c are split, so agreement is to O(dt^2) Trotter error)")
assert abs(np.mean(np.abs(p2) ** 2) - Pf) < 1e-3
p1, p2 = run_1d(np.ones(n1d, complex), np.zeros(n1d, complex), L1d, 0, 0, 0, 0.0, dl, dt, int(T / dt))
print(f"c=0: N2(T)/N = {np.mean(np.abs(p2)**2):.3e} (null)")

print("\n=== G3: XPM/SPM at equal power, g12 = 2 g11 set as input, ratio MEASURED (plane waves, distinct carriers) ===")
g11 = g22 = 1.0
g12 = 2.0
A1 = A2 = 0.5
dt, T = 0.01, 3.0
ns = int(T / dt)
k1c, k2c = 3 * 2 * np.pi / L1d, -5 * 2 * np.pi / L1d
base1 = A1 * np.exp(1j * k1c * x1d)
base2 = A2 * np.exp(1j * k2c * x1d)
q1, _ = run_1d(base1.copy(), 0 * base2, L1d, g11, g22, g12, 0, 0, dt, ns)
r1, r2 = run_1d(base1.copy(), base2.copy(), L1d, g11, g22, g12, 0, 0, dt, ns)
kin_phase = -0.5 * k1c**2 * T
ph_spm = np.angle(np.mean(q1 / base1) * np.exp(-1j * kin_phase))
ph_tot = np.angle(np.mean(r1 / base1) * np.exp(-1j * kin_phase))
ph_xpm = ph_tot - ph_spm
print(f"SPM phase = {ph_spm:.8f} (expected -g11|A1|^2 T = {-g11*A1**2*T:.8f})")
print(f"XPM phase = {ph_xpm:.8f} ; XPM/SPM measured = {ph_xpm/ph_spm:.8f} (target 2)")
assert abs(ph_xpm / ph_spm - 2) < 1e-6
A2b = 0.25
r1b, _ = run_1d(base1.copy(), (A2b / A2) * base2, L1d, g11, g22, g12, 0, 0, dt, ns)
ph_b = np.angle(np.mean(r1b / base1) * np.exp(-1j * kin_phase)) - ph_spm
print(f"unequal power |A2|=0.25: XPM/SPM = {ph_b/ph_spm:.8f} (expected g12|A2|^2/(g11|A1|^2) = {g12*A2b**2/(g11*A1**2):.8f})")

print("\n=== G4: conservation of N1, N2 separately; energy error ~ dt^2 (non-uniform 1D, g12=2 g11, c=0) ===")
n1d2, Lb = 256, 40.0
xb = (np.arange(n1d2) - n1d2 / 2) * Lb / n1d2
s1 = np.exp(-xb**2 / 4) * np.exp(1j * 2 * xb) * 0.8
s2 = np.exp(-(xb - 1) ** 2 / 4) * np.exp(-1j * 1.0 * xb) * 0.7
Tg = 4.0
errs = []
for dtt in (0.04, 0.02, 0.01):
    ns2 = int(round(Tg / dtt))
    a, b_ = run_1d(s1.copy(), s2.copy(), Lb, 1.0, 1.0, 2.0, 0, 0, dtt, ns2)
    dN1 = (np.sum(np.abs(a) ** 2) - np.sum(np.abs(s1) ** 2)) / np.sum(np.abs(s1) ** 2)
    dN2 = (np.sum(np.abs(b_) ** 2) - np.sum(np.abs(s2) ** 2)) / np.sum(np.abs(s2) ** 2)
    dE = energy_1d(a, b_, Lb, 1.0, 1.0, 2.0) - energy_1d(s1, s2, Lb, 1.0, 1.0, 2.0)
    errs.append(abs(dE))
    print(f"dt={dtt:5.3f}: dN1/N1={dN1:+.2e} dN2/N2={dN2:+.2e}  dE={dE:+.3e}")
print(f"energy error ratios dt->dt/2: {errs[0]/errs[1]:.2f}, {errs[1]/errs[2]:.2f} (second order -> ~4)")


# ---------------------------------------------------------------- reading (a): the ring Z_N
def vertices(N, m):
    """cubic vertices n1+n2-n3 = n (mod N); in = V_m = m Z_N. Counts by sector of inputs/output."""
    idx = np.arange(N)
    isin = (idx % m) == 0
    n1, n2, n3 = np.meshgrid(idx, idx, idx, indexing="ij")
    n = (n1 + n2 - n3) % N
    cls_in = isin[n1].astype(int) + isin[n2] + isin[n3]
    out_in = isin[n]
    res = {}
    for k_, name in [(3, "in,in,in"), (2, "two in+one out"), (1, "one in+two out"), (0, "out,out,out")]:
        mask = cls_in == k_
        res[f"{name} -> in"] = int(np.sum(mask & out_in))
        res[f"{name} -> out"] = int(np.sum(mask & ~out_in))
    return res


print("\n=== (a) vertex enumeration on Z_N, in = V_m = m Z_N, out = complement ===")
for N, m in [(12, 2), (12, 3), (12, 4), (12, 6), (360, 4), (360, 9)]:
    r = vertices(N, m)
    print(f"Z_{N}, m={m}: " + "; ".join(f"{k}: {v}" for k, v in r.items()))
    assert r["in,in,in -> out"] == 0
print("closure (in,in,in -> out = 0) holds in every case; nonzero 'out,out,out -> in' / 'one in+two out -> in' = the one-way leak (G2).")


def ring_evolve(a0, N, kappa, g, T, dt):
    n = np.fft.fftfreq(N, 1.0 / N)
    omega = 0.5 * kappa * n**2
    half = np.exp(-0.5j * omega * dt)
    a = a0.copy()
    snaps = [a.copy()]
    for _ in range(int(round(T / dt))):
        a = half * a
        psi = np.fft.ifft(a) * N
        psi = psi * np.exp(-1j * g * np.abs(psi) ** 2 * dt)
        a = np.fft.fft(psi) / N
        a = half * a
        snaps.append(a.copy())
    return np.array(snaps)


Nr, mr, g = 360, 4, 1.0
insec = (np.arange(Nr) % mr) == 0

print("\n=== (a) closure dynamics: strongly nonlinear, all pump modes in V_4 of Z_360 ===")
a0 = np.zeros(Nr, complex)
for nn in (4, 8, 12, -16, 40):
    a0[nn % Nr] = 0.15 * np.exp(2j * np.pi * rng.random())
sn = ring_evolve(a0, Nr, 1.0, g, 20.0, 0.005)
Nout = np.sum(np.abs(sn[:, ~insec]) ** 2, axis=1)
Nin = np.sum(np.abs(sn[:, insec]) ** 2, axis=1)
print(f"N_total(0)={Nin[0]:.6f}; max N_out(t)={Nout.max():.3e}; max |N_in-N_in(0)|={np.max(np.abs(Nin-Nin[0])):.3e}")

print("\n=== (a) one-way leak + sinc^2: pumps n=1,3 (out of V_4) and n=4 (in V_4), target n=0 in V_4 (Z_360) ===")
amp = 0.02
phases = np.exp(2j * np.pi * rng.random(3))
pumps = {1: amp * phases[0], 3: amp * phases[1], 4: amp * phases[2]}
n1p, n2p, n3p, ntar = 1, 3, 4, 0
assert (n1p + n2p - n3p) % Nr == ntar and insec[ntar] and not insec[n1p] and not insec[n2p]
Cmult = sum(1 for p in pumps for q in pumps for r_ in pumps if (p + q - r_) % Nr == ntar)
print(f"ordered pump triples that land on n={ntar}: C = {Cmult}")
amp_fwm = g * Cmult * abs(pumps[1] * pumps[3] * pumps[4])
Tgrid = np.linspace(0.0, 20.0, 41)
dtr = 0.005
step_of = lambda T: int(round(T / dtr))
for kappa in (0.0, 1.0, 2.0):
    a0 = np.zeros(Nr, complex)
    for nn, v in pumps.items():
        a0[nn % Nr] = v
    sn = ring_evolve(a0, Nr, kappa, g, Tgrid[-1], dtr)
    tar = np.array([abs(sn[step_of(T), ntar]) ** 2 for T in Tgrid])
    Delta = 0.5 * kappa * (n1p**2 + n2p**2 - n3p**2 - ntar**2)
    pred = np.array([(amp_fwm * T) ** 2 * np.sinc(Delta * T / 2 / np.pi) ** 2 for T in Tgrid])
    rel = np.max(np.abs(tar - pred)) / pred.max()
    print(f"kappa={kappa}: Delta omega = {Delta:+.3f}; max|num-pred|/max(pred) = {rel:.3e}; "
          f"peak |a_0|^2: num {tar.max():.4e} pred {pred.max():.4e}")
    if kappa > 0:
        Tz = 2 * np.pi / abs(Delta)
        a0z = np.abs(sn[step_of(Tz), ntar]) ** 2
        print(f"   nearest grid to first sinc^2 zero T=2pi/|Delta|={Tz:.4f} -> grid T={step_of(Tz)*dtr:.4f}: "
              f"|a_0|^2 = {a0z:.3e}; unsuppressed scale (amp*T)^2 = {(amp_fwm*Tz)**2:.3e}; ratio {a0z/(amp_fwm*Tz)**2:.3e}")
    assert rel < 5e-2

print("\n=== (a) all pumps in V_4 (n=4,8,12) of Z_360, kappa=1: generation into out ===")
pumps = {4: amp, 8: amp * 1j, 12: -amp}
a0 = np.zeros(Nr, complex)
for nn, v in pumps.items():
    a0[nn % Nr] = v
sn = ring_evolve(a0, Nr, 1.0, g, 20.0, dtr)
print(f"max N_out over t in [0,20]: {np.max(np.sum(np.abs(sn[:, ~insec])**2, axis=1)):.3e} ; "
      f"max single |a_n|^2 in out: {np.max(np.abs(sn[:, ~insec])**2):.3e}")


# ---------------------------------------------------------------- reading (b): 2D thin-disk lensing
def lens_run(m1=6.0, m2=50.0, GM=1.0, v=2.0, b=8.0, dt=0.02, L=40.0, N=512, sig1=1.2, sig2=0.5, x0=-12.0, x1_stop=12.0):
    G = GM / m2  # N2 = 1 particle, so lump mass M = m2
    dx = L / N
    ax = (np.arange(N) - N / 2) * dx
    X, Y = np.meshgrid(ax, ax, indexing="ij")
    k1d = 2 * np.pi * np.fft.fftfreq(N, dx)
    KX, KY = np.meshgrid(k1d, k1d, indexing="ij")
    K2 = KX**2 + KY**2
    Kabs = np.sqrt(K2)
    Kabs[0, 0] = 1.0
    kern = -2 * np.pi * G / Kabs  # thin-disk 1/r gravity in the plane
    kern[0, 0] = 0.0
    kin1 = np.exp(-0.5j * K2 / m1 * dt)
    kin2 = np.exp(-0.5j * K2 / m2 * dt)

    def gauss(xc, yc, s, kx=0.0):
        p = np.exp(-((X - xc) ** 2 + (Y - yc) ** 2) / (4 * s**2)) * np.exp(1j * kx * X)
        return p / np.sqrt(np.sum(np.abs(p) ** 2) * dx * dx)

    p1 = gauss(x0, b, sig1, kx=m1 * v)
    p2 = gauss(0.0, 0.0, sig2)

    def phi_of(src):
        return np.real(np.fft.ifft2(kern * np.fft.fft2(src)))

    # Intensity coupling only, mutual (psi1 <-> psi2); no psi1-psi1 or psi2-psi2 self-gravity.
    def pots(a, b_):
        return phi_of(m2 * np.abs(b_) ** 2), phi_of(m1 * np.abs(a) ** 2)  # (potential on psi1, potential on psi2)

    def observables(a, b_):
        f1, f2 = np.fft.fft2(a), np.fft.fft2(b_)
        w = dx * dx / N**2
        N1 = np.sum(np.abs(a) ** 2) * dx * dx
        N2 = np.sum(np.abs(b_) ** 2) * dx * dx
        Px = (np.sum(KX * np.abs(f1) ** 2) + np.sum(KX * np.abs(f2) ** 2)) * w
        Py = (np.sum(KY * np.abs(f1) ** 2) + np.sum(KY * np.abs(f2) ** 2)) * w
        py1 = np.sum(KY * np.abs(f1) ** 2) * w / N1
        px1 = np.sum(KX * np.abs(f1) ** 2) * w / N1
        cx1 = np.sum(X * np.abs(a) ** 2) * dx * dx / N1
        cy1 = np.sum(Y * np.abs(a) ** 2) * dx * dx / N1
        kin = (np.sum(K2 * np.abs(f1) ** 2) / m1 + np.sum(K2 * np.abs(f2) ** 2) / m2) * 0.5 * w
        pot = np.sum(m1 * np.abs(a) ** 2 * pots(a, b_)[0]) * dx * dx  # mutual energy, counted once
        return dict(N1=N1, N2=N2, Px=Px, Py=Py, py1=py1, px1=px1, cx1=cx1, cy1=cy1, E=kin + pot)

    o0 = observables(p1, p2)
    steps = int(round((x1_stop - x0) / v / dt))
    a, b_ = p1.copy(), p2.copy()
    for _ in range(steps):
        P1, P2 = pots(a, b_)
        a = a * np.exp(-0.5j * m1 * P1 * dt)
        b_ = b_ * np.exp(-0.5j * m2 * P2 * dt)
        a = np.fft.ifft2(kin1 * np.fft.fft2(a))
        b_ = np.fft.ifft2(kin2 * np.fft.fft2(b_))
        P1, P2 = pots(a, b_)
        a = a * np.exp(-0.5j * m1 * P1 * dt)
        b_ = b_ * np.exp(-0.5j * m2 * P2 * dt)
    o1 = observables(a, b_)
    return o0, o1, GM


def pred_dpy(o0, o1, GM, v, m1):
    s = lambda x, bb: x / np.sqrt(x * x + bb * bb)
    bb = o0["cy1"]
    return -m1 * (GM / (v * bb)) * (s(o1["cx1"], bb) - s(o0["cx1"], bb))


print("\n=== (b) two fields, intensity coupling only, 2D thin-disk lensing (no mixing term anywhere) ===")
print("predicted dp_y = -m1 (GM/(v b)) [x/sqrt(x^2+b^2)] from x0 to x1 (point-mass impulse over the travelled segment; alpha = 2GM/(b v^2) for full passage)")
cases = [
    ("base m1=6 m2=50 v=2 b=8", dict()),
    ("m1=12 (probe frequency x2)", dict(m1=12.0)),
    ("m2=25, same GM (lump frequency /2)", dict(m2=25.0)),
    ("m2=100, same GM (lump frequency x2)", dict(m2=100.0)),
    ("v=3 (probe carrier x1.5)", dict(v=3.0)),
    ("b=6", dict(b=6.0)),
    ("b=12", dict(b=12.0)),
    ("GM=2", dict(GM=2.0)),
]
res = {}
for label, kw in cases:
    o0, o1, GM = lens_run(**kw)
    m1_ = kw.get("m1", 6.0)
    dpy = o1["py1"] - o0["py1"]
    pr = pred_dpy(o0, o1, GM, o0["px1"] / m1_, m1_)
    res[label] = (dpy, pr, o0, o1)
    print(f"{label}: v_meas={o0['px1']/m1_:.4f} b_meas={o0['cy1']:.4f} x:{o0['cx1']:.3f}->{o1['cx1']:.3f}")
    print(f"   dp_y meas={dpy:+.5f} pred={pr:+.5f} ratio={dpy/pr:.4f} | dN1/N1={(o1['N1']-o0['N1'])/o0['N1']:+.2e} "
          f"dN2/N2={(o1['N2']-o0['N2'])/o0['N2']:+.2e} dPx={o1['Px']-o0['Px']:+.2e} dPy={o1['Py']-o0['Py']:+.2e} "
          f"dE/E={(o1['E']-o0['E'])/abs(o0['E']):+.2e}")

base = res["base m1=6 m2=50 v=2 b=8"]
print("\n--- frequency-blindness (same GM) ---")
for lab in ("m1=12 (probe frequency x2)", "m2=25, same GM (lump frequency /2)", "m2=100, same GM (lump frequency x2)"):
    print(f"{lab}: dp_y/(m1 pred) vs base: alpha ratio = {(res[lab][0]/res[lab][2]['px1'])/(base[0]/base[2]['px1']):.5f}")
print(f"v=3: (dp_y*v)/(dp_y(base)*v_base) = {res['v=3 (probe carrier x1.5)'][0]*3/(base[0]*2):.4f}")
print(f"b scaling: dp_y(b=6)*6/(dp_y(b=8)*8) = {res['b=6'][0]*6/(base[0]*8):.4f}; b=12: {res['b=12'][0]*12/(base[0]*8):.4f}")
print(f"GM scaling: dp_y(GM=2)/dp_y(GM=1) = {res['GM=2'][0]/base[0]:.4f}")

print("\n--- dt scaling of the lens run (base case) ---")
for dtt in (0.04, 0.02, 0.01):
    o0, o1, GM = lens_run(dt=dtt)
    print(f"dt={dtt}: dN1/N1={(o1['N1']-o0['N1'])/o0['N1']:+.2e} dN2/N2={(o1['N2']-o0['N2'])/o0['N2']:+.2e} "
          f"dE/|E|={(o1['E']-o0['E'])/abs(o0['E']):+.3e} dp_y={o1['py1']-o0['py1']:+.6f}")

print("\n--- control: lump removed (GM=1e-12): no deflection ---")
o0, o1, _ = lens_run(GM=1e-12)
print(f"GM~0: dp_y = {o1['py1']-o0['py1']:+.3e}, dN1/N1 = {(o1['N1']-o0['N1'])/o0['N1']:+.2e}")
