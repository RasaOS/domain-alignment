#!/usr/bin/env python3
"""
validate-t4.py -- VALIDATOR (crew flavor-obstruction-lab, item #33): the T4 gate (#31, fourth_direction_gate.py) and
T4 PART A (#32, t4_question.py: A1-A3, C1-C3, C5, the closed forms of the plan's 'T4 amendments') reproduced by an
independent route.  Scope per the lead's note: PART A only; PART B and C4 are not run.  The PART B null REGION is
checked against the stated literature inputs.  No calculator code is imported.

Own route:
  * EXACT layer: every identity is checked in exact rational arithmetic (python fractions; sympy is not installed
    in the crew venv).  Rotations use Pythagorean-rational cos/sin, c = (1-u^2)/(1+u^2), s = 2u/(1+u^2), and phases
    use Gaussian rationals e^{i phi} = ((1-v^2) + 2iv)/(1+v^2), so the matrices are exactly unitary and an identity
    holds iff the residual is exactly 0.  Polynomial identities are tested at 12 random rational points each.
  * FLOAT layer: own 4x4 builder from |U_a4|^2 and signs; own sampler (seed 33); 200000 draws for the x-leverage.
  * Closed forms used (derived here):
      Tr(H_e(4) H_nu(t)) = K0 + (d/2)(-D cos 2t + 2 h23 sin 2t) = K0 - (d/2) Amp cos 2(t + psi0),
        Amp cos 2psi0 = D, Amp sin 2psi0 = 2 h23   [nu2(t) = c nu2 - s nu3, nu3(t) = s nu2 + c nu3];
      the x-slope condition for psi0 const, h0_23 (s2^2 - s3^2) - D0 s2 s3 = 0, is identically minus the
        eigenvector condition of s for h0 (so "s = 0 or s an eigenvector of h0" is exactly the condition);
      dpsi0/dx = [D * 2 s2 s3 - 2 h23 (s2^2 - s3^2)] / [2 (D^2 + 4 h23^2)] at fixed s.
Tolerances (fixed before the run): exact checks must give exactly 0 (or exact inequality); float identity checks
1e-12; x-leverage quantiles vs the capture: median 0.3 deg, 90% 0.6 deg (MC: capture used 2000 draws); finite-dm SBL
deviation within a factor 2 of the capture (max over random draws).
Run: files/venv/bin/python calculations/theta23-fourth-direction/validate-t4.py
"""
import random
import sys
import time
from fractions import Fraction as Fr

import numpy as np
import scipy

T0 = time.time()
FAILS = []


def check(label, cond, detail=""):
    if not cond:
        FAILS.append(label)
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}" + (f": {detail}" if detail else ""))


print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__} | exact layer: fractions")
random.seed(33)


# ============================================================================== exact Gaussian rationals
class G:
    __slots__ = ("r", "i")

    def __init__(self, r, i=0):
        self.r, self.i = Fr(r), Fr(i)

    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r - o.r, s.i - o.i)
    def __rsub__(s, o): return G(o) - s
    def __neg__(s): return G(-s.r, -s.i)
    def __mul__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    __rmul__ = __mul__
    def conj(s): return G(s.r, -s.i)
    def abs2(s): return s.r * s.r + s.i * s.i
    def iszero(s): return s.r == 0 and s.i == 0


def mat(n, f=lambda i, j: 0):
    return [[G(f(i, j)) if not isinstance(f(i, j), G) else f(i, j) for j in range(n)] for i in range(n)]


def mm(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum((A[i][k] * B[k][j] for k in range(m)), G(0)) for j in range(p)] for i in range(n)]


def dag(A):
    return [[A[j][i].conj() for j in range(len(A))] for i in range(len(A[0]))]


def allzero(A):
    return all(x.iszero() for row in A for x in row)


def rq():                      # random rational in (-2, 2) with small denominators
    return Fr(random.randint(-199, 199), random.randint(1, 97))


def cs(u):
    u = Fr(u); return (1 - u * u) / (1 + u * u), 2 * u / (1 + u * u)


def phase(v):
    v = Fr(v); return G((1 - v * v) / (1 + v * v), 2 * v / (1 + v * v))


def Rot(i, j, c, s, ph=None, n=4):
    """gate convention: m[i,i] = m[j,j] = c, m[i,j] = s e^{-i ph}, m[j,i] = -s e^{i ph}."""
    ph = ph if ph is not None else G(1)
    M = mat(n, lambda a, b: 1 if a == b else 0)
    M[i][i] = G(c); M[j][j] = G(c); M[i][j] = G(s) * ph.conj(); M[j][i] = -(G(s) * ph)
    return M


def U4x(a, ph):
    """a = six (c, s) pairs for 12,13,23,14,24,34; ph = phases (d13, d14, d24) as unit Gaussian rationals."""
    (c12, s12), (c13, s13), (c23, s23), (c14, s14), (c24, s24), (c34, s34) = a
    M = Rot(2, 3, c34, s34)
    for f in (Rot(1, 3, c24, s24, ph[2]), Rot(0, 3, c14, s14, ph[1]), Rot(1, 2, c23, s23), Rot(0, 2, c13, s13, ph[0]),
              Rot(0, 1, c12, s12)):
        M = mm(M, f)
    return M


def pmns3(a, e):
    """standard PDG 3x3 closed form, delta via e = e^{i delta} (own transcription)."""
    (c12, s12), (c13, s13), (c23, s23) = a[:3]
    ec = e.conj()
    return [[G(c12 * c13), G(s12 * c13), G(s13) * ec],
            [G(-s12 * c23) - G(c12 * s23 * s13) * e, G(c12 * c23) - G(s12 * s23 * s13) * e, G(s23 * c13)],
            [G(s12 * s23) - G(c12 * c23 * s13) * e, G(-c12 * s23) - G(s12 * c23 * s13) * e, G(c23 * c13)]]


I4 = mat(4, lambda a, b: 1 if a == b else 0)
NPT = 12

# ============================================================================== GATE (#31), exact
print("\nGATE (#31)  exact rational checks at 12 random points (complex phases d13, d14, d24)")
ok = dict(unit=True, col4=True, red=True, NN=True, NdN=True, tr=True, sbl=True, ctrl=True)
for _ in range(NPT):
    a = [cs(rq()) for _ in range(6)]
    ph = [phase(rq()) for _ in range(3)]
    U = U4x(a, ph)
    Ud = dag(U)
    ok["unit"] &= allzero([[mm(U, Ud)[i][j] - I4[i][j] for j in range(4)] for i in range(4)]) and \
        allzero([[mm(Ud, U)[i][j] - I4[i][j] for j in range(4)] for i in range(4)])
    (c14, s14), (c24, s24), (c34, s34) = a[3], a[4], a[5]
    target = [s14 ** 2, c14 ** 2 * s24 ** 2, c14 ** 2 * c24 ** 2 * s34 ** 2, c14 ** 2 * c24 ** 2 * c34 ** 2]
    ok["col4"] &= all(U[k][3].abs2() == target[k] for k in range(4)) and sum(target) == 1
    # reduction: theta_i4 = 0 gives PMNS (+) 1
    a0 = a[:3] + [(Fr(1), Fr(0))] * 3
    U0 = U4x(a0, ph)
    P3 = pmns3(a0, ph[0])
    ok["red"] &= all((U0[i][j] - P3[i][j]).iszero() for i in range(3) for j in range(3)) and (U0[3][3] - 1).iszero() and \
        all(U0[3][j].iszero() and U0[j][3].iszero() for j in range(3))
    N = [row[:3] for row in U[:3]]
    u4 = [U[k][3] for k in range(3)]
    NNd = mm(N, dag(N))
    ok["NN"] &= all((NNd[i][j] - (1 if i == j else 0) + u4[i] * u4[j].conj()).iszero() for i in range(3) for j in range(3))
    NdN = mm(dag(N), N)
    sv = [U[3][j].conj() for j in range(3)]
    ok["NdN"] &= all((NdN[i][j] - (1 if i == j else 0) + sv[i] * sv[j].conj()).iszero() for i in range(3) for j in range(3))
    ok["tr"] &= (sum((NNd[i][i] for i in range(3)), G(0)) - 3 + sum(x.abs2() for x in u4)).iszero()
    ok["ctrl"] &= not all((NNd[i][j] - (1 if i == j else 0)).iszero() for i in range(3) for j in range(3))
    # SBL: dm21 = dm31 = 0 -> phases of nu1..3 equal (take 1), nu4 phase w = e^{-i phi4}
    w = phase(rq())
    A = sum((U[1][i].conj() * U[0][i] for i in range(3)), G(0)) + U[1][3].conj() * U[0][3] * w
    sin2half = (1 - w.r) / 2                       # sin^2(phi4/2) = (1 - cos phi4)/2
    ok["sbl"] &= A.abs2() == 4 * U[0][3].abs2() * U[1][3].abs2() * sin2half
check("(i) U U^dag = U^dag U = 1 exactly", ok["unit"])
check("(i) |U_a4|^2 = (s14^2, c14^2 s24^2, c14^2 c24^2 s34^2, c14^2 c24^2 c34^2) exactly, closure sum = 1", ok["col4"])
check("(i) theta14 = theta24 = theta34 = 0 gives PDG PMNS (+) 1 exactly (own closed form, delta = d13)", ok["red"])
check("(ii) N N^dag = 1 - |u4><u4| exactly", ok["NN"])
check("(ii) N^dag N = 1 - |s><s|, s = U[3,:3]^* exactly", ok["NdN"])
check("(ii) Tr N N^dag = 3 - sum_a |U_a4|^2 exactly; control N N^dag != 1 at every point", ok["tr"] and ok["ctrl"])
check("(iii) dm21 = dm31 = 0: |A(mu->e)|^2 = 4|U_e4|^2|U_mu4|^2 sin^2(phi4/2) exactly", ok["sbl"])

# ---- gate (iii) finite dm, float, own builder and own draws (same spec: active U(0,pi/2), sterile U(0,0.4), phases)
KM = 1.26693


def rotf(i, j, t, p=0.0, n=4):
    M = np.eye(n, dtype=complex); c, s = np.cos(t), np.sin(t)
    M[i, i] = M[j, j] = c; M[i, j] = s * np.exp(-1j * p); M[j, i] = -s * np.exp(1j * p)
    return M


def U4f(t, p):
    return (rotf(2, 3, t[5]) @ rotf(1, 3, t[4], p[2]) @ rotf(0, 3, t[3], p[1]) @ rotf(1, 2, t[2]) @ rotf(0, 2, t[1], p[0])
            @ rotf(0, 1, t[0]))


rngf = np.random.default_rng(33)
dm = np.array([0.0, 7.4e-5, 2.5e-3, 1.0])
devs = {}
for LEmax in (0.2, 0.5, 1.0, 2.0):
    g = np.linspace(0, LEmax, 401); worst = 0.0
    r2 = np.random.default_rng(331)
    for _ in range(300):
        t = np.concatenate([r2.uniform(0, np.pi / 2, 3), r2.uniform(0, 0.4, 3)]); p = r2.uniform(0, 2 * np.pi, 3)
        U = U4f(t, p)
        A = (np.conj(U[1, :])[None, :] * U[0, :][None, :] * np.exp(-1j * 2 * KM * dm[None, :] * g[:, None])).sum(1)
        Ps = 4 * abs(U[0, 3]) ** 2 * abs(U[1, 3]) ** 2 * np.sin(KM * dm[3] * g) ** 2
        worst = max(worst, np.abs(np.abs(A) ** 2 - Ps).max())
    devs[LEmax] = worst
cap_dev = {0.2: 4.925e-05, 0.5: 3.224e-04, 1.0: 1.070e-03, 2.0: 1.337e-03}
print("  (iii) finite dm21 = 7.4e-5, dm31 = 2.5e-3, dm41 = 1 eV^2, 300 own draws: max |P_full - P_SBL| "
      + ", ".join(f"L/E <= {k}: {v:.3e} (capture {cap_dev[k]:.3e})" for k, v in devs.items()))
check("(iii) finite-dm deviations within a factor 2 of the capture at every L/E", all(0.5 <= devs[k] / cap_dev[k] <= 2 for k in devs))

# ============================================================================== PART A, exact (real case)
print("\nPART A (#32)  exact rational checks, real case (delta13 in {0, 180} = sign of s13), 12 points each")
ME2 = [Fr(0.51099895) ** 2 / Fr(1776.86) ** 2, Fr(105.6583755) ** 2 / Fr(1776.86) ** 2, Fr(1)]   # units of m_tau^2


def realU(sg13=1, sterile=True):
    a = [cs(rq()) for _ in range(6)]
    a[1] = (a[1][0], sg13 * a[1][1])
    if not sterile:
        a[3] = a[4] = a[5] = (Fr(1), Fr(0))
    U = U4x(a, [G(1)] * 3)
    return [[x.r for x in row] for row in U]          # real


def col(U, k): return [U[i][k] for i in range(4)]
def dot(x, y): return sum((p * q for p, q in zip(x, y)), Fr(0))
def outer(x, y): return [[p * q for q in y] for p in x]
def madd(*Ms): return [[sum(M[i][j] for M in Ms) for j in range(len(Ms[0][0]))] for i in range(len(Ms[0]))]
def msc(c, M): return [[c * x for x in row] for row in M]
def mmr(A, B): return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


okA = dict(A1=True, A2c=True, A2s=True, A2lab=True, C1=True, Dlin=True, eig=True, s0=True, gen=True, C2=True, C3=True)
lab_examples = []
for k_ in range(NPT):
    U = realU(sg13=1 if k_ % 2 == 0 else -1)
    v1, v2, v3, v4 = (col(U, k) for k in range(4))
    PE = madd(outer(v2, v2), outer(v3, v3))
    okA["A1"] &= all(x == 0 for row in mmr(mmr(PE, outer(v4, v4)), PE) for x in row)
    # A2: rotate columns 2-3 by (c, s)
    c, s = cs(rq())
    w2 = [c * p - s * q for p, q in zip(v2, v3)]; w3 = [s * p + c * q for p, q in zip(v2, v3)]
    okA["A2c"] &= True                                   # columns 1 and 4 are untouched by construction; check the
    Ur = [[v1[i], w2[i], w3[i], v4[i]] for i in range(4)]  # rotated matrix is still orthogonal and keeps them
    okA["A2c"] &= all(dot(col(Ur, p), col(Ur, q)) == (1 if p == q else 0) for p in range(4) for q in range(4))
    okA["A2s"] &= (w2[3] == c * U[3][1] - s * U[3][2]) and (w3[3] == s * U[3][1] + c * U[3][2])
    tl0, tl1 = (U[1][2] / U[2][2]) ** 2, (w3[1] / w3[2]) ** 2      # tan^2 of label theta23 = (N_mu3 / N_tau3)^2
    okA["A2lab"] &= tl0 != tl1
    if k_ == 0:
        lab_examples.append((float(tl0) ** 0.5, float(tl1) ** 0.5))
    # A3 / C1: H_e(4) = diag(ME2, x), H_nu(t) as in the record, exact at 5 rational t
    x = abs(rq()); He = [[(ME2 + [x])[i] if i == j else Fr(0) for j in range(4)] for i in range(4)]
    M1, MB, d, m4 = rq(), rq(), rq(), rq()
    h = lambda p, q: dot(p, [He[i][i] * q[i] for i in range(4)])
    D, h23 = h(v2, v2) - h(v3, v3), h(v2, v3)
    K0 = M1 * h(v1, v1) + MB * (h(v2, v2) + h(v3, v3)) + m4 * h(v4, v4)
    for _ in range(5):
        ct, st = cs(rq())
        n2 = [ct * p - st * q for p, q in zip(v2, v3)]; n3 = [st * p + ct * q for p, q in zip(v2, v3)]
        Hn = madd(msc(M1, outer(v1, v1)), msc(MB, madd(outer(n2, n2), outer(n3, n3))),
                  msc(d / 2, madd(outer(n3, n3), msc(-1, outer(n2, n2)))), msc(m4, outer(v4, v4)))
        F = sum(He[i][i] * Hn[i][i] for i in range(4))
        c2, s2 = ct * ct - st * st, 2 * st * ct
        okA["C1"] &= F == K0 + d / 2 * (-D * c2 + 2 * h23 * s2)
    # D(x), h23(x) linear in x with slopes (s2^2 - s3^2, s2 s3)
    S2, S3 = U[3][1], U[3][2]
    He0 = [[(ME2 + [Fr(0)])[i] if i == j else Fr(0) for j in range(4)] for i in range(4)]
    h0 = lambda p, q: dot(p, [He0[i][i] * q[i] for i in range(4)])
    D0, h023 = h0(v2, v2) - h0(v3, v3), h0(v2, v3)
    okA["Dlin"] &= D == D0 + x * (S2 ** 2 - S3 ** 2) and h23 == h023 + x * S2 * S3
    # x-slope condition (psi0 const in x) == minus the eigenvector condition of s for h0 (identity)
    cond_x = h023 * (S2 ** 2 - S3 ** 2) - D0 * S2 * S3
    H22, H33 = h0(v2, v2), h0(v3, v3)
    cond_eig = (H22 * S2 + h023 * S3) * S3 - (h023 * S2 + H33 * S3) * S2      # (h0 s) x s = 0
    okA["eig"] &= cond_x == -cond_eig
    okA["gen"] &= cond_x != 0                              # generic draw: psi0 moves with x
    # C2: words in P1, P4 sandwiched by P_E are c0 P_E (n = 3..6)
    P1, P4 = outer(v1, v1), outer(v4, v4)
    for n in range(3, 7):
        c0 = rq()
        poly = msc(c0, [[Fr(int(i == j)) for j in range(4)] for i in range(4)])
        for _ in range(n):                       # n non-empty words of length 1..n in P1, P4
            word = random.choice([P1, P4])
            for _ in range(random.randint(0, n - 1)):
                word = mmr(word, random.choice([P1, P4]))
            poly = madd(poly, msc(rq(), word))
        okA["C2"] &= mmr(mmr(PE, poly), PE) == msc(c0, PE)
    # C3: N -> N diag(1, R, 1): active columns 1, 4 kept; active projector onto span(n2, n3) kept
    def aproj(a2, a3):
        g11, g12, g22 = dot(a2, a2), dot(a2, a3), dot(a3, a3); det = g11 * g22 - g12 * g12
        inv = [[g22 / det, -g12 / det], [-g12 / det, g11 / det]]
        B = [[a2[i], a3[i]] for i in range(3)]
        return mmr(mmr(B, inv), [[B[j][0] for j in range(3)], [B[j][1] for j in range(3)]])
    okA["C3"] &= aproj(v2[:3], v3[:3]) == aproj(w2[:3], w3[:3])
# s = 0: no sterile mixing -> psi0 x-independent (D and h23 do not depend on x)
for _ in range(NPT):
    U = realU(sterile=False)
    okA["s0"] &= U[3][1] == 0 and U[3][2] == 0
check("A1  P_E Q4 P_E = 0 exactly (Q4 = |nu4><nu4|)", okA["A1"])
check("A2  rotating columns 2-3 keeps U orthogonal with columns 1 and 4 unchanged", okA["A2c"])
check("A2  (U_s2, U_s3) rotates by R(t) exactly", okA["A2s"])
check("A2  label-level |N_mu3/N_tau3| changes under the rotation (exact inequality, 12 of 12)", okA["A2lab"],
      f"example |N_mu3/N_tau3| (random rational frame, not data): {lab_examples[0][0]:.6f} -> {lab_examples[0][1]:.6f}")
check("A3/C1  Tr(H_e(4) H_nu(t)) = K0 + (d/2)(-D cos 2t + 2 h23 sin 2t) exactly (single cos 2(t + psi0), no cos 4t)", okA["C1"])
check("A3  D = D0 + x(s2^2 - s3^2), h23 = h0_23 + x s2 s3 exactly", okA["Dlin"])
check("A3  x-slope condition for psi0 = - (eigenvector condition of s for h0), identically", okA["eig"])
check("A3  s = 0 when theta14 = theta24 = theta34 = 0 (psi0 then x-independent)", okA["s0"])
check("A3  generic s: x-slope condition != 0 (psi0 moves with x) at 12 of 12 points", okA["gen"])
check("C2  P_E p(P_1, P_4) P_E proportional to P_E, n = 3..6", okA["C2"])
check("C3  active projector onto span(n2, n3) unchanged by N -> N diag(1, R, 1) exactly", okA["C3"])

# ============================================================================== PART A, float: x-leverage, C5, null region
print("\nPART A (#32)  float: x-leverage over the PrGlo17 box, the pre-registered x range, C5, null-region check")
NUFIT = [("NO IC19", 33.68, 8.52, 48.5), ("NO IC24", 33.68, 8.56, 43.3), ("IO IC19", 33.68, 8.58, 48.6), ("IO IC24", 33.68, 8.59, 47.9)]
BOX = [(0.011, 0.032), (0.0016, 0.0051), (0.0, 0.071)]
LIT = {"|U_e4|^2": (0.011, 0.032), "|U_mu4|^2": (0.0016, 0.0051), "|U_tau4|^2": (0.0, 0.071)}   # PrGlo17 3sigma, record table
D2R = np.pi / 180
me2 = np.array([0.51099895 ** 2, 105.6583755 ** 2, 1776.86 ** 2]) / 1776.86 ** 2


def build_box(t12, t13, t23, sg13, ae, am, at, sg):
    """own builder: sterile sines from the box moduli and signs; batched real U (n,4,4)."""
    n = len(ae)
    s14 = sg[:, 0] * np.sqrt(ae); c14 = np.sqrt(1 - ae)
    s24 = sg[:, 1] * np.sqrt(am / (1 - ae)); c24 = np.sqrt(1 - s24 ** 2)
    s34 = sg[:, 2] * np.sqrt(at / ((1 - ae) * (1 - s24 ** 2))); c34 = np.sqrt(1 - s34 ** 2)
    def R(i, j, c, s):
        M = np.tile(np.eye(4), (n, 1, 1)); M[:, i, i] = c; M[:, j, j] = c; M[:, i, j] = s; M[:, j, i] = -s; return M
    one = np.ones(n)
    act = R(1, 2, np.cos(t23 * D2R) * one, np.sin(t23 * D2R) * one) @ R(0, 2, np.cos(t13 * D2R) * one, sg13 * np.sin(t13 * D2R) * one) \
        @ R(0, 1, np.cos(t12 * D2R) * one, np.sin(t12 * D2R) * one)
    return R(2, 3, c34, s34) @ R(1, 3, c24, s24) @ R(0, 3, c14, s14) @ act


rng = np.random.default_rng(33)
NB = 200000
ae, am, at = (rng.uniform(*BOX[k], NB) for k in range(3))
sg = rng.choice([-1.0, 1.0], size=(NB, 3))
U = build_box(33.68, 8.52, 48.5, 1, ae, am, at, sg)
orth = np.abs(np.einsum("nij,nik->njk", U, U) - np.eye(4)).max()
mods = U[:, :3, 3] ** 2
dmod = max(np.abs(mods[:, 0] - ae).max(), np.abs(mods[:, 1] - am).max(), np.abs(mods[:, 2] - at).max())
print(f"  own builder over the box: orthogonality {orth:.1e}; |U_a4|^2 reproduces the sampled moduli to {dmod:.1e}")
print("  null region vs the stated literature inputs (record table, PrGlo17 3 sigma): "
      + "; ".join(f"{k} sampled [{mods[:, i].min():.5f}, {mods[:, i].max():.5f}] vs input {LIT[k]}" for i, k in enumerate(LIT)))
check("null region = the PrGlo17 3-sigma box of the record's literature table (sampled moduli inside, edges reached to 1e-4)",
      all(LIT[k][0] - 1e-12 <= mods[:, i].min() <= LIT[k][0] + 1e-4 and LIT[k][1] - 1e-4 <= mods[:, i].max() <= LIT[k][1] + 1e-12
          for i, k in enumerate(LIT)) and orth < 1e-12 and dmod < 1e-12)


def psi0(U, x):
    v2, v3 = U[:, :, 1], U[:, :, 2]
    w = np.concatenate([me2, [x]])
    h22, h33, h23 = (v2 * w * v2).sum(1), (v3 * w * v3).sum(1), (v2 * w * v3).sum(1)
    return 0.5 * np.arctan2(2 * h23, h22 - h33), h22 - h33, h23


p0, D0f, h0f = psi0(U, 0.0)
p10, _, _ = psi0(U, 10.0)
dlt = (p10 - p0) / D2R
dlt = (dlt + 90) % 180 - 90                                    # psi0 is defined mod 180 deg
lev = np.abs(dlt)
lev_raw = np.abs(p10 - p0) / D2R
q = np.percentile(lev, [50, 90]); mx = lev.max()
print(f"  x-leverage |psi0(x = 10 m_tau^2) - psi0(0)|, NO IC19 delta 0, {NB} draws: median {q[0]:.3f} deg, 90% {q[1]:.3f}, max {mx:.3f}"
      f" (capture, 2000 draws: 4.109 / 12.98 / 16.31); unfolded difference max {lev_raw.max():.3f}")
sub = lev[: (NB // 2000) * 2000].reshape(-1, 2000)
smed, s90 = np.median(sub, axis=1), np.percentile(sub, 90, axis=1)
print(f"  MC spread of a 2000-draw estimate ({len(sub)} disjoint subsamples): median 5-95% [{np.percentile(smed, 5):.3f}, {np.percentile(smed, 95):.3f}],"
      f" 90%-quantile 5-95% [{np.percentile(s90, 5):.3f}, {np.percentile(s90, 95):.3f}]; capture inside: "
      f"{np.percentile(smed, 5) <= 4.109 <= np.percentile(smed, 95)} / {np.percentile(s90, 5) <= 12.98 <= np.percentile(s90, 95)}")
check("x-leverage median within 0.3 deg and 90% within 0.6 deg of the capture", abs(q[0] - 4.109) < 0.3 and abs(q[1] - 12.98) < 0.6)
# pre-registered x range [0, 5] eV^2 (the record scanned x in units of m_tau^2 instead)
S2, S3 = U[:, 3, 1], U[:, 3, 2]
dpdx = (D0f * 2 * S2 * S3 - 2 * h0f * (S2 ** 2 - S3 ** 2)) / (2 * (D0f ** 2 + 4 * h0f ** 2))   # per m_tau^2
fd = (psi0(U[:2000], 1e-4)[0] - p0[:2000]) / 1e-4
print(f"  dpsi0/dx closed form vs finite difference (x = 1e-4 m_tau^2, 2000 draws): max |diff| {np.abs(dpdx[:2000] - fd).max():.1e} per m_tau^2")
check("dpsi0/dx closed form = finite difference (1e-6 per m_tau^2)", np.abs(dpdx[:2000] - fd).max() < 1e-6)
MTAU2_EV2 = (1776.86e6) ** 2
sh5 = np.abs(dpdx) * 5.0 / MTAU2_EV2 / D2R
print(f"  pre-registered range x in [0, 5] eV^2: |psi0(5 eV^2) - psi0(0)| = |dpsi0/dx| * 5 eV^2 / m_tau^2: median {np.median(sh5):.2e} deg,"
      f" max {sh5.max():.2e} deg (m_tau^2 = {MTAU2_EV2:.4e} eV^2); x needed for a 1 deg median shift ~ {1 / np.median(np.abs(dpdx) * D2R ** -1):.3f} m_tau^2 (linear order)")
# C5: random real-symmetric and complex-Hermitian eta compress non-scalar with their own frame
B = U[:5000, :, 1:3]
Z = rng.normal(size=(5000, 4, 4)) + 1j * rng.normal(size=(5000, 4, 4)); eta = (Z + np.conj(np.transpose(Z, (0, 2, 1)))) / 2
he = np.einsum("nia,nij,njb->nab", B, eta, B)
Dh = (he[:, 0, 0] - he[:, 1, 1]).real; off = he[:, 0, 1]
nons = np.abs(Dh) + np.abs(off)
ang = 0.5 * np.degrees(np.arctan2(2 * np.abs(off), Dh))       # eigenframe angle of |h| from the (nu2, nu3) frame
print(f"  C5: 5000 complex-Hermitian eta: min (|D| + |h23|) = {nons.min():.3f} (non-scalar in every draw); eigenframe angle quantiles"
      f" 5/50/95% = {np.round(np.percentile(ang, [5, 50, 95]), 2)} deg (not pinned to the (nu2, nu3) frame)")
check("C5: every random eta compresses to a non-scalar 2x2 on E, frame angle spread > 30 deg", nons.min() > 0 and np.percentile(ang, 95) - np.percentile(ang, 5) > 30)

print("\n" + ("ALL CHECKS PASSED" if not FAILS else f"SOME CHECKS FAILED: {FAILS}") + f"  [{time.time() - T0:.0f} s]")
sys.exit(0 if not FAILS else 1)
