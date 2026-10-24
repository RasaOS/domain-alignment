#!/usr/bin/env python3
"""
validate-t3-jarlskog.py -- VALIDATOR (crew flavor-obstruction-lab, item #28, adversary-3 T3 challenge items 1-3):
numerical checks of three algebraic statements before they go into the record.
  (1) column-orthogonality identity (real U): r*_23 = -U_mu2 U_mu3/(U_tau2 U_tau3) = 1 + U_e2 U_e3/(U_tau2 U_tau3);
  (2) the delta 0/180 near-mirror: mu <-> tau sends r -> 1/r; r*(delta=180) vs 1/r*(delta=0) at the data theta23,
      and exactly at theta23 = 45 deg;
  (3) CP-odd closure (Jarlskog, PRL 55 (1985) 1039; formula as quoted by adversary-3):
      det[Phi, H_nu] = 2i J (n_mu - n_e)(n_tau - n_mu)(n_tau - n_e)(m2^2 - m1^2)(m3^2 - m2^2)(m3^2 - m1^2),
      Phi = diag(n_e, n_mu, n_tau), H_nu = U diag(m^2) U^dag, J = Im(U_e1 U_mu2 U_e2* U_mu1*) (PDG: c12 s12 c23 s23 c13^2 s13 sin d).
      Checked at the NuFIT data points (data delta) and 2000 random (angles, delta, masses, labels); the ratio
      det / formula is reported, and any sign/factor correction is stated.
Run: files/venv/bin/python calculations/theta23-harmonic-label/validate-t3-jarlskog.py
"""
import numpy as np

D2R = np.pi / 180
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"  {label} -> {'PASS' if cond else 'FAIL'}")


def pdg(t12, t13, t23, d):
    s12, c12, s13, c13, s23, c23 = np.sin(t12), np.cos(t12), np.sin(t13), np.cos(t13), np.sin(t23), np.cos(t23)
    e = np.exp(1j * d)
    return np.array([[c12 * c13, s12 * c13, s13 / e],
                     [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e, s23 * c13],
                     [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e, c23 * c13]])


NUFIT = [("NO IC19", 33.68, 8.52, 48.5, 177, "NO", 7.49e-5, 2.534e-3), ("NO IC24", 33.68, 8.56, 43.3, 212, "NO", 7.49e-5, 2.513e-3),
         ("IO IC19", 33.68, 8.58, 48.6, 285, "IO", 7.49e-5, -2.510e-3), ("IO IC24", 33.68, 8.59, 47.9, 274, "IO", 7.49e-5, -2.484e-3)]

print("(1) r*_23 = 1 + U_e2 U_e3/(U_tau2 U_tau3), real U (delta 0, 180)")
w1 = 0.0
rng = np.random.default_rng(13)
pts = [(np.radians(a), np.radians(b), np.radians(c), np.radians(d)) for _, a, b, c, _, *_r in NUFIT for d in (0, 180)]
pts += [(rng.uniform(0, np.pi / 2), rng.uniform(0, np.pi / 2), rng.uniform(0.05, np.pi / 2 - 0.05), rng.choice([0, np.pi])) for _ in range(2000)]
for p in pts:
    U = pdg(*p).real
    lhs = -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]); rhs = 1 + U[0, 1] * U[0, 2] / (U[2, 1] * U[2, 2])
    w1 = max(w1, abs(lhs - rhs) / max(1, abs(lhs)))
print(f"  max relative |lhs - rhs| over 8 data cells + 2000 random real U: {w1:.1e}")
check("(1) identity exact (tol 1e-12)", w1 < 1e-12)

print("\n(2) mu <-> tau mirror: r*(180) vs 1/r*(0)")
for lab, t12, t13, t23, *_ in NUFIT:
    r0 = (lambda U: -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]))(pdg(t12 * D2R, t13 * D2R, t23 * D2R, 0).real)
    r1 = (lambda U: -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]))(pdg(t12 * D2R, t13 * D2R, t23 * D2R, np.pi).real)
    r0m = (lambda U: -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]))(pdg(t12 * D2R, t13 * D2R, (90 - t23) * D2R, 0).real)
    print(f"  {lab}: r*(180) = {r1:.6f}, 1/r*(0) = {1/r0:.6f} (diff {r1 - 1/r0:+.2e}); exact mirror 1/r*(0; 90 - th23) = {1/r0m:.6f} (diff {r1 - 1/r0m:+.1e})")
w2 = max(abs((lambda U: -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]))(pdg(t12 * D2R, t13 * D2R, 45 * D2R, np.pi).real) *
             (lambda U: -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]))(pdg(t12 * D2R, t13 * D2R, 45 * D2R, 0).real) - 1) for _, t12, t13, *_ in NUFIT)
print(f"  at theta23 = 45: max |r*(180) r*(0) - 1| = {w2:.1e}")
check("(2) mirror exact at theta23 = 45 and under theta23 -> 90 - theta23 (tol 1e-12)",
      w2 < 1e-12 and all(abs((lambda U: -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]))(pdg(a * D2R, b * D2R, c * D2R, np.pi).real) *
                             (lambda U: -U[1, 1] * U[1, 2] / (U[2, 1] * U[2, 2]))(pdg(a * D2R, b * D2R, (90 - c) * D2R, 0).real) - 1) < 1e-12
                         for _, a, b, c, *_r in NUFIT))

print("\n(3) det[Phi, H_nu] vs 2i J (n_mu-n_e)(n_tau-n_mu)(n_tau-n_e)(m2^2-m1^2)(m3^2-m2^2)(m3^2-m1^2)")


def both(U, m2, n):
    Phi = np.diag(n).astype(complex)
    H = U @ np.diag(m2) @ U.conj().T
    det = np.linalg.det(Phi @ H - H @ Phi)
    J = np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0]))
    f = 2j * J * (n[1] - n[0]) * (n[2] - n[1]) * (n[2] - n[0]) * (m2[1] - m2[0]) * (m2[2] - m2[1]) * (m2[2] - m2[0])
    return det, f, J


ratios = []
for lab, t12, t13, t23, dl, order, dm21, dm3l in NUFIT:
    U = pdg(t12 * D2R, t13 * D2R, t23 * D2R, dl * D2R)
    ml = 0.01
    if order == "NO":
        m2 = np.array([ml**2, ml**2 + dm21, ml**2 + dm3l])
    else:
        m2b = ml**2 - dm3l; m2 = np.array([m2b - dm21, m2b, ml**2])
    for n in ((0, 1, 2), (0, 49, 40), (3, 7, 5)):
        det, f, J = both(U, m2, np.array(n, float))
        Jpdg = np.cos(t12*D2R)*np.sin(t12*D2R)*np.cos(t23*D2R)*np.sin(t23*D2R)*np.cos(t13*D2R)**2*np.sin(t13*D2R)*np.sin(dl*D2R)
        ratios.append(det / f)
        if n == (0, 1, 2):
            print(f"  {lab} (delta {dl}, m_l 0.01): J = {J:+.6e} (PDG closed form {Jpdg:+.6e}); det = {det:.6e}; formula = {f:.6e}; det/formula = {det/f:.12f}")
for _ in range(2000):
    U = pdg(*rng.uniform(0, np.pi / 2, 3), rng.uniform(0, 2 * np.pi))
    m2 = np.sort(rng.uniform(0, 3e-3, 3)) if rng.uniform() < 0.5 else rng.uniform(0, 3e-3, 3)
    n = rng.integers(-60, 61, 3).astype(float)
    det, f, J = both(U, m2, n)
    if abs(f) > 1e-30:
        ratios.append(det / f)
ratios = np.array(ratios)
print(f"  det/formula over 12 data cases + random points: real part {ratios.real.min():.12f} .. {ratios.real.max():.12f},"
      f" max |imag| {np.abs(ratios.imag).max():.1e}")
sign = np.sign(np.median(ratios.real))
check(f"(3) det[Phi, H_nu] = {'+' if sign > 0 else '-'}2i J (n_mu-n_e)(n_tau-n_mu)(n_tau-n_e) Dm21 Dm32 Dm31, to 1e-9 relative",
      np.max(np.abs(ratios - sign)) < 1e-9)
if sign < 0:
    print("  CORRECTION: the quoted formula has the opposite sign in this convention; the identity holds with -2i J.")
print("  consequence: the labels enter only through the Vandermonde factor (n_mu-n_e)(n_tau-n_mu)(n_tau-n_e); the CP-odd")
print("  invariant is J times label- and mass-differences, so labels rescale it and cannot orient through it.")
print("\n" + ("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED"))
