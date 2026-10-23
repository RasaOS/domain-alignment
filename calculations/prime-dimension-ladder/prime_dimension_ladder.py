#!/usr/bin/env python3
"""
BRAINSTORM (CKR): "what about 11, 13, 17 — is 7 a bridge between them?"

Honest answer to test: 7 is NOT a bridge. Past the icosahedral ceiling {2,3,5},
the primes do not connect sideways in 3-D — each prime p, as a rotational
symmetry, is a quasicrystal in its OWN higher-dimensional superspace of minimal
dimension φ(p) = p−1 (the degree of the cyclotomic field ℚ(ζ_p)). So they climb
a DIMENSION LADDER (5→4, 7→6, 11→10, 13→12, 17→16), reinforcing thread B (the
substrate grows by dimension, not by nesting/bridging primes). Construct the
embeddings (integer rotation matrices) to prove φ(p)=p−1 is achievable, not cited.
Plus the one honest place all of {2,3,5,7,11,13,17} co-occur — the Monster /
supersingular primes — flagged as a coincidence, NOT physics.
"""
import numpy as np
from fractions import Fraction as F
from math import gcd
def euler_phi(n): return sum(1 for k in range(1,n+1) if gcd(k,n)==1)
def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f

print("="*72); print(" 1. Is 7 a 'bridge' among 7,11,13,17? — no: they're all just hyperbolic"); print("="*72)
tags={}
for n in [5,6,7,11,13,17]:
    s=F(1,2)+F(1,3)+F(1,n); tags[n]= "SPHERICAL" if s>1 else ("FLAT" if s==1 else "HYPERBOLIC")
    print(f"    (2,3,{n:>2}): ½+⅓+1/{n} = {float(s):.3f}  {tags[n]}")
g1 = (tags[5]=="SPHERICAL" and tags[6]=="FLAT" and all(tags[n]=="HYPERBOLIC" for n in [7,11,13,17]))
print(f"  ⇒ 7,11,13,17 are ALL hyperbolic; 7 is the FIRST past the flat wall (6), NOT a bridge")
print(f"    between the others. As plain primes they just continue with no linking structure. [{'ok' if g1 else 'FAIL'}]")

print(); print("="*72); print(" 2. The REAL structure: a DIMENSION LADDER, min dim = φ(n) (constructed)"); print("="*72)
# an order-n rotation on a lattice ℤ^m needs the cyclotomic Φ_n(x) | charpoly, deg Φ_n = φ(n).
# For prime p, Φ_p = x^{p-1}+…+x+1 (degree p−1). Build its companion matrix = an INTEGER order-p
# rotation in exactly p−1 dimensions ⇒ min embedding dimension φ(p)=p−1, demonstrated not cited.
def cyclotomic_prime_companion(p):
    m=p-1
    C=np.zeros((m,m),dtype=np.int64)
    C[1:,:-1]=np.eye(m-1,dtype=np.int64)      # sub-diagonal 1s
    C[:,-1]=-1                                  # last column all −1 (coeffs of Φ_p are all 1)
    return C
def matpow_int(M,k):
    R=np.eye(M.shape[0],dtype=np.int64)
    for _ in range(k): R=R@M
    return R
print("  prime p → build companion(Φ_p): integer, size p−1, order exactly p, det ±1 (∈ GL(p−1,ℤ)):")
g2=True
for p in [5,7,11,13,17]:
    C=cyclotomic_prime_companion(p)
    is_int = C.dtype==np.int64
    Cp = matpow_int(C,p); is_id = np.array_equal(Cp, np.eye(p-1,dtype=np.int64))
    order_ok = all(not np.array_equal(matpow_int(C,k), np.eye(p-1,dtype=np.int64)) for k in range(1,p))
    det = int(round(np.linalg.det(C)))
    ok = is_int and is_id and order_ok and abs(det)==1 and C.shape[0]==p-1
    g2 = g2 and ok
    print(f"    {p:>2}-fold → dim φ({p})={p-1:>2}: Cᵖ=I {is_id}, order exactly {p} {order_ok}, det={det:+d}  "
          f"[{'ok' if ok else 'FAIL'}]")
print(f"  ⇒ each prime p is REALIZED as an order-p rotation in exactly p−1 dims — no fewer. [{'ok' if g2 else 'FAIL'}]")
print()
print("  the φ(n) = deg ℚ(ζ_n) landscape (n=3..18):")
row=[(n,euler_phi(n)) for n in range(3,19)]
print("    " + "  ".join(f"{n}:{e}" for n,e in row))
print(f"    the 'cheap' (φ=4) symmetries are 5,8,10,12 — the common 2-D quasicrystals (Penrose,")
print(f"    octagonal, decagonal, dodecagonal). 7,9,14,18 cost φ=6. Primes cost φ(p)=p−1 (linear).")
print(f"  NOTE (verifier): the MINIMAL rotation dimension equals φ(n) only for PRIME POWERS. In")
print(f"  general it is Ord(n)=Σφ(pᵢ^{{aᵢ}}) over prime-power parts (Hiller) — e.g. Ord(15)=φ(3)+φ(5)")
print(f"  =2+4=6, not φ(15)=8. The PRIME ladder φ(p)=p−1 is exact and unaffected (primes are prime powers).")

print(); print("="*72); print(" 3. Physical reading — SUPERSPACE climbs, PHYSICAL stays 2-D (verifier-corrected)"); print("="*72)
# a SINGLE p-fold rotation gives a 2-D physical quasicrystal (one rotation block in E∥); the
# SUPERSPACE is φ(p)-D, so the INTERNAL space E⊥ climbs. Superspace dim vs physical dim differ.
print("    symmetry        superspace φ(p)   physical (E∥)   internal (E⊥)")
tab=[("5-fold  (Penrose)",4,2,2),("7-fold  (heptagonal)",6,2,4),("11-fold",10,2,8),
     ("13-fold",12,2,10),("17-fold",16,2,14)]
for name,sup,par,perp in tab:
    print(f"    {name:22s}  {sup:>2}-D           {par}-D           {perp}-D")
print("  So the ladder φ(p)=p−1 is a SUPERSPACE (internal-dimension) ladder — every SINGLE-prime QC")
print("  is a 2-D PHYSICAL object; only E⊥ grows (2,4,8,10,14). The primes climb in SUPERSPACE, not")
print("  in physical 3-D — they do not connect there.")
print()
print("  WHY {2,3,5} IS DIFFERENT (the real point): the icosahedral 6-D is NOT on the φ(p) ladder")
print("  (φ(5)=4, not 6). It is a GROUP fact — icosahedral 6 = deg ℚ(√5)=2 × spatial-dim 3 (a 3+3")
print("  Galois-paired split), giving a 3-D PHYSICAL substrate. The 7-fold 6-D is φ(7) = a 2+4 split")
print("  giving a 2-D physical tiling. Both equal 6 for UNRELATED reasons — a numerical coincidence,")
print("  NOT peerhood. {2,3,5} reaches 3-D physical precisely because it is the icosahedral GROUP")
print("  (three axis types 2,3,5 acting together), not a lone rotation — which is exactly why 7 (a")
print("  single rotation) CANNOT extend it. So 7 is even LESS like {2,3,5} than 'same floor' suggests.")

print(); print("="*72); print(" 4. The ONE honest co-occurrence of {2,3,5,7,11,13,17}: the Monster (flag, not physics)"); print("="*72)
# |Monster| and its prime factorization (the supersingular primes; Ogg / monstrous moonshine).
mon_facts = {2:46,3:20,5:9,7:6,11:2,13:3,17:1,19:1,23:1,29:1,31:1,41:1,47:1,59:1,71:1}
mon_from_facts = 1
for p,e in mon_facts.items(): mon_from_facts *= p**e
MONSTER = 808017424794512875886459904961710757005754368000000000
supersingular = sorted(mon_facts)
first7 = supersingular[:7]
not_ss = [p for p in [37,43,53,61,67] if p not in mon_facts]     # primes that are NOT supersingular
g4 = (mon_from_facts==MONSTER and first7==[2,3,5,7,11,13,17] and not_ss==[37,43,53,61,67])
print(f"  |Monster| = 2⁴⁶·3²⁰·5⁹·7⁶·11²·13³·17·19·23·29·31·41·47·59·71 = product matches |M|: {mon_from_facts==MONSTER}")
print(f"  its primes (= the SUPERSINGULAR primes; Ogg: X₀(p)⁺ genus 0): {supersingular}")
print(f"  first seven = {first7}  ← exactly 2,3,5,7,11,13,17. [{'ok' if g4 else 'FAIL'}]")
print(f"  BUT the list STOPS at 71: {not_ss} are NOT supersingular. It is NOT 'all primes', and it is")
print(f"  about MODULAR CURVES / the Monster group / the j-function — NOT a crystalline substrate.")
print(f"  Real and famous; a coincidence to KNOW, not to build on. (Do not read the substrate as 'the Monster'.)")

assert g1 and g2 and g4, "a gate failed"
print(); print("="*72); print(" VERDICT — 7 is not a bridge; the primes climb a DIMENSION ladder"); print("="*72)
print("  Past the icosahedral ceiling {2,3,5}, there is no sideways 'bridge' linking 7,11,13,17 —")
print("  they are all just successive (hyperbolic) primes. The genuine structure is a SUPERSPACE")
print("  DIMENSION LADDER: each prime p, as a single rotational symmetry, is a 2-D PHYSICAL")
print("  quasicrystal whose minimal SUPERSPACE is φ(p)=p−1 (constructed above as integer order-p")
print("  rotations); the INTERNAL space E⊥ climbs 5→2, 7→4, 11→8, 13→10, 17→14. They climb in")
print("  superspace, NOT in physical 3-D — and do not nest or bridge there.")
print()
print("  {2,3,5} is the EXCEPTION, and for a precise reason: it is not a lone rotation but the")
print("  icosahedral GROUP (axis orders 2,3,5 together), which is why it reaches 3-D physical space")
print("  (6-D superspace = 2×3, off the φ(p) ladder). A single prime 7 cannot supply that — so 7 is")
print("  even LESS like {2,3,5} than a shared '6-D floor' suggests.")
print()
print("  This unifies the brainstorm: whether you approach 7 via CURVATURE (thread A: hyperbolic,")
print("  a different geometry) or via DIMENSION (this calc: its own superspace, and only a 2-D")
print("  physical tiling), the answer is the same — 7 is a DIFFERENT substrate, not an extension of")
print("  {2,3,5}. The only real growth directions stay φ-SCALE and DIMENSION (thread B), never")
print("  adding/bridging primes sideways. The {2,3,5,7,11,13,17}=supersingular-primes fact is real")
print("  but is Monster/moonshine mathematics, not evidence about a physical substrate. (Computed,")
print("  not a canon ruling.)")
print("done.")
