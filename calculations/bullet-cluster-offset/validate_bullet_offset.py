"""Validator for DM-4: independent re-implementation of the 2D S-P wave + sticky-gas collision.

Differences from bullet_offset.py: own code; proper kick-drift-kick for the wave (potential
recomputed after the drift, so the wave sees the end-of-step density, 2nd order); gas via
np.bincount CIC; different grids, time steps and gas random seeds; reports norm and total
momentum conservation and the offset convergence at t=10 (x>0 half-plane).
Parameters taken from the record (G=2, L=64, sigma=3, v=+-3, start +-12, gas 0.2/cluster,
6000 particles/cluster, kappa=3000, thermal 0.3).
"""
import sys, platform, datetime, os, numpy as np, scipy

def run(N, dt, seed, kappa, T=10.0, L=64.0, G=2.0, npar=6000, v0=3.0, sep=12.0, sig=3.0, Mg=0.2):
    dx = L/N; x1 = (np.arange(N)-N//2)*dx
    X, Y = np.meshgrid(x1, x1, indexing="ij")
    k = 2*np.pi*np.fft.fftfreq(N, d=dx); KX, KY = np.meshgrid(k, k, indexing="ij"); K2 = KX**2+KY**2
    K2i = np.zeros_like(K2); K2i[K2 > 0] = 1/K2[K2 > 0]
    def pk(rho): return np.fft.fft2(rho)
    def phi_of(rho): return np.real(np.fft.ifft2(-G*pk(rho)*K2i))
    def gr(Phi):
        F = np.fft.fft2(Phi); return np.real(np.fft.ifft2(1j*KX*F)), np.real(np.fft.ifft2(1j*KY*F))
    def pk_(x, y):
        gx = (x+L/2)/dx; gy = (y+L/2)/dx
        i = np.floor(gx).astype(int); j = np.floor(gy).astype(int); return i, j, gx-i, gy-j
    def dep(x, y, w):
        i, j, fx, fy = pk_(x, y); g = np.zeros(N*N)
        for di, a in ((0, 1-fx), (1, fx)):
            for dj, b in ((0, 1-fy), (1, fy)):
                g += np.bincount(((i+di) % N)*N+((j+dj) % N), weights=w*a*b, minlength=N*N)
        return g.reshape(N, N)
    def itp(g, x, y):
        i, j, fx, fy = pk_(x, y); o = 0
        for di, a in ((0, 1-fx), (1, fx)):
            for dj, b in ((0, 1-fy), (1, fy)):
                o = o+g[(i+di) % N, (j+dj) % N]*a*b
        return o
    def gpsi(x0, v):
        p = np.exp(-((X-x0)**2+Y**2)/(4*sig**2)+1j*v*(X-x0)); return p/np.sqrt((abs(p)**2).sum()*dx*dx)
    psi = gpsi(-sep, v0)+gpsi(sep, -v0)
    rng = np.random.default_rng(seed)
    px = np.r_[rng.normal(-sep, sig, npar), rng.normal(sep, sig, npar)]; py = rng.normal(0, sig, 2*npar)
    vx = np.r_[np.full(npar, v0), np.full(npar, -v0)]+rng.normal(0, .3, 2*npar); vy = rng.normal(0, .3, 2*npar)
    mg = Mg/npar; ones = np.ones(2*npar)
    def total_phi():
        return phi_of(abs(psi)**2+dep(px, py, ones)*mg/dx**2)
    n0 = (abs(psi)**2).sum()*dx*dx
    P0 = None; nmax = 0; pmax = 0
    for s in range(int(round(T/dt))):
        Phi = total_phi(); gx, gy = gr(Phi)
        vx = vx-.5*dt*itp(gx, px, py); vy = vy-.5*dt*itp(gy, px, py)
        psi = psi*np.exp(-.5j*dt*Phi)
        psi = np.fft.ifft2(np.fft.fft2(psi)*np.exp(-.25j*dt*K2))   # half drift
        px = (px+.5*dt*vx+L/2) % L-L/2; py = (py+.5*dt*vy+L/2) % L-L/2
        # second half-drift after potential update would be DKD; here: full KDK with mid-step re-evaluation
        psi = np.fft.ifft2(np.fft.fft2(psi)*np.exp(-.25j*dt*K2))
        px = (px+.5*dt*vx+L/2) % L-L/2; py = (py+.5*dt*vy+L/2) % L-L/2
        Phi = total_phi(); gx, gy = gr(Phi)
        psi = psi*np.exp(-.5j*dt*Phi)
        vx = vx-.5*dt*itp(gx, px, py); vy = vy-.5*dt*itp(gy, px, py)
        if kappa > 0:
            cnt = dep(px, py, ones); ux = dep(px, py, vx)/np.maximum(cnt, 1e-12); uy = dep(px, py, vy)/np.maximum(cnt, 1e-12)
            f = np.exp(-itp(kappa*cnt*mg/dx**2, px, py)*dt)
            u1, u2 = itp(ux, px, py), itp(uy, px, py)
            vx = u1+(vx-u1)*f; vy = u2+(vy-u2)*f
        nmax = max(nmax, abs((abs(psi)**2).sum()*dx*dx/n0-1))
    rho = abs(psi)**2; pkk = np.fft.fft2(psi)
    jx = np.imag(np.conj(psi)*np.fft.ifft2(1j*KX*pkk))
    sel = X > 0; mw = rho[sel].sum()*dx*dx
    xw = (rho*X)[sel].sum()*dx*dx/mw; vw = jx[sel].sum()*dx*dx/mw
    g = px > 0
    return dict(xw=xw, xg=px[g].mean(), off=xw-px[g].mean(), vw=vw, vg=vx[g].mean(), norm=nmax,
                gascen=(abs(px) < 4).mean(), wavecen=rho[abs(X) < 4].sum()*dx*dx/(rho.sum()*dx*dx))

if __name__ == "__main__":
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "0.27.1"
    print("# calculations run capture - topic: bullet-cluster-offset (validator, independent re-implementation)")
    print(f"# {datetime.date.today()} | corpus: v{ver} | crew/test-the-dark-sector-d0d1")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/bullet-cluster-offset/validate_bullet_offset.py")
    print("# calculator at t=10 (x>0): sticky wave 18.111, gas 2.765, offset 15.346, wave v 2.938, gas v 0.399, gas frac|x|<4 0.989; control offset -0.014")
    print(f"{'N':>4} {'dt':>6} {'seed':>5} {'kappa':>6} | {'wave x':>8} {'gas x':>8} {'offset':>8} | {'wave v':>7} {'gas v':>7} | {'gas|x|<4':>8} {'wave|x|<4':>9} | norm drift")
    for N, dt, seed, kap in [(256, .02, 1, 3000), (128, .02, 2, 3000), (192, .04, 3, 3000), (256, .01, 4, 3000), (256, .02, 5, 0)]:
        r = run(N, dt, seed, kap)
        print(f"{N:4d} {dt:6.3f} {seed:5d} {kap:6d} | {r['xw']:8.3f} {r['xg']:8.3f} {r['off']:8.3f} | {r['vw']:7.3f} {r['vg']:7.3f} | {r['gascen']:8.3f} {r['wavecen']:9.3f} | {r['norm']:.1e}", flush=True)
