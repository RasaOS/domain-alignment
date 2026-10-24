"""D10 gate (item #62): Gamma_3=A4 level-3 modular forms at tau=i (Feruglio 1706.08749)
and what is left free in theta23 at the fixed point.
Parts: A  Y_i(tau) from Dedekind-eta log-derivatives, checked against q-series, the
          constraint Y2^2+2 Y1 Y3 = 0 and the direction Y ~ (1, 1-sqrt3, -2+sqrt3) at tau=i.
       B  Example 1 (Weinberg operator, m_nu from tau alone): angles at tau=i vs closed forms.
       C  Example 2 (seesaw, g enters only as overall scale): angles at tau=i, g swept.
       D  Example 3 (no flavons, g2/g1 complex free): theta23 at tau=i as g2/g1 is swept.
Only numpy. Angles from |U| of the Takagi factor; both row-permutation readings of
theta23 are printed (charged-lepton row permutation is an ambiguity in the source)."""
import numpy as np
S3 = np.sqrt(3.0)
w = np.exp(2j*np.pi/3)

def E2(t, N=200):
    n = np.arange(1, N+1)
    sig = np.array([sum(d for d in range(1, k+1) if k % d == 0) for k in n], float)
    return 1 - 24*np.sum(sig*np.exp(2j*np.pi*t*n))

def lde(t):  # eta'(t)/eta(t), derivative in t:  (i pi/12) E2(t)
    return 1j*np.pi/12*E2(t)

def Y(tau):
    a, b, c = lde(tau/3), lde((tau+1)/3), lde((tau+2)/3)
    y1 = 1j/(2*np.pi)*(a+b+c-27*lde(3*tau))
    y2 = -1j/np.pi*(a + w**2*b + w*c)
    y3 = -1j/np.pi*(a + w*b + w**2*c)
    return np.array([y1, y2, y3])

def Ymat(y):
    y1, y2, y3 = y
    return np.array([[2*y1, -y3, -y2], [-y3, 2*y2, -y1], [-y2, -y1, 2*y3]])

def takagi_abs(m):
    """returns masses ascending and |U| (columns = mass states), m = U* diag U^dagger"""
    h = m.conj().T @ m
    ev, V = np.linalg.eigh(h)
    return np.sqrt(np.abs(ev)), np.abs(V)

def angles(absU):
    s13 = absU[0, 2]**2
    s12 = absU[0, 1]**2/(1-s13)
    s23 = absU[1, 2]**2/(1-s13)
    return s12, s13, s23, absU[2, 2]**2/(1-s13)

def report(tag, m):
    ms, A = takagi_abs(m)
    s12, s13, s23a, s23b = angles(A)
    print(f"  {tag}: m_i/m_max={np.round(ms/ms.max(),5)}  s12^2={s12:.5f} s13^2={s13:.5f} s23^2={s23a:.5f} (perm: {s23b:.5f})")
    return ms, A

print("== PART A: Y_i(tau)")
tau = 1j
y = Y(tau)
print("  Y(i) =", np.round(y, 10))
yn = y/y[0]
print("  Y/Y1 =", np.round(yn, 10), " target (1, 1-sqrt3, -2+sqrt3) =", np.round([1, 1-S3, -2+S3], 10))
print("  max |Y/Y1 - target| =", np.max(np.abs(yn-np.array([1, 1-S3, -2+S3]))))
print("  constraint Y2^2+2 Y1 Y3 at i:", abs(y[1]**2+2*y[0]*y[2]))
t2 = 0.31+0.97j
q = np.exp(2j*np.pi*t2)
y2 = Y(t2)
qs = np.array([1+12*q+36*q**2, -6*q**(1/3)*(1+7*q), -18*q**(2/3)*(1+2*q)])
print("  q-series check at tau=0.31+0.97i: max |Y - qseries|/|Y| =", np.max(np.abs(y2-qs)/np.abs(y2)),
      " constraint:", abs(y2[1]**2+2*y2[0]*y2[2]))
print("  note: q^(1/3) principal branch; expansions truncated at O(q^2) relative")

print("== PART B: Example 1 (Weinberg operator), m_nu = Ymat(Y(tau)), no free coupling")
mB = Ymat(y)
ms, A = report("tau=i (|U| from m^dag m: degenerate pair, theta12 ambiguous here)", mB)
print("  Y(i) real:", np.max(np.abs(mB.imag)), "=> use signed real-symmetric eigendecomposition")
ev, V = np.linalg.eigh(mB.real)
print("  signed eigenvalues of m_nu (units Y1(i)):", np.round(ev/abs(y[0]), 6), " (paper: IO, m1=-m2, m3=0, dm2_sol=0)")
order = np.argsort(np.abs(ev))[::-1]         # m1,m2 = the two |m|=max states, m3 = null state
ev, V = ev[order], V[:, order]
Ua = np.abs(V)
s13 = Ua[0, 2]**2
print("  s13^2 = %.5f  (closed form ((3-sqrt3)/6)^2 = %.5f)" % (s13, ((3-S3)/6)**2))
print("  s12^2 (columns 1,2 = the +/-m pair; both labellings) = %.5f / %.5f  closed form (11-6sqrt3)/26 = %.5f"
      % (Ua[0, 1]**2/(1-s13), Ua[0, 0]**2/(1-s13), (11-6*S3)/26))
print("  s23^2 = %.5f (perm %.5f)  closed form (16-4sqrt3)/26 = %.5f (perm %.5f)"
      % (Ua[1, 2]**2/(1-s13), Ua[2, 2]**2/(1-s13), (16-4*S3)/26, 1-(16-4*S3)/26))
print("  m_nu is fixed by tau alone: no coupling in the matrix (overall v_u^2/Lambda only)")

print("== PART C: Example 2 (seesaw): Ynu=g P23-ish, M_R=Ymat*Lambda; m=-Ynu^T M_R^-1 Ynu")
P = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex)
MR = Ymat(y)
for g in [0.3, 1.0, 2.7, 1j, 0.5+0.5j]:
    Yn = g*P
    m = -Yn.T @ np.linalg.inv(MR) @ Yn
    report(f"g={g}", m)

print("== PART D: Example 3 (no flavons): Ynu with g1=1, g2 free complex, M_R as above")
def ex3(g1, g2, y):
    y1, y2, y3 = y
    Yn = np.array([[2*g1*y1, (-g1+g2)*y3, (-g1-g2)*y2],
                   [(-g1-g2)*y3, 2*g1*y2, (-g1+g2)*y1],
                   [(-g1+g2)*y2, (-g1-g2)*y1, 2*g1*y3]])
    return -Yn.T @ np.linalg.inv(Ymat(y)) @ Yn
s23 = []
for g2 in [0, 0.029j, 0.1, 0.3j, 0.5, 1.0, 1j, 2.0, 3j]:
    ms, A = report(f"g2/g1={g2}", ex3(1.0, g2, y))
    s23.append(angles(A)[2])
rng = np.random.default_rng(1)
vals = []
for _ in range(2000):
    g2 = 3*rng.random()*np.exp(2j*np.pi*rng.random())
    vals.append(angles(takagi_abs(ex3(1.0, g2, y))[1])[2])
vals = np.array(vals)
print("  s23^2 over 2000 random g2/g1 (|g2|<3, seed 1) at tau=i: min %.4f  max %.4f  p5 %.4f  p95 %.4f"
      % (vals.min(), vals.max(), *np.percentile(vals, [5, 95])))
print("  Example 3 at tau=i, g2/g1=0 (degenerate g1-only): ", end="")
report("", ex3(1.0, 0.0, y))
