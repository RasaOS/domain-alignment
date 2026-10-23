#!/usr/bin/env python3
"""
eta-jtau-map.py -- VALIDATOR (crew flavor-obstruction-lab, item #23, challenge item 4): map the T2 tau-Yukawa probe
strength eta onto T1's running integral J_tau, and check that the T2 octant rule sign(eta) sign(Dm2_atm) is the
T1 rule +sign(C) sign(Dm2_atm) at the same point.

Mapping (stated, then checked numerically):
  T1 (theta23-rg-running, Antusch et al. Eq. 3, alpha factored out): kappa(M_Z) = E kappa(M1) E,
     E = diag(e^{-J_e}, e^{-J_mu}, e^{-J_tau}), J_f = int_{ln M_Z}^{ln M1} C y_f^2 dt / 16 pi^2, sign(J_f) = sign(C).
  T2 (theta23-majorana-phase Part 3b, gate B constant-P flow): m -> E m E, E = diag(1, 1, e^{-eta}), seed = the
     high-scale m, result compared with data at the low scale.
  => eta = J_tau, up to J_e/J_tau = (m_e/m_tau)^2 = 7.8e-8 and J_mu/J_tau = (m_mu/m_tau)^2 = 3.5e-3 (dropped in T2).
Checks:
  (1) same point, both seeds: apply T1's E (SM and MSSM tan b = 50 J values from the T1 capture, J_e and J_mu
      included) to T1's mu-tau permutation seed (th13 = 0) and to T2's reflection seed (th13 data, delta = +-90, four
      CP patterns), NO and IO, m_l = 0.01: sign(th23 - 45) vs +sign(C) sign(Dm2_atm).
  (2) the T2 probe with eta = J_tau vs the full E with J_e, J_mu: difference in th23.
  (3) reach: T2 Part 3b rows (parsed from run-2026-10-23-t2.txt): eta needed vs J_tau available. MSSM: eta > 0 and
      eta <= J_tau(tb 50) = 4.5517e-2 (T1 PART 5 range 4.3336e-2 .. 4.8459e-2 also reported); SM: eta < 0, |eta| <= 2.8014e-5.
Inputs: J_tau values from theta23-rg-running/run-2026-10-23.txt (PART 1 lines, PART 5); NuFIT central values as in T2.
Run: files/venv/bin/python calculations/theta23-majorana-phase/eta-jtau-map.py
"""
import os
import re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D2R = np.pi / 180
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


ME, MMU, MTAU = 0.000487, 0.1027, 1.746          # T1 inputs (rg_running.py)
T1CAP = open(os.path.join(HERE, "..", "theta23-rg-running", "run-2026-10-23.txt")).read()
J = {}
for mdl, tb, val in re.findall(r"  (SM|MSSM)(?: tanb=(\d+))?: J_tau = int C ytau\^2 dt/16pi\^2 = ([+-][\d.e+-]+)", T1CAP):
    J[(mdl, int(tb) if tb else None)] = float(val)
p5 = [float(x) for x in re.findall(r"MSSM tb=50\s+\S+(?: \S+)*?\s+J_tau = ([+-][\d.e+-]+)", T1CAP)]
print(f"T1 J_tau (capture): {J}")
print(f"T1 PART 5 MSSM tb=50 J_tau range: {min(p5):.4e} .. {max(p5):.4e}")
check("T1 J values parsed (5 models, PART 5 >= 6)", len(J) == 5 and len(p5) >= 6)
CMODEL = {"SM": -1.5, "MSSM": 1.0}

NUFIT = {"NO IC19": ("NO", 33.68, 8.52, 48.5, 177, 7.49, 2.534), "NO IC24": ("NO", 33.68, 8.56, 43.3, 212, 7.49, 2.513),
         "IO IC19": ("IO", 33.68, 8.58, 48.6, 285, 7.49, -2.510), "IO IC24": ("IO", 33.68, 8.59, 47.9, 274, 7.49, -2.484)}


def masses(order, ml, dm21, dm3l):
    dm21, dm3l = dm21 * 1e-5, dm3l * 1e-3
    if order == "NO":
        return np.array([ml, np.sqrt(ml**2 + dm21), np.sqrt(ml**2 + dm3l)])
    m2 = np.sqrt(ml**2 - dm3l)
    return np.array([np.sqrt(m2**2 - dm21), m2, ml])


def pmns(t12, t13, t23, d, a21=0.0, a31=0.0):
    s12, c12, s13, c13, s23, c23 = np.sin(t12), np.cos(t12), np.sin(t13), np.cos(t13), np.sin(t23), np.cos(t23)
    e = np.exp(1j * d)
    V = np.array([[c12 * c13, s12 * c13, s13 / e],
                  [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
                  [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]])
    return V * np.exp(0.5j * np.array([0, a21, a31]))[None, :]


def th23(M, order):
    w, V = np.linalg.eigh(M.conj().T @ M)
    idx = [0, 1, 2] if order == "NO" else [1, 2, 0]
    A = np.abs(V[:, idx])
    return np.degrees(np.arctan2(A[1, 2], A[2, 2]))


print("\n(1)+(2) same point: m_l = 0.01; E = diag(e^-Je, e^-Jmu, e^-Jtau) with T1's J; rule +sign(C) sign(Dm2_atm)")
allok, maxdiff = True, 0.0
for lab in ("NO IC19", "IO IC19"):
    order, t12, t13, _, _, dm21, dm3l = NUFIT[lab]
    m = masses(order, 0.01, dm21, dm3l)
    sat = 1 if order == "NO" else -1
    for key in (("SM", None), ("MSSM", 50)):
        Jt = J[key]
        E = np.diag(np.exp(-Jt * np.array([ME, MMU, MTAU]) ** 2 / MTAU ** 2))
        Ep = np.diag([1, 1, np.exp(-Jt)])           # T2 probe with eta = J_tau
        rule = int(np.sign(CMODEL[key[0]]) * sat)
        seeds = [("T1 permutation seed", pmns(t12 * D2R, 0.0, 45 * D2R, 0.0, a, b)) for a, b in ((0, 0), (np.pi, 0))]
        seeds += [(f"T2 reflection seed ({a/np.pi:.0f},{b/np.pi:.0f}) d{sd:+d}", pmns(t12 * D2R, t13 * D2R, 45 * D2R, sd * D2R, a, b))
                  for a, b in ((0, 0), (np.pi, 0), (0, np.pi), (np.pi, np.pi)) for sd in (90, -90)]
        for name, U in seeds:
            M0 = U.conj() @ np.diag(m) @ U.conj().T
            d_full = th23(E @ M0 @ E, order) - 45
            d_probe = th23(Ep @ M0 @ Ep, order) - 45
            maxdiff = max(maxdiff, abs(d_full - d_probe) / max(abs(d_full), 1e-300))
            allok &= int(np.sign(d_full)) == rule and int(np.sign(d_probe)) == rule
        print(f"  {lab} {key[0]}{'' if key[1] is None else ' tb=50'} J_tau={Jt:+.4e}: rule {rule:+d}; "
              f"last seed d23 full {d_full:+.6f}, probe(eta=J_tau) {d_probe:+.6f}")
print(f"  max relative |d23(full E) - d23(eta = J_tau only)| = {maxdiff:.2e} (J_mu/J_tau = {(MMU/MTAU)**2:.2e})")
check("T2 rule sign(eta) sign(Dm2_atm) with eta = J_tau equals T1 rule +sign(C) sign(Dm2_atm) at every seed (both seeds)", allok)
check("dropping J_e, J_mu (T2 probe) changes d23 by < 1% relative", maxdiff < 1e-2)

print("\n(3) reach: T2 Part 3b rows, eta needed vs J_tau available")
T2CAP = open(os.path.join(HERE, "run-2026-10-23-t2.txt")).read().splitlines()
rows = []
for ln in T2CAP:
    m_ = re.match(r"\s+(NO|IO) (IC19|IC24)\s+([\d.]+)\s+\((\d),(\d)\)\s+([+-]\d+)\s+([+-]\d)\s+([+-]\d)\s+(\S+)", ln)
    if m_ and not m_.group(9).startswith("none"):
        lab = f"{m_.group(1)} {m_.group(2)}"
        order, *_r, dm21, dm3l = NUFIT[lab]
        Sm = masses(order, float(m_.group(3)), dm21, dm3l).sum()
        rows.append((lab, float(m_.group(3)), float(m_.group(9)), Sm))
print(f"  parsed {len(rows)} rows with a root")
check("96 probe rows parsed", len(rows) == 96)
Jm, Js = J[("MSSM", 50)], J[("SM", None)]
for lab in NUFIT:
    R = [r for r in rows if r[0] == lab]
    Ra = [r for r in R if r[3] <= 0.12 + 1e-9]
    sgn = sorted(set(np.sign([r[2] for r in R])))
    mssm = [r for r in Ra if r[2] > 0 and r[2] <= Jm]
    mssm_hi = [r for r in Ra if r[2] > 0 and r[2] <= max(p5)]
    sm = [r for r in Ra if r[2] < 0 and abs(r[2]) <= abs(Js)]
    etas = [abs(r[2]) for r in Ra]
    print(f"  {lab}: needed eta sign(s) {[int(x) for x in sgn]}; LCDM-allowed rows {len(Ra)}/{len(R)}; |eta| {min(etas):.4f}-{max(etas):.4f};"
          f" reachable MSSM tb50 (eta>0, <= {Jm:.4e}): {len(mssm)}/{len(Ra)} (with PART 5 max {max(p5):.4e}: {len(mssm_hi)});"
          f" SM (eta<0, |eta| <= {abs(Js):.2e}): {len(sm)}/{len(Ra)}; SM shortfall min|eta|/|J_SM| = {min(etas)/abs(Js):.0f}")
print("\n" + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
