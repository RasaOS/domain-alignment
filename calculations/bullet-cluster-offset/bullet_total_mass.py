"""DM-4 revision (challenge #2, #3, #4): total-mass (wave + gas) peak vs gas, regime, seed spread.
Reuses bullet_offset.py (imported, not copied): same model, same parameters, no retuning.
Run: python3 calculations/bullet-cluster-offset/bullet_total_mass.py
"""
import numpy as np
import bullet_offset as B

B.header_cmd = "python3 calculations/bullet-cluster-offset/bullet_total_mass.py"
print("# calculations run capture - topic: bullet-cluster-offset")
import subprocess, platform, datetime, os, scipy
br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
ver = open("VERSION").read().strip()
print(f"# {datetime.date.today()} | corpus: v{ver} | {br}")
print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
print("# cmd: python3 calculations/bullet-cluster-offset/bullet_total_mass.py\n")

dt, G, v0, sep, sig = 0.02, 2.0, 3.0, 12.0, 3.0
Mdm, Mgas, npar = 1.0, 0.2, 6000
mg = Mgas / npar
dx, X = B.dx, B.X

print("## regime (units hbar = m = 1, 2D)")
lam = 2 * np.pi / v0
sol_sig = B.sigma_x(B.imag_time_soliton(G))
print(f"de Broglie wavelength 2pi/v = {lam:.4f}; halo packet sigma = {sig}: lambda/sigma = {lam/sig:.4f}; relaxed soliton sigma_x = {sol_sig:.4f}: lambda/sigma_soliton = {lam/sol_sig:.4f}")
print("units are dimensionless; no sigma/m (cm^2/g) or kpc comparison is possible.\n")


def make_gas(seed):
    rng = np.random.default_rng(seed)
    px = np.concatenate([rng.normal(-sep, sig, npar), rng.normal(sep, sig, npar)])
    py = np.concatenate([rng.normal(0, sig, npar), rng.normal(0, sig, npar)])
    vx = np.concatenate([np.full(npar, v0), np.full(npar, -v0)]) + rng.normal(0, 0.3, 2 * npar)
    vy = rng.normal(0, 0.3, 2 * npar)
    return px, py, vx, vy


n10 = int(round(10.0 / dt))
print("## total-mass (wave + gas) vs gas at t = 10, x>0 half; seeds 12345, 1, 2; kappa = 3000 and control kappa = 0")
print("columns: total-density centroid, total-density peak (argmax cell), wave centroid, gas centroid (mean), gas centroid (median), offsets total-gas(mean), total-gas(median), gas mass fraction |x|<4, wave+gas mass share of gas in x>0 half")
for label, kap in (("sticky kappa=3000", 3000.0), ("control kappa=0", 0.0)):
    print(f"-- {label}")
    for seed in (12345, 1, 2):
        psi = np.sqrt(Mdm) * (B.gaussian_psi(-sep, 0, sig, v0) + B.gaussian_psi(sep, 0, sig, -v0))
        gas = make_gas(seed)
        pf, gf, out, nrm = B.run(psi, G, mg, 10.0, dt, gas=gas, kappa=kap, snaps=(n10,))
        t, p, g = out[n10]
        rho_w = np.abs(p) ** 2
        rho_g = B.deposit(g[0], g[1]) * mg / dx**2
        rho_t = rho_w + rho_g
        sel = X > 0
        m_t = rho_t[sel].sum()
        xt = (rho_t * X)[sel].sum() / m_t
        xw = (rho_w * X)[sel].sum() / rho_w[sel].sum()
        rt = np.where(sel, rho_t, -1)
        ipk = np.unravel_index(np.argmax(rt), rt.shape)
        xpk = X[ipk]
        gx = g[0][g[0] > 0]
        print(f"   seed {seed:5d}: total centroid {xt:7.3f} | total peak {xpk:7.3f} | wave {xw:7.3f} | gas mean {gx.mean():7.3f} median {np.median(gx):7.3f} | "
              f"offset total-gas(mean) {xt-gx.mean():7.3f}, (median) {xt-np.median(gx):7.3f} | gas |x|<4: {(np.abs(g[0])<4).mean():.3f} | wave share of total mass in x>0: {rho_w[sel].sum()/m_t:.3f}")
