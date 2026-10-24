#!/usr/bin/env python3
"""
BRAINSTORM THREAD A — "does 2,3,5 → 2,3,5,7 give a next shape?" and "does leaving
the sphere (the hyperbolic (2,3,7) regime) mean anything for the substrate?"

Honest finding to test: 5 and 7 are NOT a ladder. They sit on OPPOSITE sides of the
flat case 6. The (2,3,n) triangle groups run:
   n=3,4,5 → SPHERICAL (finite polyhedra: tetra, octa, icosa; symmetry primes {2,3,5})
   n=6     → EUCLIDEAN (flat tiling)
   n≥7     → HYPERBOLIC (infinite negatively-curved tiling; n=7 = Klein quartic)
So 'adding 7' is a CURVATURE PHASE TRANSITION, not a bigger polyhedron — and the
icosahedron {2,3,5} is the LAST finite (spherical) case. Test the transition, and ask
what a hyperbolic substrate would mean.
"""
from fractions import Fraction as F
def approx(a,b,t=1e-9): return abs(a-b)<=t
def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f

print("="*72); print(" 1. The curvature ladder: (2,3,n) angle sum vs 1 (Gauss–Bonnet sign)"); print("="*72)
print("  ½+⅓+1/n > 1 ⇒ SPHERICAL (finite) ; = 1 ⇒ FLAT ; < 1 ⇒ HYPERBOLIC (infinite)")
rows=[]
for n in range(3,9):
    s=F(1,2)+F(1,3)+F(1,n)
    curv = "SPHERICAL (finite)" if s>1 else ("EUCLIDEAN (flat)" if s==1 else "HYPERBOLIC (infinite)")
    obj={3:"tetrahedron",4:"octa/cube",5:"icosa/dodeca",6:"triangular tiling",
         7:"Klein quartic (2,3,7)",8:"(2,3,8) tiling"}[n]
    rows.append((n,s,curv))
    print(f"    (2,3,{n}): ½+⅓+1/{n} = {str(s):>6} = {float(s):.3f}  {curv:22s} {obj}")
g1 = ([r[2] for r in rows] == ["SPHERICAL (finite)"]*3 + ["EUCLIDEAN (flat)"] + ["HYPERBOLIC (infinite)"]*2)
print(f"  ⇒ n=5 is the LAST spherical (finite) case; n=6 flat; n=7 the FIRST hyperbolic. [{'ok' if g1 else 'FAIL'}]")
print(f"    5 and 7 straddle the flat 6 — they are NOT consecutive rungs of one ladder.")

print(); print("="*72); print(" 2. Face-count F = 4n/(6−n) for {3,n}: finite → ∞ → negative"); print("="*72)
# regular polyhedron/tiling with TRIANGLE faces, n meeting per vertex: F = 4n/(6−n).
print("  {3,n} = triangle faces, n around each vertex.  F = 4n/(6−n):")
faces={}
for n in range(3,9):
    denom=6-n
    F_ = F(4*n, denom) if denom!=0 else None
    faces[n]=F_
    tag = f"F = {F_}" if F_ is not None else "F → ∞ (flat, infinite)"
    kind = ("finite polyhedron" if (F_ is not None and F_>0) else
            ("flat tiling" if F_ is None else "NO finite solution (hyperbolic)"))
    name={3:"tetrahedron",4:"octahedron",5:"icosahedron",6:"triangular tiling",7:"{3,7}",8:"{3,8}"}[n]
    print(f"    {{3,{n}}} {name:16s}: {tag:26s} {kind}")
g2 = (faces[3]==4 and faces[4]==8 and faces[5]==20 and faces[6] is None and faces[7]<0)
print(f"  ⇒ finite triangle-faced regular polyhedra are EXACTLY tetra/octa/icosa (n=3,4,5).")
print(f"    F blows up at n=6 (flat) and goes NEGATIVE at n≥7 (no finite solution). [{'ok' if g2 else 'FAIL'}]")
print(f"    Their symmetry primes: tetra{{2,3}}, octa{{2,3}}, icosa{{2,3,5}} — the ceiling is {{2,3,5}}.")

print(); print("="*72); print(" 3. Where 7 lives: the Klein quartic / PSL(2,7) (the (2,3,7) Hurwitz group)"); print("="*72)
PSL27 = 168
print(f"  |PSL(2,7)| = {PSL27} = {factor(PSL27)}  — note it carries the prime 7 (2³·3·7).")
# {3,7} triangulation of the genus-3 Klein quartic: 56 triangles.
Ftri=56; Etri=Ftri*3//2; Vtri=Ftri*3//7   # each vertex meets 7 triangles
chi = Vtri - Etri + Ftri; genus = (2-chi)//2
hurwitz = 84*(genus-1)                     # Hurwitz automorphism bound |Aut| ≤ 84(g−1)
print(f"  {{3,7}} tiling of the Klein quartic: F={Ftri} triangles, E={Etri}, V={Vtri}")
print(f"  Euler χ = V−E+F = {chi} = 2−2g ⇒ genus g = {genus}")
print(f"  Hurwitz bound 84(g−1) = {hurwitz} = |PSL(2,7)| (the surface is MAXIMALLY symmetric).")
g3 = (genus==3 and hurwitz==PSL27 and factor(PSL27)=={2:3,3:1,7:1})
print(f"  ⇒ 7 first appears as PSL(2,7) on a genus-3 HYPERBOLIC surface — not a polyhedron. [{'ok' if g3 else 'FAIL'}]")

print(); print("="*72); print(" 4. Growth: hyperbolic tilings are EXPONENTIAL (can't sit in flat 3-space)"); print("="*72)
# combinatorial ball growth of a {3,7} tiling vs a flat {3,6} tiling: count vertices within
# graph radius r. Flat ~ polynomial (r²); hyperbolic ~ exponential (λ^r, λ>1).
def ball_growth(q, R):   # {3,q} illustrative linear-recurrence growth model (q>6 ⇒ ratio>1).
    # The RIGOROUS reason for exponential growth is Gauss–Bonnet: in negative curvature the
    # area of a disk grows like e^r (vs r² in flat space), and vertex count ~ area. Any correct
    # {3,q} recurrence reproduces this; this a_r = (q-4)a_{r-1} - a_{r-2} model just illustrates it.
    a=[1, q]
    for r in range(2,R+1): a.append((q-4)*a[-1]-a[-2])
    tot=[]; s=0
    for x in a: s+=x; tot.append(s)
    return a, tot
# flat {3,6}: shell size grows linearly (6r) → cumulative ~ 3r²+3r+1 (polynomial)
flat_shell=[1]+[6*r for r in range(1,7)]; flat_tot=[]; s=0
for x in flat_shell: s+=x; flat_tot.append(s)
hyp_shell, hyp_tot = ball_growth(7, 6)
print(f"  FLAT {{3,6}} cumulative vertices within radius r=0..6 : {flat_tot}   (~3r²: polynomial)")
print(f"  HYP  {{3,7}} cumulative vertices within radius r=0..6 : {hyp_tot}   (λ^r: exponential)")
ratio_flat = flat_tot[-1]/max(1,flat_tot[-2])
ratio_hyp  = hyp_tot[-1]/max(1,hyp_tot[-2])
g4 = (hyp_tot[-1] > 5*flat_tot[-1]) and (ratio_hyp > ratio_flat)
print(f"  growth ratio (r=6/r=5): flat {ratio_flat:.2f} (→1, polynomial)  vs  hyperbolic {ratio_hyp:.2f} (→>1)")
print(f"  ⇒ hyperbolic {{3,7}} grows EXPONENTIALLY (Gauss–Bonnet: area~e^r in negative curvature)")
print(f"    — most sites on the boundary; it does NOT embed in flat 3-space. [{'ok' if g4 else 'FAIL'}]")

assert g1 and g2 and g3 and g4, "a gate failed"
print(); print("="*72); print(" VERDICT — 7 is a CURVATURE TRANSITION, not the next shell"); print("="*72)
print("  The Platonic/spherical world is CLOSED at {2,3,5}: the icosahedron is the last finite")
print("  (positive-curvature) case, and its symmetry primes are exactly {2,3,5}. The number 7")
print("  is NOT the next rung — it sits on the far side of the flat case 6, in HYPERBOLIC")
print("  (negative-curvature) geometry: the Klein quartic / PSL(2,7)=2³·3·7, a genus-3 surface,")
print("  infinite and exponentially-growing. So 'adding 7' does not enlarge the icosahedral")
print("  substrate — it would REPLACE it with a negatively-curved one.")
print()
print("  FOR THE SUBSTRATE (honest): the icosahedral quasicrystal is the maximal-symmetry")
print("  structure FLAT 3-space allows — finite {2,3,5} clusters tiled aperiodically. {2,3,7} is")
print("  geometrically UNAVAILABLE in flat 3-space; a 7-fold substrate would have to be HYPERBOLIC.")
print("  That is a real, studied option (hyperbolic lattices / band theory — Kollár–Fischer–Houck")
print("  circuit-QED 2019; any {p,q} tiling, no crystallographic restriction), but it is a DIFFERENT")
print("  geometry (negative curvature, exponential growth, boundary-dominated) — NOT an extension of")
print("  the {2,3,5} cluster.")
print()
print("  WHAT ACTUALLY EXCLUDES 7 (verifier fix — do NOT say 'isotropy'): hyperbolic H³ is EQUALLY")
print("  isotropic (isometry group SO(3,1), dim 6 = same as flat E³ and spherical S³), so isotropy")
print("  does NOT pick flat over hyperbolic. The real excluder is the assumption that PHYSICAL SPACE")
print("  IS FLAT 3-D — which the framework takes as given, not derived. (And note: 'no finite")
print("  closure' is only true IN FLAT 3-space — the COMPACT Klein quartic itself is a finite,")
print("  closed, 7-fold surface; it just can't sit in flat 3-space.) The framework's OWN lever that")
print("  disfavors hyperbolic is its closure/'divide the cycle' tenet, which needs a finite closable")
print("  cycle — the same tenet at issue elsewhere this session.")
print("  ⇒ nesting/shells cannot climb 5→7; 7 is a fork to a whole different (hyperbolic) substrate,")
print("    and choosing spherical-clustered (quasicrystal) vs hyperbolic is CKR's. (Computed, not a ruling.)")
print("done.")
