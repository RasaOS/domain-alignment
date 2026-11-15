"""Fixed-HALO-mass scan of the S-P soliton core (response to challenge objection 2).
Core radius from Schive+2014 (arXiv:1407.7762) Eq.7 at z=0: r_c = 1.6 m22^-1 (M_h/1e9 Msun)^(-1/3) kpc (read from the paper).
Core mass M_c(<r_c) from the exact S-P ground state (sp_soliton.py): M_c r_c m^2 = hbar^2 mu_h x_h/(4 pi G).
Cross-check vs the paper's Eq.6 (z=0, a=1): M_c = (1/4) (M_h/M_min)^(1/3) M_min, M_min = 4.4e7 m22^-3/2 Msun.
Run: python3 calculations/wave-dark-matter-core/core_halo_scan.py
"""
import os, platform, datetime, subprocess
import numpy as np, scipy
from scipy import constants as C
import sp_soliton as sp

if __name__ == "__main__":
    print("# calculations run capture - topic: wave-dark-matter-core (fixed-halo scan)")
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "?"
    print(f"# {datetime.date.today()} | corpus: v{ver} | {br}")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/wave-dark-matter-core/core_halo_scan.py")
    P = sp.profile_scalars(1.0)
    xh, mu = P["rh"], P["Mh"]
    Msun = 1.98841e30; kpc = 1e3*C.parsec
    print(f"soliton constants from the exact solver: x_h = {xh:.6f}, mu_h = {mu:.6f}")
    for Mh in (1e9, 1e10, 1e11):
        print(f"\nfixed halo mass M_h = {Mh:.0e} Msun")
        print(f"{'m [eV]':>9} {'r_c [kpc]':>11} {'M_c solver [Msun]':>18} {'M_c Eq.6 [Msun]':>16} {'solver/Eq6':>11} {'v_c [km/s]':>11}")
        xs, ys = [], []
        for m_eV in (1e-23, 3e-23, 1e-22, 3e-22, 1e-21, 1e-20):
            m22 = m_eV/1e-22
            rc = 1.6/m22*(Mh/1e9)**(-1/3)
            mk = m_eV*C.e/C.c**2
            Mc = C.hbar**2*mu*xh/(4*np.pi*C.G*mk**2*rc*kpc)/Msun
            Mmin = 4.4e7*m22**-1.5
            Mc6 = 0.25*(Mh/Mmin)**(1/3)*Mmin
            vc = np.sqrt(C.G*Mc*Msun/(rc*kpc))/1e3
            xs.append(np.log(m_eV)); ys.append(np.log(rc))
            print(f"{m_eV:9.1e} {rc:11.4e} {Mc:18.4e} {Mc6:16.4e} {Mc/Mc6:11.4f} {vc:11.2f}")
        print(f"log-log slope r_c vs m at fixed M_h = {np.polyfit(xs, ys, 1)[0]:.6f}")
