# crystal-spacetime-elastic-substrate — final report (lead), 2026-10-27

Ask (Chazz): spacetime as a crystal substrate — dense, stiff yet malleable, vibrating, with defects as reoriented domains — and push the math forward.

## Results (each a committed topic with independent reproduction + adversary challenge)
1. **River model** (`river-model-schwarzschild/`, exact, reproduced): Schwarzschild = flat space + inflow at escape speed v = √(2GM/r) ("v equals root two G M over r"); horizon at |v| = c; river acceleration exactly −GM/r²; FRW = Hubble flow. Caveat: a conserved substrate density needs ρ ∝ r^{-3/2}, which gives only a conformally related metric (known, Visser).
2. **Plain / Cosserat crystal has no gravitational waves** (`crystal-substrate-modes/`): its modes are helicity 0 and ±1 only, with plus/cross = 0 identically. Known; linear, single-mode scope.
3. **Kerr twist is not a crystal microrotation**: ζ ~ (2/3)a√(2M) r^{-3/2} ("zeta, the twist, about two-thirds a root two M, r to the minus three-halves"), and steady micropolar spin balance has only the trivial solution. The slice-curl = Lense–Thirring result is textbook gravitomagnetism (validation, not a finding).
4. **Tensor-ordered substrate** (`tensor-substrate-modes/`, 28/28, reproduced):
   - Local theory: all helicities share one gap, so h0 and h1 can't be gapped while h2 stays massless.
   - Exactly 2 modes at c needs one of: full diffeomorphism gauge (= linearised GR), a scalar constraint, or a tuned zero-shear corner.
   - Spatial-only gauge = projectable Hořava: scalar ω²/k² = −(λ−1)/(3λ−1) ("omega squared over k squared equals minus lambda-minus-one over three lambda minus one"). It is unstable or a ghost except at λ = 1, where 2 modes appear at c (known form reproduced).
   - Traceless gauge = Xu-type, ω² = 2k⁴.
5. **Shear stiffness ⇒ graviton mass** (`crystal-graviton-mass/`): m_G = √(16πGμ/c²) for the propagating TT graviton (Zaanen–Balm–Beekman eq 67–72, read from the PDF).
   - Bounds give μ ≤ 6.3e7–8.1e10 Pa.
   - Planck shear (4.6e113 Pa) is excluded by about 10^102–10^106.
6. **Stiffness split** (`crystal-stiffness-split/`):
   - μ = ρ_c c² gives m_g c² = √6 ħH ≈ 3.5e-33 eV, which survives the mass bounds by about 10^9–10^10.
   - It assumes c_T² = μ/(ρ+p) and w = 0. Vacuum-like w = −1 gives μ = 0.
   - Its strong-coupling length ħc/Λ₂ ≈ 30–67 μm lands on the Eöt-Wash tested range (52 μm), so it is marginal and convention-limited.
   - Bulk-stiff + shear-soft = a fluid for gravity: no helicity-2.

## Synthesis
A substrate that carries exactly gravity must have:
- tensor-valued order;
- no site identity (gauge symmetry or an equivalent constraint);
- no rest frame (Lorentz symmetry);
- near-zero shear stiffness while being free to be bulk-stiff.

No material has this combination, which is Chazz's point. The only reading passing every wall is "the substrate is the metric field". The open frontier is whether a melted tensor crystal *dynamically generates* that gauge symmetry (Kleinert–Zaanen hint at it, never shown in 3+1).

## For Chazz
- Is the substrate's energy vacuum-like (w = −1 kills shear)?
- Bulk or shear "stiffness"?
- Preferred frame acceptable?
- Target: analog or fundamental?
Records: calculations/_crew/crystal-spacetime/. Not pushed.
