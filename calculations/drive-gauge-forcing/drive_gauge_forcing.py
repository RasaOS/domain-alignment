#!/usr/bin/env python3
"""
drive-gauge-forcing: symbolize the framework's DRIVE, impose its symmetry, and
compute what is FORCED (the gauge principle) + where the SCALE must enter.

THE EQUATIONS (all standard; this is compact-U(1) lattice gauge-Higgs / the
Abelian Higgs / London model — the rigorous home of the demonstration):

  DRIVE (the alignment functional, = "Truth = argmin 𝓕"):
     𝓕[θ] = ∫ ½|∇θ|²      (continuum)   →   Σ_links [1 − cos(Δθ)]   (lattice XY)
     θ(x) is circle-valued = ORIENTATION (the 'Alignment' order parameter).

  GLOBAL symmetry: θ → θ + α (const).  Noether current: J^μ = ∂^μθ, ∂_μJ^μ = 0.

  GAUGE PRINCIPLE (Weyl 1929) — IF we DEMAND the symmetry hold LOCALLY, θ→θ+α(x)
  (this demand is an imposed POSTULATE, not derived from the drive):
     𝓕 is no longer invariant → a connection A_μ is forced, with
        A_μ → A_μ + (1/g)∂_μα ,  covariant derivative D_μθ = ∂_μθ − g A_μ.
     𝓛 = ½(D_μθ)² − ¼ F_μν F^μν ,   F_μν = ∂_μA_ν − ∂_νA_μ  (forced kinetic term).
     A Maxwell-like field is forced BY THE DEMAND for local symmetry — standard
     physics (this is textbook scalar QED / the Abelian-Higgs / London model),
     not a framework-specific discovery.

  SCALE — where a dimensionful number must be inserted by hand:
     complex ψ = ρe^{iθ},  V(ρ) = λ(ρ² − v²)².  (U(1) forces only V = V(ρ²);
     the double-well additionally assumes renormalizability + μ²<0 for SSB.  The
     VEV v is NOT fixed by any symmetry.)  Broken vacuum ρ=v ⇒ gauge mass
        m_A = g v .
     Symmetry fixes the RELATION m_A=g·v, never v itself. v is the sole
     dimensionful freedom; g and λ remain free dimensionless inputs.

Deterministic (seeded). numpy only. No network.
"""
import sys
import numpy as np

rng = np.random.default_rng(1618)
L = 24                                   # 2D periodic lattice L×L
G = 0.7                                  # gauge coupling g (a free dimensionless input)


def wrap(x):
    return (x + np.pi) % (2 * np.pi) - np.pi


# link differences: Δθ on x-links = θ(i+1,j) − θ(i,j); covariant = Δθ − g·A
def dtheta_x(th):
    return wrap(np.roll(th, -1, axis=0) - th)
def dtheta_y(th):
    return wrap(np.roll(th, -1, axis=1) - th)


def E_bare(th):
    return np.sum(1 - np.cos(dtheta_x(th))) + np.sum(1 - np.cos(dtheta_y(th)))


def E_cov(th, Ax, Ay):
    cx = dtheta_x(th) - G * Ax
    cy = dtheta_y(th) - G * Ay
    return np.sum(1 - np.cos(cx)) + np.sum(1 - np.cos(cy))


def gauge_transform(th, Ax, Ay, alpha):
    # θ_i → θ_i + α_i ;  A on link i→j  →  A + (α_j − α_i)/g
    th2 = wrap(th + alpha)
    Ax2 = Ax + (np.roll(alpha, -1, axis=0) - alpha) / G
    Ay2 = Ay + (np.roll(alpha, -1, axis=1) - alpha) / G
    return th2, Ax2, Ay2


def plaquette(Ax, Ay):
    # F_□ = A_x(i,j) + A_y(i+1,j) − A_x(i,j+1) − A_y(i,j)
    return (Ax + np.roll(Ay, -1, axis=0) - np.roll(Ax, -1, axis=1) - Ay)


print("=" * 76)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("drive-gauge-forcing — gauge the alignment drive; find what is forced + the scale")
print("=" * 76)

th = rng.uniform(-np.pi, np.pi, (L, L))
Ax = rng.uniform(-0.5, 0.5, (L, L))
Ay = rng.uniform(-0.5, 0.5, (L, L))
alpha = rng.uniform(-np.pi, np.pi, (L, L))       # a LOCAL gauge transform

# ---- (A) THE GAUGE PRINCIPLE: local symmetry forces the field A -------------
E_bare_before = E_bare(th)
th_g, _, _ = gauge_transform(th, Ax, Ay, alpha)[0], None, None
th_g = wrap(th + alpha)
E_bare_after = E_bare(th_g)
E_cov_before = E_cov(th, Ax, Ay)
th2, Ax2, Ay2 = gauge_transform(th, Ax, Ay, alpha)
E_cov_after = E_cov(th2, Ax2, Ay2)
print("\n(A) GAUGE PRINCIPLE — apply a LOCAL orientation shift θ_i → θ_i + α_i")
print(f"    bare drive 𝓕[θ]  (no gauge field):  {E_bare_before:.6f} → {E_bare_after:.6f}"
      f"   Δ = {E_bare_after-E_bare_before:+.4f}")
print(f"    covariant 𝓕[θ, A] (A absorbs α):    {E_cov_before:.6f} → {E_cov_after:.6f}"
      f"   Δ = {E_cov_after-E_cov_before:+.2e}")
gateA = abs(E_bare_after - E_bare_before) > 1.0 and abs(E_cov_after - E_cov_before) < 1e-10
print(f"    -> the bare drive is NOT locally invariant; the covariant one IS (Δ=0.0).")
print(f"       IF we DEMAND local invariance (a postulate), a connection A is forced to")
print(f"       restore it — Weyl's gauge principle. NOTE: this is an algebraic IDENTITY")
print(f"       (D_μθ is built to absorb α), so Δ=0.0 verifies the construction is")
print(f"       correct, not a physical prediction. GATE: {'PASS' if gateA else 'FAIL'}")

# ---- (B) the FORCED curvature (field strength) is the gauge-invariant object -
F_before = plaquette(Ax, Ay)
F_after = plaquette(Ax2, Ay2)
dF = np.max(np.abs(wrap(F_before - F_after)))
print("\n(B) FIELD STRENGTH — F_□ = curl A (the plaquette / Wilson loop)")
print(f"    max|F_□ − F'_□| under the gauge transform: {dF:.2e}")
gateB = dF < 1e-10
print(f"    -> F_μν is gauge-invariant (to 1e-10): the forced kinetic term −¼F² is")
print(f"       well-defined. (Also an IDENTITY: F=curl A, curl(grad α)=0, so 1.8e-15 is")
print(f"       roundoff of an exact cancellation.) GATE: {'PASS' if gateB else 'FAIL'}")

# ---- (C) NOETHER: the shift symmetry's current is conserved on solutions -----
# relax θ to a stationary point of E_cov (∂E/∂θ_i = 0 = discrete current divergence)
t = th.copy()
for _ in range(4000):
    Jx = np.sin(dtheta_x(t) - G * Ax)          # current on x-links
    Jy = np.sin(dtheta_y(t) - G * Ay)
    # ∂E/∂θ_i = (incoming) − (outgoing) = −div J
    grad = (Jx - np.roll(Jx, 1, axis=0)) + (Jy - np.roll(Jy, 1, axis=1))
    t = wrap(t - 0.2 * grad)
Jx = np.sin(dtheta_x(t) - G * Ax)
Jy = np.sin(dtheta_y(t) - G * Ay)
divJ = (Jx - np.roll(Jx, 1, axis=0)) + (Jy - np.roll(Jy, 1, axis=1))
print("\n(C) NOETHER — global shift symmetry ⇒ conserved current J^μ = D^μθ")
print(f"    max|∂_μ J^μ| (site divergence of the current at the relaxed solution): "
      f"{np.max(np.abs(divJ)):.2e}")
gateC = np.max(np.abs(divJ)) < 1e-6
print(f"    -> on a solution the Noether current is divergence-free (∂_μJ^μ=0 to 1e-6).")
print(f"       (This is the one non-trivial gate: stationarity of 𝓕 IS div J=0 — Noether")
print(f"       = the equation of motion.) GATE: {'PASS' if gateC else 'FAIL'}")

# ---- (D) THE SCALE — symmetry fixes V's shape, never its size v -------------
def E_hop(th_, Ax_, Ay_, rho_):
    # ρ-weighted covariant hopping energy (London / Abelian-Higgs)
    rx = rho_ * np.roll(rho_, -1, axis=0)
    ry = rho_ * np.roll(rho_, -1, axis=1)
    cx = dtheta_x(th_) - G * Ax_
    cy = dtheta_y(th_) - G * Ay_
    return np.sum(rx * (1 - np.cos(cx))) + np.sum(ry * (1 - np.cos(cy)))

print("\n(D) SCALE-ENTRY — V(ρ)=λ(ρ²−v²)²; gauge mass m_A = g·v (Higgs mechanism)")
print("      v (VEV, by hand)   argmin_ρ V   m_A²(finite-diff)   g²v²(theory)   rel.err   m_A/v")
lam = 1.0
h = 1e-4
th0 = np.zeros((L, L))
zero = np.zeros((L, L))
ok_scale = True
for v in [0.5, 1.0, 2.0, 5.0, 13.0]:
    # vacuum: minimize V(ρ)=λ(ρ²−v²)² → ρ*=v for ANY v (no symmetry selects v)
    rgrid = np.linspace(0.01, 2 * v + 1, 20000)
    rho_star = rgrid[np.argmin(lam * (rgrid**2 - v**2) ** 2)]
    rhov = np.full((L, L), v)
    # gauge mass² = (1/N_xlinks) · d²E_hop/dε² at the vacuum (uniform Ax=ε), by
    # a real finite-difference second derivative of the lattice energy:
    def Eeps(eps):
        return E_hop(th0, np.full((L, L), eps), zero, rhov)
    mA2 = (Eeps(h) - 2 * Eeps(0.0) + Eeps(-h)) / h**2 / (L * L)
    mA2_theory = (G * v) ** 2
    rel = abs(mA2 - mA2_theory) / mA2_theory
    ok_scale &= abs(rho_star - v) < 1e-2 and rel < 1e-5
    print(f"      v = {v:5.1f}          {rho_star:6.3f}       {mA2:11.5f}       "
          f"{mA2_theory:10.4f}   {rel:.1e}   {np.sqrt(mA2)/v:.4f}")
print(f"    -> argmin_ρ = v for EVERY v (the vacuum manifold is v-parametrized; no")
print(f"       symmetry prefers any v). The finite-difference gauge mass reproduces")
print(f"       m_A = g·v; the scale enters ONLY through the hand-input v.")
print(f"       GATE (mass law m_A²=g²v²): {'PASS' if ok_scale else 'FAIL'}")

# ---- (E) SCALE-FREEDOM — the theory fixes the RATIO, never the SCALE --------
print("\n(E) SCALE-FREEDOM — the structure fixes the RELATION m_A = g·v, not the values:")
ratios = [(G * v) / v for v in [0.5, 1.0, 2.0, 5.0, 13.0]]
print(f"    m_A/v across all v: {[round(r,4) for r in ratios]}  (all = g = {G}, a HARDCODED")
print(f"    free input) -> m_A/v = g is a TAUTOLOGY of m_A=gv, NOT a prediction of g.")
print(f"    -> the structure determines NEITHER g NOR v. v is the sole DIMENSIONFUL")
print(f"       freedom; g and λ remain free dimensionless inputs (λ sets a second, Higgs,")
print(f"       mass whose ratio to m_A is also unfixed). No absolute scale emerges.")

allpass = gateA and gateB and gateC and ok_scale
print("\n" + "=" * 76)
print("VERDICT:", "ALL GATES PASS." if allpass else "GATE FAILURE — see above.")
print("This is the standard Abelian-Higgs / compact-U(1) lattice gauge-Higgs result")
print("(gauge principle: Weyl 1929; photon mass: Higgs/London) — it derives NO new")
print("physics. Its honest content: the framework's drive 𝓕=∫½|∇θ|², IF its symmetry is")
print("demanded locally, LANDS ON the gauge principle — an EM-like (spin-1, U(1)) force —")
print("and locates the one dimensionful freedom at the Higgs VEV v, exactly where the")
print("Standard Model always puts it. It does not force a force from nothing, fix any")
print("coupling, or reach the scale; it names where the scale must enter.")
print("")
print("GRAVITY FIREWALL: this is the spin-1 (Maxwell-like) case ONLY. Gravity is the")
print("spin-2 / diffeomorphism case, HARDER and blocked by the Weinberg–Witten theorem")
print("(no emergent massless spin-2 from a theory with a Lorentz-covariant conserved")
print("stress tensor; GR evades it only via a covariantly-conserved pseudotensor). 'A")
print("force is forced' here MUST NOT slide into 'gravity is forced'. The graviton case")
print("is NOT shown and cannot be inferred from this U(1) success.")
print("=" * 76)
