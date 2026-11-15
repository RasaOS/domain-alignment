"""Validator for DM-7: independent routes for reading (a) counts and reading (b) deflection.

(a) closed-form residue counting vs pure-Python brute force vs the record's capture numbers.
    in = m Z_N (m | N). Vertex n = n1 + n2 - n3 (mod N). With M = N/m and residues mod m:
      in,in,in -> in   = M^3 ; in,in,in -> out = 0 ;
      out,out,out -> in = (m-1)(m-2) M^3   (r1+r2 = r3 mod m with all residues nonzero).
(b) Two independent estimates of the probe's momentum kick dp_y:
    (i)  analytic extended-source impulse: Gaussian probe (sigma1) and lump (sigma2), each freely
         spreading, straight-line probe path, exact 2D thin-disk (1/r) interaction energy
         U(R) = -m1 GM * (1/2) sqrt(pi/a) ive(0, R^2/(8a)),  a = (s1(t)^2 + s2(t)^2)/2
         (from int_0^inf exp(-a k^2) J0(kR) dk), dp_y = -int dt dU/dY. No grid, no PDE.
    (ii) a different PDE integrator: classical RK4 in time (not split-step), pseudo-spectral in space
         on a different grid (N=384, L=48, dt=0.01 vs N=512, L=40, dt=0.02), same coupled equations
         i psi1_t = -lap/(2 m1) psi1 + m1 Phi[m2|psi2|^2] psi1 ; i psi2_t = -lap/(2 m2) psi2 + m2 Phi[m1|psi1|^2] psi2,
         Phi_k = -2 pi (GM/m2) rho_k/|k|. Reports separate norms N1, N2 (exchange must vanish).
"""
import platform, datetime, os, itertools, numpy as np, scipy
from scipy.special import ive
from scipy.integrate import quad

def count_closed(N, m):
    M = N//m
    return {"in,in,in->in": M**3, "in,in,in->out": 0, "out,out,out->in": (m-1)*(m-2)*M**3}

def count_brute(N, m):
    c = {"in,in,in->in": 0, "in,in,in->out": 0, "out,out,out->in": 0}
    for n1, n2, n3 in itertools.product(range(N), repeat=3):
        n = (n1+n2-n3) % N
        i1, i2, i3, io = n1 % m == 0, n2 % m == 0, n3 % m == 0, n % m == 0
        if i1 and i2 and i3: c["in,in,in->in" if io else "in,in,in->out"] += 1
        if not (i1 or i2 or i3) and io: c["out,out,out->in"] += 1
    return c

def dpy_analytic(m1=6.0, m2=50.0, GM=1.0, v=2.0, b=8.0, s1=1.2, s2=0.5, x0=-12.0, x1=12.0, spread=True):
    T = (x1-x0)/v
    def sig2(s, m, t): return s*s*(1+(t/(2*m*s*s))**2) if spread else s*s
    def force_y(t):
        X = x0+v*t; Y = b
        a = 0.5*(sig2(s1, m1, t)+sig2(s2, m2, t)); R = np.hypot(X, Y)
        z = R*R/(8*a)
        dU_dR = -m1*GM*0.5*np.sqrt(np.pi/a)*(ive(1, z)-ive(0, z))*R/(4*a)
        return -dU_dR*Y/R               # F_y = -dU/dY
    return quad(force_y, 0, T, limit=400, epsabs=1e-12)[0]

def dpy_periodic(m1=6.0, m2=50.0, GM=1.0, v=2.0, b=8.0, s1=1.2, s2=0.5, x0=-12.0, x1=12.0, L=40.0, K=25, nt=2401):
    """Same extended-source impulse, but summed over periodic images (the FFT kernel with k=0 dropped is the periodic lattice sum)."""
    T = (x1-x0)/v; t = np.linspace(0, T, nt)
    a = 0.5*(s1*s1*(1+(t/(2*m1*s1*s1))**2)+s2*s2*(1+(t/(2*m2*s2*s2))**2))
    Xc = x0+v*t; Fy = np.zeros_like(t)
    for nx in range(-K, K+1):
        for ny in range(-K, K+1):
            X = Xc+nx*L; Y = b+ny*L; R = np.hypot(X, Y); z = R*R/(8*a)
            dU = -m1*GM*0.5*np.sqrt(np.pi/a)*(ive(1, z)-ive(0, z))*R/(4*a)
            Fy += -dU*Y/R
    return np.trapezoid(Fy, t)

def rk4_run(m1=6.0, m2=50.0, GM=1.0, v=2.0, b=8.0, N=384, L=48.0, dt=0.01, s1=1.2, s2=0.5, x0=-12.0, x1=12.0):
    dx = L/N; ax = (np.arange(N)-N//2)*dx; X, Y = np.meshgrid(ax, ax, indexing="ij")
    k = 2*np.pi*np.fft.fftfreq(N, dx); KX, KY = np.meshgrid(k, k, indexing="ij"); K2 = KX**2+KY**2
    kk = np.sqrt(K2); kk[0, 0] = 1; ker = -2*np.pi*(GM/m2)/kk; ker[0, 0] = 0
    # dealias (2/3) to keep the explicit scheme stable
    mask = (np.abs(KX) < (2/3)*np.pi/dx) & (np.abs(KY) < (2/3)*np.pi/dx)
    Phi = lambda rho: np.real(np.fft.ifft2(ker*np.fft.fft2(rho)))
    def g(xc, yc, s, kx):
        p = np.exp(-((X-xc)**2+(Y-yc)**2)/(4*s*s)+1j*kx*X); return p/np.sqrt((abs(p)**2).sum()*dx*dx)
    def rhs(a, c):
        la = np.fft.ifft2(-K2*mask*np.fft.fft2(a)); lc = np.fft.ifft2(-K2*mask*np.fft.fft2(c))
        return (1j*(la/(2*m1))-1j*m1*Phi(m2*abs(c)**2)*a, 1j*(lc/(2*m2))-1j*m2*Phi(m1*abs(a)**2)*c)
    a, c = g(x0, b, s1, m1*v), g(0, 0, s2, 0)
    def obs(a, c):
        fa = np.fft.fft2(a); w = dx*dx/N**2
        N1 = (abs(a)**2).sum()*dx*dx; N2 = (abs(c)**2).sum()*dx*dx
        return N1, N2, (KY*abs(fa)**2).sum()*w/N1, (X*abs(a)**2).sum()*dx*dx/N1
    n10, n20, py0, cx0 = obs(a, c)
    for _ in range(int(round((x1-x0)/v/dt))):
        k1 = rhs(a, c); k2 = rhs(a+.5*dt*k1[0], c+.5*dt*k1[1]); k3 = rhs(a+.5*dt*k2[0], c+.5*dt*k2[1]); k4 = rhs(a+dt*k3[0], c+dt*k3[1])
        a = a+dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); c = c+dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
    n11, n21, py1, cx1 = obs(a, c)
    return py1-py0, (n11-n10)/n10, (n21-n20)/n20, cx0, cx1

if __name__ == "__main__":
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "0.27.1"
    print("# calculations run capture - topic: sector-passthrough (validator, independent routes)")
    print(f"# {datetime.date.today()} | corpus: v{ver} | crew/test-the-dark-sector-d0d1")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/sector-passthrough/validate_passthrough.py\n")
    print("## (a) closure counts: closed form vs brute force (record: Z_12 m=4: 27, 0, 162)")
    for N, m in [(12, 2), (12, 3), (12, 4), (12, 6), (24, 4)]:
        cf, bf = count_closed(N, m), count_brute(N, m)
        print(f"Z_{N} m={m}: closed {cf} | brute {bf} | equal: {cf == bf}")
    print("Z_360 m=4 closed form (in,in,in->in, ->out, out,out,out->in):", count_closed(360, 4)); print("Z_360 m=9:", count_closed(360, 9))
    print("\n## (b) probe kick dp_y: record (split-step) vs (i) analytic extended-source impulse vs (ii) RK4")
    rec = {"base": -0.61996, "m1=12": -1.23821, "m2=25": -0.62196, "m2=100": -0.61915, "v=3": -0.40803, "b=6": -0.95018, "b=12": -0.29747, "GM=2": -1.26156}
    cases = {"base": {}, "m1=12": dict(m1=12.0), "m2=25": dict(m2=25.0), "m2=100": dict(m2=100.0), "v=3": dict(v=3.0), "b=6": dict(b=6.0), "b=12": dict(b=12.0), "GM=2": dict(GM=2.0)}
    print(f"{'case':8s} {'record':>9s} {'analytic(spread)':>17s} {'rel':>7s} {'analytic(no spread)':>20s}")
    for k, kw in cases.items():
        d1 = dpy_analytic(**kw); d0 = dpy_analytic(spread=False, **kw)
        print(f"{k:8s} {rec[k]:+9.5f} {-abs(d1):+17.5f} {abs(d1)/abs(rec[k])-1:+7.3f} {-abs(d0):+20.5f}")
    print("\n-- same impulse summed over periodic images (record box L=40; RK4 box L=48), images |n|<=25 per axis")
    print(f"{'case':8s} {'record':>9s} {'periodic L=40':>14s} {'rel to record':>14s} {'periodic L=48':>14s}")
    pc = {}
    for k, kw in cases.items():
        p40 = dpy_periodic(L=40.0, **kw); p48 = dpy_periodic(L=48.0, **kw); pc[k] = p48
        print(f"{k:8s} {rec[k]:+9.5f} {p40:+14.5f} {p40/rec[k]-1:+14.4f} {p48:+14.5f}")
    print("(sign: record dp_y<0 is toward the lump at y=0 from y=b; analytic magnitudes shown with that sign)")
    print("\n-- RK4, N=384 L=48 dt=0.01 (PDE, independent integrator and grid)")
    for k in ("base", "m2=25", "m2=100", "b=12", "GM=2"):
        dp, dn1, dn2, cx0, cx1 = rk4_run(**cases[k])
        print(f"{k:7s}: dp_y = {dp:+.5f} | periodic-image analytic at L=48 {pc[k]:+.5f} (rel {dp/pc[k]-1:+.4f}) | record(L=40) {rec[k]:+.5f} | dN1/N1 = {dn1:+.1e} dN2/N2 = {dn2:+.1e} | cx {cx0:.3f}->{cx1:.3f}", flush=True)
    dp0 = rk4_run(GM=1e-12)[0]; print(f"control GM=1e-12: dp_y = {dp0:+.2e}")

