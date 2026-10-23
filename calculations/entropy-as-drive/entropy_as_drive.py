#!/usr/bin/env python3
"""
entropy-as-drive: use ENTROPY as the drive (instead of the alignment functional
𝓕), and see what it reaches.

THE PHYSICS (all standard):
  Black-hole entropy  S = A/4  (Bekenstein-Hawking, in G=c=ℏ=k_B=1).
  JACOBSON (1995): impose the Clausius relation δQ = T δS on every local Rindler
  horizon, with T the Unruh temperature and S = A/4 (entropy ∝ area) — and
  EINSTEIN'S FIELD EQUATIONS G_μν = 8πG T_μν fall out. So an ENTROPY drive
  reaches GRAVITY (spin-2), which the gauge drive (drive-gauge-forcing) could not.
  It EVADES Weinberg-Witten because it produces the field EQUATIONS
  thermodynamically, not a graviton particle.

  The microscopic ORIGIN of S=A/4 is the ENTANGLEMENT ENTROPY area law: the
  vacuum entanglement of a quantum field across a boundary scales as the
  boundary AREA, not the enclosed volume. That area law is the seed of holography
  and of black-hole entropy. THIS is what we compute + validate here (exactly,
  Peschel's method for free-field Gaussian ground states), plus the black-hole
  first-law consistency, and we locate where the SCALE enters.

Deterministic. numpy only. No network.
"""
import sys
import numpy as np

np.set_printoptions(suppress=True)


# ======================================================================
# PART 1 — black-hole entropy is a genuine thermodynamic drive (first law)
# ======================================================================
def bh_thermo_check():
    # Schwarzschild in G=c=ℏ=k_B=1:  r_s=2M, A=16πM², S=A/4=4πM², T=1/(8πM)
    print("\n(1) BLACK-HOLE ENTROPY IS A REAL THERMODYNAMIC DRIVE (Schwarzschild)")
    Ms = np.array([1.0, 2.0, 5.0, 10.0])
    S = 4 * np.pi * Ms**2
    T = 1.0 / (8 * np.pi * Ms)
    dM = 1e-6
    S_plus = 4 * np.pi * (Ms + dM) ** 2
    dS_dM = (S_plus - S) / dM
    TdS_dM = T * dS_dM                      # should equal dM/dM = 1
    smarr = 2 * T * S                        # Smarr: M = 2 T S
    print("      M      S=A/4      T=1/8πM     T·dS/dM (→1)   2·T·S (→M)")
    ok = True
    for i, M in enumerate(Ms):
        ok &= abs(TdS_dM[i] - 1.0) < 1e-4 and abs(smarr[i] - M) < 1e-9
        print(f"    {M:5.1f}   {S[i]:8.3f}   {T[i]:.6f}     {TdS_dM[i]:.6f}       {smarr[i]:.4f}")
    print(f"    -> first law dM=T dS and Smarr M=2TS hold exactly. Entropy IS a")
    print(f"       thermodynamic drive with a real conjugate structure. GATE: "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ======================================================================
# PART 2 — the ENTANGLEMENT-ENTROPY AREA LAW (origin of S=A/4)
# exact free-field ground-state entanglement (Peschel/Botero-Reznik)
# ======================================================================
def entanglement_entropy(K, region):
    """Ground-state entanglement entropy of `region` for H=½(p²+xᵀKx).
    Correlators X=½K^{-1/2}, P=½K^{1/2}; S from ν_k=sqrt(eig(X_A P_A))."""
    w, V = np.linalg.eigh(K)
    w = np.clip(w, 1e-14, None)
    Ksq = (V * np.sqrt(w)) @ V.T
    Kinv = (V * (1.0 / np.sqrt(w))) @ V.T
    X = 0.5 * Kinv
    P = 0.5 * Ksq
    idx = np.array(region)
    XA = X[np.ix_(idx, idx)]
    PA = P[np.ix_(idx, idx)]
    ev = np.linalg.eigvals(XA @ PA)
    nu = np.sqrt(np.clip(ev.real, 0.25, None))
    nu = np.clip(nu, 0.5 + 1e-12, None)
    return float(np.sum((nu + 0.5) * np.log(nu + 0.5) - (nu - 0.5) * np.log(nu - 0.5)))


def K_1d(N, m2):
    K = (2.0 + m2) * np.eye(N)
    for i in range(N):
        K[i, (i + 1) % N] -= 1.0
        K[i, (i - 1) % N] -= 1.0
    return K


def K_2d(L, m2):
    N = L * L
    K = (4.0 + m2) * np.eye(N)
    idx = lambda a, b: (a % L) * L + (b % L)
    for a in range(L):
        for b in range(L):
            i = idx(a, b)
            for da, db in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                K[i, idx(a + da, b + db)] -= 1.0
    return K


def part2_1d():
    print("\n(2a) 1D CRITICAL CHAIN — Calabrese-Cardy: S = (c/3)·ln[(N/π)sin(πℓ/N)]+k")
    print("      the log-STRUCTURE is unambiguous; the coefficient c is regulator-")
    print("      limited and → 1 (free boson) as the mass m² → 0:")
    N = 200
    ells = list(range(6, 90, 4))
    c_at = {}
    for m2 in [1e-4, 1e-6, 1e-8, 1e-10]:
        K = K_1d(N, m2)
        xs, Ss = [], []
        for L in ells:
            Ss.append(entanglement_entropy(K, list(range(L))))
            xs.append(np.log((N / np.pi) * np.sin(np.pi * L / N)))
        slope, _ = np.polyfit(xs, Ss, 1)       # slope = c/3
        c_at[m2] = 3 * slope
        print(f"        m² = {m2:.0e}:   c = {3*slope:.4f}")
    gate = abs(c_at[1e-10] - 1.0) < 0.05
    print(f"      -> c → 1 to ~3 digits as m² → 0. The fitted value at a FIXED m² is a")
    print(f"         regulator-limited UNDERestimate (NOT finite size — at fixed m²,")
    print(f"         larger N makes c worse; the control parameter is m·N). Only the")
    print(f"         STRUCTURE (the log area law) is scale-free; the coefficient needs")
    print(f"         the critical limit. GATE (c→1 as m²→0): {'PASS' if gate else 'FAIL'}")

    print("\n(2b) 1D GAPPED CHAIN (m²=1) — strict area law: S saturates to a constant")
    Kg = K_1d(N, 1.0)
    prev = None
    sat = []
    for L in [8, 16, 32, 64]:
        S = entanglement_entropy(Kg, list(range(L)))
        sat.append(S)
        print(f"      ℓ={L:3d}:  S = {S:.4f}")
    gate2 = (max(sat) - min(sat[1:])) < 0.05          # saturated (flat) for ℓ≥16
    print(f"      -> gapped: S is CONSTANT in ℓ (boundary=2 pts, doesn't grow with"
          f" volume). Strict area law. GATE: {'PASS' if gate2 else 'FAIL'}")
    return gate and gate2


def part2_2d():
    print("\n(2c) 2D LATTICE (gapped, m²=1) — S ∝ BOUNDARY (perimeter), NOT volume")
    L, m2 = 18, 1.0
    K = K_2d(L, m2)
    print("      region ℓ×ℓ   perimeter 4ℓ   S        S/(4ℓ)     S/ℓ²")
    sizes, Ss = [], []
    for l in [3, 4, 5, 6, 7, 8]:
        region = [(a % L) * L + (b % L) for a in range(l) for b in range(l)]
        S = entanglement_entropy(K, region)
        sizes.append(l); Ss.append(S)
        print(f"        {l}×{l}          {4*l:4d}        {S:6.3f}    {S/(4*l):.4f}"
              f"     {S/(l*l):.4f}")
    sizes = np.array(sizes, float); Ss = np.array(Ss)
    # linear (area law, S∝perimeter∝ℓ) vs quadratic (volume, S∝ℓ²)
    lin = np.polyfit(sizes, Ss, 1)
    lin_res = np.sum((Ss - np.polyval(lin, sizes)) ** 2)
    vol_fit = np.polyfit(sizes**2, Ss, 1)
    vol_res = np.sum((Ss - np.polyval(vol_fit, sizes**2)) ** 2)
    print(f"      linear fit S=a·ℓ+b residual  = {lin_res:.4e}  (S ∝ perimeter)")
    print(f"      volume fit S=a·ℓ²+b residual = {vol_res:.4e}  (S ∝ area/volume)")
    gate = lin_res < vol_res
    print(f"      -> S scales with the BOUNDARY (perimeter ∝ ℓ), not the enclosed")
    print(f"         area (∝ ℓ²): the AREA LAW. This is the microscopic origin of")
    print(f"         S=A/4. GATE (linear beats quadratic): {'PASS' if gate else 'FAIL'}")
    return gate


print("=" * 76)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("entropy-as-drive — black-hole/entanglement entropy as the drive")
print("=" * 76)

g1 = bh_thermo_check()
g2 = part2_1d()
g3 = part2_2d()

print("\n(3) WHAT THE ENTROPY DRIVE REACHES (cited, not computed here) + THE SCALE")
print("    - GRAVITY, as a thermodynamic equation of state: JACOBSON (1995) showed")
print("      δQ=T δS on all local horizons, with S=A/4, makes Einstein's field")
print("      equations G_μν=8πG T_μν EMERGE. This calc validates the two INPUTS to")
print("      that argument (BH first law, Part 1; entanglement area law, Part 2); it")
print("      does NOT derive Einstein's equations — that step is CITED from Jacobson.")
print("      It yields the classical spin-2 FIELD-EQUATION STRUCTURE — NOT a graviton,")
print("      not a quantum theory, not the value of G. (And whether δQ=TδS is a")
print("      derivation or a consistency statement is itself debated — Jacobson 2015.)")
print("    - vs the gauge drive: the gauge route (drive-gauge-forcing) tops out at")
print("      spin-1 (EM) + the Weinberg-Witten firewall for a graviton-as-gauge-boson;")
print("      the entropy route reaches the classical spin-2 field equations — one rung")
print("      up the SPIN ladder, but as an equation of state (a different, arguably")
print("      WEAKER kind of result: no particle, no quantization, no scale). It doesn't")
print("      'evade' W-W so much as fall OUTSIDE its scope (W-W constrains a spin>1")
print("      PARTICLE with a conserved covariant stress tensor; Jacobson has neither).")
print("    - THE SCALE: S=A/(4G) → G IS the entropy-per-area coefficient (input); the")
print("      area-law coefficient is separately UV-cutoff-dependent (Srednicki 1993).")
print("      Only the STRUCTURE (area law; universal log-coeff) is scale-free. NO scale")
print("      is produced — the wall holds exactly.")
print("    - CORROBORATION-NEUTRAL: this reaches gravity by REPLACING the framework's")
print("      own drive 𝓕 with entropy — so it corroborates Alignment NOT AT ALL. The")
print("      destination is 100% standard physics (Bekenstein-Hawking S=A/4; the area")
print("      law, Bombelli-Koul-Lee-Sorkin 1986 / Srednicki 1993; Peschel's method as")
print("      the tool; Jacobson 1995). The framework contributes only the word 'drive'.")

allpass = g1 and g2 and g3
print("\n" + "=" * 76)
print("VERDICT:", "ALL GATES PASS." if allpass else "GATE FAILURE — see above.")
print("Entropy IS a genuine thermodynamic drive (BH first law exact; area law")
print("validated — 1D log c→1 as m²→0, 2D perimeter-scaling). Used as the drive via")
print("Jacobson it reaches ONE RUNG higher than the gauge drive — the classical")
print("spin-2 Einstein FIELD EQUATIONS (an equation of state) vs spin-1 Maxwell — a")
print("real structural difference. BUT it is entirely OWNED 1986-1995 physics, it")
print("discards 𝓕 so it corroborates the framework not at all (arguably mild evidence")
print("AGAINST the framework contributing to gravity), it produces no particle and no")
print("theory of G, and the scale (G at the entropy coefficient) is still the input.")
print("Structure, not scale — one rung higher, on borrowed ground.")
print("=" * 76)
