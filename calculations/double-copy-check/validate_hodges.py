"""Validator for DM-1: independent route to the 4-graviton MHV amplitude.

Differs from klt_four_point.py:
 * kinematics: 4-vectors in the CM frame with a (complex) scattering angle, spinors from the rank-1
   momentum matrix p_{a adot} = lambda_a lambdatilde_adot (column/row factorization), not random spinors
   with a solved lambdatilde;
 * bracket convention: [ij] defined with the opposite sign, so that s_ij = <ij>[ji] (physics convention);
 * third graviton formula: Hodges' reduced determinant of the MHV matrix Phi (reference spinors x,y random),
   M_H = <12>^8 * det'(Phi), not Berends-Giele-Kuijf; for n=4 det' = Phi_44 / (<12><23><31>)^2.
 * KLT and BGK as in the record (same quoted phases), so the ratios are comparable.
Reports ratios M_KLT/M_BGK, M_KLT/M_H, M_BGK/M_H in both bracket conventions. Nothing tuned.
"""
import platform, datetime, os
import numpy as np, scipy

rng = np.random.default_rng(777)

def spinors(p):
    """p = (E,px,py,pz) complex null; return lam (2,), lt (2,) with lam_a lt_adot = P_{a adot}."""
    E, px, py, pz = p
    P = np.array([[E+pz, px-1j*py], [px+1j*py, E-pz]])
    if abs(P[0, 0]) > 1e-9:
        r = np.sqrt(P[0, 0]+0j); return P[:, 0]/r, P[0, :]/r
    r = np.sqrt(P[1, 1]+0j); return P[:, 1]/r, P[1, :]/r

def point(theta, E=0.5+0j, phi=0.0):
    c, s = np.cos(theta), np.sin(theta)
    cp, sp = np.cos(phi), np.sin(phi)
    ks = [np.array([E, 0, 0, E]), np.array([E, 0, 0, -E]),
          -E*np.array([1, s*cp, s*sp, c]), -E*np.array([1, -s*cp, -s*sp, -c])]
    out = [spinors(k) for k in ks]
    return [o[0] for o in out], [o[1] for o in out], ks

det2 = lambda a, b: a[0]*b[1]-a[1]*b[0]
ang = det2
def sq(a, b, sign): return sign*det2(a, b)          # sign=+1: record's convention; -1: physics s=<ij>[ji]

def s_ij(lam, lt, i, j):
    P = np.outer(lam[i], lt[i])+np.outer(lam[j], lt[j]); return np.linalg.det(P)

def PT(lam, o):
    den = 1
    for a, b in zip(o, o[1:]+o[:1]): den *= ang(lam[a], lam[b])
    return 1j*ang(lam[0], lam[1])**4/den

def M_klt(lam, lt):
    return -1j*s_ij(lam, lt, 0, 1)*PT(lam, (0, 1, 2, 3))*PT(lam, (0, 1, 3, 2))

def M_bgk(lam, lt, sign):
    N = 1
    for i in range(4):
        for j in range(i+1, 4): N *= ang(lam[i], lam[j])
    return 1j*ang(lam[0], lam[1])**8*sq(lt[0], lt[1], sign)/(ang(lam[2], lam[3])*N)

def M_hodges(lam, lt, sign, x, y):
    """Hodges: Phi_ij = [ij]/<ij>, Phi_ii = -sum_{j!=i} [ij]<jx><jy>/(<ij><ix><iy>); reduced det removing rows/cols {1,2,3}."""
    n = 4
    def Phi_ii(i):
        return -sum(sq(lt[i], lt[j], sign)*ang(lam[j], x)*ang(lam[j], y)/(ang(lam[i], lam[j])*ang(lam[i], x)*ang(lam[i], y))
                    for j in range(n) if j != i)
    detp = Phi_ii(3)/(ang(lam[0], lam[1])*ang(lam[1], lam[2])*ang(lam[2], lam[0]))**2
    return ang(lam[0], lam[1])**8*detp

if __name__ == "__main__":
    ver = open("VERSION").read().strip() if os.path.exists("VERSION") else "0.27.1"
    print("# calculations run capture - topic: double-copy-check (validator, independent route: Hodges determinant + CM-frame kinematics)")
    print(f"# {datetime.date.today()} | corpus: v{ver} | crew/test-the-dark-sector-d0d1")
    print(f"# python {platform.python_version()} / numpy {np.__version__} / scipy {scipy.__version__}")
    print("# cmd: python3 calculations/double-copy-check/validate_hodges.py\n")
    pts = []
    for _ in range(1000):
        th = rng.uniform(0.1, 3.0)+1j*rng.uniform(-1.0, 1.0)
        E = rng.uniform(0.3, 2.0)+1j*rng.uniform(-0.5, 0.5); ph = rng.uniform(0, 6.28)+1j*rng.uniform(-0.5, 0.5)
        pts.append(point(th, E, ph))
    print("## 1. kinematics (1000 complex CM-frame points: complex angle, energy, azimuth)")
    print(f"max |sum_i p_i| = {max(abs(sum(np.outer(l[i], t[i]) for i in range(4))).max() for l, t, _ in pts):.2e}")
    print(f"max |s12-s34| = {max(abs(s_ij(l,t,0,1)-s_ij(l,t,2,3)) for l,t,_ in pts):.2e};  max |s12 + s13 + s14|/|s12| = {max(abs(s_ij(l,t,0,1)+s_ij(l,t,0,2)+s_ij(l,t,0,3))/abs(s_ij(l,t,0,1)) for l,t,_ in pts):.2e}")
    for sign, lab in ((+1, "record's [ij]"), (-1, "opposite-sign [ij]")):
        r = [s_ij(l, t, 0, 1)/(ang(l[0], l[1])*sq(t[1], t[0], sign)) for l, t, _ in pts]
        print(f"  s12/(<12>[21]) with {lab}: mean {np.mean(r).real:+.12f} spread {np.abs(np.array(r)-np.mean(r)).max():.1e}")
    print("\n## 2. graviton MHV three ways; ratios (mean, max deviation of ratio from its mean, over the 1000 points)")
    for sign, lab in ((+1, "[ij] = +<..> form on lambdatilde (record's)"), (-1, "[ij] = -(..) (so s_ij=<ij>[ji])")):
        print(f"-- bracket convention: {lab}")
        for name, f in (("M_KLT/M_BGK", lambda l, t, x, y: M_klt(l, t)/M_bgk(l, t, sign)),
                        ("M_KLT/M_Hodges", lambda l, t, x, y: M_klt(l, t)/M_hodges(l, t, sign, x, y)),
                        ("M_BGK/M_Hodges", lambda l, t, x, y: M_bgk(l, t, sign)/M_hodges(l, t, sign, x, y))):
            R = np.array([f(l, t, rc[0], rc[1]) for (l, t, _), rc in zip(pts, [(rng.normal(size=2)+1j*rng.normal(size=2), rng.normal(size=2)+1j*rng.normal(size=2)) for _ in pts])])
            print(f"   {name:15s} mean = {R.mean():+.10f}  max|R-mean| = {np.abs(R-R.mean()).max():.2e}  max||R|-1| = {np.abs(np.abs(R)-1).max():.2e}")
    print("\n## 3. Hodges reference-spinor independence (same point, 5 random (x,y)): spread of M_H")
    l, t, _ = pts[0]; vals = [M_hodges(l, t, -1, rng.normal(size=2)+1j*rng.normal(size=2), rng.normal(size=2)+1j*rng.normal(size=2)) for _ in range(5)]
    print(f"   max |M_H/M_H[0] - 1| = {max(abs(v/vals[0]-1) for v in vals):.2e}")
    print("\n## 4. real physical CM scan, theta = 0.2..3.0 (E=0.5, s=1): |M| against closed form 4 s^... = |s12^3/(s13 s14)|... (see below) ")
    print(f"{'theta':>7} {'|M_KLT|':>12} {'|M_H|':>12} {'s^3/(t u)':>12}")
    for th in (0.2, 0.7, np.pi/2, 2.0, 3.0):
        l, t, _ = point(th)
        s, tt, u = (s_ij(l, t, 0, 1).real, s_ij(l, t, 0, 2).real, s_ij(l, t, 0, 3).real)
        print(f"{th:7.3f} {abs(M_klt(l,t)):12.6f} {abs(M_hodges(l,t,-1,np.array([0.3,0.7+0j]),np.array([1.1,-0.4+0j]))):12.6f} {abs(s**3/(tt*u)):12.6f}")
