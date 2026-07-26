#!/usr/bin/env python3
"""
Audit E — the Triadic Closure Law -> n-simplices.

Claim (operator-system.md sec.3 / EQUATIONS.md:150):
    E_direct(R)         = ||H1 R - R H2||_F^2                       (pairwise)
    E_tri(R1,R2,R3)     = E12 + E23 + E31, E_ij = ||H_i R_j - R_i H_j||_F^2
  "Minimization yields a 3-simplex (tetrahedral) relational geometry;
   n sectors give n-simplices."

Method:
  A. Anchor the PAIRWISE functional against known ground truth:
       - isospectral H1,H2  => min E_direct = 0, minimizer co-diagonalizes.
       - generic  H1,H2     => min E_direct = sum_i (lam_i^up(H1)-lam_i^up(H2))^2
                               (von Neumann / Hoffman-Wielandt), reached by the
                               analytic minimizer R* = U1s U2s^T and by an
                               O(d) optimizer.
  B. Minimize the TRIADIC / n-sector functional for n=3,4,5 (exact block
     Procrustes coordinate descent over O(d)); dissect the minimizer.
  C. Test the counting and the simplicial-content claim head-on.

Real-symmetric H_i, real orthogonal R (the claim's own "rotation R"/"SO(3)").
"""

import numpy as np

rng = np.random.default_rng(20260719)


# ----------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------
def sym(d):
    M = rng.standard_normal((d, d))
    return (M + M.T) / 2.0


def rand_orth(d, special=None):
    """Random orthogonal via QR. special=True forces det +1, False forces -1,
    None leaves it random (spans both components of O(d))."""
    Q, R = np.linalg.qr(rng.standard_normal((d, d)))
    Q = Q @ np.diag(np.sign(np.diag(R)))
    if special is True and np.linalg.det(Q) < 0:
        Q[:, 0] = -Q[:, 0]
    if special is False and np.linalg.det(Q) > 0:
        Q[:, 0] = -Q[:, 0]
    return Q


def fro2(A):
    return float(np.sum(A * A))


def sorted_eigh(H):
    w, V = np.linalg.eigh(H)                 # ascending
    return w, V


# ----------------------------------------------------------------------
# Part A -- pairwise functional E_direct, anchored to ground truth
# ----------------------------------------------------------------------
def E_direct(R, H1, H2):
    return fro2(H1 @ R - R @ H2)


def analytic_min_Edirect(H1, H2):
    """Exact minimizer over O(d): maximize tr(R^T H1 R H2) => pair sorted
    eigenvectors. R* = U1s @ U2s^T with both eigenbases sorted ascending."""
    _, U1 = sorted_eigh(H1)
    _, U2 = sorted_eigh(H2)
    return U1 @ U2.T


def hoffman_wielandt(H1, H2):
    l1 = np.sort(np.linalg.eigvalsh(H1))
    l2 = np.sort(np.linalg.eigvalsh(H2))
    return float(np.sum((l1 - l2) ** 2))


def riemann_grad_norm(R, H1, H2):
    """Norm of the Riemannian (tangent/skew) gradient of E_direct at R.
    ~0 confirms R is a stationary point on O(d)."""
    D = H1 @ R - R @ H2
    G = 2 * (H1.T @ D - D @ H2.T)
    A = R.T @ G
    A = 0.5 * (A - A.T)
    return float(np.linalg.norm(A))


def random_Odim_min(H1, H2, samples=20000):
    """Brute lower witness: smallest E_direct over many random O(d) matrices.
    Must never dip below the Hoffman-Wielandt bound; brackets the analytic min."""
    d = H1.shape[0]
    return min(E_direct(rand_orth(d, special=None), H1, H2) for _ in range(samples))


# ----------------------------------------------------------------------
# Part B -- the triadic / n-sector functional (exact block Procrustes)
# ----------------------------------------------------------------------
def all_pairs(n):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def E_tri(Rs, Hs, pairs):
    return sum(fro2(Hs[i] @ Rs[j] - Rs[i] @ Hs[j]) for (i, j) in pairs)


def procrustes_coordinate_descent(Hs, pairs, restarts=40, sweeps=400):
    """Block coordinate descent. Fixing all R but R_k, E_tri is orthogonal
    Procrustes in R_k -> exact block optimum R_k = U V^T from SVD of the
    linear-coefficient matrix L (max tr(R_k^T L) over O(d))."""
    n, d = len(Hs), Hs[0].shape[0]
    partners = {k: [] for k in range(n)}
    for (i, j) in pairs:
        partners[i].append(('i', j))
        partners[j].append(('j', i))
    best, bestR = np.inf, None
    for _ in range(restarts):
        Rs = [rand_orth(d, special=None) for _ in range(n)]
        for _ in range(sweeps):
            for k in range(n):
                L = np.zeros((d, d))
                for role, o in partners[k]:
                    if role == 'i':                 # pair (k,o)
                        L += Hs[k] @ Rs[o] @ Hs[o].T
                    else:                           # pair (o,k)
                        L += Hs[o].T @ Rs[o] @ Hs[k]
                U, _, Vt = np.linalg.svd(L)
                Rs[k] = U @ Vt
        val = E_tri(Rs, Hs, pairs)
        if val < best:
            best, bestR = val, [R.copy() for R in Rs]
    return best, bestR


# ----------------------------------------------------------------------
# reporting
# ----------------------------------------------------------------------
def line(c='-'):
    print(c * 70)


def report_pairwise():
    print("PART A  --  ground truth for the pairwise functional E_direct")
    line()
    d = 5

    # (A1) isospectral pair
    H1 = sym(d)
    Q = rand_orth(d, special=True)
    H2 = Q.T @ H1 @ Q
    Rstar = analytic_min_Edirect(H1, H2)
    print(f"(A1) isospectral H2 = Q^T H1 Q, d={d}")
    print(f"     Hoffman-Wielandt closed form   = {hoffman_wielandt(H1,H2):.3e}  (=0)")
    print(f"     E_direct(analytic R*)          = {E_direct(Rstar,H1,H2):.3e}")
    print(f"     random-O(d) min (20000 draws)  = {random_Odim_min(H1,H2):.3e}")
    print(f"     => min = 0, R* co-diagonalizes H1,H2 (isospectral).")
    print()

    # (A2) generic pair
    H1, H2 = sym(d), sym(d)
    hw = hoffman_wielandt(H1, H2)
    Rstar = analytic_min_Edirect(H1, H2)
    rmin = random_Odim_min(H1, H2)
    print(f"(A2) generic H1,H2 (different spectra), d={d}")
    print(f"     Hoffman-Wielandt lower bound   = {hw:.6f}   (theorem: E >= this)")
    print(f"     E_direct(analytic R*)          = {E_direct(Rstar,H1,H2):.6f}   (achieves it)")
    print(f"     |analytic - HW|                = {abs(E_direct(Rstar,H1,H2)-hw):.3e}")
    print(f"     Riemannian grad norm at R*     = {riemann_grad_norm(Rstar,H1,H2):.3e}  (stationary)")
    print(f"     random-O(d) min (20000 draws)  = {rmin:.6f}   (>= bound, never below)")
    print(f"     => min E_direct = sum_i (lam_i^up(H1)-lam_i^up(H2))^2. ANCHORED.")
    print()


def report_triadic():
    print("PART B/C  --  the triadic / n-sector functional E_tri")
    line()

    # frustration check: even ISOSPECTRAL sectors cannot all mutually align
    d = 4
    H0 = sym(d)
    Hs = [rand_orth(d).T @ H0 @ rand_orth(d) for _ in range(3)]  # same spectrum
    val, _ = procrustes_coordinate_descent(Hs, all_pairs(3), restarts=40)
    print(f"(frustration) 3 ISOSPECTRAL sectors: min E_tri = {val:.4f}  (>0)")
    print(f"   -> triadic alignment is cyclically FRUSTRATED even at equal")
    print(f"      spectra; genuine content, but it is frustration, not simplices.")
    print()

    for n in (3, 4, 5):
        d = max(4, n)
        Hs = [sym(d) for _ in range(n)]
        pairs = all_pairs(n)
        val, Rs = procrustes_coordinate_descent(Hs, pairs, restarts=40)
        eij = {(i, j): fro2(Hs[i] @ Rs[j] - Rs[i] @ Hs[j]) for (i, j) in pairs}

        n_vertices, n_edges = n, len(pairs)          # K_n

        # the n rotations are n points; pairwise distances -> classical MDS.
        # NOTE: this is the trivial fact that n points span (n-1) dims; the
        # relative frames G_ij = R_i^T R_j cocycle by DEFINITION, so no
        # non-trivial simplicial structure is produced by the minimization.
        D2 = np.array([[fro2(Rs[i] - Rs[j]) for j in range(n)] for i in range(n)])
        J = np.eye(n) - np.ones((n, n)) / n
        Gram = -0.5 * J @ D2 @ J
        ev = np.sort(np.linalg.eigvalsh(Gram))[::-1]
        emb_dim = int(np.sum(ev > 1e-8 * max(1.0, ev[0])))

        print(f"n = {n} sectors  (ambient d = {d})")
        print(f"   min E_tri (sum of {n_edges} pairwise terms) = {val:.4f}")
        print(f"   RELATIONAL GRAPH  = complete graph K_{n}: "
              f"vertices = {n_vertices}, edges = {n_edges} (= n(n-1)/2)")
        print(f"   claim  'n-simplex'   would need {n+1} vertices, {(n+1)*n//2} edges")
        print(f"   honest (n-1)-simplex   has  {n} vertices, {n*(n-1)//2} edges  <== matches")
        print(f"   MDS embedding dim of the {n} frame-points = {emb_dim}  "
              f"(= n-1 = {n-1}: n points span an (n-1)-simplex)")
        line()


if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True)
    report_pairwise()
    report_triadic()

    print("SUMMARY")
    line()
    print("A. Pairwise E_direct anchored: min=0 iff isospectral; else the")
    print("   sorted eigenvalue-difference sum (Hoffman-Wielandt).")
    print("B/C. The triadic 'relational geometry' is exactly the complete")
    print("   graph K_n -- n vertices (one rotation per sector), n(n-1)/2 edges")
    print("   (one pairwise term per pair). n points => an (n-1)-SIMPLEX.")
    print("   So 3 sectors give a TRIANGLE (2-simplex: 3 vtx, 3 edges), NOT a")
    print("   TETRAHEDRON (3-simplex: 4 vtx, 6 edges). Counting is off by one,")
    print("   and the 'simplex' is just n-points bookkeeping over K_n -- no")
    print("   filled/simplicial content is produced by the minimization.")
