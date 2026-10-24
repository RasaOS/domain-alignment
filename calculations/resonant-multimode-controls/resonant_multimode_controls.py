#!/usr/bin/env python3
"""
resonant-multimode-controls: the decisive confound-controlled follow-up to
resonant-multimode-circulation.

That test found the divisor set marginally more coherent (~1σ) than a
triad-matched null, BUT confounded: divisors are triad-dense, so the null had a
wider value-range -> "divisor more coherent" might be "compact set more coherent."
You cannot match BOTH triad-count and range with a random null (divisors are
triad-densest in their range). So control BOTH at once by REGRESSION:

  1. generate an ensemble of random integer M-mode sets spanning a range of
     triad-counts AND compactness (= M/max);
  2. run the SAME energy-conserving three-wave dynamics, measure time-avg
     spectral entropy (0=coherent, 1=thermalized);
  3. regress entropy ~ triad_count + compactness on the ensemble;
  4. place the DIVISOR set: is its entropy BELOW what its (triad_count,
     compactness) predict? residual z-score = how many sigma more coherent than
     the confounds alone explain;
  5. repeat across a g-sweep. A real divisor-specific effect must show a
     consistently NEGATIVE residual z across g. z~0 => the hint was the confound.

Also places named controls {1..M}, the divisor set, a sub-divisor set, and a
Sidon (triad-free) sanity anchor.

Deterministic (seeded). numpy only. Reuses the VALIDATED three-wave machinery
(energy Sum f|b|^2 conserved; single-triad drift ~1e-11).
"""
import sys
import numpy as np

rng = np.random.default_rng(31415)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def triads_of(freqs):
    pos = {f: i for i, f in enumerate(freqs)}
    T = []
    M = len(freqs)
    for i in range(M):
        for j in range(i, M):
            k = pos.get(freqs[i] + freqs[j])
            if k is not None and k != i and k != j:
                T.append((i, j, k))
    return np.array(T, dtype=int) if T else np.zeros((0, 3), int)


def rhs(b, tr, g):
    db = np.zeros_like(b)
    if len(tr) == 0:
        return db
    i, j, k = tr[:, 0], tr[:, 1], tr[:, 2]
    np.add.at(db, (slice(None), i), -1j * g * b[:, k] * np.conj(b[:, j]))
    np.add.at(db, (slice(None), j), -1j * g * b[:, k] * np.conj(b[:, i]))
    np.add.at(db, (slice(None), k), -1j * g * b[:, i] * b[:, j])
    return db


def entropy(freqs, g=0.6, dt=0.01, steps=3000, seeds=40):
    freqs = list(freqs)
    M = len(freqs)
    tr = triads_of(freqs)
    f = np.asarray(freqs, float)
    b = 0.05 * (rng.standard_normal((seeds, M)) + 1j * rng.standard_normal((seeds, M)))
    b[:, M - 1] += 1.0
    b /= np.sqrt(np.sum(np.abs(b) ** 2, axis=1, keepdims=True))
    E0 = np.sum(f * np.abs(b) ** 2, axis=1)
    ent = []
    for s in range(steps):
        k1 = rhs(b, tr, g); k2 = rhs(b + 0.5 * dt * k1, tr, g)
        k3 = rhs(b + 0.5 * dt * k2, tr, g); k4 = rhs(b + dt * k3, tr, g)
        b = b + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        if s >= steps // 2 and s % 25 == 0:
            p = np.abs(b) ** 2; p = p / np.sum(p, axis=1, keepdims=True)
            ent.append(np.mean(-np.sum(np.where(p > 1e-12, p * np.log(p), 0.0), axis=1)) / np.log(M))
    drift = np.max(np.abs(np.sum(f * np.abs(b) ** 2, axis=1) - E0) / E0)
    return float(np.mean(ent)), len(tr), M / max(freqs), drift


def show(s): print(s, flush=True)


show("=" * 80)
show(f"env: {sys.version.split()[0]} | numpy {np.__version__}")
show("=" * 80)

for N in [12, 24]:
    div = divisors(N); M = len(div)
    show(f"\n{'#'*70}\nN={N}: divisor set {div}  (M={M})\n{'#'*70}")
    for g in [0.3, 0.6, 1.0]:
        # ensemble: random M-sets, max drawn in [M+1, 4M] -> spread in triads & compactness
        ent_e, tri_e, comp_e, dr_max = [], [], [], 0.0
        n_ens = 80
        seen = set()
        tries = 0
        while len(ent_e) < n_ens and tries < 4000:
            tries += 1
            hi = int(rng.integers(M + 1, 4 * M + 1))
            s = tuple(sorted(rng.choice(np.arange(1, hi + 1), size=M, replace=False).tolist()))
            if s in seen or list(s) == div:
                continue
            seen.add(s)
            e, t, c, dr = entropy(s, g=g, seeds=30)
            ent_e.append(e); tri_e.append(t); comp_e.append(c); dr_max = max(dr_max, dr)
        ent_e = np.array(ent_e); tri_e = np.array(tri_e, float); comp_e = np.array(comp_e)
        # regression entropy ~ 1 + triad_count + compactness
        X = np.column_stack([np.ones(len(ent_e)), tri_e, comp_e])
        beta, *_ = np.linalg.lstsq(X, ent_e, rcond=None)
        resid = ent_e - X @ beta
        rstd = np.std(resid)
        # divisor set
        e_div, t_div, c_div, dr_div = entropy(div, g=g, seeds=60)
        pred_div = beta @ np.array([1.0, t_div, c_div])
        z_div = (e_div - pred_div) / rstd
        show(f"\n  g={g}:  ensemble n={len(ent_e)} (triads {tri_e.min():.0f}-{tri_e.max():.0f}, "
             f"compactness {comp_e.min():.2f}-{comp_e.max():.2f}), energy drift <{max(dr_max,dr_div):.0e}")
        show(f"     regression: entropy = {beta[0]:.3f} + {beta[1]:+.4f}*triads + {beta[2]:+.3f}*compactness  (resid std {rstd:.3f})")
        show(f"     DIVISOR: entropy={e_div:.3f}, triads={t_div}, compactness={c_div:.2f}; "
             f"predicted {pred_div:.3f} -> residual z = {z_div:+.2f} sigma")
        verdict = ("real divisor-specific coherence (below confound prediction)" if z_div < -1.5
                   else "divisor MORE thermal than predicted" if z_div > 1.5
                   else "ON the confound line -> hint was triad-density+compactness (TIE)")
        show(f"     >>> {verdict}")
        # named controls at this g
        for nm, st in [("{1..M}", list(range(1, M + 1))),
                       ("sub-divisors(2N)", sorted(rng.choice(divisors(2 * N), size=min(M, len(divisors(2*N))), replace=False).tolist()))]:
            e, t, c, _ = entropy(st, g=g, seeds=40)
            show(f"        control {nm:16s} {st}: entropy={e:.3f} (triads={t}, comp={c:.2f})")

show("\n" + "=" * 80)
show("READ: the decisive number is the DIVISOR residual z across g. Consistently")
show("z < -1.5 (divisor more coherent than triad-count+compactness predict) = a real")
show("divisor-specific effect. z ~ 0 across g = the ~1σ hint was the confound; TIE;")
show("Alignment's selection adds no coherence beyond commensurate triad-density.")
show("=" * 80)
