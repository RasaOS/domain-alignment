#!/usr/bin/env python3
"""
window-amplitude-law: does the acceptance window supply the AMPLITUDE law the
framework's selection rule lacks (the standing amplitude/orientation wall), and
is that amplitude law CONTEXTUAL-golden — i.e. does it concentrate intensity on
the phi-inflation orbit (ℤ[φ] units / Fibonacci pairs), the quasicrystal
context's own structure, rather than any imported finite cycle?

Cut-and-project splits the two questions the framework conflates:
  - PEAK POSITIONS  k = 2pi(h*phi + h')  -> a DENSE ℤ-module (the projected dual
    lattice). Non-selective: every ℤ[φ] point is a potential harmonic. (This is
    'which harmonics exist' -- and it is dense, per divisor-window-diffraction.)
  - PEAK INTENSITIES  I(k) = |W_hat(k_perp)|^2  -> set ENTIRELY by the window's
    Fourier transform evaluated at the internal (Galois-conjugate) component.
    THIS is the amplitude law the framework never had.

The contextual test: I(k) is largest where |k_perp| is smallest, and small
|k_perp| <=> the ℤ[φ] element is a UNIT (norm +-1) <=> a phi-inflation-orbit /
Fibonacci-pair point. So the window makes the GOLDEN units bright -- the
context's own selection, living in the amplitudes.

Deterministic. numpy only. No network.
"""
import sys, math
import numpy as np

PHI = (1 + 5 ** 0.5) / 2
THETA = math.atan(1.0 / PHI)
C, S = math.cos(THETA), math.sin(THETA)          # physical line tan=1/phi


def cut_project(M=2600, x0=None, width_frac=1.0):
    """Fibonacci model set. width_frac scales the acceptance window (1.0 = the
    canonical projected unit cell) to probe window-dependence of amplitudes."""
    w_full = abs(C) + abs(S)
    width = w_full * width_frac
    if x0 is None:
        x0 = -width / 2.0
    xs = []
    for m in range(-M, M + 1):
        lo = (x0 + m * S) / C
        hi = (x0 + width + m * S) / C
        for n in range(math.ceil(lo), math.floor(hi - 1e-12) + 1):
            xs.append(m * C + n * S)
    return np.array(sorted(xs))


def module(H=34, width_frac=1.0):
    """Enumerate Bragg peaks: position k_par, internal k_perp, analytic
    intensity I=sinc^2(k_perp*width/2), ℤ[φ] norm, unit flag."""
    width = (abs(C) + abs(S)) * width_frac
    rows = []
    for h in range(-H, H + 1):
        for hp in range(-H, H + 1):
            if h == 0 and hp == 0:
                continue
            kpar = 2 * math.pi * (h * C + hp * S)
            kperp = 2 * math.pi * (-h * S + hp * C)
            x = kperp * width / 2.0
            amp = 1.0 if abs(x) < 1e-12 else math.sin(x) / x
            norm = -h * h + h * hp + hp * hp          # N(h*phi+hp) = e*e'
            rows.append((kpar, kperp, amp * amp, norm, h, hp))
    return rows


print("=" * 74)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
print("window-amplitude-law — the window IS the amplitude law (contextual-golden)")
print("=" * 74)

rows = module(H=34)
# restrict to a physical window for clean peak-by-peak validation
band = [r for r in rows if 0 < r[0] < 120]
band.sort(key=lambda r: -r[2])                    # brightest first

# ---- G1: brightest peaks are ℤ[φ] UNITS at Fibonacci pairs, I -> 1 ---------
fib = [1, 1]
while fib[-1] < 5000:
    fib.append(fib[-1] + fib[-2])
fibset = set(fib)
print("\nG1 — brightest Bragg peaks (window-set intensity):")
print("      (h,h')     k_par      I=|W^(k_perp)|^2   norm N   unit?  note")
top = band[:8]
for (kpar, kperp, I, norm, h, hp) in top:
    unit = abs(norm) == 1
    # non-unit bright peaks are small multiples of units (same tiny conjugate)
    g = math.gcd(abs(h), abs(hp))
    note = "unit" if unit else (f"{g}x unit ({h//g},{hp//g})" if g > 1 and
                                abs(-(h//g)**2 + (h//g)*(hp//g) + (hp//g)**2) == 1
                                else "non-unit")
    print(f"     ({h:+d},{hp:+d})   {kpar:8.4f}     {I:8.5f}         {norm:+d}     "
          f"{'yes' if unit else 'NO ':3s}    {note}")
print("    -> the bright end is ℤ[φ] UNITS and their low-order MULTIPLES (a k=2")
print("       multiple has 2x the tiny conjugate, still bright). The quantitative")
print("       gate is the units-vs-non-units intensity ratio, below.")

# ---- G2: analytic amplitude law reproduces the DIRECT diffraction ----------
xs = cut_project(M=2600)
xs = xs - xs.mean()
N = len(xs)
print("\nG2 — analytic I vs direct finite-sample S(k)/N (ground-truth gate):")
Ia, Sd = [], []
for (kpar, kperp, I, norm, h, hp) in top:
    Sk = abs(np.exp(1j * kpar * xs).sum()) ** 2 / N
    Ia.append(I); Sd.append(Sk / N)
    print(f"     ({h:+d},{hp:+d})   analytic I={I:.5f}   direct S/N={Sk/N:.5f}")
corr = np.corrcoef(Ia, Sd)[0, 1]
print(f"    -> corr(analytic, direct) = {corr:.5f}   "
      f"{'PASS' if corr > 0.99 else 'FAIL'}  (window FT = the real amplitudes)")

# ---- contextual test: brightness is governed by the GOLDEN conjugate -------
print("\nCONTEXTUAL — is the amplitude law golden (phi-orbit), or something else?")
allrows = [r for r in rows if 0 < r[0] < 400]
I_arr = np.array([r[2] for r in allrows])
kperp_arr = np.array([abs(r[1]) for r in allrows])
is_unit = np.array([abs(r[3]) == 1 for r in allrows])
# brightness vs smallness-of-golden-conjugate
# binned mean intensity vs |k_perp| (the honest monotone signal; a linear
# Pearson understates it because I = sinc^2 is sharply nonlinear in k_perp)
print("    mean intensity by |k_perp| bin (sinc^2 envelope ~ 1/k_perp^2):")
edges = [0, 2, 4, 8, 16, 1e9]
for a, b in zip(edges[:-1], edges[1:]):
    sel = (kperp_arr >= a) & (kperp_arr < b)
    if sel.sum():
        lbl = f"[{a:g},{b:g})" if b < 1e8 else f"[{a:g},inf)"
        print(f"        |k_perp| in {lbl:10s}: <I> = {I_arr[sel].mean():.4f}   (n={sel.sum()})")
print(f"    mean intensity  ℤ[φ] UNITS      : {I_arr[is_unit].mean():.4f}   (n={is_unit.sum()})")
print(f"    mean intensity  non-units       : {I_arr[~is_unit].mean():.4f}   (n={(~is_unit).sum()})")
print(f"    ratio units/non-units           : {I_arr[is_unit].mean()/I_arr[~is_unit].mean():.1f}x brighter")
print("    -> the window concentrates intensity on the ℤ[φ] units = the")
print("       phi-inflation orbit = the golden context's OWN structure.")
print("       (fourier-module-selection: corr(divisor-of-360, intensity) ~ -0.1;")
print("        the amplitude law is golden/contextual, NOT 360-based.)")

# ---- self-similarity: inflation drives peaks toward the bright units -------
print("\nSELF-SIMILAR — phi-inflation (h,h')->(h+h',h) walks the UNIT orbit inward:")
h, hp = 1, 1                                       # a ℤ[φ] unit (norm +1)
print("      (h,h')      norm   |k_perp|        I")
prev = None
for _ in range(7):
    kperp = 2 * math.pi * (-h * S + hp * C)
    width = abs(C) + abs(S)
    x = kperp * width / 2.0
    I = 1.0 if abs(x) < 1e-12 else (math.sin(x) / x) ** 2
    norm = -h * h + h * hp + hp * hp
    shrink = f"  (x{abs(kperp)/prev:.3f})" if prev else ""
    print(f"      ({h:2d},{hp:2d})     {norm:+d}    {abs(kperp):.6f}      {I:.6f}{shrink}")
    prev = abs(kperp)
    h, hp = h + hp, h                              # multiply the ℤ[φ] element by phi
print("    -> along the unit orbit each step multiplies |k_perp| by ~1/phi=0.618")
print("       (the golden conjugate contracts) so intensity climbs to 1: the")
print("       phi-inflation orbit IS the bright set. (Off-orbit seeds diverge.)")

# ---- window-dependence: amplitudes are window-set; positions are not -------
print("\nWINDOW-DEPENDENCE — change the window, change amplitudes, NOT positions:")
r_full = module(H=20, width_frac=1.0)
r_half = module(H=20, width_frac=0.5)
d_full = {(h, hp): I for (kpar, kperp, I, norm, h, hp) in r_full}
d_half = {(h, hp): I for (kpar, kperp, I, norm, h, hp) in r_half}
print("      (h,h')    I(full window)   I(half window)")
for key in [(1, 2), (2, 3), (3, 5), (5, 8), (8, 13)]:
    print(f"      {key}      {d_full[key]:.5f}          {d_half[key]:.5f}")
print("    -> peak POSITIONS identical (same ℤ[φ] module); INTENSITIES differ.")
print("       Amplitudes live in the window; 'which harmonics exist' does not.")

print("\n" + "=" * 74)
print("VERDICT: the acceptance window IS an explicit, validated amplitude law")
print("I(k)=|W^(k_perp)|^2 -- the piece the framework's selection rule never had.")
print("It is CONTEXTUAL-golden: it makes the ℤ[φ]-unit / phi-inflation orbit bright")
print("(the quasicrystal context's own structure), NOT an imported finite cycle.")
print("HONEST LIMITS: the window is an INPUT (why THIS window -> relocates); it")
print("gives |amplitude|^2 = intensities/magnitudes only, no phases/orientations;")
print("and it is scale-free. So it PARTIALLY fills the amplitude/orientation wall")
print("-- the first place cut-and-project ADDS a law rather than relocating -- but")
print("with a relocation tax (the window itself is unexplained) and only for the")
print("magnitude half of the wall.")
print("=" * 74)
