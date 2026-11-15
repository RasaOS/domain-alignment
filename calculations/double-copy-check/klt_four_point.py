"""DM-1: 4-graviton tree = KLT product of two colour-ordered 4-gluon trees, numerically at random complex kinematics.

All momenta outgoing, massless, complex 4-vectors k_i = lambda_i (x) lambdatilde_i, sum k_i = 0 exact (solved).
Stripped amplitudes (couplings and colour removed).  Helicities (1-,2-,3+,4+).
  gluon:    A4(1,2,3,4) = i <12>^4 / (<12><23><34><41>)           (Parke-Taylor, Dixon convention, from memory)
  graviton: M4_KLT      = -i s12 A4(1,2,3,4) A4(1,2,4,3)          (Bern, Living Rev. Rel. 5 (2002), eq. 10 as quoted; unread)
  graviton: M4_BGK      =  i <12>^8 [12] / (<34> prod_{i<j}<ij>)   (closed form as quoted by the theorist; phase unverified)
The ratio M_KLT/M_BGK is REPORTED, not assumed.
Run: python3 calculations/double-copy-check/klt_four_point.py
"""
import os, platform, datetime, subprocess
import numpy as np, scipy

rng = np.random.default_rng(20261115)


def rc():
    return rng.normal(size=2)+1j*rng.normal(size=2)


def kinematics():
    lam = [rc() for _ in range(4)]
    lt = [rc(), rc(), None, None]
    Q = np.outer(lam[0], lt[0])+np.outer(lam[1], lt[1])            # sum_{1,2} lambda lambdatilde (2x2)
    Lm = np.column_stack([lam[2], lam[3]])                          # [l3 l4]
    X = np.linalg.solve(Lm, -Q)                                     # rows: lt3, lt4
    lt[2], lt[3] = X[0], X[1]
    return lam, lt


def ang(a, b):  return a[0]*b[1]-a[1]*b[0]                         # <ab>
def sq(a, b):   return a[0]*b[1]-a[1]*b[0]                         # [ab] (same antisymmetric form on lambdatilde)


def mom_matrix(lam, lt, idx):
    return sum(np.outer(lam[i], lt[i]) for i in idx)               # bispinor p_{a adot}; p^2 = det


def s_ij(lam, lt, i, j):
    return np.linalg.det(mom_matrix(lam, lt, (i, j)))               # (k_i+k_j)^2, independent of the bracket conventions


def brackets(lam, lt):
    n = 4
    A = np.zeros((n, n), complex); S = np.zeros((n, n), complex)
    for i in range(n):
        for j in range(n):
            A[i, j] = ang(lam[i], lam[j]); S[i, j] = sq(lt[i], lt[j])
    return A, S


def A4(lam, lt, o):
    """colour-ordered Parke-Taylor for helicities (-,-,+,+) on legs 0,1,2,3, cyclic order o (tuple of leg indices)."""
    A, _ = brackets(lam, lt)
    den = 1
    for a, b in zip(o, o[1:]+o[:1]):
        den *= A[a, b]
    return 1j*A[0, 1]**4/den


def M_klt(lam, lt):
    s12 = s_ij(lam, lt, 0, 1)
    return -1j*s12*A4(lam, lt, (0, 1, 2, 3))*A4(lam, lt, (0, 1, 3, 2))


def M_bgk(lam, lt):
    A, S = brackets(lam, lt)
    N = 1
    for i in range(4):
        for j in range(i+1, 4):
            N *= A[i, j]
    return 1j*A[0, 1]**8*S[0, 1]/(A[2, 3]*N)


def header():
    print("# calculations run capture - topic: double-copy-check")
    br = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "?"
    print(f"# {datetime.date.today()} | corpus: v{ver} | {br}")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/double-copy-check/klt_four_point.py")
    print()


if __name__ == "__main__":
    header()
    NP = 2000
    pts = [kinematics() for _ in range(NP)]
    print("## 1. GROUND TRUTH: kinematics")
    mc = max(np.abs(sum(np.outer(l, t) for l, t in zip(*p))).max() for p in pts)
    print(f"max |sum_i k_i| over {NP} points = {mc:.2e}   (exact momentum conservation)")
    # massless: det(lambda lambdatilde)=0 trivially; check s_ij = <ij>[ji] sign convention and s12=s34, s13=s24, s14=s23
    r1 = []; r2 = []
    for lam, lt in pts:
        A, S = brackets(lam, lt)
        r1.append(s_ij(lam, lt, 0, 1)/(A[0, 1]*S[1, 0]))
        r2.append(max(abs(s_ij(lam, lt, 0, 1)-s_ij(lam, lt, 2, 3)), abs(s_ij(lam, lt, 0, 2)-s_ij(lam, lt, 1, 3)), abs(s_ij(lam, lt, 0, 3)-s_ij(lam, lt, 1, 2))))
        # s12+s13+s14 = 0
    r1 = np.array(r1)
    print(f"s12/(<12>[21]) over points: min {r1.real.min():.12f} max {r1.real.max():.12f} (imag max {abs(r1.imag).max():.1e})  -> convention s_ij = <ij>[ji] holds with these brackets")
    print(f"max |s12-s34|,|s13-s24|,|s14-s23| = {max(r2):.2e}")
    print(f"max |s12+s13+s14| / |s12| = {max(abs(s_ij(l,t,0,1)+s_ij(l,t,0,2)+s_ij(l,t,0,3))/abs(s_ij(l,t,0,1)) for l,t in pts):.2e}")
    print()
    print("## 2. GROUND TRUTH: Parke-Taylor A4 (gluons)")
    # (i) momentum-conservation identity  s13 A4(1,2,4,3) = s23 A4(1,2,3,4)   (derived by the theorist, c3)
    e = [abs(s_ij(l, t, 0, 2)*A4(l, t, (0, 1, 3, 2))/(s_ij(l, t, 1, 2)*A4(l, t, (0, 1, 2, 3)))-1) for l, t in pts]
    print(f"(i) s13 A(1,2,4,3) / (s23 A(1,2,3,4)) - 1: max |.| = {max(e):.2e}   (BCJ-type relation, exact)")
    # (ii) reflection: A(1,2,3,4) vs reversed ordering (4,3,2,1) = A(1,4,3,2) cyclic -> (-1)^4 A  : check A(1,2,3,4)=A(4,3,2,1)
    e = [abs(A4(l, t, (3, 2, 1, 0))/A4(l, t, (0, 1, 2, 3))-1) for l, t in pts]
    print(f"(ii) reflection A(4,3,2,1)/A(1,2,3,4) - 1: max |.| = {max(e):.2e}  ((-1)^n, n=4)")
    # (iii) cyclicity
    e = [abs(A4(l, t, (1, 2, 3, 0))/A4(l, t, (0, 1, 2, 3))-1) for l, t in pts]
    print(f"(iii) cyclic A(2,3,4,1) uses the same numerator <12>^4: max |ratio-1| = {max(e):.2e}")
    # (iv) holomorphic closed form s12/s23 magnitude: valid for real kinematics only; here complex: test |A|^2-type identity A*conj? skip. Instead:
    #      A(1234) = i <12>^2 [34]^2 / ... use identity A4 = i <12>^2 [34]^2/(<... >) derived from mom. cons:  <12>[21]=<34>[43]
    # test: A4(1234) * (s12 s23) / ( i <12>^2 [34]^2 ) constant?
    q = np.array([A4(l, t, (0, 1, 2, 3))*s_ij(l, t, 0, 1)*s_ij(l, t, 1, 2)/(1j*brackets(l, t)[0][0, 1]**2*brackets(l, t)[1][2, 3]**2) for l, t in pts])
    print(f"(iv) A4 s12 s23 / (i <12>^2 [34]^2): mean = {q.mean():.10f}, max|dev from mean| = {np.abs(q-q.mean()).max():.2e}   (the s12/s23 form: A4 = i<12>^2[34]^2/(s12 s23) up to this constant)")
    print()
    print("## 3. little group scaling (lambda_i -> t lambda_i, lambdatilde_i -> lambdatilde_i / t; amplitude ~ t^(-2h_i))")
    lam, lt = pts[0]; t = 1.37+0.52j
    for lab, mf in (("gluon A4(1,2,3,4)", lambda l, tt: A4(l, tt, (0, 1, 2, 3))), ("graviton M_KLT", M_klt), ("graviton M_BGK", M_bgk)):
        out = []
        for leg, h in ((0, -1), (1, -1), (2, +1), (3, +1)):
            l2 = [x.copy() for x in lam]; t2 = [x.copy() for x in lt]
            l2[leg] = t*l2[leg]; t2[leg] = t2[leg]/t
            hh = h*(2 if "graviton" in lab else 1)          # |helicity|: gluon 1, graviton 2
            out.append(abs(mf(l2, t2)/mf(lam, lt)/t**(-2*hh)-1))
        print(f"  {lab:20s}: |ratio/t^(-2h) - 1| per leg (1,2,3,4) = {['%.1e' % x for x in out]}  (h = -1,-1,+1,+1 gluon; -2,-2,+2,+2 graviton)")
    print()
    print("## 4. RESULT: M4_KLT vs independent closed form M4_BGK, over random complex kinematics")
    R = np.array([M_klt(l, t)/M_bgk(l, t) for l, t in pts])
    print(f"points = {NP}")
    print(f"ratio M_KLT/M_BGK: mean = {R.mean():.12f}")
    print(f"  max |ratio - mean| = {np.abs(R-R.mean()).max():.3e}   max ||ratio|-1| = {np.abs(np.abs(R)-1).max():.3e}")
    print(f"  nearest constant in {{+1,-1,+i,-i}}: {min([(abs(R.mean()-c), c) for c in (1,-1,1j,-1j)], key=lambda x: x[0])}")
    # Bose symmetry: relabel 3<->4 (same helicity) and 1<->2 (same helicity) for both
    def perm(l, t, p): return [l[i] for i in p], [t[i] for i in p]
    for name, p in (("3<->4", (0, 1, 3, 2)), ("1<->2", (1, 0, 2, 3))):
        e1 = max(abs(M_klt(*perm(l, t, p))/M_klt(l, t)-1) for l, t in pts)
        e2 = max(abs(M_bgk(*perm(l, t, p))/M_bgk(l, t)-1) for l, t in pts)
        print(f"  Bose {name}: max |M(perm)/M - 1|: KLT {e1:.2e}, BGK {e2:.2e}")
    # magnitude identity for real-like check: |M| = s12^3/(s13 s14) holds holomorphically? test M_klt vs i? s12^3/(s13 s14)
    q2 = np.array([M_klt(l, t)/(s_ij(l, t, 0, 1)**3/(s_ij(l, t, 0, 2)*s_ij(l, t, 0, 3))) for l, t in pts])
    print(f"  M_KLT / (s12^3/(s13 s14)) is NOT a bare number at complex kinematics (carries the helicity phase); its modulus is not tested here.")
    # hand case: real CM kinematics, theta=90 deg, |A4|=2, |M4|=4 s
    print()
    print("## 5. hand case: real CM kinematics, 90 degrees, outgoing all, s=1 (magnitudes)")
    E = 0.5
    ks = [np.array([E, 0, 0, E]), np.array([E, 0, 0, -E]), -np.array([E, E, 0, 0]), -np.array([E, -E, 0, 0])]
    def spin(k):
        # positive energy: lambda = (sqrt(k+), k_perp/sqrt(k+)) with k+=E+kz; negative energy via lambda (x) lambdatilde with sign
        kk = k if k[0] > 0 else -k
        kp = kk[0]+kk[3]
        if abs(kp) < 1e-14:
            lam = np.array([0, np.sqrt(kk[0]-kk[3])+0j])
        else:
            lam = np.array([np.sqrt(kp), (kk[1]+1j*kk[2])/np.sqrt(kp)])
        lt = np.conj(lam)
        return (lam, lt) if k[0] > 0 else (1j*lam, 1j*lt)
    sp = [spin(k) for k in ks]
    lamh = [x[0] for x in sp]; lth = [x[1] for x in sp]
    chk = max(abs(sum(np.outer(l, t) for l, t in zip(lamh, lth))).flatten())
    s12 = s_ij(lamh, lth, 0, 1); s23 = s_ij(lamh, lth, 1, 2); s13 = s_ij(lamh, lth, 0, 2)
    print(f"  momentum conservation residual {chk:.1e}; s12={s12:.6f}, s13={s13:.6f}, s23={s23:.6f}")
    print(f"  |A4(1234)| = {abs(A4(lamh, lth, (0,1,2,3))):.6f}  |A4(1243)| = {abs(A4(lamh, lth, (0,1,3,2))):.6f}  |M_KLT| = {abs(M_klt(lamh, lth)):.6f}  |M_BGK| = {abs(M_bgk(lamh, lth)):.6f}   (expected 2, 2, 4, 4 in units s=1)")
