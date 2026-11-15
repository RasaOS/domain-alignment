"""Validator for DM-8: S-P ground state by a different algorithm (self-consistent field,
finite-difference eigenproblem), not shooting.

Units hbar = m = 4 pi G = 1. u = r f (f = psi), -1/2 u'' + phi u = E u, u(0)=u(R)=0,
phi(r) = -int_r^R m(r')/(4 pi r'^2) dr' + (-M/(4 pi R))  with m(r)=4 pi int f^2 r^2.
Iterate: eigh_tridiagonal for the lowest state, rescale to a chosen total mass M, mix phi.
Scale symmetry gives invariants of the calculator's solution: E/M^2, r_h*M, M(<r_h)*r_h, 2K/|W|.
The calculator's values (from run-2026-11-15.txt, A=1): E=-0.692229, M=25.914833, r_h=1.299271,
M(<r_h)=6.124962 -> E/M^2=-1.030642e-3, r_h*M=33.6693, M_h*r_h=7.957985.
Units restoration uses independently typed CODATA 2018 constants (no scipy.constants).
"""
import sys, platform, numpy as np, scipy
from scipy.linalg import eigh_tridiagonal

def scf(M, R, n, iters=400, mix=0.5):
    h = R / n
    r = h * np.arange(1, n)                 # interior nodes
    phi = -M / (4*np.pi*np.sqrt(r*r + (R/50)**2))   # initial guess
    for it in range(iters):
        d = 1.0/h**2 + phi
        e = -0.5/h**2 * np.ones(n-2)
        # H = -1/2 d2 + phi : diagonal 1/h^2 + phi, offdiag -1/(2h^2)
        w, v = eigh_tridiagonal(d, e, select='i', select_range=(0, 0))
        E = w[0]; u = v[:, 0]
        rho = (u/r)**2
        rho *= M / (4*np.pi*np.trapezoid(rho*r*r, r))      # rescale to mass M
        m_enc = 4*np.pi*np.concatenate([[0], np.cumsum(0.5*(rho[1:]*r[1:]**2 + rho[:-1]*r[:-1]**2)*np.diff(r))])
        M_tot = m_enc[-1]
        g = m_enc/(4*np.pi*r*r)                              # phi'
        # phi(r) = phi(R) - int_r^R g ; phi(R) = -M_tot/(4 pi R)
        tail = np.concatenate([np.cumsum((0.5*(g[1:]+g[:-1])*np.diff(r))[::-1])[::-1], [0.0]])
        phi_new = -M_tot/(4*np.pi*R) - tail
        err = np.max(np.abs(phi_new - phi))
        phi = (1-mix)*phi + mix*phi_new
        if err < 1e-13: break
    f = u/r*np.sqrt(M/(4*np.pi*np.trapezoid((u/r)**2*r*r, r)))
    rho = f*f
    m_enc = 4*np.pi*np.concatenate([[0], np.cumsum(0.5*(rho[1:]*r[1:]**2 + rho[:-1]*r[:-1]**2)*np.diff(r))])
    fp = np.gradient(f, r)
    K = 0.5*np.trapezoid(4*np.pi*r*r*fp*fp, r)
    W = 0.5*np.trapezoid(4*np.pi*r*r*phi*rho, r)
    ih = np.argmax(rho < 0.5*rho[0]); rh = np.interp(0.5*rho[0], rho[ih:ih-2:-1], r[ih:ih-2:-1])
    Mh = np.interp(rh, r, m_enc)
    ihm = np.argmax(m_enc >= 0.5*m_enc[-1]); rhm = np.interp(0.5*m_enc[-1], m_enc[ihm-1:ihm+1], r[ihm-1:ihm+1])
    return dict(E=E, M=m_enc[-1], K=K, W=W, rh=rh, Mh=Mh, rhm=rhm, it=it, err=err, rho0=rho[0], f=f, r=r, m_enc=m_enc)

if __name__ == "__main__":
    import datetime, os
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "0.27.1"
    print("# calculations run capture - topic: wave-dark-matter-core (validator, independent route)")
    print(f"# {datetime.date.today()} | corpus: v{ver} | crew/test-the-dark-sector-d0d1")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/wave-dark-matter-core/validate_sp_scf.py\n")
    CAL = dict(E=-0.692229, M=25.914833, rh=1.299271, Mh=6.124962)
    cal_inv = dict(E_M2=CAL['E']/CAL['M']**2, rhM=CAL['rh']*CAL['M'], MhRh=CAL['Mh']*CAL['rh'], MhM=CAL['Mh']/CAL['M'], rhmrh=1.4649)
    print("## 1. SCF grid convergence at M=1 (invariants vs calculator's shooting values)")
    print(f"calculator: E/M^2={cal_inv['E_M2']:.6e} r_h*M={cal_inv['rhM']:.5f} M_h*r_h={cal_inv['MhRh']:.5f} M_h/M={cal_inv['MhM']:.5f} r_hm/r_h={cal_inv['rhmrh']}")
    res = {}
    for R, n in [(300, 6000), (400, 8000), (400, 16000)]:
        P = scf(1.0, R, n); res[(R, n)] = P
        print(f"R={R} n={n} iters={P['it']} err={P['err']:.1e}: E/M^2={P['E']/P['M']**2:.6e} r_h*M={P['rh']*P['M']:.5f} "
              f"M_h*r_h={P['Mh']*P['rh']:.5f} M_h/M={P['Mh']/P['M']:.5f} r_hm/r_h={P['rhm']/P['rh']:.4f} (2K+W)/|W|={(2*P['K']+P['W'])/abs(P['W']):.2e}")
    P = res[(400, 16000)]
    print("\n## 2. comparison, finest grid (rel. diff)")
    mine = dict(E_M2=P['E']/P['M']**2, rhM=P['rh']*P['M'], MhRh=P['Mh']*P['rh'], MhM=P['Mh']/P['M'], rhmrh=P['rhm']/P['rh'])
    for k in cal_inv:
        print(f"{k:7s} mine={mine[k]:.6e} calc={cal_inv[k]:.6e} reldiff={abs(mine[k]/cal_inv[k]-1):.2e}")
    print("\n## 3. core scaling: r_h*M and r_c-mass-slope")
    Ms = [0.5, 1.0, 2.0, 4.0]
    rh = []
    for M in Ms:
        Q = scf(M, 400.0/M, 8000)          # box scales as 1/M so the grid is the same shape
        rh.append(Q['rh']); print(f"M={M}: r_h={Q['rh']:.6f} r_h*M={Q['rh']*M:.5f} E/M^2={Q['E']/M**2:.6e}")
    print(f"log-log slope of r_h vs M = {np.polyfit(np.log(Ms), np.log(rh), 1)[0]:.5f}  (expect -1, i.e. r_c M_c = const)")
    print("\n## 4. units (CODATA 2018 typed in, not scipy.constants)")
    hbar, G, c, eV, Msun, pc = 1.054571817e-34, 6.67430e-11, 299792458.0, 1.602176634e-19, 1.98841e30, 3.0856775814913673e16
    I = P['Mh']*P['rh']
    Mc = 1e8*Msun
    print(f"invariant M_h*r_h = {I:.5f} (calc 7.957985)")
    for m_eV in (1e-23, 1e-22, 1e-21):
        mk = m_eV*eV/c**2
        rc = hbar**2*I/(4*np.pi*G*mk**2*Mc)
        print(f"m={m_eV:.0e} eV: r_c(M_c=1e8 Msun) = {rc/pc:.4e} pc  (calc: 5.4118e4, 5.4118e2, 5.4118e0)")
    mk = 1e-22*eV/c**2
    rc = hbar**2*I/(4*np.pi*G*mk**2*Mc)
    rg = G*Mc/c**2; lamC = hbar/(mk*c)
    print(f"r_c*r_g/lamC^2 = {rc*rg/lamC**2:.6f} (calc 0.633276 = I/(4 pi) = {I/(4*np.pi):.6f})")
    x4 = P['rh']**4; K0 = hbar**2*x4/(4*np.pi*G*(1e-23*eV/c**2)**2)/(Msun/pc**3)/(1e3*pc)**4
    # rho_c r_h^4 in the M=1 solution: need rho0*r_h^4
    K0 = hbar**2*(P['rho0']*P['rh']**4)/(4*np.pi*G*(1e-23*eV/c**2)**2)/(Msun/pc**3)/(1e3*pc)**4
    print(f"rho_c r_c^4 m^2 at 1e-23 eV = {K0:.4f} Msun/pc^3 kpc^4 (calc 1.9379; Schive 1.9)")
