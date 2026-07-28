"""
piezo-subgroups-electrostriction
================================

Pushes the icosahedral-piezo result (calculations/substrate-symmetry-and-piezo,
which found piezo count = 0 for both chiral I (60) and centrosymmetric I_h (120))
in two directions:

BLOCK 1 — HOW MUCH symmetry must break to turn on a LINEAR piezoelectric
          (sound<->EM) coupling.
  Breaking inversion alone (I_h -> I) leaves piezo = 0. To get a nonzero linear
  piezoelectric tensor you must break DOWN to a lower chiral subgroup. We build
  an explicit chain of chiral matrix SUBGROUPS OF I — T(12), D5(10), D3(6),
  D2(4), C5(5), C3(3), C2(2), C1(1) — extracted from the closed I group itself,
  and compute each piezo count via the same trivial-rep projection:

     n_piezo = (1/|G|) * sum_g  chi_V(g) * chi_{Sym^2 V}(g)

BLOCK 2 — the BULK-allowed sound<->EM coupling is ELECTROSTRICTION, which is
          EVEN-rank and survives inversion.
  Electrostriction:  S_ij = Q_ijkl E_k E_l   (strain ~ field-squared).
  Q is symmetric in (ij) and in (kl) but the two pairs are physically distinct
  (strain vs field), so Q lives in  Sym^2(V) (x) Sym^2(V)  (dim 36), and

     n_electro = (1/|G|) * sum_g  chi_{Sym^2 V}(g)^2 .

  Key contrast: I_h electrostriction is NONZERO while I_h piezo is ZERO — a
  quadratic bulk sound<->EM coupling is symmetry-allowed even under full
  centrosymmetric icosahedral symmetry; the LINEAR one is not.

Method = standard crystallographic representation theory (Neumann's principle).
Piezo/electro counts are class functions -> orientation-independent, so a
subgroup's count equals its canonical-orientation textbook count. We gate every
count that has a KNOWN textbook value before reading the non-crystallographic
(C5, D5) and headline (icosahedral) answers.

numpy only, deterministic, no network.
"""

import numpy as np

PHI = (1.0 + np.sqrt(5.0)) / 2.0
GATES = []  # (name, ok, detail)


# ----------------------------------------------------------------------
# group machinery  (reused from substrate-symmetry-and-piezo)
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


def matrix_order(M, maxk=120):
    """Smallest k with M^k == I  (robust for any rotation)."""
    P = M.copy()
    for k in range(1, maxk + 1):
        if np.allclose(P, np.eye(3), atol=1e-6):
            return k
        P = P @ M
    return -1


def rotation_axis(M):
    """Unit axis of a proper rotation (eigenvector for eigenvalue +1)."""
    w, v = np.linalg.eig(M)
    idx = int(np.argmin(np.abs(w - 1.0)))
    ax = np.real(v[:, idx])
    return ax / np.linalg.norm(ax)


# ----------------------------------------------------------------------
# character projections
# ----------------------------------------------------------------------
def chi_V(g):
    return np.trace(g)


def chi_sym2V(g):
    cV = chi_V(g)
    cV2 = chi_V(g @ g)
    return 0.5 * (cV * cV + cV2)


def piezo_count(group):
    """Trivial-rep multiplicity in V (x) Sym^2(V)  (linear piezoelectric)."""
    total = 0.0
    for g in group:
        total += chi_V(g) * chi_sym2V(g)
    return total / len(group)


def electro_count(group):
    """Trivial-rep multiplicity in Sym^2(V) (x) Sym^2(V)  (electrostriction)."""
    total = 0.0
    for g in group:
        c = chi_sym2V(g)
        total += c * c
    return total / len(group)


def add_gate(name, computed, expected):
    ok = abs(computed - round(computed)) < 1e-6 and int(round(computed)) == expected
    GATES.append((name, ok, f"computed={computed:.6f} expected={expected}"))
    tag = "[ok]" if ok else "[FAIL]"
    print(f"  {tag} {name:46s} {computed:8.4f}  (expected {expected})")
    return ok


def add_order_gate(name, group, expected):
    ok = len(group) == expected
    GATES.append((name, ok, f"|G|={len(group)} expected={expected}"))
    tag = "[ok]" if ok else "[FAIL]"
    print(f"  {tag} {name:46s} |G|={len(group):4d}  (expected {expected})")
    return ok


def report(name, value, note=""):
    """Print a computed value that has no textbook gate (reported, not gated)."""
    print(f"  [rep ] {name:46s} {value:8.4f}   {note}")


# ======================================================================
# BUILD I AND I_h
# ======================================================================
print("=" * 74)
print("BUILD  I (chiral icosahedral, 60)  and  I_h = I U (-I)  (120)")
print("=" * 74)

C5g = rot([0, 1, PHI], 2 * np.pi / 5)      # 5-fold through vertex (0,1,phi)
C2e = rot([0, 0, 1], np.pi)                # 2-fold through edge midpoint (0,0,1)
I_group = close_group([C5g, C2e])
inv = -np.eye(3)
Ih = I_group + [inv @ g for g in I_group]

print(f"\nphi = {PHI:.6f}")
add_order_gate("|I| == 60", I_group, 60)
add_order_gate("|I_h| == 120", Ih, 120)

# element-order census of I  (A5: orders are only {1,2,3,5})
orders_I = sorted(set(matrix_order(g) for g in I_group))
print(f"element orders present in I: {orders_I}   (A5 has only 1,2,3,5)")


# ======================================================================
# EXTRACT EXPLICIT CHIRAL SUBGROUPS OF I
# ======================================================================
print("\n" + "=" * 74)
print("EXTRACT CHIRAL SUBGROUPS OF I  (genuine matrix subgroups)")
print("=" * 74)

# classify non-identity elements of I by order
by_order = {}
for g in I_group:
    o = matrix_order(g)
    by_order.setdefault(o, []).append(g)

g2 = by_order[2][0]                        # some C2 element of I
g3 = by_order[3][0]                        # some C3 element of I
g5 = C5g                                   # a C5 element of I (a generator)

# --- cyclic subgroups -------------------------------------------------
C1 = [np.eye(3)]
C2 = close_group([g2])
C3 = close_group([g3])
C5 = close_group([g5])

# --- dihedral subgroups: n-fold axis + a perpendicular 2-fold of I ----
def perp_c2(axis, tol=1e-6):
    """Find a C2 element of I whose axis is perpendicular to `axis`."""
    a = axis / np.linalg.norm(axis)
    for h in by_order[2]:
        if abs(np.dot(rotation_axis(h), a)) < tol:
            return h
    raise RuntimeError("no perpendicular C2 found in I")

a5 = rotation_axis(g5)
a3 = rotation_axis(g3)
a2 = rotation_axis(g2)

D5 = close_group([g5, perp_c2(a5)])        # order 10
D3 = close_group([g3, perp_c2(a3)])        # order 6
D2 = close_group([g2, perp_c2(a2)])        # order 4 (two perpendicular C2s)

# --- T (A4, order 12): first C3xC2 pair of I that closes to exactly 12 -
T = None
for x in by_order[3]:
    for y in by_order[2]:
        H = close_group([x, y])
        if len(H) == 12:
            T = H
            break
    if T is not None:
        break
assert T is not None, "failed to extract T (A4) from I"

print("\nsubgroup orders (must match the named group order):")
add_order_gate("|C1| == 1", C1, 1)
add_order_gate("|C2 < I| == 2", C2, 2)
add_order_gate("|C3 < I| == 3", C3, 3)
add_order_gate("|C5 < I| == 5", C5, 5)
add_order_gate("|D2 < I| == 4", D2, 4)
add_order_gate("|D3 < I| == 6", D3, 6)
add_order_gate("|D5 < I| == 10", D5, 10)
add_order_gate("|T  < I| == 12", T, 12)


# ======================================================================
# BLOCK 1a : GROUND-TRUTH piezo counts (reproduce KNOWN textbook values)
# ======================================================================
print("\n" + "=" * 74)
print("BLOCK 1a - GROUND-TRUTH: KNOWN piezoelectric counts (gate before reading)")
print("=" * 74 + "\n")
# these subgroups all have textbook linear-piezoelectric component counts;
# gating them simultaneously proves the extraction produced the right groups.
add_gate("C1 piezo == 18 (triclinic 1, free)", piezo_count(C1), 18)
add_gate("C2 piezo == 8  (monoclinic 2)", piezo_count(C2), 8)
add_gate("C3 piezo == 6  (trigonal 3)", piezo_count(C3), 6)
add_gate("D2 piezo == 3  (orthorhombic 222)", piezo_count(D2), 3)
add_gate("D3 piezo == 2  (trigonal 32, a-quartz)", piezo_count(D3), 2)
add_gate("T  piezo == 1  (cubic 23)", piezo_count(T), 1)


# ======================================================================
# BLOCK 1b : the symmetry-breaking chain  I_h -> I -> chiral subgroups
# ======================================================================
print("\n" + "=" * 74)
print("BLOCK 1b - LINEAR piezo along the breaking chain (how much must break?)")
print("=" * 74 + "\n")

# breaking inversion ALONE (I_h -> I) leaves 0
add_gate("I_h (centro, 120) piezo == 0", piezo_count(Ih), 0)
add_gate("I   (chiral, 60)  piezo == 0", piezo_count(I_group), 0)

print("\n  break DOWN to chiral subgroups -> the coupling turns on:")
# non-crystallographic (5-fold) subgroups: reported, no textbook gate
report("C5 (5-fold, 5) piezo", piezo_count(C5),
       "non-crystallographic; matches cyclic n>=4 pattern (C4=C6=4)")
report("D5 (5-fold, 10) piezo", piezo_count(D5),
       "non-crystallographic; matches D_{n>=4}=1 pattern (D4=D6=1)")
# crystallographic ones already gated above; echo them for the chain picture
print(f"\n  chain summary (piezo count):")
print(f"    I_h(120)=0  ->  I(60)=0  ->  T(12)={piezo_count(T):.0f}  "
      f"D5(10)={piezo_count(D5):.0f}  D3(6)={piezo_count(D3):.0f}  "
      f"D2(4)={piezo_count(D2):.0f}")
print(f"                                    C5(5)={piezo_count(C5):.0f}  "
      f"C3(3)={piezo_count(C3):.0f}  C2(2)={piezo_count(C2):.0f}  "
      f"C1(1)={piezo_count(C1):.0f}")


# ======================================================================
# BLOCK 2 : ELECTROSTRICTION (even-rank, survives inversion)
# ======================================================================
print("\n" + "=" * 74)
print("BLOCK 2 - ELECTROSTRICTION  Q in Sym^2(V) (x) Sym^2(V)  (bulk, quadratic)")
print("=" * 74 + "\n")

# ground truth: free tensor = full dim 36; cubic (even-rank) = 3
add_gate("C1 electro == 36 (free = dim Sym2V(x)Sym2V)", electro_count(C1), 36)

# cubic anchor: chiral cubic O/432 electrostriction = 3 (Q11,Q12,Q44)
C4z = rot([0, 0, 1], np.pi / 2)
C3d = rot([1, 1, 1], 2 * np.pi / 3)
O = close_group([C4z, C3d])
add_order_gate("|O (432)| == 24", O, 24)
add_gate("O/432 electro == 3 (cubic Q11,Q12,Q44)", electro_count(O), 3)

# [CITED] isotropic even-rank tensor: 2 independent constants
#   (Sym^2V = D0 (+) D2 under SO(3); (D0(+)D2)^{(x)2} has trivial mult 2).
print("\n  [CITED] isotropic electrostriction constants = 2 "
      "(Sym2V = D0(+)D2; 1x1 + 5x5 -> 2 invariants)")
print("  [CITED] isotropic elastic constants          = 2 "
      "(Lame lambda, mu)")

print("\n  THE HEADLINE — icosahedral electrostriction:")
add_gate("I_h electro == 2 (== isotropic; even-rank icos = iso)",
         electro_count(Ih), 2)
add_gate("I   electro == 2 (== isotropic)", electro_count(I_group), 2)

# the KEY structural contrast, both sides computed
ih_e = electro_count(Ih)
ih_p = piezo_count(Ih)
key_ok = (round(ih_e) > 0) and (round(ih_p) == 0)
GATES.append(("KEY: I_h electro>0 AND I_h piezo==0", key_ok,
              f"electro={ih_e:.4f}>0 and piezo={ih_p:.4f}==0"))
tag = "[ok]" if key_ok else "[FAIL]"
print(f"\n  {tag} KEY: I_h electro (>0) AND I_h piezo (==0) "
      f"-> electro={ih_e:.1f}, piezo={ih_p:.1f}")


# ======================================================================
# SUMMARY + HARD ASSERTIONS
# ======================================================================
print("\n" + "=" * 74)
print("SUMMARY")
print("=" * 74)
n_fail = sum(1 for _, ok, _ in GATES if not ok)
for name, ok, detail in GATES:
    print(f"  {'[ok]  ' if ok else '[FAIL]'} {name:46s} {detail}")
print(f"\n{len(GATES) - n_fail}/{len(GATES)} gates pass, {n_fail} fail")

assert all(ok for _, ok, _ in GATES), "AT LEAST ONE GATE FAILED"
print("\nALL GATES PASS.")
print("Block 1: linear piezo is 0 for I_h AND I; it turns on only after breaking")
print("         DOWN to a lower chiral subgroup (T->1, D3->2, C2->8, C1->18, ...).")
print("Block 2: I_h electrostriction = 2 (> 0) while I_h piezo = 0 -> the BULK")
print("         sound<->EM coupling exists but is QUADRATIC, not linear, and is")
print("         elastically isotropic (icosahedral even-rank tensor = isotropic).")
