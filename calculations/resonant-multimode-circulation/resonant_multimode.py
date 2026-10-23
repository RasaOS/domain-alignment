#!/usr/bin/env python3
"""
resonant-multimode-circulation: does the DIVISOR structure (beyond commensurability
+ triad density) help energy circulate coherently in a nonlinear mode network, or
does it thermalize -- and does it beat a triad-count-matched non-divisor null?

The one regime both scouts flagged as where a divisor/gcd-LCM selection could add
non-trivial value: simultaneous MULTI-MODE internal resonance in a NONLINEAR network.

Model (energy-conserving three-wave / Manley-Rowe, interaction picture):
  modes i with INTEGER frequencies f_i (a set S). complex amplitudes b_i(t).
  for every resonant triad (i,j,k) with f_i+f_j=f_k:
     db_i/dt += -i g b_k conj(b_j)
     db_j/dt += -i g b_k conj(b_i)
     db_k/dt += -i g b_i b_j
  conserves sum|b|^2 exactly (checked). Out<=In; no drive, pure redistribution.
  Alignment Index A = 1 - S/ln(M) is bounded [0,1] (A>1 => bug = over-unity tripwire).

Metric (dimensionless): time-averaged spectral entropy S/ln(M) of the modal energy
distribution. LOW = coherent/concentrated; HIGH(->1) = thermalized/equipartitioned.

Sets compared at matched cardinality M:
  divisors of N in {12,24,60}   (framework)
  random commensurate subsets    (coarse null: fewer triads)
  TRIAD-COUNT-MATCHED non-divisor (DECISIVE null: same #triads, different structure)
  Sidon / sum-free (no triads)   (sanity: no coupling -> must stay coherent)

Deterministic (seeded). numpy only. No network.
"""
import sys
import numpy as np

rng = np.random.default_rng(2026_07_28)


def divisors(N):
    return [d for d in range(1, N + 1) if N % d == 0]


def triads_of(freqs):
    """indices (i,j,k), i<=j, with freqs[i]+freqs[j]=freqs[k]."""
    pos = {f: i for i, f in enumerate(freqs)}
    T = []
    M = len(freqs)
    for i in range(M):
        for j in range(i, M):
            s = freqs[i] + freqs[j]
            k = pos.get(s)
            if k is not None and k != i and k != j:
                T.append((i, j, k))
    return np.array(T, dtype=int) if T else np.zeros((0, 3), int)


def rhs(b, tr, g):
    """b: (K,M) complex; tr: (T,3). returns db (K,M)."""
    db = np.zeros_like(b)
    if len(tr) == 0:
        return db
    i, j, k = tr[:, 0], tr[:, 1], tr[:, 2]
    bi, bj, bk = b[:, i], b[:, j], b[:, k]
    np.add.at(db, (slice(None), i), -1j * g * bk * np.conj(bj))
    np.add.at(db, (slice(None), j), -1j * g * bk * np.conj(bi))
    np.add.at(db, (slice(None), k), -1j * g * bi * bj)
    return db


def run(freqs, tr, g=0.6, dt=0.01, steps=7000, seeds=100, seed_mode=None):
    M = len(freqs)
    if seed_mode is None:
        seed_mode = M - 1                       # seed the top mode (can down-convert)
    f = np.asarray(freqs, float)
    b = 0.05 * (rng.standard_normal((seeds, M)) + 1j * rng.standard_normal((seeds, M)))
    b[:, seed_mode] += 1.0
    b /= np.sqrt(np.sum(np.abs(b) ** 2, axis=1, keepdims=True))
    E0 = np.sum(f * np.abs(b) ** 2, axis=1)       # CONSERVED invariant = energy Sum f|b|^2
    ent = []
    for s in range(steps):
        k1 = rhs(b, tr, g)
        k2 = rhs(b + 0.5 * dt * k1, tr, g)
        k3 = rhs(b + 0.5 * dt * k2, tr, g)
        k4 = rhs(b + dt * k3, tr, g)
        b = b + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        if s >= steps // 2 and s % 20 == 0:     # average over 2nd half
            p = np.abs(b) ** 2
            p = p / np.sum(p, axis=1, keepdims=True)
            S = -np.sum(np.where(p > 1e-12, p * np.log(p), 0.0), axis=1)
            ent.append(S / np.log(M))
    Ef = np.sum(f * np.abs(b) ** 2, axis=1)
    drift = float(np.max(np.abs(Ef - E0) / E0))  # RELATIVE energy drift
    ent = np.array(ent)                          # (nsamples, seeds)
    return float(np.mean(ent)), float(np.std(np.mean(ent, axis=0))), drift


def random_subset(M, hi):
    return sorted(rng.choice(np.arange(1, hi + 1), size=M, replace=False).tolist())


def sidon_set(M, hi=400):
    # greedy Sidon (sum-free-ish): no a+b=c
    s = []
    for _ in range(20000):
        x = int(rng.integers(1, hi + 1))
        if x in s:
            continue
        ok = True
        S = set(s)
        for a in s:
            if (a + x) in S or any((a + b) == x for b in s):
                ok = False; break
        if ok:
            s.append(x)
        if len(s) >= M:
            break
    return sorted(s[:M])


print("=" * 78, flush=True)
print(f"env: {sys.version.split()[0]} | numpy {np.__version__}", flush=True)
print("=" * 78, flush=True)

# --- validate: single triad {1,2,3} must exchange energy + conserve sum|b|^2 -----
vf = [1, 2, 3]
vt = triads_of(vf)
e, s, dr = run(vf, vt, seeds=20, steps=3000, seed_mode=2)   # seed mode f=3
print(f"VALIDATE single triad {vf}: {len(vt)} triad, RELATIVE energy drift {dr:.1e} "
      f"(must be ~0), entropy {e:.3f} (>0 = energy exchanged) -> "
      f"{'PASS' if dr < 1e-4 and e > 0.05 else 'CHECK'}", flush=True)

for N in [12, 24, 60]:
    div = divisors(N)
    M = len(div)
    Tdiv = triads_of(div)
    ent_div, sd_div, dr = run(div, Tdiv)
    print(f"\nN={N}: divisor set {div}", flush=True)
    print(f"  M={M} modes, {len(Tdiv)} resonant triads, invariant drift {dr:.1e}", flush=True)
    print(f"  DIVISOR      time-avg spectral entropy = {ent_div:.4f} +/- {sd_div:.4f}  (0=coherent,1=thermal)", flush=True)

    # coarse null: random commensurate subsets of [1,N]
    ents = []
    for _ in range(8):
        s = random_subset(M, N)
        ents.append(run(s, triads_of(s), seeds=40)[0])
    print(f"  RANDOM[1..N] time-avg entropy = {np.mean(ents):.4f} +/- {np.std(ents):.4f}  (n=8 sets)", flush=True)

    # DECISIVE null: triad-count-matched non-divisor sets (denser range so triad-rich
    # sets exist; divisor sets are unusually triad-dense so this must search hard)
    matched = []
    tries = 0
    hi = 4 * M
    tol = max(2, len(Tdiv) // 6)
    while len(matched) < 8 and tries < 30000:
        tries += 1
        s = random_subset(M, hi)
        if s == div:
            continue
        t = triads_of(s)
        if abs(len(t) - len(Tdiv)) <= tol:
            matched.append(run(s, t, seeds=40)[0])
    if matched:
        print(f"  MATCHED-TRIAD non-divisor entropy = {np.mean(matched):.4f} +/- {np.std(matched):.4f}  "
              f"(n={len(matched)} sets, triads~{len(Tdiv)})", flush=True)
        delta = np.mean(matched) - ent_div
        print(f"  >>> DIVISOR vs MATCHED-TRIAD null: Delta(entropy) = {delta:+.4f}  "
              f"({'divisor MORE coherent' if delta > 0.02 else 'divisor MORE thermal' if delta < -0.02 else 'TIE (no divisor-specific effect)'})", flush=True)
    else:
        print(f"  MATCHED-TRIAD null: could not build enough matched sets (tries={tries})", flush=True)

    # sanity: Sidon / triad-free -> must stay coherent
    sset = sidon_set(M)
    ts = triads_of(sset)
    ent_s = run(sset, ts, seeds=40)[0]
    print(f"  SIDON(triad-free) {sset}: {len(ts)} triads, entropy = {ent_s:.4f} (sanity: should be ~0)", flush=True)

print("\n" + "=" * 78)
print("READ: headline = DIVISOR vs MATCHED-TRIAD null. TIE => divisor structure adds")
print("nothing beyond triad density (constructive heuristic, not new physics -- the")
print("selection-vs-engine wall). Divisor MORE thermal => 'more coherent modes better'")
print("is actively wrong (Chirikov). Divisor MORE coherent => a real, flagged lead.")
print("Sidon must be ~0 (no triads = no coupling = stays put) or the metric is broken.")
print("=" * 78)
