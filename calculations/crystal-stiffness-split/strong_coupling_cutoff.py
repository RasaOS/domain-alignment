"""crystal-stiffness-split addendum (item #17): strong-coupling lengths of a
Hubble-mass graviton. Pre-registered in README.md (gates C0-C2).

Lambda_2 = (m M_Pl)^(1/2)      Dubovsky hep-th/0409124 eq. 3 (solid / m0 = 0 class)
Lambda_3 = (m^2 M_Pl)^(1/3)    AGS hep-th/0210184; Dubovsky eq. 1 (~ (1000 km)^-1)
Lambda_5 = (m^4 M_Pl)^(1/5)    AGS hep-th/0210184, generic Fierz-Pauli (comparison)
Run from this folder: python3.11 strong_coupling_cutoff.py
"""
import numpy as np
from scipy import constants as C

c, hbar, G, eV = C.c, C.hbar, C.G, C.e
Mpc = 1e6 * C.parsec
hbarc_eVm = hbar * c / eV  # eV m

MPl = {"reduced (hbar c^5/8piG)^1/2": np.sqrt(hbar * c**5 / (8 * np.pi * G)) / eV,
       "unreduced (hbar c^5/G)^1/2": np.sqrt(hbar * c**5 / G) / eV}
CUT = {"Lambda_2 = (m M)^1/2": lambda m, M: (m * M) ** 0.5,
       "Lambda_3 = (m^2 M)^1/3": lambda m, M: (m**2 * M) ** (1 / 3),
       "Lambda_5 = (m^4 M)^1/5": lambda m, M: (m**4 * M) ** (1 / 5)}
ok_all = []


def gate(tag, ok, msg=""):
    ok_all.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {tag} {msg}")


print(f"   hbar c = {hbarc_eVm:.6e} eV m")
for k_, v in MPl.items():
    print(f"   M_Pl {k_} = {v:.4e} eV")

# ---- C0: validation against Dubovsky's quoted orders, m c^2 = hbar H0
H0 = 67.4e3 / Mpc
mH = hbar * H0 / eV
print(f"\n== C0: m c^2 = hbar H0 (H0 = 67.4 km/s/Mpc) = {mH:.4e} eV ==")
for name, target in (("Lambda_2 = (m M)^1/2", 1e-4), ("Lambda_3 = (m^2 M)^1/3", 1e6)):
    hit = False
    for mk, M in MPl.items():
        L = hbarc_eVm / CUT[name](mH, M)
        r = L / target
        hit |= (1 / 3 <= r <= 3)
        print(f"   {name}, M_Pl {mk}: hbar c/Lambda = {L:.4e} m ; / Dubovsky {target:.0e} m = {r:.3f}")
    gate(f"C0 {name.split(' =')[0]} within factor 3 of Dubovsky", hit)

# ---- C1: the (a) graviton masses (crystal-stiffness-split run-2026-10-27.txt lines 28, 34)
EOTWASH_SEP, EOTWASH_YUK, R_MOON = 52e-6, 38.6e-6, 3.844e8
print("\n== C1/C2: breakdown lengths hbar c/Lambda for the (a) masses ==")
print(f"   comparison: Eot-Wash min separation {EOTWASH_SEP:.3e} m, Yukawa range excluded >= {EOTWASH_YUK:.3e} m (95%);"
      f" Moon semimajor axis {R_MOON:.4e} m")
for lab, m in (("H0 = 67.4", 3.5217e-33), ("H0 = 73.04", 3.8164e-33)):
    print(f"\n   m_g c^2 = {m:.4e} eV ({lab})")
    for mk, M in MPl.items():
        for name, f in CUT.items():
            Lam = f(m, M)
            L = hbarc_eVm / Lam
            cmp = []
            cmp.append(f"/52um = {L/EOTWASH_SEP:.3e}")
            cmp.append(f"/R_moon = {L/R_MOON:.3e}")
            print(f"      M_Pl {mk[:9]:9s} {name:24s} Lambda = {Lam:.4e} eV  hbar c/Lambda = {L:.4e} m  ({', '.join(cmp)})")

print("\n== C2 summary (reduced M_Pl, H0 = 67.4 mass) ==")
M = MPl["reduced (hbar c^5/8piG)^1/2"]
L2 = hbarc_eVm / CUT["Lambda_2 = (m M)^1/2"](3.5217e-33, M)
L3 = hbarc_eVm / CUT["Lambda_3 = (m^2 M)^1/3"](3.5217e-33, M)
print(f"   hbar c/Lambda_2 = {L2:.4e} m  > 52 um ? {L2 > EOTWASH_SEP}")
print(f"   hbar c/Lambda_3 = {L3:.4e} m  > R_moon ? {L3 > R_MOON}")
print(f"\n{sum(ok_all)}/{len(ok_all)} gates pass")
