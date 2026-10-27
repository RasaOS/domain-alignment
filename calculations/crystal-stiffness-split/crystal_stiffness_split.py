"""crystal-stiffness-split: (a) shear modulus mu = rho_c c^2 vs graviton-mass
bounds; (b) bulk-stiff (K = K_P) / shear-soft (mu <= mu_max) isotropic crystal:
modes, speeds, helicities.

Pre-registered in README.md (gates S0a-S0d, S1, S2).
Run from this folder: python3.11 crystal_stiffness_split.py
"""
import numpy as np
import sympy as sp
import mpmath as mp
from scipy import constants as C

c, hbar, G, eV = C.c, C.hbar, C.G, C.e
Mpc = 1e6 * C.parsec
mp.mp.dps = 400  # 200 failed S0c-ii: K/mu ~ 1e106 (1e123 for mu_c) eats that many digits
ok_all = True


def report(tag, ok, msg):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} {msg}")


def mu_max(m_eV):
    """Shear modulus giving graviton mass m_eV via m_g^2 = 2 mu / M_Pl^2."""
    lb = hbar * c / (m_eV * eV)
    return c**4 / (16 * np.pi * G * lb**2)


def m_g_eV(mu_pa):
    lb = c**2 / np.sqrt(16 * np.pi * G * mu_pa)
    return hbar * c / lb / eV


# bounds as cited in calculations/crystal-graviton-mass (m_g in eV/c^2)
BOUNDS = [("GWTC-3 v3 propagation (90%)", 2.42e-23),
          ("Bernus 2020 Yukawa (99.7%)", 3.62e-23),
          ("Mariani 2023 Yukawa (99.7%)", 1.01e-24)]
K_P = c**7 / (hbar * G**2)
rho_P = c**5 / (hbar * G**2)

# ---------------------------------------------------------------- S0a
print("== S0a: reproduce crystal-graviton-mass GWTC-3 v3 mu_max ==")
m0 = mu_max(2.42e-23)
print(f"   mu_max(2.42e-23 eV) = {m0:.4e} Pa  (crystal-graviton-mass: 3.6213e+10)")
report("S0a", f"{m0:.4e}" == "3.6213e+10", "matches to 5 s.f.")

# ---------------------------------------------------------------- S0b
print("\n== S0b: closed form for mu = rho_c c^2 (sympy) ==")
cs, hb, Gs, H = sp.symbols("c hbar G H", positive=True)
rho_c_s = 3 * H**2 / (8 * sp.pi * Gs)
mu_s = rho_c_s * cs**2
MPl2 = hb * cs**5 / (8 * sp.pi * Gs)
mgc2_sq = 2 * mu_s * (hb * cs)**3 / MPl2
res = sp.simplify(mgc2_sq - 6 * hb**2 * H**2)
print(f"   (m_g c^2)^2 - 6 hbar^2 H^2 = {res}")
report("S0b-i", res == 0, "m_g c^2 = sqrt(6) hbar H exactly")
H0 = 67.4e3 / Mpc
num = m_g_eV(3 * H0**2 / (8 * np.pi * G) * c**2)
closed = np.sqrt(6) * hbar * H0 / eV
print(f"   numeric {num:.12e} eV | closed {closed:.12e} eV | rel {num/closed-1:+.2e}")
report("S0b-ii", abs(num / closed - 1) < 1e-12, "numeric pipeline matches closed form")


# ---------------------------------------------------------------- S0c / solver
def christoffel_modes(K, mu, rho, khat):
    """Return [(c^2, |khat.e|)] for the isotropic Christoffel matrix at k = 1."""
    K, mu, rho = mp.mpf(K), mp.mpf(mu), mp.mpf(rho)
    k = mp.matrix(khat)
    Gm = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            Gm[i, j] = (K + mu / 3) * k[i] * k[j] + (mu if i == j else 0)
    E, Q = mp.eigsy(Gm)
    out = []
    for n in range(3):
        e = Q[:, n]
        out.append((E[n] / rho, abs(sum(k[i] * e[i] for i in range(3)))))
    return sorted(out, key=lambda t: t[0])


rng = np.random.default_rng(13)
v = rng.normal(size=3)
khat = [mp.mpf(x) for x in v / np.linalg.norm(v)]
nrm = mp.sqrt(sum(x**2 for x in khat))
khat = [x / nrm for x in khat]


def check_modes(tag, K, mu, rho):
    modes = christoffel_modes(K, mu, rho, khat)
    cL2 = (mp.mpf(K) + 4 * mp.mpf(mu) / 3) / mp.mpf(rho)
    cT2 = mp.mpf(mu) / mp.mpf(rho)
    rT = max(abs(modes[i][0] / cT2 - 1) for i in (0, 1))
    rL = abs(modes[2][0] / cL2 - 1)
    hel = [modes[0][1], modes[1][1], modes[2][1]]
    ok = rT < mp.mpf("1e-150") and rL < mp.mpf("1e-150") \
        and hel[0] < mp.mpf("1e-150") and hel[1] < mp.mpf("1e-150") and abs(hel[2] - 1) < mp.mpf("1e-150")
    print(f"   {tag}: rel err c_T^2 {mp.nstr(rT, 3)}, c_L^2 {mp.nstr(rL, 3)}; |k.e| = "
          f"{mp.nstr(hel[0], 3)}, {mp.nstr(hel[1], 3)}, {mp.nstr(hel[2] - 1, 3)} (+1)")
    return ok, modes


print("\n== S0c: 400-digit Christoffel solver vs closed form ==")
ok1, _ = check_modes("steel-like K=1.6e11, mu=7.93e10, rho=7850", 1.6e11, 7.93e10, 7850)
report("S0c-i", ok1, "eigenvalues = (K+4mu/3)/rho, mu/rho (x2); helicity 0 + 2 transverse")
ok2, _ = check_modes("K=K_P, mu=6.31e7, rho=rho_P", K_P, 6.31e7, rho_P)
report("S0c-ii", ok2, "same at K/mu ~ 1e106")

print("\n== S0d: float64 control (expected to lose the transverse mode) ==")
kv = v / np.linalg.norm(v)
Gf = (K_P + 6.31e7 / 3) * np.outer(kv, kv) + 6.31e7 * np.eye(3)
ef = np.sort(np.linalg.eigvalsh(Gf))
print(f"   float64 eigenvalues {ef[0]:.3e}, {ef[1]:.3e}, {ef[2]:.3e}  (exact transverse = 6.310e+07)")
print(f"   transverse recovered: {bool(abs(ef[0]/6.31e7 - 1) < 1e-3)}  (control; not a gate)")

if not ok_all:
    print("\nS0 FAILED - run void")
    raise SystemExit(1)

# ---------------------------------------------------------------- S1 (a)
print("\n== S1 (a): mu = rho_c c^2 ==")
Om_L = 0.6847
for lab, H0kms in (("Planck 2018 VI", 67.4), ("Riess 2022 SH0ES", 73.04)):
    H0 = H0kms * 1e3 / Mpc
    rc = 3 * H0**2 / (8 * np.pi * G)
    muc = rc * c**2
    mg = m_g_eV(muc)
    lb = hbar * c / (mg * eV)
    HL = H0 * np.sqrt(Om_L)
    print(f"   H0 = {H0kms} km/s/Mpc ({lab}): rho_c = {rc:.4e} kg/m^3, mu_c = {muc:.4e} Pa")
    print(f"      m_g = {mg:.4e} eV, m_g c^2/(hbar H0) = {mg*eV/(hbar*H0):.6f}, lambda_bar = {lb:.4e} m, lambda_bar/(c/H0) = {lb/(c/H0):.6f}")
    print(f"      m_g^2 c^4/(hbar H_Lambda)^2 = {(mg*eV/(hbar*HL))**2:.4f}  (Higuchi: >= 2 on exact de Sitter; indicative)")
    for bl, bm in BOUNDS:
        mm = mu_max(bm)
        print(f"      vs {bl:30s}: m_g/bound = {mg/bm:.4e} (log10 {np.log10(mg/bm):.2f}), mu_c/mu_max = {muc/mm:.4e} -> {'SURVIVES' if mg <= bm else 'REFUTED'}")
mu_c674 = 3 * (67.4e3 / Mpc)**2 / (8 * np.pi * G) * c**2

# ---------------------------------------------------------------- S2 (b)
print("\n== S2 (b): K = K_P, shear-soft ==")
print(f"   K_P = {K_P:.4e} Pa, rho_P = {rho_P:.4e} kg/m^3, 2/sqrt3 = {2/np.sqrt(3):.10f}")
rho_c674 = mu_c674 / c**2
CASES = [(f"mu_max {b[0]}", mu_max(b[1])) for b in BOUNDS] + [("mu_c (H0=67.4)", mu_c674)]
# rho_P taken as K_P/c^2 in mpmath so c_L/c - 1 is not float64 roundoff of rho_P c^2 vs K_P
for rho_lab, rho in (("rho_P = K_P/c^2", mp.mpf(K_P) / mp.mpf(c)**2), ("rho_c (secondary)", rho_c674)):
    print(f"   inertia {rho_lab} = {mp.nstr(rho, 5)} kg/m^3")
    for lab, mu in CASES:
        modes = christoffel_modes(K_P, mu, rho, khat)
        cT = mp.sqrt(modes[0][0]); cT2b = mp.sqrt(modes[1][0]); cL = mp.sqrt(modes[2][0])
        K, m = mp.mpf(K_P), mp.mpf(mu)
        nu = (3 * K - 2 * m) / (2 * (3 * K + m))
        hel = ["0" if abs(md[1] - 1) < mp.mpf("1e-150") else ("+-1" if md[1] < mp.mpf("1e-150") else "?") for md in modes]
        print(f"      {lab:38s} mu = {mu:.4e} Pa")
        print(f"         modes: 3; helicities (slow->fast) {hel}; c_T1 = c_T2: {abs(cT/cT2b-1) < mp.mpf('1e-150')}")
        print(f"         c_L/c = {mp.nstr(cL/c, 12)}, c_L/c - 1 = {mp.nstr(cL/c - 1, 6)}  [(2/3) mu/K_P = {mp.nstr(2*m/(3*K), 6)}]")
        print(f"         c_T/c = {mp.nstr(cT/c, 6)}, c_T = {mp.nstr(cT, 6)} m/s")
        print(f"         c_L/c_T = {mp.nstr(cL/cT, 6)} (> 2/sqrt3: {cL/cT > 2/mp.sqrt(3)}), nu = {mp.nstr(nu, 12)}, 1/2 - nu = {mp.nstr(mp.mpf(1)/2 - nu, 6)}")

print("\nAll S0 gates passed." if ok_all else "\nSome gate failed.")
