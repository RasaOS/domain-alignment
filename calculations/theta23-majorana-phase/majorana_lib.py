"""Shared helpers for theta23-majorana-phase/t2_question.py.

takagi, pdg_params, pdg_U and bmv are the functions gated in majorana_gate.py (run-2026-10-23.txt);
t2_question.py re-runs the GL/HS gate checks on them at start-up so its own capture carries the validation.
refl_rho generalizes the gate's refl_residual (rephasing-minimized distance from mu-tau reflection).
"""
import numpy as np
from scipy.optimize import minimize

S = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex)  # GL Eq.(10)


def takagi(M):
    """GL Eq.(8): U^T M U = diag(m), m >= 0, ascending (non-degenerate masses)."""
    w, V = np.linalg.eigh(M.conj().T @ M)
    d = np.diag(V.T @ M @ V)
    V = V * np.exp(-0.5j * np.angle(d))[None, :]
    return V, np.real(np.diag(V.T @ M @ V))


def pdg_params(U):
    """PDG U = P_l V(th12,th13,th23,delta) diag(1, e^{i a21/2}, e^{i a31/2}); rephasing-invariant extraction."""
    A = np.abs(U)
    s13 = A[0, 2]
    c13 = np.sqrt(1 - s13**2)
    th13 = np.arcsin(s13)
    th12 = np.arctan2(A[0, 1], A[0, 0])
    th23 = np.arctan2(A[1, 2], A[2, 2])
    s12, c12, s23, c23 = np.sin(th12), np.cos(th12), np.sin(th23), np.cos(th23)
    J = np.imag(U[0, 0] * U[1, 1] * np.conj(U[0, 1]) * np.conj(U[1, 0]))
    sd = J / (c12 * s12 * c23 * s23 * c13**2 * s13)
    cd = (A[1, 0] ** 2 - s12**2 * c23**2 - c12**2 * s23**2 * s13**2) / (2 * s12 * c12 * c23 * s23 * s13)
    delta = np.arctan2(sd, cd)
    a21 = 2 * np.angle(U[0, 1] * np.conj(U[0, 0]))
    a31 = 2 * (np.angle(U[0, 2] * np.conj(U[0, 0])) + delta)
    wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
    return dict(th12=th12, th13=th13, th23=th23, delta=delta, a21=wrap(a21), a31=wrap(a31), J=J, sd=sd, cd=cd)


def pdg_U(th12, th13, th23, delta, a21=0.0, a31=0.0):
    """GL Eqs.(16)-(20) with PDG Majorana factor diag(1, e^{i a21/2}, e^{i a31/2})."""
    s12, c12, s13, c13, s23, c23 = np.sin(th12), np.cos(th12), np.sin(th13), np.cos(th13), np.sin(th23), np.cos(th23)
    U23 = np.array([[1, 0, 0], [0, c23, s23], [0, -s23, c23]], dtype=complex)
    U13 = np.array([[c13, 0, s13 * np.exp(-1j * delta)], [0, 1, 0], [-s13 * np.exp(1j * delta), 0, c13]])
    U12 = np.array([[c12, s12, 0], [-s12, c12, 0], [0, 0, 1]], dtype=complex)
    return U23 @ U13 @ U12 @ np.diag([1, np.exp(0.5j * a21), np.exp(0.5j * a31)])


def bmv(a, b, r, s):
    """GL Eq.(3)."""
    return np.array([[a, r, np.conj(r)], [r, s, b], [np.conj(r), b, np.conj(s)]], dtype=complex)


def rephase(M, x):
    D = np.diag(np.exp(1j * np.asarray(x)))
    return D @ M @ D


def odd_part(M):
    """reflection-odd part (M - S M* S)/2; even part is M - odd."""
    return 0.5 * (M - S @ M.conj() @ S)


def refl_rho(M, rng, nstart=24):
    """rho = min over flavour rephasings D of ||odd(D M D)||_F / ||M||_F. Returns (rho, x*, rephased M)."""
    nM = np.linalg.norm(M)

    def f(x):
        return np.linalg.norm(odd_part(rephase(M, x))) ** 2

    best = None
    for _ in range(nstart):
        r = minimize(f, rng.uniform(-np.pi, np.pi, 3), method="BFGS", options=dict(gtol=1e-14))
        if best is None or r.fun < best.fun:
            best = r
    Mp = rephase(M, best.x)
    return np.sqrt(max(best.fun, 0.0)) / nM, best.x, Mp


def odd_fractions(O):
    """Fractions of ||O||_F^2 in the four reflection-odd structures:
    Im m_ee, Im m_mutau, (m_mumu - m_tautau*), (m_emu - m_etau*)."""
    n2 = np.linalg.norm(O) ** 2
    if n2 == 0:
        return np.zeros(4)
    return np.array([abs(O[0, 0]) ** 2, 2 * abs(O[1, 2]) ** 2,
                     abs(O[1, 1]) ** 2 + abs(O[2, 2]) ** 2, 2 * abs(O[0, 1]) ** 2 + 2 * abs(O[0, 2]) ** 2]) / n2
