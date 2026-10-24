"""Validator for #63 (D10 gate): independent route to the tau=i Weinberg-operator angles.
Not the calculator's route (Dedekind-eta log-derivatives). Here the A4 level-3 weight-2 forms come from
Borwein cubic theta lattice sums: Y1 = a(q)^2, Y2 = -2 a(q) c(q), Y3 = -2 c(q)^2, with
  a(q) = sum_{m,n} q^(m^2+mn+n^2),  c(q) = sum_{m,n} q^((m+1/3)^2+(m+1/3)(n+1/3)+(n+1/3)^2),  q = e^{2 pi i tau}.
(Identity checked here against the paper's q-series Y1=1+12q+36q^2+12q^3, Y2=-6q^(1/3)(1+7q+8q^2), Y3=-18q^(2/3)(1+2q+5q^2).)
Then: m_nu = Ymat(Y) of Feruglio 1706.08749 Ex.1 (matrix read from the TeX), S-invariance check with the paper's rho(S),
signed real-symmetric diagonalisation, closed-form eigenvalues, angles, scale/coupling independence, degree values."""
import numpy as np
S3 = np.sqrt(3.0)
R = 40  # lattice cutoff

def abc(tau):
    q13 = np.exp(2j*np.pi*tau/3)          # q^(1/3), principal
    q = q13**3
    n = np.arange(-R, R+1)
    M, N = np.meshgrid(n, n, indexing="ij")
    a = np.sum(q**(M*M+M*N+N*N))
    e = (M+1/3)**2+(M+1/3)*(N+1/3)+(N+1/3)**2   # = (m^2+mn+n^2) + m + n + 1/3 ... integer + 1/3 offset
    c = np.sum(q13**(3*e))
    return q, a, c

def Y(tau):
    q, a, c = abc(tau)
    return np.array([a*a, -2*a*c, -2*c*c])

def Ymat(y):
    y1, y2, y3 = y
    return np.array([[2*y1, -y3, -y2], [-y3, 2*y2, -y1], [-y2, -y1, 2*y3]])

print("== V1: lattice-sum forms vs the paper's q-series (tau=0.31+0.97i, 4 terms in q)")
t = 0.31+0.97j
q = np.exp(2j*np.pi*t); q13 = np.exp(2j*np.pi*t/3)
ser = np.array([1+12*q+36*q**2+12*q**3, -6*q13*(1+7*q+8*q**2), -18*q13**2*(1+2*q+5*q**2)])
y = Y(t)
print("  max |Y_lattice - Y_series| / |Y| =", np.max(np.abs(y-ser)/np.abs(y)), " (|q|=%.4f; series truncated at relative O(q^3) for Y2,Y3, O(q^4) for Y1)" % abs(q))
print("  constraint Y2^2+2Y1Y3 =", abs(y[1]**2+2*y[0]*y[2]))

print("== V2: Y(i)")
yi = Y(1j)
print("  Y(i) =", np.round(yi, 12))
tgt = np.array([1, 1-S3, -2+S3])
print("  max |Y/Y1 - (1,1-sqrt3,-2+sqrt3)| =", np.max(np.abs(yi/yi[0]-tgt)))
print("  imag part max:", np.max(np.abs(yi.imag)))
y_ = yi.real
Yr = Ymat(y_)

print("== V3: S-invariance (paper rho(S) = (1/3)[[-1,2,2],[2,-1,2],[2,2,-1]])")
Sm = np.array([[-1, 2, 2], [2, -1, 2], [2, 2, -1]])/3.0
print("  S Y(i) + ... : max |S Y - (-Y)| =", np.max(np.abs(Sm@y_ + y_)), "(eigenvalue -1 as paper states)")
for sgn in (+1, -1):
    print("  S^T m S = %+d m : max dev = %.2e" % (sgn, np.max(np.abs(Sm.T@Yr@Sm - sgn*Yr))))

print("== V4: spectrum, closed form")
ev, V = np.linalg.eigh(Yr)
print("  eigenvalues / Y1(i):", np.round(ev/y_[0], 12), " closed form (-(3sqrt3-3), 0, +(3sqrt3-3)) =", np.round([-(3*S3-3), 0, 3*S3-3], 12))
print("  char. poly check: det(m - x) at x=+-(3sqrt3-3)Y1:", abs(np.linalg.det(Yr-(3*S3-3)*y_[0]*np.eye(3))), abs(np.linalg.det(Yr+(3*S3-3)*y_[0]*np.eye(3))))
print("  => |m1|=|m2| (degenerate in |m|, Majorana phase pi), m3=0: dm2_sol = m2^2-m1^2 =", ev[2]**2-ev[0]**2)

print("== V5: angles (U columns: [+-m pair, null]); PMNS rows e,mu,tau; both row readings of theta23")
U = np.abs(V)
null = np.argmin(np.abs(ev)); pair = [i for i in range(3) if i != null]
s13 = U[0, null]**2
s12 = [U[0, p]**2/(1-s13) for p in pair]
s23 = U[1, null]**2/(1-s13); s23p = U[2, null]**2/(1-s13)
d = lambda s: np.degrees(np.arcsin(np.sqrt(s)))
print("  s13^2=%.8f (%.4f deg)  closed ((3-sqrt3)/6)^2=%.8f" % (s13, d(s13), ((3-S3)/6)**2))
print("  s12^2 = %.8f / %.8f  closed (11-6sqrt3)/26=%.8f  theta12 = %.4f / %.4f deg" % (*s12, (11-6*S3)/26, d(s12[0]), d(s12[1])))
print("  s23^2 = %.8f -> theta23 = %.4f deg ; permuted reading %.8f -> %.4f deg" % (s23, d(s23), s23p, d(s23p)))
print("  closed (16-4sqrt3)/26 = %.8f (%.4f deg), 1-that = %.8f (%.4f deg)" % ((16-4*S3)/26, d((16-4*S3)/26), 1-(16-4*S3)/26, d(1-(16-4*S3)/26)))

print("== V6: no coupling enters: m_nu has no free parameter; rescaling v_u^2/Lambda (complex) leaves |U| unchanged")
for lam in [1.0, 0.01, 7.3, 1j, 2-3j]:
    m = lam*Yr
    # complex symmetric: Takagi via real eigh of Re part after removing phase (phase absorbable)
    ph = np.exp(-0.5j*np.angle(lam)); mm = (m*ph*ph).real
    e2, V2 = np.linalg.eigh(mm); A = np.abs(V2); nl = np.argmin(np.abs(e2))
    s13b = A[0, nl]**2
    print("  lambda=%-8s s13^2=%.8f s23^2=%.8f" % (lam, s13b, A[1, nl]**2/(1-s13b)))

print("== V7: window comparison (NuFIT 6.0 3sigma theta23, from repo CSV values quoted in README): 41.0-50.5, 41.4-50.6, 41.3-49.9, 41.5-49.8")
lo, hi = 41.0, 50.6
for th in (d(s23), d(s23p)):
    print("  theta23 = %.4f deg; inside any window [41.0,50.6]? %s" % (th, lo <= th <= hi))
