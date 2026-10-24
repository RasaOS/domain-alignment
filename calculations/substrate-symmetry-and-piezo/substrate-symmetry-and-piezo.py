"""
substrate-symmetry-and-piezo
============================

Question: does the substrate's point-group symmetry PERMIT a piezoelectric
(sound <-> EM) coupling?  Specifically, does an ICOSAHEDRAL point group (chiral
I, order 60, or centrosymmetric I_h, order 120) allow a nonzero ordinary linear
piezoelectric tensor?

Method (Reynolds / character projection):
  The piezoelectric tensor d_i(jk) is 3rd-rank, symmetric in its last two
  indices, so it lives in  V (x) Sym^2(V)  where V is the 3-D vector rep.
  The number of independent components allowed by a point group G is the
  multiplicity of the TRIVIAL rep in that space:

     n_piezo = (1/|G|) * sum_g  chi_V(g) * chi_{Sym^2 V}(g)

  with
     chi_V(g)      = trace(g)
     chi_{Sym^2V}(g) = (1/2) ( chi_V(g)^2 + chi_V(g^2) )

  We build each point group as an explicit set of 3x3 orthogonal matrices,
  verify its order against the known |G|, then evaluate the projection.

  Secondary (elastic, 4th-rank): the elastic stiffness tensor lives in
  Sym^2(Sym^2 V).  n_elastic = (1/|G|) sum_g chi_{Sym^2 W}(g) with W = Sym^2 V,
  chi_{Sym^2 W}(g) = (1/2)( chi_W(g)^2 + chi_W(g^2) ),
  chi_W(g)  = (1/2)( chi_V(g)^2  + chi_V(g^2) ),
  chi_W(g^2)= (1/2)( chi_V(g^2)^2 + chi_V(g^4) ).

All counts are gate-verified against KNOWN results before the icosahedral
answer is read.  numpy only, deterministic, no network.
"""

import numpy as np

PHI = (1.0 + np.sqrt(5.0)) / 2.0
GATES = []  # (name, ok, detail)


# ----------------------------------------------------------------------
# group machinery
# ----------------------------------------------------------------------
def rot(axis, angle):
    """Rodrigues rotation matrix about `axis` (need not be unit) by `angle`."""
    u = np.asarray(axis, dtype=float)
    u = u / np.linalg.norm(u)
    x, y, z = u
    K = np.array([[0, -z, y],
                  [z, 0, -x],
                  [-y, x, 0]], dtype=float)
    return (np.eye(3) * np.cos(angle)
            + np.sin(angle) * K
            + (1 - np.cos(angle)) * np.outer(u, u))


def _key(M):
    """Hashable rounded key so float products dedup exactly."""
    return tuple(np.round(M.reshape(-1), 6) + 0.0)  # +0.0 kills -0.0


def close_group(generators, max_order=2000):
    """Close a set of generator matrices under multiplication (+ identity)."""
    elems = {}
    I = np.eye(3)
    elems[_key(I)] = I
    frontier = [I] + list(generators)
    for g in generators:
        elems[_key(g)] = g
    changed = True
    while changed:
        changed = False
        current = list(elems.values())
        for a in current:
            for b in generators:
                p = a @ b
                k = _key(p)
                if k not in elems:
                    elems[k] = p
                    changed = True
                    if len(elems) > max_order:
                        raise RuntimeError("group blew past max_order — bad generators")
    return list(elems.values())


# ----------------------------------------------------------------------
# character projections
# ----------------------------------------------------------------------
def chi_V(g):
    return np.trace(g)


def piezo_count(group):
    """Multiplicity of trivial rep in V (x) Sym^2(V)."""
    total = 0.0
    for g in group:
        cV = chi_V(g)
        cV2 = chi_V(g @ g)
        chi_sym2 = 0.5 * (cV * cV + cV2)
        total += cV * chi_sym2
    return total / len(group)


def elastic_count(group):
    """Multiplicity of trivial rep in Sym^2(Sym^2 V)."""
    total = 0.0
    for g in group:
        g2 = g @ g
        g4 = g2 @ g2
        cV = chi_V(g)
        cV2 = chi_V(g2)
        cV4 = chi_V(g4)
        chi_W = 0.5 * (cV * cV + cV2)      # chi_{Sym^2 V}(g)
        chi_W_g2 = 0.5 * (cV2 * cV2 + cV4)  # chi_{Sym^2 V}(g^2)
        chi_sym2W = 0.5 * (chi_W * chi_W + chi_W_g2)
        total += chi_sym2W
    return total / len(group)


def add_gate(name, computed, expected):
    ok = abs(computed - round(computed)) < 1e-6 and int(round(computed)) == expected
    GATES.append((name, ok, f"computed={computed:.6f} expected={expected}"))
    tag = "[ok]" if ok else "[FAIL]"
    print(f"  {tag} {name:42s} {computed:8.4f}  (expected {expected})")
    return ok


def add_order_gate(name, group, expected):
    ok = len(group) == expected
    GATES.append((name, ok, f"|G|={len(group)} expected={expected}"))
    tag = "[ok]" if ok else "[FAIL]"
    print(f"  {tag} {name:42s} |G|={len(group):4d}  (expected {expected})")
    return ok


# ======================================================================
# BUILD THE GROUPS
# ======================================================================
print("=" * 70)
print("BUILDING POINT GROUPS (as explicit 3x3 orthogonal matrices)")
print("=" * 70)

# --- C1 (order 1) : trivial group -------------------------------------
C1 = [np.eye(3)]

# --- D3 / 32 (order 6) : alpha-quartz ---------------------------------
#   3-fold about z + 2-fold about x
C3z = rot([0, 0, 1], 2 * np.pi / 3)
C2x = rot([1, 0, 0], np.pi)
D3 = close_group([C3z, C2x])

# --- T / 23 (order 12) : tetrahedral rotation group -------------------
#   2-fold about z + 3-fold about the body diagonal (1,1,1)
C2z = rot([0, 0, 1], np.pi)
C3d = rot([1, 1, 1], 2 * np.pi / 3)
T = close_group([C2z, C3d])

# --- O / 432 (order 24) : octahedral rotation group -------------------
#   4-fold about z + 3-fold about (1,1,1)
C4z = rot([0, 0, 1], np.pi / 2)
O = close_group([C4z, C3d])

# --- I (order 60) : chiral icosahedral rotation group -----------------
#   icosahedron vertices are cyclic perms of (0, +-1, +-phi).
#   5-fold axis through vertex (0,1,phi); 2-fold axis through edge
#   midpoint (0,0,1) [midpoint of the (0,1,phi)-(0,-1,phi) edge].
C5 = rot([0, 1, PHI], 2 * np.pi / 5)
C2_edge = rot([0, 0, 1], np.pi)
I_group = close_group([C5, C2_edge])

# --- I_h (order 120) = I  U  (-I) : add inversion ---------------------
inv = -np.eye(3)
Ih = I_group + [inv @ g for g in I_group]
# (already a group: I is a subgroup of index 2; closure under inversion)

# sanity: all rotations det +1, I_h contains det -1
dets_I = [round(np.linalg.det(g)) for g in I_group]

print(f"\nphi = {PHI:.6f}")
print(f"all det(I) == +1 : {all(d == 1 for d in dets_I)}")
print(f"I_h has det -1 elements: {any(round(np.linalg.det(g)) == -1 for g in Ih)}")


# ======================================================================
# STEP 1 : GROUND-TRUTH GATES  (order + KNOWN piezo counts)
# ======================================================================
print("\n" + "=" * 70)
print("STEP 1 - GROUND-TRUTH GATES (verify |G|, reproduce KNOWN piezo counts)")
print("=" * 70)

print("\norder checks:")
add_order_gate("|C1| == 1", C1, 1)
add_order_gate("|D3 (32)| == 6", D3, 6)
add_order_gate("|T (23)| == 12", T, 12)
add_order_gate("|O (432)| == 24", O, 24)
add_order_gate("|I| == 60", I_group, 60)
add_order_gate("|I_h| == 120", Ih, 120)

print("\nKNOWN piezoelectric counts (must match textbook values):")
add_gate("C1 piezo  == 18 (triclinic, free)", piezo_count(C1), 18)
add_gate("D3/32 piezo == 2 (alpha-quartz)", piezo_count(D3), 2)
add_gate("T/23 piezo == 1", piezo_count(T), 1)          # REQUIRED
add_gate("O/432 piezo == 0 (non-centro, non-piezo)", piezo_count(O), 0)  # REQUIRED


# ======================================================================
# STEP 2 : THE ICOSAHEDRAL ANSWER
# ======================================================================
print("\n" + "=" * 70)
print("STEP 2 - ICOSAHEDRAL PIEZOELECTRIC COUNT")
print("=" * 70 + "\n")
add_gate("I  (chiral, 60) piezo == 0", piezo_count(I_group), 0)
add_gate("I_h (centro, 120) piezo == 0", piezo_count(Ih), 0)


# ======================================================================
# STEP 3 : SECONDARY - elastic (4th-rank) invariant count
# ======================================================================
print("\n" + "=" * 70)
print("STEP 3 - ELASTIC (4th-rank) INDEPENDENT-CONSTANT COUNT")
print("=" * 70 + "\n")
add_gate("C1 elastic == 21 (triclinic, free)", elastic_count(C1), 21)
add_gate("O/432 elastic == 3 (cubic)", elastic_count(O), 3)
add_gate("I  elastic == 2 (isotropic)", elastic_count(I_group), 2)
add_gate("I_h elastic == 2 (isotropic)", elastic_count(Ih), 2)


# ======================================================================
# SUMMARY + HARD ASSERTIONS
# ======================================================================
print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
n_fail = sum(1 for _, ok, _ in GATES if not ok)
for name, ok, detail in GATES:
    print(f"  {'[ok]  ' if ok else '[FAIL]'} {name:42s} {detail}")
print(f"\n{len(GATES) - n_fail}/{len(GATES)} gates pass, {n_fail} fail")

# The two REQUIRED trust anchors, then the headline result.
assert all(ok for _, ok, _ in GATES), "AT LEAST ONE GATE FAILED"
print("\nALL GATES PASS.")
print("Headline: icosahedral symmetry (chiral I AND centrosymmetric I_h)")
print("gives piezo count = 0 -> ordinary linear piezoelectricity is")
print("SYMMETRY-FORBIDDEN, exactly like the cubic 432 group.")
