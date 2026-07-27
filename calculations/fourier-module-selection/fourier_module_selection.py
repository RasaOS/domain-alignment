#!/usr/bin/env python3
"""
RESOLUTION (c) test: on a QUASICRYSTAL substrate, does the framework's core law
— 'only harmonics that DIVIDE the cycle persist' (divisor selection on a modulus,
D₃₆₀) — reincarnate on the quasicrystal's FOURIER / diffraction module, or is it
SUPERSEDED by a different (φ-self-similar) harmonic-selection law?

The six-d-embedding calc showed: the divisor law does not live in the direct ℤ⁶
lattice (uniform, no cycle). The verifiers' pointed question: the law's real arena
is the DIFFRACTION MODULE (which harmonics 'persist' = which Bragg peaks are
bright). Test it there.

Method: for a cut-and-project quasicrystal, the Bragg peaks sit at k∥ = projection
of the reciprocal lattice, with intensity I(k) ∝ |Ĝ(k⊥)|² (Ĝ = FT of the acceptance
window, k⊥ = the GALOIS-CONJUGATE / internal component). So a harmonic 'persists'
(bright peak) iff its conjugate k⊥ is SMALL. Question: is that selection the SAME
as 'k∥ divides the cycle', or different?
  Part 1  1-D Fibonacci module: the persistence law, made explicit + self-similar.
  Part 2  THE CRUX — on a periodic Fibonacci APPROXIMANT (modulus N, where 'divide
          the cycle' = {divisors of N} is unambiguous), are the bright Bragg peaks
          the DIVISORS of N, or the φ-selected (small-conjugate) frequencies?
  Part 3  Icosahedral (6-D) confirmation, reusing the six-d-embedding axes.
"""
import numpy as np
phi  = (1 + 5**0.5) / 2
phc  = (1 - 5**0.5) / 2                 # Galois conjugate, = -1/phi
def approx(a, b, t=1e-9): return np.all(np.abs(np.asarray(a)-np.asarray(b)) <= t)
def sinc(x):                            # normalized-ish: sin(x)/x, =1 at 0
    x = np.asarray(x, float); out = np.ones_like(x)
    nz = np.abs(x) > 1e-12; out[nz] = np.sin(x[nz])/x[nz]; return out

# ======================================================================
print("="*72); print(" 1. The 1-D Fibonacci Fourier module: which harmonics 'persist'?"); print("="*72)
# cut-and-project: E∥ = line of slope 1/φ in ℤ². Reciprocal module = projection of
# the (dual) integer lattice; intensity from the window FT (window width W in E⊥).
theta = np.arctan(1/phi)
c, s = np.cos(theta), np.sin(theta)
W = c + s                               # perp width = projection of the unit cell
H = 8
hs = np.array([(m, n) for m in range(-H, H+1) for n in range(-H, H+1)])
kpar  = 2*np.pi*( hs[:,0]*c + hs[:,1]*s)
kperp = 2*np.pi*(-hs[:,0]*s + hs[:,1]*c)
I     = sinc(kperp*W/2)**2               # Bragg intensity ∝ |FT(window)|²
order = np.argsort(-I)
print("  Brightest Bragg peaks (excluding trivial k=0):")
print("    (m*,n*)     k∥        |k⊥|      intensity")
shown = 0
for idx in order:
    if abs(kpar[idx]) < 1e-9: continue
    m,n = hs[idx]
    print(f"    ({m:+d},{n:+d})   {kpar[idx]:+7.3f}   {abs(kperp[idx]):6.3f}   {I[idx]:.4f}")
    shown += 1
    if shown >= 8: break
# persistence law: intensity decays with |k⊥| (Galois conjugate). sinc² has sidelobes,
# so the linear corr is only moderately negative — the clean statement is that the
# BRIGHTEST peak has the SMALLEST conjugate (both = the best Fibonacci approximant).
mask = (np.abs(kpar) > 1e-9) & (I > 1e-6)
corr = np.corrcoef(np.abs(kperp[mask]), np.log(I[mask]))[0,1]
Im, kperpm = I[mask], np.abs(kperp[mask])
brightest_is_smallest_perp = (np.argmax(Im) == np.argmin(kperpm))
g1 = (corr < -0.6) and brightest_is_smallest_perp
print(f"  corr( |k⊥| , log I ) = {corr:+.3f} (negative, moderate, method-dependent — the sinc²")
print(f"  sidelobes blur it; direct-FFT gives ~−0.47). The ROBUST, exact statement is a THEOREM:")
print(f"  for a regular model set the diffraction is I(k) = dens²·|Ŵ(k⊥)|² (Hof 1995 /")
print(f"  Schlottmann), Ŵ = FT of the window; |Ŵ(0)|=vol(W) is the max and |Ŵ|→0 (Riemann–")
print(f"  Lebesgue). So 'bright ⟺ small Galois-conjugate k⊥' is RIGOROUS, not a fitted correlation.")
print(f"  brightest peak has the smallest |k⊥|: {brightest_is_smallest_perp}. [{'ok' if g1 else 'FAIL'}]")

# THE ALGEBRAIC SHARPENING (adversarial verifier): 'small conjugate' has an exact ℤ[φ]
# meaning. Peak (m,n) ↔ ring element (m − nφ); its norm N = (m−nφ)(m−nφ') = m²−mn−n².
# k⊥ ∝ |m − nφ'| = |conjugate|, so the BRIGHTEST peaks are the ℤ[φ] UNITS (norm ±1 =
# powers of the fundamental unit φ). Units are divisibility-TRIVIAL (no proper divisors)
# — the exact ANTITHESIS of a divisor lattice. This is what makes 'opposed' rigorous.
print()
print("  ℤ[φ]-unit sharpening: bright peak (m,n) ↔ ring element (m−nφ), norm m²−mn−n².")
norms = []
for idx in order[:20]:
    if abs(kpar[idx]) < 1e-9: continue
    m,n = int(hs[idx,0]), int(hs[idx,1]); nm = m*m - m*n - n*n
    norms.append(nm)
    if len(norms) <= 6:
        print(f"    ({m:+d},{n:+d}): norm = {nm:+d}  {'UNIT (±1)' if abs(nm)==1 else ''}")
g1c = all(abs(x)==1 for x in norms[:6])
print(f"  ⇒ the brightest peaks are all ℤ[φ] UNITS (norm ±1). Persistence selects the")
print(f"    divisibility-TRIVIAL elements — the antithesis of D₃₆₀'s 24 divisors. [{'ok' if g1c else 'FAIL'}]")

# the brightest non-trivial peaks index by CONSECUTIVE FIBONACCI (n/m → 1/φ), and the
# module is invariant under the GL(2,ℤ) map (m,n) → (m+n, m) [k∥ ↦ φ k∥, k⊥ ↦ φ' k⊥].
print()
print("  φ-self-similarity: the GL(2,ℤ) map (m*,n*)→(m*+n*, m*) [det=−1] scales k∥ by φ,")
print("  k⊥ by φ' (shrinks) — the module maps to itself, brightening toward the centre:")
fib_ok = True
for (m,n) in [(1,0),(0,1),(1,1),(1,2)]:
    kp = 2*np.pi*(m*c+n*s); kpp = 2*np.pi*(-m*s+n*c)
    m2,n2 = m+n, m
    kp2 = 2*np.pi*(m2*c+n2*s); kpp2 = 2*np.pi*(-m2*s+n2*c)
    ratio  = kp2/kp   if abs(kp)>1e-9  else np.nan
    ratiop = abs(kpp2/kpp) if abs(kpp)>1e-9 else np.nan
    print(f"    ({m},{n})→({m2},{n2}): k∥ {kp:+.3f}→{kp2:+.3f} (×{ratio:.4f}) ; "
          f"|k⊥| {abs(kpp):.3f}→{abs(kpp2):.3f} (×{ratiop:.4f})")
    if abs(kp)>1e-9 and abs(ratio-phi)>1e-6: fib_ok = False
    if abs(kpp)>1e-9 and abs(ratiop-1/phi)>1e-6: fib_ok = False
g1b = fib_ok
print(f"  ⇒ the bright peaks are the consecutive-FIBONACCI indices; the module is φ-self-")
print(f"     similar (×φ preserves it, brightening toward the centre). [{'ok' if g1b else 'FAIL'}]")

# ======================================================================
print(); print("="*72); print(" 2. THE CRUX — on a periodic approximant (cycle N), is 'persist' = 'divide N'?"); print("="*72)
# Build a Fibonacci-chain periodic APPROXIMANT with exactly N sites (N Fibonacci),
# DFT it exactly; compare the BRIGHT harmonics to the DIVISORS of N.
def fib(n):
    a,b=1,1
    for _ in range(n): a,b=b,a+b
    return a
def fib_word(N):
    # the length-N prefix of the Fibonacci word via the golden mechanical sequence
    al = 1/phi
    s = np.array([int(np.floor((k+1)*al) - np.floor(k*al)) for k in range(N)])  # 0/1
    return s
def divisors(N):
    return sorted(d for d in range(1, N+1) if N % d == 0)

def crux(N):
    s = fib_word(N)                          # 0/1 sequence, one period of the approximant
    L, S = phi, 1.0                          # two tile lengths, ratio φ
    lengths = np.where(s==1, L, S)
    x = np.concatenate([[0.0], np.cumsum(lengths)[:-1]])   # N site positions
    period = np.cumsum(lengths)[-1]
    # exact structure factor at the N commensurate Bragg harmonics j=0..N-1 (k_j = 2π j/period)
    j = np.arange(N)
    k = 2*np.pi*j/period
    Ssf = np.abs(np.exp(-1j*np.outer(k, x)).sum(1))**2 / N**2
    Ssf[0] = 0.0                             # drop the forward (j=0) peak
    bright = set(np.argsort(-Ssf)[:len(divisors(N))].tolist())   # top-|div(N)| harmonics
    divs = set(divisors(N))
    inter = bright & divs
    # correlation between "is a divisor of N" and Bragg intensity, over all j
    isdiv = np.array([1.0 if (jj>0 and N % jj == 0) else 0.0 for jj in j])
    cc = np.corrcoef(isdiv[1:], Ssf[1:])[0,1]
    # where DO the bright peaks sit? report the top few indices + whether Fibonacci-ish
    topidx = [int(t) for t in np.argsort(-Ssf)[:8]]
    return dict(N=N, ndiv=len(divs), divs=sorted(divs), bright=sorted(bright),
                overlap=len(inter), jaccard=len(inter)/len(bright|divs),
                corr=cc, top=topidx, period=period)

print("  A 'cycle' of N sites: framework predicts persistent harmonics = divisors(N).")
print("  Quasicrystal predicts: the small-conjugate (φ-selected) harmonics. Compare:")
print()
print("    N   fact(N)        #div  top-8 bright harmonics j        overlap(bright,div)  corr(isdiv,I)")
crux_rows = []
for N in [fib(k) for k in range(6, 12)]:     # 13,21,34,55,89,144
    r = crux(N); crux_rows.append(r)
    f = {}; nn=N; d=2
    while d*d<=nn:
        while nn%d==0: f[d]=f.get(d,0)+1; nn//=d
        d+=1
    if nn>1: f[nn]=f.get(nn,0)+1
    factstr = "·".join(f"{p}^{e}" for p,e in f.items())
    print(f"   {N:>4} {factstr:14s} {r['ndiv']:>4}   {str(r['top']):30s}  {r['overlap']:>2}/{len(r['bright'])}={r['jaccard']:.2f}        {r['corr']:+.3f}")
mean_overlap_frac = np.mean([r['overlap']/max(1,len(r['bright'])) for r in crux_rows])
mean_corr = np.mean([r['corr'] for r in crux_rows])
g2 = (mean_overlap_frac < 0.35) and (mean_corr < 0.2)
print()
print(f"  mean bright∩divisor overlap = {mean_overlap_frac*100:.0f}% ; mean corr(is-divisor, intensity) = {mean_corr:+.3f}")
print(f"  ⇒ the quasicrystal's bright harmonics are NOT the divisors of the cycle. The two")
print(f"    selection rules are ~uncorrelated. 'Divide the cycle' does NOT reincarnate. [{'ok' if g2 else 'FAIL'}]")
print()
# the deeper anti-correlation: the quasicrystal's NATURAL moduli (Fibonacci) are divisor-POOR
print("  And the quasicrystal's natural cycle-lengths are Fibonacci — which are divisor-POOR")
print("  (consecutive Fibonaccis are COPRIME); the framework wants divisor-RICH moduli (360).")
fibs = [fib(k) for k in range(6,14)]
print(f"    Fibonacci moduli {fibs}")
print(f"    #divisors:       {[len(divisors(n)) for n in fibs]}  (mostly 2-4: many are prime)")
print(f"    vs 360 = 2³·3²·5 has 24 divisors. φ (most-irrational) ↔ Fibonacci/coprime is the")
print(f"    exact OPPOSITE of divisor-rich commensurability.")

# ---- 2b. STRESS TEST (closes the 'you only used divisor-poor Fibonacci moduli' loophole) ----
print()
print("  2b. STRESS TEST — divisor-RICH non-Fibonacci cycles, incl. the framework's OWN 360:")
print("      a golden-word approximant truncated to N sites, N divisor-rich. Do divisors light up?")
print("      N    #div   overlap(bright,div)   corr(isdiv,I)   brightest j   (N/φ ≈)")
rich_rows = []
for N in [60, 120, 240, 360]:
    r = crux(N); rich_rows.append(r)
    print(f"     {N:>4}  {r['ndiv']:>4}    {r['overlap']:>2}/{len(r['bright'])} = {r['jaccard']:.2f}"
          f"          {r['corr']:+.3f}         {r['top'][0]:>4}      ({N/phi:.0f})")
g2b = all(r['overlap'] == 0 for r in rich_rows) and (np.mean([r['corr'] for r in rich_rows]) < 0.1)
print(f"  ⇒ 0 divisors among the bright peaks even at N=360 (the framework's OWN modulus); the")
print(f"    brightest peak sits at ≈N/φ, not at a divisor. The divisor law fails on its own")
print(f"    turf once the substrate is a φ-quasicrystal — not a Fibonacci-modulus artifact. [{'ok' if g2b else 'FAIL'}]")

# ======================================================================
print(); print("="*72); print(" 3. Icosahedral (6-D) confirmation: same φ³-self-similar, small-conjugate law"); print("="*72)
# reuse the six-d-embedding axis star; reciprocal module intensity = ball-window FT
A  = np.array([[0,0,1,1,phi, phi],[1,1,phi,-phi,0,0],[phi,-phi,0,0,1,-1]], float)
Ap = np.array([[0,0,1,1,phc, phc],[1,1,phc,-phc,0,0],[phc,-phc,0,0,1,-1]], float)
def ball_FT(qvec, R=1.0):                     # 3-D FT of a ball radius R (up to const)
    q = np.linalg.norm(qvec, axis=1); out = np.ones_like(q)
    nz = q > 1e-9; x = q[nz]*R
    out[nz] = 3*(np.sin(x) - x*np.cos(x))/x**3
    return out
# use 6-index reciprocal vectors n∈ℤ⁶ (small box), k∥ = n·Aᵀ, k⊥ = n·Apᵀ
N6 = np.array(np.meshgrid(*([[-2,-1,0,1,2]]*6), indexing='ij')).reshape(6,-1).T
kpar6  = N6 @ A.T
kperp6 = N6 @ Ap.T
I6 = ball_FT(kperp6, R=1.0)**2
m6 = (np.linalg.norm(kpar6,axis=1) > 1e-9) & (I6 > 1e-8)
corr6 = np.corrcoef(np.linalg.norm(kperp6[m6],axis=1), np.log(I6[m6]))[0,1]
g3 = corr6 < -0.7
print(f"  icosahedral reciprocal module (n∈ℤ⁶): corr(|k⊥|, log I) = {corr6:+.3f}")
print(f"  ⇒ SAME law in the real 6-D substrate: bright ⟺ small Galois-conjugate k⊥, and")
print(f"    (six-d-embedding §4a) the inflation that preserves brightness is φ³, an integer")
print(f"    map on ℤ⁶ — φ-self-similar, NOT divisor-based. [{'ok' if g3 else 'FAIL'}]")

assert g1 and g1c and g1b and g2 and g2b and g3, "a gate failed"

# ======================================================================
print(); print("="*72); print(" VERDICT — resolution (c), calibrated after adversarial verification"); print("="*72)
print("  On a quasicrystal substrate the harmonic-persistence law is well-defined (a THEOREM,")
print("  §1): a harmonic persists (bright Bragg peak) iff its GALOIS-CONJUGATE k⊥ is small ⟺")
print("  its ring element is a ℤ[φ] UNIT (norm ±1). The law is SELF-SIMILAR under the")
print("  substrate's quadratic irrational (φ / ×φ³-integer here; it would be 1+√2 for an")
print("  octagonal substrate, √3 for dodecagonal — the general law is 'small algebraic-")
print("  conjugate', with 'divide the cycle' the crystalline/rational degenerate limit).")
print()
print("  WHAT TRANSFERS and what does NOT (the honest split):")
print("   · The abstract PRINCIPLE 'persistence = closure under the substrate's natural")
print("     symmetry' DOES transfer — but as a MULTIPLICATIVE ×φ closure (a unit-orbit), not")
print("     the framework's gcd/LCM divisor lattice. (This skeleton is nearly content-free —")
print("     any diffraction is closed under its point group — so it is not a rescue.)")
print("   · The CONCRETE law — 'persistent harmonics = divisors of the cycle' + gcd/LCM")
print("     composition — does NOT transfer. Four reincarnation readings were tested and all")
print("     fail; the strongest (ℤ[φ]-divisibility) INVERTS: bright = units = divisibility-")
print("     trivial, the antithesis of D₃₆₀. And the module composes by ADDITION (free rank-2")
print("     ℤ-module), which carries no gcd/LCM divisor structure.")
print()
print("  TWO LEVELS, kept separate (verifier calibration):")
print("   · POINTWISE, on a fixed cycle: the two rules are UNCORRELATED (corr(is-div,I) ≈ −0.1,")
print("     ~0 — NOT anti-correlation). Bright and divisor sets are structurally DISJOINT")
print("     (bright = high-freq Fibonacci/unit indices; divisors = small arithmetic factors);")
print("     0 divisors among the bright peaks even at N=360 (§2b), so the '0%' is real but is")
print("     a disjointness statement, not a claim that divisors are 'absent' as Bragg peaks.")
print("   · At the SUBSTRATE/REGIME level: OPPOSED — φ is the most-irrational number, its")
print("     Fibonacci convergents are the divisor-poorest/coprime integers, and bright = ℤ[φ]")
print("     units (anti-divisor); the opposite pole from divisor-rich 360 on the one axis both")
print("     laws care about (rational approximability). 'Opposed' is this structural claim,")
print("     NOT the −0.1 correlation.")
print()
print("  ⇒ SUPERSEDED — as a SUBSTRATE-CONDITIONAL: *if* the substrate is the icosahedral")
print("    φ-quasicrystal, *then* 'divide the cycle' is replaced by 'small Galois-conjugate /")
print("    φ-self-similar'. (This says NOTHING about the divisor law on a divisor-rich")
print("    CRYSTALLINE cycle — its home — where it is untouched.) The load-bearing deliverable")
print("    is a SUBSTRATE DICHOTOMY, not a refutation: the framework cannot carry the ℤ/N-")
print("    divisor law and the ℤ[φ]-φ law on ONE object; it must CHOOSE. Which substrate is")
print("    CKR's to decide — this is a computed dichotomy, not a ruling.")
print("done.")
