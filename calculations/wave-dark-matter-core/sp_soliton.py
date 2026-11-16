"""Spherical stationary Schrodinger-Poisson ground state (soliton), shooting.

Dimensionless: -1/2 lap f + phi f = E f ; lap phi = f^2   (hbar = m = 4 pi G = 1, rho = f^2).
Shoot with E-shifted potential s = phi - E (so s -> -E ... decays when tuned):
    f'' = -2 f'/r + 2 s f ,  s'' = -2 s'/r + f^2 ,  f(0)=A, f'(0)=0, s'(0)=0, s(0)=s0.
Bisect on s0 (< 0) for the node-free decaying solution; then E = -s(inf).
Run: python3 calculations/wave-dark-matter-core/sp_soliton.py
"""
import sys, platform
import numpy as np, scipy
from scipy.integrate import solve_ivp, simpson
from scipy import constants as C

R_MAX = 40.0


def shoot(A, s0, rmax=R_MAX):
    """Integrate outward; return (status, r, f, s). status +1 f turned up (undershoot), -1 node crossed."""
    def rhs(r, y):
        f, fp, s, sp = y
        if r < 1e-12:
            return [fp, (2*s*f)/3.0, sp, (f*f)/3.0]
        return [fp, -2*fp/r + 2*s*f, sp, -2*sp/r + f*f]
    ev_node = lambda r, y: y[0]
    ev_node.terminal = True; ev_node.direction = -1
    ev_up = lambda r, y: y[1]
    ev_up.terminal = True; ev_up.direction = 1
    sol = solve_ivp(rhs, [0, rmax], [A, 0, s0, 0], events=[ev_node, ev_up],
                    rtol=1e-12, atol=1e-14, dense_output=True, method="DOP853")
    if sol.t_events[0].size: return -1, sol
    if sol.t_events[1].size: return +1, sol
    return 0, sol


def ground_state_robust(A):
    lo, hi = -3.0*A*A, -1e-4*A*A   # lo: node, hi: turns up
    assert shoot(A, lo)[0] == -1 and shoot(A, hi)[0] == +1, "bracket"
    for _ in range(70):
        mid = 0.5*(lo+hi)
        st = shoot(A, mid)[0]
        if st == -1: lo = mid
        else: hi = mid
    s0 = 0.5*(lo+hi)
    st, sol = shoot(A, s0)
    # cut at the last point where f is still decreasing & positive (before divergence): use rcut where f ~ 1e-4*A
    r = np.linspace(0, sol.t[-1], 20001)
    y = sol.sol(r)
    f, s = y[0], y[2]
    ok = np.where((f > 0) & (f < 1e-4*A))[0]
    # first index where f has fallen below 1e-4 A: stop there
    ic = ok[0] if ok.size else len(r)-1
    return s0, r[:ic+1], f[:ic+1], s[:ic+1], y[1][:ic+1], y[3][:ic+1]


def observables(r, f, s, fp, sp):
    rho = f*f
    mass_enc = 4*np.pi*np.concatenate([[0], np.cumsum(0.5*(rho[1:]*r[1:]**2 + rho[:-1]*r[:-1]**2)*np.diff(r))])
    M = mass_enc[-1]
    rc = r[-1]
    # outer potential: phi_true = -M/(4 pi r) beyond cut; s = phi_true - E  => E = -(s_c + M/(4 pi rc)) ... s(r)=phi-E, phi->0
    phi_c = -M/(4*np.pi*rc)
    E = phi_c - s[-1]           # s = phi - E at rc
    phi = s + E
    # K = 1/2 int |grad f|^2 ; W = 1/2 int phi rho (self-energy)
    K = 0.5*simpson(4*np.pi*r*r*fp*fp, x=r)
    W = 0.5*simpson(4*np.pi*r*r*phi*rho, x=r)
    return dict(M=M, E=E, K=K, W=W, mass_enc=mass_enc, phi=phi)


def profile_scalars(A):
    s0, r, f, s, fp, sp = ground_state_robust(A)
    o = observables(r, f, s, fp, sp)
    rho = f*f
    ih = np.argmax(rho < 0.5*rho[0])
    rh = np.interp(0.5*rho[0], rho[ih-1:ih+1][::-1], r[ih-1:ih+1][::-1])
    Mh = np.interp(rh, r, o["mass_enc"])
    ihm = np.argmax(o["mass_enc"] >= 0.5*o["M"])
    rhm = np.interp(0.5*o["M"], o["mass_enc"][ihm-1:ihm+1], r[ihm-1:ihm+1])
    return dict(A=A, s0=s0, r=r, f=f, rho=rho, rh=rh, Mh=Mh, rhm=rhm, **o)


if __name__ == "__main__":
    print("# calculations run capture - topic: wave-dark-matter-core")
    import subprocess
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    ver = open("VERSION").read().strip() if __import__("os").path.exists("VERSION") else "?"
    import datetime
    print(f"# {datetime.date.today()} | corpus: v{ver} | {br}")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/wave-dark-matter-core/sp_soliton.py")
    print()
    print("## 1. GROUND TRUTH (dimensionless, hbar=m=4piG=1, rho=f^2)")
    P = profile_scalars(1.0)
    r, f = P["r"], P["f"]
    print(f"f(0)=1  s0={P['s0']:.10f}  cut r={r[-1]:.3f} (f/f0 there={f[-1]:.2e})")
    nodes = int(np.sum(np.sign(f[1:]) != np.sign(f[:-1])))
    print(f"node count = {nodes}   min f = {f.min():.3e}  (node-free if >0)")
    print(f"E (eigenvalue) = {P['E']:.6f}   M = {P['M']:.6f}")
    K, W = P["K"], P["W"]
    print(f"K = {K:.6f}  W = {W:.6f}  2K+W = {2*K+W:.3e}   (2K+W)/|W| = {(2*K+W)/abs(W):.3e}")
    # eigenvalue consistency: E*N = 2K + 2W ; i.e. N*E = K + int phi rho = K + 2W
    print(f"E*M - (K+2W) = {P['E']*P['M']-(K+2*W):.3e}   (eigenvalue-energy consistency)")
    print(f"r_half-density = {P['rh']:.6f}  M(<r_h) = {P['Mh']:.6f}  M(<r_h)/M = {P['Mh']/P['M']:.4f}  r_half-mass/r_h = {P['rhm']/P['rh']:.4f}")
    print()
    print("## 2. scale symmetry (psi,r,phi)->(l^2 psi, r/l, l^2 phi...)  ; expect (r_h, rho_c, M, E) -> (1/l, l^4, l, l^3)")
    print(f"{'lambda':>7} {'r_h*l':>12} {'rho_c/l^4':>12} {'M/l':>12} {'E/l^3':>12} {'2K+W/|W|':>11}")
    for lam in [0.5, 1.0, 2.0, 3.0]:
        Q = profile_scalars(lam**2)
        print(f"{lam:7.2f} {Q['rh']*lam:12.8f} {1.0:12.8f}*  {Q['M']/lam:12.8f} {Q['E']/lam**3:12.8f} {(2*Q['K']+Q['W'])/abs(Q['W']):11.2e}")
    print("(* rho_c/l^4 = f0^2/l^4 = 1 by construction)")
    print()
    print("## 3. profile vs Schive+2014 (arXiv:1407.7762 Eq.3, read from the paper): rho/rho_c = [1+0.091 (r/r_c)^2]^-8, r_c = half-density radius, fit 'accurate to 2% for 0<=x<~3 x_c'")
    x = r/P["rh"]; m = x <= 3
    fit = (1+0.091*x**2)**-8
    dev = np.abs(P["rho"]/P["rho"][0]/fit-1)
    print(f"max |rho/fit - 1| over 0<=r<=3 r_c = {dev[m].max():.4f}  at r/r_c={x[m][np.argmax(dev[m])]:.3f}")
    print(f"M(<3 r_c)/M_total = {np.interp(3*P['rh'], r, P['mass_enc'])/P['M']:.4f}   (paper: ~95%)")
    print(f"half-mass radius / r_c = {P['rhm']/P['rh']:.4f}   (paper: ~1.45)")
    print()
    print("## 4. restore units")
    hbar, G, c, h, eV = C.hbar, C.G, C.c, C.h, C.e
    Msun = 1.98841e30; pc = C.parsec; kpc = 1e3*pc
    mkg = lambda m_eV: m_eV*eV/c**2
    # rho0*r_h^4 = hbar^2 x_h^4/(4 pi G m^2) ; M(<r_h)*r_h = hbar^2 mu_h x_h/(4 pi G m^2) ; here x_h = rh, mu_h = Mh (dimensionless, A=1)
    xh, mu = P["rh"], P["Mh"]
    m0 = mkg(1e-23)
    K_rho = hbar**2*xh**4/(4*np.pi*G*m0**2)        # kg/m^3 * m^4 at m=1e-23 eV
    K_rho_astro = K_rho/(Msun/pc**3)/kpc**4   # Msun/pc^3 * kpc^4
    print(f"rho_c r_c^4 m^2 constant: this work = {K_rho_astro:.4f} Msun/pc^3 kpc^4 at m=1e-23 eV  (Schive Eq.3 coefficient: 1.9)")
    Kmr = hbar**2*mu*xh/(4*np.pi*G)               # M(<r_c) * r_c * m^2   [kg^3 m^3...]
    print("M_c(<r_c) r_c m^2 = hbar^2 mu_h x_h/(4 pi G)  =>  r_c = hbar^2 mu_h x_h /(4 pi G m^2 M_c)  [r_c ~ 1/(m^2 M_c), NOT 1/(m M_c)]")
    print(f"mu_h x_h = {mu*xh:.6f} ; rho_c r_c^4 constant x_h^4 = {xh**4:.6f}")
    print()
    Mc = 1e8*Msun
    print(f"fixed M_c(<r_c) = 1e8 Msun ; lambda_dB = h/(m v), v = 200 km/s")
    print(f"{'m [eV]':>9} {'r_c [pc]':>12} {'r_c/lamC':>14} {'lamdB [pc]':>12} {'r_c/lamdB':>10} {'v_c[km/s]':>10} {'f_C [Hz]':>11} {'r_c*r_g/lamC^2':>15}")
    rg = G*Mc/c**2
    rows = []
    for m_eV in [1e-23, 3e-23, 1e-22, 3e-22, 1e-21, 3e-21, 1e-20]:
        mk = mkg(m_eV)
        rc = hbar**2*mu*xh/(4*np.pi*G*mk**2*Mc)
        lamC = hbar/(mk*c)
        lam = h/(mk*200e3)
        vc = np.sqrt(G*Mc/rc)
        fC = mk*c**2/h
        rows.append((m_eV, rc))
        print(f"{m_eV:9.1e} {rc/pc:12.4e} {rc/lamC:14.4e} {lam/pc:12.4e} {rc/lam:10.4f} {vc/1e3:10.2f} {fC:11.4e} {rc*rg/lamC**2:15.8f}")
    sl = np.polyfit(np.log([a for a,_ in rows]), np.log([b for _,b in rows]), 1)[0]
    print(f"log-log slope r_c vs m at fixed M_c = {sl:.6f}   (m^-2 => -2 ; hypothesis 1/m => -1)")
    print(f"invariant r_c*r_g/lamC^2 (r_g=GM_c/c^2, lamC=hbar/mc) = {hbar**2*mu*xh/(4*np.pi*G*Mc)*G*Mc/c**2/(hbar/c)**2:.8f} = mu_h x_h/(4 pi)")
    print("virial speed v_c = sqrt(G M_c/r_c); dimensionless r_c m v_c/hbar is mass-independent:")
    # fixed-velocity statement: v_c^2 = G M/r => r = G M / v^2; combine: r_c * m * v_c = hbar*sqrt(mu x /(4pi)) ? compute numerically
    for m_eV in [1e-23, 1e-21]:
        mk = mkg(m_eV); rc = hbar**2*mu*xh/(4*np.pi*G*mk**2*Mc); vc = np.sqrt(G*Mc/rc)
        print(f"m={m_eV:.0e}: r_c m v_c/hbar = {rc*mk*vc/hbar:.6f}   ( = 2 pi r_c/lambda_dB(v_c) )")
