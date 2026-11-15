"""DM-3 revision: concentration scan, fixed/shuffled-M_h controls, baryons-only and empirical-RAR rows.
Reuses the loader, cuts and wave model of rar_wave.py (imported, not copied).
Run: python3 calculations/radial-acceleration-relation/rar_controls.py   (needs network + curl)
"""
import os, sys, platform, datetime, subprocess
import numpy as np, scipy
from scipy.optimize import minimize_scalar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rar_wave as rw

KP = rw.KMS2_PER_KPC


def set_conc(c):
    rw.CONC = c
    rw.MUC = np.log(1+c)-c/(1+c)


def chi_at(g, lm, m):
    v = rw.vmodel(g, lm, m)
    return np.sum(((g["Vo"]-v)/g["eV"])**2), v


def stats(S, vfun, g_dag=1.20e-10):
    """vfun(name, g) -> model V; returns chi2/N, rms log(gobs/gmod), rms log(gmod/RAR(gbar))."""
    chi = 0; n = 0; a = []; b = []
    for nm, g in S.items():
        v = vfun(nm, g)
        chi += np.sum(((g["Vo"]-v)/g["eV"])**2); n += len(g["R"])
        gm = v**2/g["R"]*KP; go = g["Vo"]**2/g["R"]*KP; gb = g["gb2"]/g["R"]*KP
        k = (gb > 0) & (gm > 0)
        a.append(np.log10(go[k]/gm[k])); b.append(np.log10(gm[k]/rw.rar_fn(gb[k], g_dag)))
    a = np.concatenate(a); b = np.concatenate(b)
    return chi/n, np.sqrt(np.mean(a**2)), np.sqrt(np.mean(b**2))


if __name__ == "__main__":
    print("# calculations run capture - topic: radial-acceleration-relation (controls, revision)")
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "?"
    print(f"# {datetime.date.today()} | corpus: v{ver} | {br}")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/radial-acceleration-relation/rar_controls.py")
    print()
    gal, meta = rw.load()
    S = rw.build(gal, meta)
    print(f"galaxies = {len(S)}, points = {sum(len(g['R']) for g in S.values())}")
    print("\n## A. reference rows (no halo free parameters)")
    r = stats(S, lambda n, g: np.sqrt(np.maximum(g["gb2"], 0)))
    print(f"  baryons only (Upsilon 0.5/0.7)            : chi2/N = {r[0]:9.2f}  rms log(gobs/gmod) = {r[1]:.4f}  rms log(gmod/RAR) = {r[2]:.4f}")
    for gd in (1.20e-10, 1.1603e-10):
        def vf(n, g, gd=gd):
            gb = g["gb2"]/g["R"]*KP
            return np.sqrt(np.maximum(rw.rar_fn(np.maximum(gb, 1e-30), gd)*g["R"]/KP, 0))
        r = stats(S, vf, g_dag=gd)
        print(f"  empirical RAR g_dagger={gd:.4e}          : chi2/N = {r[0]:9.2f}  rms log(gobs/gmod) = {r[1]:.4f}  rms log(gmod/RAR) = {r[2]:.4f}")

    print("\n## B. per-galaxy free M_h (grid 7..14, 0.05 dex): concentration scan; does the m-ranking survive?")
    masses = [None, 1e-22, 3e-22, 1e-21, 1e-20]
    best = {}
    for c in (5.0, 10.0, 15.0, 20.0):
        set_conc(c)
        print(f"  c = {c:g}")
        res = {}
        for m in masses:
            lm = {}
            def vf(n, g, m=m):
                chi, l = rw.fit_galaxy(g, m)
                lm[n] = l
                return rw.vmodel(g, l, m)
            r = stats(S, vf)
            res[m] = r
            best[(c, m)] = lm
            lab = "NFW only     " if m is None else f"m={m:.0e} eV"
            print(f"    {lab:>14}: chi2/N = {r[0]:8.3f}  rms log(gobs/gmod) = {r[1]:.4f}  rms log(gmod/RAR) = {r[2]:.4f}  median log M_h = {np.median(list(lm.values())):.2f}")
        order = sorted([m for m in masses if m], key=lambda x: res[x][0])
        print(f"    wave ranking by chi2/N (best first): {[f'{x:.0e}' for x in order]};  any wave m beating NFW-only: {[f'{x:.0e}' for x in order if res[x][0] < res[None][0]]}")

    print("\n## C. controls on the scatter claim (c = 10)")
    set_conc(10.0)
    for m in (None, 1e-22):
        lab = "NFW only" if m is None else f"m={m:.0e}"
        # one global M_h for every galaxy (best single value by total chi2)
        grid = np.arange(8.0, 13.51, 0.1)
        tot = []
        for lmh in grid:
            tot.append(stats(S, lambda n, g, lmh=lmh, m=m: rw.vmodel(g, lmh, m))[0])
        lbest = grid[int(np.argmin(tot))]
        r = stats(S, lambda n, g, m=m: rw.vmodel(g, lbest, m))
        print(f"  {lab:>9} fixed global M_h (best log M_h = {lbest:.1f}): chi2/N = {r[0]:9.2f}  rms log(gobs/gmod) = {r[1]:.4f}  rms log(gmod/RAR) = {r[2]:.4f}")
        # shuffled M_h: permute the per-galaxy best-fit M_h among galaxies
        lm = best[(10.0, m)]
        names = list(S.keys()); vals = np.array([lm[n] for n in names])
        rng = np.random.default_rng(7)
        out = []
        for _ in range(20):
            perm = rng.permutation(vals)
            d = dict(zip(names, perm))
            out.append(stats(S, lambda n, g, d=d, m=m: rw.vmodel(g, d[n], m)))
        out = np.array(out)
        print(f"  {lab:>9} shuffled best-fit M_h (20 shuffles): chi2/N = {out[:,0].mean():9.2f} +- {out[:,0].std():.2f}  rms log(gobs/gmod) = {out[:,1].mean():.4f}  rms log(gmod/RAR) = {out[:,2].mean():.4f} +- {out[:,2].std():.4f}")
