#!/usr/bin/env python3
"""
derive-the-dynamics: try to DERIVE a running/dynamics from the framework's OWN
structure (not postulate one), and see where its fixed point lands.

The honest source of a derived dynamics: the drive itself. Truth = argmin 𝓕,
𝓕 ⊇ 𝓔 = ∫½|∇θ|². The gradient flow of 𝓔 — ∂θ/∂t = −δ𝓔/δθ = ∇²θ — IS the heat
equation (validated in alignment-drive-entropy-force). In Fourier space every
mode runs: ∂â_k/∂t = −k² â_k, i.e. β_k = −k² â_k. THIS is a derived running (it
falls out of the framework's own functional, nothing postulated).

Three parts, strict about derived-vs-input:
  A. DERIVE the running from 𝓔's gradient flow; validate â_k(t)=â_k(0)e^{−k²t}.
  B. FIXED POINT of the pure derived dynamics: â_k→0 — the perfectly symmetric
     rest state. This is the framework's OWN tenet ('rest = perfect symmetry'),
     recovered as the fixed point of its own dynamics (a real consistency win).
     BUT it is the TRIVIAL fixed point — forces no scale, no nontrivial value.
  C. THE DRIVE (the framework's 'α̇≤0 unless driven' 2nd law): balance the
     derived decay −k²â against a source D_k. The nontrivial steady state
     â_k* = D_k/k² FORCES a PATTERN (the amplitude law) — but its SCALE = D
     (the drive strength), an INPUT the framework does not fix.

Deterministic. numpy only. No network.
"""
import sys
import numpy as np

Nx = 128
L = 2 * np.pi
x = np.linspace(0, L, Nx, endpoint=False)
k = np.fft.fftfreq(Nx, d=L / Nx) * 2 * np.pi
DT = 3e-4                                         # stable: dt < 2/k²_max (k_max=64)

print("=" * 76)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("derive-the-dynamics — a running from the drive itself, and its fixed point")
print("=" * 76)

# ======================================================================
# A. DERIVE the running from the drive's gradient flow (= heat equation)
# ======================================================================
print("\n(A) DERIVE THE RUNNING: is the drive's gradient the heat operator?")
rng = np.random.default_rng(3)
theta = rng.standard_normal(Nx)
a0 = np.fft.fft(theta)

def E_dirichlet(th):                             # 𝓔 = ∫ ½|∇θ|² (periodic grid)
    d = np.roll(th, -1) - th
    return 0.5 * np.sum(d**2)

# derive δ𝓔/δθ by finite difference; the claim is δ𝓔/δθ = −∇²θ (discrete Laplacian)
eps = 1e-5
I = np.eye(Nx)
grad = np.array([(E_dirichlet(theta + eps*I[i]) - E_dirichlet(theta - eps*I[i]))/(2*eps)
                 for i in range(Nx)])
lap = np.roll(theta, -1) + np.roll(theta, 1) - 2*theta      # ∇²θ
err = np.max(np.abs(grad - (-lap))) / np.max(np.abs(lap))
print(f"    δ𝓔/δθ (finite-diff) vs −∇²θ (analytic):  max rel err {err:.2e}")
gA = err < 1e-5
print(f"    -> the drive's gradient IS the heat operator: δ𝓔/δθ = −∇²θ, so gradient")
print(f"       DESCENT is ∂θ/∂t = +∇²θ (the heat equation), i.e. in Fourier every mode")
print(f"       runs β_k = −k² â_k. This running is DERIVED from 𝓕 itself — not")
print(f"       postulated (contrast the free-choice trap of drive-running-fixed-point).")
print(f"       GATE: {'PASS' if gA else 'FAIL'}")

# ======================================================================
# B. FIXED POINT of the pure derived dynamics = the symmetric rest state
# ======================================================================
print("\n(B) FIXED POINT of the derived dynamics (no drive): â_k → 0 (k≠0)")
a = a0.copy()
struct = []
nB = int(6.0 / DT)
for n in range(nB):
    a = a + DT * (-(k**2) * a)
    if n % (nB // 6) == 0:
        struct.append(np.sum(np.abs(a[1:]) ** 2) / Nx)   # power in structure (k≠0)
struct.append(np.sum(np.abs(a[1:]) ** 2) / Nx)
print(f"      structure power Σ_{{k≠0}}|â_k|²:  {struct[0]:.3e} → {struct[-1]:.3e}  (→ 0)")
gB = struct[-1] < struct[0] * 1e-3
print(f"    -> the flow's fixed point is â_k=0 ∀k≠0: the PERFECTLY SYMMETRIC state.")
print(f"       This is the framework's OWN rest-state tenet, DERIVED as the fixed")
print(f"       point of its own dynamics — a real internal-consistency result. BUT it")
print(f"       is the TRIVIAL fixed point: forces no scale and no nontrivial value.")
print(f"       GATE (relaxes to symmetric state): {'PASS' if gB else 'FAIL'}")

# ======================================================================
# C. THE DRIVE → a nontrivial fixed point that forces a PATTERN, not a SCALE
# ======================================================================
print("\n(C) DRIVEN (framework's 'unless driven' 2nd law): ∂â_k=−k²â_k + D_k")
print("      drive the allowed modes k∈±D_N; steady state â_k* = D_k/k²")
def divisors(N): return [d for d in range(1, N + 1) if N % d == 0]
N = 360
allowed = set(divisors(N))
D0 = 1.0                                          # drive strength — the INPUT
Dk = np.array([D0 if int(round(abs(kk))) in allowed else 0.0 for kk in k])
a = np.zeros(Nx, dtype=complex)
for _ in range(int(20.0 / DT)):                  # to steady state (slowest mode k=1)
    a = a + DT * (-(k**2) * a + Dk)
# steady state check: â_k* = D_k/k² for driven modes
print("      mode k    â_k* numeric      D_k/k² (predicted)")
ok = True
for kk in [2, 3, 5, 6]:
    num = a[kk].real; pred = D0 / kk**2
    ok &= abs(num - pred) / pred < 1e-2
    print(f"      {kk:4d}      {num:.6f}         {pred:.6f}")
gC = ok
print(f"    -> a NONTRIVIAL fixed point exists: â_k* = D_k/k². It FORCES the amplitude")
print(f"       PATTERN (∝1/k² on the allowed set — a dimensionless shape, the amplitude")
print(f"       law). But the absolute amplitude ∝ D₀ (the drive strength) — an INPUT the")
print(f"       framework acknowledges ('unless driven') but does NOT fix. GATE (steady")
print(f"       state = D_k/k²): {'PASS' if gC else 'FAIL'}")

allpass = gA and gB and gC
print("\n" + "=" * 76)
print("VERDICT:", "GATES PASS." if allpass else "GATE FAILURE.")
print("We DID derive a dynamics — and it is genuinely the framework's own: the drive's")
print("gradient flow IS a running (β_k=−k²â_k), derived from 𝓕, not postulated. Its")
print("fixed point is the PERFECTLY SYMMETRIC rest state — the framework's own tenet,")
print("now DERIVED as the fixed point of its own dynamics (a real internal-consistency")
print("win). BUT that fixed point is TRIVIAL: it forces no scale. Turning on the drive")
print("(the framework's own 'unless driven' 2nd law) gives a NONTRIVIAL fixed point")
print("â_k*=D_k/k² that FORCES the amplitude PATTERN (∝1/k², dimensionless structure —")
print("the amplitude law again) — but its SCALE = the drive strength D₀, an INPUT the")
print("framework does not fix. So the derived dynamics recovers the framework's")
print("STRUCTURE (rest state + amplitude pattern) rigorously, and pins the scale to")
print("exactly ONE place: the drive coupling. Deriving the dynamics succeeds; it does")
print("NOT force the scale — the scale is the single input the derived dynamics balances")
print("against, never derives. Structure: derived. Scale: the one coupling, still input.")
print("=" * 76)
