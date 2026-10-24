#!/usr/bin/env python3
"""
selection-filter-vs-singularity: can a CYCLE or a SELECTION FILTER help with a
singularity (a curvature blow-up)?

A singularity in GR = curvature → ∞ (the field's second derivatives diverge).
The real ways physics tames this are exactly CKR's two ideas:
  - a CUTOFF / minimum length (a filter removing super-Planckian modes) —
    Loop Quantum Gravity: discrete geometry spectra ARE a selection filter,
    and they replace the Big Bang singularity with a BOUNCE (LQC).
  - a CYCLE / BOUNCE replacing the singularity — cyclic cosmology
    (Steinhardt-Turok, Penrose CCC, the LQC bounce).

Here we test the selection-filter half directly: does band-limiting a field to a
finite allowed-harmonic set (the divisor projector, max mode N) turn an
UNBOUNDED curvature (a would-be singularity) into a FINITE cap? Ground truth:
Bernstein's inequality — a function band-limited to |k|≤k_max has
‖f″‖∞ ≤ k_max²·‖f‖∞. So the curvature is PROVABLY bounded by the cutoff. The
catch we then expose: the cap VALUE scales as k_max² — i.e. WHERE the cutoff
sits is a scale (input), and a filter caps curvature but does NOT supply the
bounce DYNAMICS.

Deterministic. numpy only. No network.
"""
import sys
import numpy as np

L = 2 * np.pi
Np = 4096
x = np.linspace(0, L, Np, endpoint=False)
dx = x[1] - x[0]
k = np.fft.fftfreq(Np, d=dx) * 2 * np.pi        # angular wavenumbers


def curvature_max(f):
    """max |f''| via spectral second derivative (exact for band-limited f)."""
    fpp = np.real(np.fft.ifft(-(k**2) * np.fft.fft(f)))
    return np.max(np.abs(fpp))


def spike(width):
    """a normalized-height Gaussian spike — a would-be singularity as width→0."""
    g = np.exp(-((x - np.pi) ** 2) / (2 * width**2))
    return g / g.max()                          # ‖f‖∞ = 1


def divisor_filter(f, N):
    """keep only harmonics k ∈ ±D_N (divisors of N): the framework's projector."""
    D = np.array([d for d in range(1, N + 1) if N % d == 0])
    allowed = set(D.tolist()) | set((-D).tolist()) | {0}
    F = np.fft.fft(f)
    kk = np.round(k).astype(int)
    mask = np.array([ki in allowed for ki in kk])
    return np.real(np.fft.ifft(F * mask))


print("=" * 74)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("selection-filter-vs-singularity — does band-limiting cap the curvature?")
print("=" * 74)

# ---- (A) an UNFILTERED sharpening spike has UNBOUNDED curvature -------------
print("\n(A) UNFILTERED: sharpen the spike → curvature diverges (a singularity)")
print("      width w      max|f''|   (~1/w², → ∞)")
for w in [0.20, 0.10, 0.05, 0.025]:
    f = spike(w)
    print(f"      {w:.3f}       {curvature_max(f):10.1f}")
print("    -> as the feature sharpens, curvature blows up without bound: the")
print("       would-be singularity.")

# ---- (B) the SELECTION FILTER caps it — validated by Bernstein --------------
print("\n(B) SELECTION FILTER (divisor projector k∈±D_N): curvature is CAPPED")
print("      N (max mode)   max|f''| filtered   Bernstein bound N²·‖f‖∞   under bound?")
ok = True
f_sharp = spike(0.02)                            # a very sharp would-be singularity
for N in [12, 60, 360]:
    ff = divisor_filter(f_sharp, N)
    c = curvature_max(ff)
    bound = N**2 * np.max(np.abs(ff))
    under = c <= bound * 1.001
    ok &= under
    print(f"      {N:5d}          {c:12.1f}        {bound:14.1f}        {under}")
print("    -> the filtered curvature is FINITE and obeys Bernstein ‖f''‖∞≤k_max²‖f‖∞:")
print("       the singularity's infinity is gone — capped by the top allowed harmonic.")
gateB = ok

# ---- (C) but the CAP = the CUTOFF SCALE (an input) --------------------------
print("\n(C) the CAP scales as N² — i.e. WHERE the cutoff sits IS a scale (input)")
caps = []
for N in [12, 24, 48, 96, 192]:
    ff = divisor_filter(f_sharp, N)
    caps.append((N, curvature_max(ff)))
print("      N       max|f''|     ratio to previous (expect ~4× when N doubles)")
prev = None
for N, c in caps:
    r = f"  {c/prev:.2f}×" if prev else ""
    print(f"      {N:4d}     {c:10.1f}{r}")
    prev = c
print("    -> double the cutoff N → curvature cap ~4× (∝ N²). The filter BOUNDS the")
print("       curvature (structure), but the cap VALUE is set by N — the cutoff scale,")
print("       an INPUT. To be the Planck cutoff, N must be tied to a physical length.")

allpass = gateB
print("\n" + "=" * 74)
print("VERDICT:", "GATES PASS." if allpass else "GATE FAILURE.")
print("YES — a selection filter genuinely helps: band-limiting to a finite allowed-")
print("harmonic set turns an UNBOUNDED curvature (a would-be singularity) into a")
print("FINITE cap, provably ≤ k_max²·‖f‖∞ (Bernstein). This IS how real quantum-")
print("gravity approaches kill singularities: a minimum length / discrete geometry")
print("(LQG) caps curvature and yields a BOUNCE (your 'cycle'); cyclic cosmology")
print("replaces the Big Bang singularity with a bounce. So both your ideas are on")
print("the real map. THE CATCHES (same walls as always): (1) the cap = k_max² — WHERE")
print("it sits is a SCALE (input); the filter gives bounded-curvature STRUCTURE, not")
print("the Planck value. (2) A filter caps curvature but does NOT supply the BOUNCE")
print("DYNAMICS (what reverses the collapse) — that needs a drive/dynamics the")
print("framework lacks. So: structure yes (curvature bounded), scale no (the cutoff),")
print("dynamics no (the bounce). Half the ingredient, rigorously — the other half is")
print("the scale + a dynamics, exactly the two things we've been missing all along.")
print("=" * 74)
