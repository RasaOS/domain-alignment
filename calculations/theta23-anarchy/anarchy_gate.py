"""
theta23-anarchy (R2-D9) GATE: reproduce de Gouvea-Murayama's anarchy KS statistic exactly.

Sources (read from the arXiv PDFs, item #41):
  [dGM03] A. de Gouvea, H. Murayama, "Statistical test of anarchy", hep-ph/0301050.
          Eqs (6)-(7) one-variable KS: P(x0) = 2 min(x0, 1 - x0) for x flat on [0, 1];
          Eqs (8)-(9) Haar U(3) marginal flat in cos^4 th13, sin^2 th12, sin^2 th23;
          Eqs (10)-(13) eps0 = P(th12) P(th13) P(th23) = 8 s12^2 (2 s13^2 - s13^4) s23^2;
          Eqs (14)-(15) P(KS) = Prob(eps <= eps0) = eps0 (1 - log eps0 + (1/2) log^2 eps0);
          Eq (16) eps = 2.4 (s13^2 - s13^4/2) at s12^2 = 0.3, s23^2 = 0.5;
          text: "Given the bound sin^2 th13 <~ 0.05 ... consistent ... with probability 64%";
          text + Table I: CKM (90% ranges) "probability smaller than 6 x 10^-6";
          Eq (18) P(KS)_1d = 4 (s13^2 - s13^4/2).
  [dGM12] A. de Gouvea, H. Murayama, "Neutrino Mixing Anarchy: Alive and Kicking", arXiv:1204.1249.
          Eq (3) dU = ds12^2 dc13^4 ds23^2 d(delta) d(eta) d(phi1) d(phi2) d(chi1) d(chi2);
          Eqs (4)-(5) P3KS = eps3 (1 - log eps3 + (1/2) log^2 eps3),
                      eps3 = 2 s12^2 x 2 min(s23^2, c23^2) x 2 (1 - c13^4);
          text: central Eq (2) (0.312, 0.52, 0.023) -> eps3 = 0.054, P3KS = 44%;
          Fig 1 text: inside the 3 sigma region [STV 1108.1376 Table 1; Daya Bay s13^2] P3KS > 24%;
          Eqs (6)-(9) P2KS = eps2 (1 - log eps2).
  [STV11] T. Schwetz, M. Tortola, J.W.F. Valle, arXiv:1108.1376v3 Table 1 (the 3 sigma ranges dGM12 Fig 1 uses).

Checks:
  G0  Haar U(3) sampler: QR of a complex Gaussian with the Mezzadri phase fix (the complex form of T3b's
      O(3) sampler, theta23-harmonic-frame/harmonic_frame_gate.py:56, and of the D7 sampler,
      theta23-sum-rules/sum_rules_gate.py:320). Ground truth: Haar moments E|U_ij|^2 = 1/3, E|U_ij|^4 = 2/(n(n+1)) = 1/6;
      bi-invariance (V U W has the same law); dGM12 Eq (3): s12^2, c13^4, s23^2, delta each flat (KS vs uniform).
      Angle extraction (vectorized) cross-checked against theta23-sum-rules extract() (loaded by ast, not copied).
  G1  The closed forms: Prob(u1 u2 u3 <= e) and Prob(u1 u2 <= e) for independent uniforms, vs scipy quadrature.
  G2  dGM03 numbers: Eq (13) = product of Eqs (10)-(12) via Eq (6); Eq (16) coefficient; 64% at s13^2 = 0.05;
      CKM bound < 6e-6 from Table I; Eq (18).
  G3  dGM12 numbers: eps3 = 0.054, P3KS = 44% at Eq (2); min P3KS over the STV 3 sigma box x Daya Bay 3 sigma.
  G4  End to end: the fraction of Haar U(3) draws whose own eps (general form, u = 2 min(x, 1 - x) per angle)
      is <= eps0 equals P3KS(eps0): the statistic is exactly a Haar p-value.
No NuFIT 6.0 number is computed here (the scored question is pre-registered in README.md, not run).
"""
import ast, math, sys
from pathlib import Path
import numpy as np
import scipy
from scipy import integrate, optimize
from scipy.stats import kstest

HERE = Path(__file__).resolve().parent
rng = np.random.default_rng(20261023)
FAIL = []


def check(name, ok, detail=""):
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def info(name, detail):
    print(f"  [info] {name}: {detail}")


# D7's PDG constructor and scalar extraction, loaded from its gated script (functions only).
tree = ast.parse((HERE.parent / "theta23-sum-rules" / "sum_rules_gate.py").read_text())
ns = {"np": np, "math": math}
exec(compile(ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("R", "pdg_matrix", "extract")],
                        type_ignores=[]), "d7", "exec"), ns)
pdg_matrix, extract_d7 = ns["pdg_matrix"], ns["extract"]


def haar_u3(n):
    Z = rng.normal(size=(n, 3, 3)) + 1j * rng.normal(size=(n, 3, 3))
    Q, Rr = np.linalg.qr(Z)
    d = np.diagonal(Rr, axis1=1, axis2=2)
    return Q * (d / np.abs(d))[:, None, :]


def angles(U):
    """Vectorized PDG s12^2, s13^2, s23^2, delta (rad, (-pi, pi]) from moduli and J."""
    A2 = np.abs(U)**2
    s13sq = A2[:, 0, 2]; c13sq = 1 - s13sq
    s12sq = A2[:, 0, 1] / c13sq; s23sq = A2[:, 1, 2] / c13sq
    s12, c12, s23, c23, s13 = np.sqrt(s12sq), np.sqrt(1 - s12sq), np.sqrt(s23sq), np.sqrt(1 - s23sq), np.sqrt(s13sq)
    J = (U[:, 0, 0] * U[:, 1, 1] * np.conj(U[:, 0, 1]) * np.conj(U[:, 1, 0])).imag
    cd = (A2[:, 2, 0] - (s12 * s23)**2 - (c12 * c23 * s13)**2) / (-2 * s12 * s23 * c12 * c23 * s13)
    sd = J / (s12 * c12 * s23 * c23 * s13 * c13sq)
    return s12sq, s13sq, s23sq, np.arctan2(sd, cd)


def P3(e):
    L = np.log(e)
    return e * (1 - L + 0.5 * L**2)


def P2(e):
    return e * (1 - np.log(e))


def eps3_dgm12(s12sq, s23sq, s13sq):
    c13_4 = (1 - s13sq)**2
    return (2 * s12sq) * (2 * min(s23sq, 1 - s23sq)) * (2 * (1 - c13_4))


def u_general(x):
    return 2 * np.minimum(x, 1 - x)


print("# D9 gate: de Gouvea-Murayama anarchy KS statistic (hep-ph/0301050, arXiv:1204.1249)")
print(f"# python {sys.version.split()[0]} | numpy {np.__version__} | scipy {scipy.__version__}")

# ---------------------------------------------------------------- G0
print("\nG0  Haar U(3) sampler and the induced measure (dGM12 Eq 3)")
N = 1_000_000
U = haar_u3(N)
A2 = np.abs(U)**2
m2, m4 = A2.mean(axis=0), (A2**2).mean(axis=0)
se2, se4 = A2.std(axis=0).max() / math.sqrt(N), (A2**2).std(axis=0).max() / math.sqrt(N)
check("E|U_ij|^2 = 1/3 (all 9 entries)", np.abs(m2 - 1 / 3).max() < 5 * se2, f"max dev {np.abs(m2 - 1/3).max():.2e} (5 se = {5*se2:.2e})")
check("E|U_ij|^4 = 1/6 (all 9 entries)", np.abs(m4 - 1 / 6).max() < 5 * se4, f"max dev {np.abs(m4 - 1/6).max():.2e} (5 se = {5*se4:.2e})")
unit = np.abs(np.einsum("nij,nkj->nik", U, np.conj(U)) - np.eye(3)).max()
check("unitarity of the draws", unit < 1e-13, f"max |U U^+ - 1| {unit:.1e}")

s12sq, s13sq, s23sq, dl = angles(U)
c13_4 = (1 - s13sq)**2
for name, x in (("sin^2 th12", s12sq), ("cos^4 th13", c13_4), ("sin^2 th23", s23sq), ("delta/(2pi) + 1/2", dl / (2 * math.pi) + 0.5)):
    p = kstest(x, "uniform").pvalue
    check(f"{name} flat on [0,1] (KS vs uniform, N = {N})", p > 0.01, f"p = {p:.3f}")
cm = np.corrcoef(np.vstack([s12sq, c13_4, s23sq, dl]))
off = np.abs(cm - np.eye(4)).max()
check("pairwise correlations of (s12^2, c13^4, s23^2, delta) vanish", off < 5 / math.sqrt(N), f"max |r| {off:.2e} (5/sqrt N = {5/math.sqrt(N):.2e})")
V, W = haar_u3(1)[0], haar_u3(1)[0]
s12b, s13b, s23b, _ = angles(np.einsum("ij,njk,kl->nil", V, haar_u3(200_000), W))
pb = min(kstest(s12b, "uniform").pvalue, kstest((1 - s13b)**2, "uniform").pvalue, kstest(s23b, "uniform").pvalue)
check("bi-invariance: V U W (fixed Haar V, W) keeps the three flat marginals", pb > 0.01, f"min KS p = {pb:.3f}")

worst = 0.0
for k in range(2000):
    t12, t13, t23, d, _ = extract_d7(U[k])
    a = angles(U[k:k + 1])
    worst = max(worst, abs(math.sin(t12)**2 - a[0][0]), abs(math.sin(t13)**2 - a[1][0]), abs(math.sin(t23)**2 - a[2][0]),
                abs(((d - a[3][0] + math.pi) % (2 * math.pi)) - math.pi))
check("vectorized extraction = theta23-sum-rules extract() on 2000 Haar draws", worst < 1e-12, f"max {worst:.1e}")
p0 = (0.59, 0.15, 0.8, 1.3)
a = angles(pdg_matrix(*p0)[None])
rt = max(abs(a[0][0] - math.sin(p0[0])**2), abs(a[1][0] - math.sin(p0[1])**2), abs(a[2][0] - math.sin(p0[2])**2), abs(a[3][0] - p0[3]))
check("round trip on a PDG matrix (U_e3 = s13 e^{-i delta})", rt < 1e-13, f"{rt:.1e}")

# ---------------------------------------------------------------- G1
print("\nG1  closed forms: Prob(u1 u2 u3 <= e) = e(1 - ln e + ln^2 e / 2), Prob(u1 u2 <= e) = e(1 - ln e)")
w1 = w2 = 0.0
for e in (0.5, 0.1, 0.054, 0.01, 1e-4, 6e-6):
    # Prob(u1 u2 <= e) = int_0^1 min(1, e/u1) du1 ;  Prob(u1 u2 u3 <= e) = int_0^1 Prob(u2 u3 <= e/u1) du1
    q2 = e + integrate.quad(lambda u: e / u, e, 1, epsabs=1e-15, epsrel=1e-13)[0]
    q3 = e + integrate.quad(lambda u: P2(e / u), e, 1, epsabs=1e-15, epsrel=1e-13)[0]
    w2 = max(w2, abs(q2 - P2(e)) / P2(e)); w3 = abs(q3 - P3(e)) / P3(e); w1 = max(w1, w3)
check("P2 closed form vs quadrature (6 values of e)", w2 < 1e-10, f"max rel {w2:.1e}")
check("P3 closed form (dGM03 Eq 15, dGM12 Eq 4) vs quadrature (6 values of e)", w1 < 1e-10, f"max rel {w1:.1e}")

# ---------------------------------------------------------------- G2
print("\nG2  dGM03 (hep-ph/0301050)")
worst = 0.0
for _ in range(1000):
    s12, s23 = rng.uniform(0.01, 0.499, 2); s13 = rng.uniform(1e-6, 0.29)
    D13, D12, D23 = (1 - s13)**2, 1 - s12, 1 - s23            # Eqs 10-12 (s12^2, s23^2 < 1/2; c13^4 > 1/2)
    e_prod = 2 * (1 - D12) * 2 * (1 - D13) * 2 * (1 - D23)     # Eq 6: P = 2(1 - D)
    e13 = 8 * s12 * (2 * s13 - s13**2) * s23                    # Eq 13
    worst = max(worst, abs(e_prod - e13) / e13)
check("Eq 13 = product of Eqs 10-12 through Eq 6", worst < 1e-13, f"max rel {worst:.1e}")
coef = 8 * 0.3 * 0.5 * 2
check("Eq 16: 8 s12^2 s23^2 x 2 = 2.4 at s12^2 = 0.3, s23^2 = 0.5", abs(coef - 2.4) < 1e-14, f"{coef:.15f}")
e64 = 2.4 * (0.05 - 0.05**2 / 2)
p64 = P3(e64)
check("64% at the CHOOZ bound s13^2 = 0.05", round(100 * p64) == 64, f"eps = {e64:.6f}, P(KS) = {p64:.4f}")
# CKM, Table I 90% ranges: |Vub|^2 (6.2-23)e-6, sin^2 th_C 0.048-0.051, |Vcb|^2 (1.4-1.9)e-3. eps increases in each
# (all three below 1/2), so the maximum P over the box is at the upper corner.
s13c, s12c, s23c = 23e-6, 0.051, 1.9e-3
eC = 8 * s12c * (2 * s13c - s13c**2) * s23c
pC = P3(eC)
eClo = 8 * 0.048 * (2 * 6.2e-6 - 6.2e-12) * 1.4e-3
check("CKM: P(KS) over the Table I box < 6e-6", pC < 6e-6, f"max (upper corner) eps = {eC:.3e}, P = {pC:.3e}; lower corner P = {P3(eClo):.3e}")
s = np.array([1e-4, 1e-3, 0.01, 0.05])
lhs = 4 * (s - s**2 / 2); rhs = u_general((1 - s)**2)
check("Eq 18 P_1d = 4(s13^2 - s13^4/2) = 2 min(c13^4, 1 - c13^4) (Eq 7 on the flat variable)", np.abs(lhs - rhs).max() < 1e-15, f"max {np.abs(lhs - rhs).max():.1e}")
info("dGM03 P_1d at s13^2 = 0.05", f"{4*(0.05-0.05**2/2):.4f}")

# ---------------------------------------------------------------- G3
print("\nG3  dGM12 (arXiv:1204.1249)")
e0 = eps3_dgm12(0.312, 0.52, 0.023)
p0v = P3(e0)
check("eps3 = 0.054 at Eq 2 central (0.312, 0.52, 0.023)", round(e0, 3) == 0.054, f"eps3 = {e0:.6f}")
check("P3KS = 44% at Eq 2 central", round(100 * p0v) == 44, f"P3KS = {p0v:.4f}")
# Fig 1: s12^2, s23^2 over STV11 Table 1 3 sigma (0.27-0.36; 0.39-0.64, both hierarchies' rows read as 0.39-0.64);
# s13^2 over the Daya Bay 3 sigma lines. dGM12 quotes Daya Bay 0.023 +- 0.004; its 3 sigma lines are read as
# 0.023 +- 3(0.004) = [0.011, 0.035] (an assumption: the Fig 1 dotted lines are not labelled numerically).
lo12, lo23, lo13 = 0.27, 0.64, 0.011    # smallest eps: smallest s12^2, s23^2 farthest from 1/2, smallest s13^2
eMin = eps3_dgm12(lo12, lo23, lo13)
pMin = P3(eMin)
info("dGM12 '> 24% inside 3 sigma' (Fig 1 read-off; inputs not all stated)",
     f"corner (s12^2, s23^2, s13^2) = ({lo12}, {lo23}, {lo13}): eps3 = {eMin:.5f}, P3KS = {pMin:.4f} -> "
     f"{'REPRODUCED' if pMin > 0.24 else 'NOT REPRODUCED under this reading'}")
for s13lo in (0.010, 0.011, 0.012):
    info("sensitivity of the box minimum to the Daya Bay 3 sigma edge", f"s13^2 = {s13lo}: P3KS = {P3(eps3_dgm12(lo12, lo23, s13lo)):.4f}")
s13need = optimize.brentq(lambda x: P3(eps3_dgm12(lo12, lo23, x)) - 0.24, 1e-4, 0.05)
info("s13^2 edge at which the corner P3KS = 24% (s12^2 0.27, s23^2 0.64)", f"{s13need:.5f}")
# Daya Bay arXiv:1203.1669 abstract (read 2026-10-23): sin^2 2th13 = 0.092 +- 0.016(stat) +- 0.005(syst); 3 sigma edge with errors in quadrature
s22lo = 0.092 - 3 * math.hypot(0.016, 0.005)
s13db = (1 - math.sqrt(1 - s22lo)) / 2
info("Daya Bay 3 sigma edge from sin^2 2th13 (stat+syst in quadrature)", f"sin^2 2th13 = {s22lo:.4f} -> s13^2 = {s13db:.5f}: corner P3KS = {P3(eps3_dgm12(lo12, lo23, s13db)):.4f}")
info("corner with the unfolded s23^2 edge 0.39 (if the fold of 0.64 to 0.36 were not applied)", f"s13^2 = 0.011: P3KS = {P3(eps3_dgm12(lo12, 0.39, 0.011)):.4f}")
info("dGM12 P3KS maximum in the box (s12^2 0.36, s23^2 0.5, s13^2 0.035)", f"{P3(eps3_dgm12(0.36, 0.5, 0.035)):.4f}")
for lab, e2 in (("(12,23)", 2 * 0.312 * 2 * 0.48), ("(12,13)", 2 * 0.312 * 2 * (1 - 0.977**2)), ("(13,23)", 2 * 0.48 * 2 * (1 - 0.977**2))):
    info(f"dGM12 Eq 6 P2KS{lab} at Eq 2 central", f"eps2 = {e2:.4f}, P2KS = {P2(e2):.4f}")

# ---------------------------------------------------------------- G4
print("\nG4  end to end: the statistic is a Haar p-value (fraction of Haar draws with eps(U) <= eps0)")
epsU = u_general(s12sq) * u_general(c13_4) * u_general(s23sq)
for lab, e in (("dGM12 central", e0), ("dGM03 s13^2 = 0.05", e64), ("dGM12 box corner", eMin), ("e = 0.01", 0.01)):
    f = np.mean(epsU <= e); se = math.sqrt(P3(e) * (1 - P3(e)) / N)
    check(f"Haar fraction = P3KS at {lab}", abs(f - P3(e)) < 4 * se, f"{f:.5f} vs {P3(e):.5f} (4 se = {4*se:.5f})")
pk = kstest(epsU, P3).pvalue
check("eps(U) over 1e6 Haar draws has CDF P3 (KS)", pk > 0.01, f"p = {pk:.3f}")
info("what the statistic contains", "three mixing angles only (s12^2, c13^4, s23^2); delta, Majorana and unphysical phases "
     "marginalized (dGM12 below Eq 5); no mass or mass-ratio input (dGM03: 'We have nothing to say about the value of the neutrino masses')")
info("octant", "dGM12 Eq 5 folds th23 with min(s23^2, c23^2): the statistic is octant-blind by construction")

print(f"\nSUMMARY: {'ALL CHECKS PASS' if not FAIL else 'FAILED: ' + '; '.join(FAIL)}")
sys.exit(1 if FAIL else 0)
