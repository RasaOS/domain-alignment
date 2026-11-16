"""2D Schrodinger-Poisson collision of two wave halos + a sticky gas (particles with drag).

Dimensionless units hbar = m = 1 (wave), 2D periodic box.  i psi_t = -1/2 lap psi + Phi psi,
lap Phi = G (rho_w + rho_g - mean).  Gas: particles, CIC, drag a = -kappa rho_cell (v - u_cell)
(relaxation to the local gas mean velocity: a collisional, momentum-conserving-in-cell model).
Run: python3 calculations/bullet-cluster-offset/bullet_offset.py
"""
import sys, os, platform, datetime, subprocess
import numpy as np, scipy

N, L = 256, 64.0
dx = L/N
x1 = (np.arange(N)-N//2)*dx
X, Y = np.meshgrid(x1, x1, indexing="ij")
k1 = 2*np.pi*np.fft.fftfreq(N, d=dx)
KX, KY = np.meshgrid(k1, k1, indexing="ij")
K2 = KX**2+KY**2
K2i = np.where(K2 > 0, 1.0/np.where(K2 > 0, K2, 1), 0.0)


def poisson(rho, G):
    return np.real(np.fft.ifft2(-G*np.fft.fft2(rho)*K2i))   # k=0 dropped = mean removed


def gaussian_psi(x0, y0, sig, v):
    p = np.exp(-((X-x0)**2+(Y-y0)**2)/(4*sig**2)+1j*v*(X-x0))
    p /= np.sqrt(np.sum(np.abs(p)**2)*dx*dx)
    return p


def wave_step(psi, Phi, dt):
    psi = psi*np.exp(-0.5j*Phi*dt)
    psi = np.fft.ifft2(np.fft.fft2(psi)*np.exp(-0.5j*K2*dt))
    return psi


def cic(px, py):
    gx = (px+L/2)/dx; gy = (py+L/2)/dx
    i0 = np.floor(gx).astype(int); j0 = np.floor(gy).astype(int)
    fx = gx-i0; fy = gy-j0
    return i0 % N, j0 % N, fx, fy


def deposit(px, py, w=None):
    i0, j0, fx, fy = cic(px, py)
    w = np.ones_like(px) if w is None else w
    g = np.zeros((N, N))
    for di, wx in ((0, 1-fx), (1, fx)):
        for dj, wy in ((0, 1-fy), (1, fy)):
            np.add.at(g, ((i0+di) % N, (j0+dj) % N), w*wx*wy)
    return g


def interp(grid, px, py):
    i0, j0, fx, fy = cic(px, py)
    out = 0
    for di, wx in ((0, 1-fx), (1, fx)):
        for dj, wy in ((0, 1-fy), (1, fy)):
            out = out + grid[(i0+di) % N, (j0+dj) % N]*wx*wy
    return out


def gradients(Phi):
    Fk = np.fft.fft2(Phi)
    return (np.real(np.fft.ifft2(1j*KX*Fk)), np.real(np.fft.ifft2(1j*KY*Fk)))


def run(psi, G, mg, T, dt, gas=None, kappa=0.0, snaps=(), tag=""):
    """gas = (px,py,vx,vy) numpy arrays; each particle mass mg. Returns final state + snapshots."""
    out = {}
    px = py = vx = vy = None
    if gas is not None:
        px, py, vx, vy = [a.copy() for a in gas]
    nst = int(round(T/dt))
    norms = []
    for n in range(nst+1):
        t = n*dt
        if n in snaps:
            out[n] = (t, psi.copy(), None if gas is None else (px.copy(), py.copy(), vx.copy(), vy.copy()))
        if n == nst: break
        rho_w = np.abs(psi)**2
        rho_g = deposit(px, py)*mg/dx**2 if gas is not None else 0
        Phi = poisson(rho_w+rho_g, G)
        # kick half for gas
        if gas is not None:
            gxg, gyg = gradients(Phi)
            vx = vx-0.5*dt*interp(gxg, px, py); vy = vy-0.5*dt*interp(gyg, px, py)
        # wave: kick-drift-kick with potential frozen over the step (potential of start)
        psi = wave_step(psi, Phi, dt)
        psi = psi*np.exp(-0.5j*Phi*dt)  # second half kick (same Phi; 2nd-order enough for dt small)
        if gas is not None:
            px = px+dt*vx; py = py+dt*vy
            px = (px+L/2) % L-L/2; py = (py+L/2) % L-L/2
            rho_g = deposit(px, py)*mg/dx**2
            Phi = poisson(np.abs(psi)**2+rho_g, G)
            gxg, gyg = gradients(Phi)
            vx = vx-0.5*dt*interp(gxg, px, py); vy = vy-0.5*dt*interp(gyg, px, py)
            if kappa > 0:
                cnt = deposit(px, py); mx = deposit(px, py, vx); my = deposit(px, py, vy)
                with np.errstate(invalid="ignore", divide="ignore"):
                    ux = np.where(cnt > 1e-12, mx/cnt, 0); uy = np.where(cnt > 1e-12, my/cnt, 0)
                rate = kappa*cnt*mg/dx**2
                r_p = interp(rate, px, py)
                f = np.exp(-r_p*dt)
                vx = interp(ux, px, py)+(vx-interp(ux, px, py))*f
                vy = interp(uy, px, py)+(vy-interp(uy, px, py))*f
        norms.append(np.sum(np.abs(psi)**2)*dx*dx)
    return psi, (px, py, vx, vy), out, np.array(norms)


def current_x(psi):
    pk = np.fft.fft2(psi)
    dpx = np.fft.ifft2(1j*KX*pk)
    return np.imag(np.conj(psi)*dpx)   # j_x = Im(psi* d_x psi)


def sigma_x(psi):
    r = np.abs(psi)**2
    m = r.sum()*dx*dx
    xm = (r*X).sum()*dx*dx/m
    return np.sqrt((r*(X-xm)**2).sum()*dx*dx/m)


def imag_time_soliton(G, sig0=3.0, steps=4000, dt=0.02):
    psi = gaussian_psi(0, 0, sig0, 0)
    for _ in range(steps):
        Phi = poisson(np.abs(psi)**2, G)
        psi = psi*np.exp(-0.5*Phi*dt)
        psi = np.fft.ifft2(np.fft.fft2(psi)*np.exp(-0.5*K2*dt))
        psi = psi*np.exp(-0.5*Phi*dt)
        psi = psi/np.sqrt(np.sum(np.abs(psi)**2)*dx*dx)
    return psi


def header():
    print("# calculations run capture - topic: bullet-cluster-offset")
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "?"
    print(f"# {datetime.date.today()} | corpus: v{ver} | {br}")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/bullet-cluster-offset/bullet_offset.py")
    print()


def half_stats(psi, gas, mg):
    rho = np.abs(psi)**2
    j = current_x(psi)
    px, py, vx, vy = gas
    res = {}
    for name, sel in (("x>0", X > 0), ("x<0", X < 0)):
        mw = rho[sel].sum()*dx*dx
        xw = (rho*X)[sel].sum()*dx*dx/mw
        vw = j[sel].sum()*dx*dx/mw
        gs = px > 0 if name == "x>0" else px < 0
        xg = px[gs].mean(); vg = vx[gs].mean()
        res[name] = (xw, xg, vw, vg, mw, gs.mean())
    return res


if __name__ == "__main__":
    header()
    dt = 0.02
    print("## 1. GROUND TRUTH")
    # (a) free 2D Gaussian packet: sigma(t) = sigma0 sqrt(1+(t/(2 sigma0^2))^2)
    s0 = 3.0
    psi0 = gaussian_psi(0, 0, s0, 0)
    pf, _, snap, nrm = run(psi0, 0.0, 0.0, 10.0, dt, snaps=(250, 500))
    print(f"(a) free Gaussian (G=0), sigma0={s0}: t, sigma_num, sigma_exact, rel.err")
    for n in (250, 500):
        t, p, _ = snap[n]
        ex = s0*np.sqrt(1+(t/(2*s0**2))**2)
        print(f"    t={t:5.2f}  {sigma_x(p):.8f}  {ex:.8f}  {abs(sigma_x(p)/ex-1):.2e}")
    print(f"    norm drift (G=0, 500 steps) = {abs(nrm-nrm[0]).max():.2e}")
    # (b) isolated ground-state soliton stays stationary
    G = 2.0
    sol = imag_time_soliton(G)
    r0 = np.abs(sol)**2
    pf, _, snap, nrm = run(sol, G, 0.0, 10.0, dt, snaps=(500,))
    r1 = np.abs(snap[500][1])**2
    print(f"(b) soliton (2D ground state, G={G}, imaginary-time): sigma_x={sigma_x(sol):.6f}, rho_max={r0.max():.6f}")
    print(f"    after t=10 real time: rho_max={r1.max():.6f}  max|drho|/rho_max={np.abs(r1-r0).max()/r0.max():.2e}  sigma_x={sigma_x(snap[500][1]):.6f}")
    print(f"    norm drift = {abs(nrm-nrm[0]).max():.2e}")
    # (b2) free packet with G>0 must NOT stay stationary (sanity: gate is discriminating)
    pg = gaussian_psi(0, 0, 3.0, 0)
    pf2, _, snap2, _ = run(pg, G, 0.0, 10.0, dt, snaps=(500,))
    print(f"    control: unrelaxed Gaussian under same G changes sigma_x {sigma_x(pg):.4f} -> {sigma_x(snap2[500][1]):.4f}")
    print()

    # ---- the collision
    v0, sep, sig = 3.0, 12.0, 3.0
    Mdm, Mgas = 1.0, 0.2           # per cluster; gas fraction 0.2/1.2 = 0.167
    rng = np.random.default_rng(12345)
    npar = 6000
    mg = Mgas/npar
    def make_gas():
        px = np.concatenate([rng.normal(-sep, sig, npar), rng.normal(sep, sig, npar)])
        py = np.concatenate([rng.normal(0, sig, npar), rng.normal(0, sig, npar)])
        vx = np.concatenate([np.full(npar, v0), np.full(npar, -v0)])+rng.normal(0, 0.3, 2*npar)
        vy = rng.normal(0, 0.3, 2*npar)
        return px, py, vx, vy
    snaps = tuple(int(round(t/dt)) for t in (0, 2, 4, 6, 8, 10, 12))
    print(f"## 2. COLLISION: two wave halos (mass {Mdm} each, sigma={sig}, v=+-{v0}, start x=+-{sep}), gas {Mgas} each ({npar} particles), G={G}, box {L}, {N}^2 cells")
    for label, kap in (("collisionless gas (kappa=0, control)", 0.0), ("sticky gas kappa=3000", 3000.0)):
        psi = (np.sqrt(Mdm)*gaussian_psi(-sep, 0, sig, v0)+np.sqrt(Mdm)*gaussian_psi(sep, 0, sig, -v0))
        # sqrt(mass)*normalized psi so rho_w has total mass 2*Mdm (cross term at t=0 negligible: separation 24 = 4 sigma_psi... see overlap print)
        gas = make_gas()
        ov = abs(np.sum(np.conj(gaussian_psi(-sep, 0, sig, v0))*gaussian_psi(sep, 0, sig, -v0))*dx*dx)
        pf, gf, out, nrm = run(psi, G, mg, 12.0, dt, gas=gas, kappa=kap, snaps=snaps)
        print(f"-- {label}; initial wave overlap |<psi1|psi2>| = {ov:.2e}; norm drift = {abs(nrm-nrm[0]).max()/nrm[0]:.2e}")
        print(f"   {'t':>5} | wave x(x>0) gas x(x>0) offset | wave v(x>0)  gas v(x>0) | wave x(x<0) gas x(x<0) offset | wave v(x<0) gas v(x<0) | gas frac |x|<4 | wave frac |x|<4")
        for n in snaps:
            t, p, g = out[n]
            h = half_stats(p, g, mg)
            a, b = h["x>0"], h["x<0"]
            gcen = (np.abs(g[0]) < 4).mean()
            rho = np.abs(p)**2
            wcen = rho[np.abs(X) < 4].sum()*dx*dx/(rho.sum()*dx*dx)
            print(f"   {t:5.1f} | {a[0]:9.3f} {a[1]:9.3f} {a[0]-a[1]:7.3f} | {a[2]:9.3f} {a[3]:9.3f} | {b[0]:9.3f} {b[1]:9.3f} {b[0]-b[1]:7.3f} | {b[2]:9.3f} {b[3]:9.3f} | {gcen:8.3f} | {wcen:8.3f}")
        print()
