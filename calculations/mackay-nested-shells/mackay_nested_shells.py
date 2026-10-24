#!/usr/bin/env python3
"""
BRAINSTORM THREAD B — the "nested resonant cavity / phased array" intuition, made real.
The docs' nested-Platonic-shells idea IS a real structure: the MACKAY icosahedral cluster
(Mackay 1962) — concentric icosahedral shells — and its quasicrystal self-similarity is
φ-scaling (Bergman/Tsai clusters in real i-QCs: Al-Pd-Mn, Al-Cu-Fe). Test the two facts:
  1. The shells have the ICOSAHEDRAL MAGIC NUMBERS (10n²+2; cumulative 1,13,55,147,309,561)
     — the observed magic numbers of real icosahedral clusters. All shells are {2,3,5}.
  2. The nesting adds SCALE, not primes: the whole structure is self-similar under φ-inflation
     (integer ×φ³ on the 6-D lattice), so 'a cavity within a cavity' at ratio φ³ — the physical
     realization of the φⁿΛ model-set chain (recovery calc), NOT a climb to bigger polyhedra.
"""
import numpy as np
phi = (1+5**0.5)/2
phc = (1-5**0.5)/2
def approx(a,b,t=1e-9): return np.all(np.abs(np.asarray(a)-np.asarray(b))<=t)

print("="*72); print(" 1. Mackay icosahedral shells: the MAGIC NUMBERS (all shells {2,3,5})"); print("="*72)
# shell k (k≥1) of the Mackay icosahedron carries 10k²+2 atoms; center = 1.
shells = [10*k*k+2 for k in range(1,6)]        # 12, 42, 92, 162, 252
cum = np.cumsum([1]+shells)                     # 1, 13, 55, 147, 309, 561
print(f"  shell atom counts 10k²+2 (k=1..5): {shells}")
print(f"  cumulative (with centre):          {list(cum)}")
magic = [1,13,55,147,309,561]
g1 = (list(cum)==magic)
print(f"  ⇒ these ARE the observed icosahedral MAGIC NUMBERS 1,13,55,147,309,561. Every shell is")
print(f"    icosahedral — {{2,3,5}}. [{'ok' if g1 else 'FAIL'}]")
print(f"  CAVEAT (verifier): these magic numbers test icosahedral SHELL PACKING, NOT quasiperiodicity")
print(f"  — the SAME numbers appear in Lennard-Jones rare-gas clusters (Xe, Ar; Echt 1981) and metal")
print(f"  nanoclusters that are ordinary geometric packings, not quasicrystals. What actually")
print(f"  DISCRIMINATES a quasicrystal is τ(φ)-scaled, 6-integer-indexed BRAGG DIFFRACTION with")
print(f"  phason-broadened peaks (six-d-embedding / fourier-module) — a packing pile has no such peaks.")

print(); print("="*72); print(" 2. The 12-vertex icosahedral shell really is {2,3,5} (5-fold axes)"); print("="*72)
# icosahedron vertices = cyclic (0,±1,±φ); confirm 12 verts, each 5 nearest neighbours (5-fold).
V=[]
for a,b in [(1,phi)]:
    for s1 in (1,-1):
        for s2 in (1,-1):
            V += [(0,s1*a,s2*b),(s1*a,s2*b,0),(s2*b,0,s1*a)]
V=np.unique(np.array(sorted(set(map(tuple,np.round(V,9))))),axis=0)
D=np.sqrt(((V[:,None,:]-V[None,:,:])**2).sum(-1)); emin=D[D>1e-6].min()
deg=(np.abs(D-emin)<1e-6).sum(1)
g2=(len(V)==12 and np.all(deg==5))
print(f"  {len(V)} vertices, each with {int(deg[0])} nearest neighbours (5-fold) ⇒ icosahedral {{2,3,5}}. [{'ok' if g2 else 'FAIL'}]")

print(); print("="*72); print(" 3. The nesting is φ-SCALE (self-similar), not more primes"); print("="*72)
# reuse the six-d icosahedral axes; the integer inflation that maps the quasilattice into itself
# is ×φ³ (six-d-embedding §4a). So concentric self-similar shells sit at radius ratio φ³.
A  = np.array([[0,0,1,1,phi, phi],[1,1,phi,-phi,0,0],[phi,-phi,0,0,1,-1]], float)
Ap = np.array([[0,0,1,1,phc, phc],[1,1,phc,-phc,0,0],[phc,-phc,0,0,1,-1]], float)
Bfull=np.vstack([A,Ap]); Binv=np.linalg.inv(Bfull)
found=None
for name,s,sc in [("φ",phi,phc),("φ²",phi**2,phc**2),("φ³",phi**3,phc**3)]:
    M=Binv@np.diag([s,s,s,sc,sc,sc])@Bfull
    if approx(M,np.rint(M),1e-8): found=(name,s,int(round(np.linalg.det(np.rint(M))))); break
g3 = (found is not None and found[0]=="φ³")
print(f"  smallest integer self-similarity of the icosahedral quasilattice: ×{found[0]} "
      f"(M∈GL(6,ℤ), det={found[1+1]}), scaling radius by φ³={phi**3:.4f}.")
radii=[round(phi**(3*k),3) for k in range(0,4)]
print(f"  ⇒ the INFINITE tiling is self-similar at ratios {{1, φ³, φ⁶, …}} = {radii} — hierarchical")
print(f"    superclusters, the physical form of the φⁿΛ chain (recovery calc). [{'ok' if g3 else 'FAIL'}]")
print(f"  TWO DISTINCT growth modes (don't conflate — verifier): (i) a single Mackay cluster grows")
print(f"  LINEARLY in shell index k (the 10k²+2 magic numbers, §1); (ii) the WHOLE tiling self-")
print(f"  similates by ×φ³ (this §). Both are real; the Mackay shell-nesting itself does NOT step by φ³.")

print(); print("="*72); print(" 4. It fills FLAT 3-space — measured on the REAL model set (not a tautology)"); print("="*72)
# verifier fix: the old gate assumed N=(4/3)πR³ then 'checked' R³∝R³ (vacuous). Here we COUNT
# actual cut-and-project points and fit the growth exponent — it must come out ≈ 3 (flat, dim 3),
# in contrast to the hyperbolic {3,7} exponential (thread A).
box = np.array(np.meshgrid(*([range(-4,5)]*6), indexing='ij')).reshape(6,-1).T   # ℤ⁶, ±4
acc = np.linalg.norm(box @ Ap.T, axis=1) <= 1.4                                   # ball window
r = np.sort(np.linalg.norm((box[acc]) @ A.T, axis=1))
Rs = np.array([3.0,4.0,5.0,6.0,7.0])
Ns = np.array([int((r<=R).sum()) for R in Rs])
slope = np.polyfit(np.log(Rs), np.log(Ns), 1)[0]        # log N vs log R → the space-filling dimension
g4 = abs(slope-3.0) < 0.4
print(f"  cut-and-project model set: {int(acc.sum())} accepted points; N(<R) for R={[float(x) for x in Rs]}:")
print(f"    N = {[int(x) for x in Ns]}  ⇒ log-log slope = {slope:.2f} ≈ 3 (fills flat 3-space, dim 3). [{'ok' if g4 else 'FAIL'}]")
print(f"  (Contrast thread A: hyperbolic {{3,7}} grows EXPONENTIALLY, not ~R³.)")
print(f"  ISOTROPY: first icosahedral anisotropy is ℓ=6 (phason-elasticity §1) ⇒ the resonator's")
print(f"  band gap is isotropic TO LEADING ORDER (ℓ=6 anisotropy still present) — the real, bounded")
print(f"  form of the docs' 'distributes resonance uniformly'.")

assert g1 and g2 and g3 and g4, "a gate failed"
print(); print("="*72); print(" VERDICT — the nested resonant cavity is real; it grows by φ, not by primes"); print("="*72)
print("  The 'nested resonant cavity / phased array' intuition is a REAL structure — the MACKAY")
print("  (pseudo-Mackay) icosahedral cluster (magic numbers 1,13,55,147,309,561), the cluster type")
print("  of real i-QCs Al-Pd-Mn (pseudo-Mackay) and Al-Cu-Fe (Mackay). (NOTE: Bergman [1-12-20-12]")
print("  and Tsai [~66-atom] clusters are DIFFERENT families, different shell counts, different")
print("  alloys [Al-Mg-Zn, Cd-Yb] — not this 10k²+2 sequence.) A quasicrystal's diffraction is")
print("  governed by the SAME coherent-interference / higher-D-projection mathematics as a phased")
print("  array (an analogy on the math, not a literal identity of objects).")
print()
print("  BUT the nesting grows by SCALE, not by primes: every shell is {2,3,5}; the infinite tiling")
print("  self-similates by ×φ³ (the integer inflation), the physical form of the φⁿΛ chain. You do")
print("  NOT climb 5→7 by nesting (thread A: 7 is a curvature transition to hyperbolic). The two")
print("  honest growth directions are φ-SCALE (Mackay superclusters) and DIMENSION (the 6-D")
print("  superspace, whose internal directions ARE the phason space). The structure fills FLAT")
print("  3-space (measured slope ≈3, §4) and is isotropic to leading order (ℓ=6). The real, buildable")
print("  version of the docs' 'harmonic phase array' is an icosahedral-quasicrystalline resonator")
print("  array with a near-isotropic band gap (photonic/phononic quasicrystal — real, fabricated).")
print("  BUT the magic numbers alone don't prove quasiperiodicity (§1 caveat: packings share them);")
print("  the discriminating signature is τ-scaled Bragg diffraction. No zero-point, no water memory —")
print("  just a quasicrystal doing what quasicrystals measurably do. (Computed, not canon.)")
print("done.")
