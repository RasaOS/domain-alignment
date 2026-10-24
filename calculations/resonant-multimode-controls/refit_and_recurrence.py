#!/usr/bin/env python3
"""
Red-team-driven follow-up to resonant_multimode_controls.py. Two fixes the
adversarial verification demanded:

  FIX 1 (ceiling artifact): the linear regression entropy~triads+compactness
  extrapolates past the entropy=1 ceiling, manufacturing NEGATIVE residuals for
  every triad-dense set (divisor AND {1..M}). Refit with a SATURATING model
  (logit link) and re-score. If the divisor/{1..M} leans shrink toward 0, the
  ~0.5σ lean was the ceiling, not physics.

  FIX 2 (blind observable): 2nd-half TIME-AVERAGED entropy washes out recurrence.
  Add the observable a near-integrability effect would live in: the time-MINIMUM
  spectral entropy over the 2nd half (energy RE-concentrating = recurrence). Ask
  whether commensurate sets (divisor, {1..M}) recur more than the random ensemble
  — and whether divisors are special within the commensurate class.

Also explicitly SCORES {1..M} and a sub-divisor set (the verification's point:
{1..M} is itself anomalously coherent, so it is NOT a clean null).

Deterministic (seeded). numpy only. Reuses validated three-wave machinery.
"""
import sys
import numpy as np

rng = np.random.default_rng(27182)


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


def observe(freqs, g=0.6, dt=0.01, steps=3200, seeds=40):
    """returns (time-avg entropy, time-MIN entropy [recurrence], triads, compactness)."""
    freqs = list(freqs); M = len(freqs); tr = triads_of(freqs)
    f = np.asarray(freqs, float)
    b = 0.05 * (rng.standard_normal((seeds, M)) + 1j * rng.standard_normal((seeds, M)))
    b[:, M - 1] += 1.0
    b /= np.sqrt(np.sum(np.abs(b) ** 2, axis=1, keepdims=True))
    ent_t = []
    for s in range(steps):
        k1 = rhs(b, tr, g); k2 = rhs(b + 0.5 * dt * k1, tr, g)
        k3 = rhs(b + 0.5 * dt * k2, tr, g); k4 = rhs(b + dt * k3, tr, g)
        b = b + (dt / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        if s >= steps // 2 and s % 20 == 0:
            p = np.abs(b) ** 2; p = p / np.sum(p, axis=1, keepdims=True)
            ent_t.append(np.mean(-np.sum(np.where(p > 1e-12, p * np.log(p), 0.0), axis=1)) / np.log(M))
    ent_t = np.array(ent_t)
    return float(ent_t.mean()), float(ent_t.min()), len(tr), M / max(freqs)


def logit(x):
    x = np.clip(x, 1e-4, 1 - 1e-4)
    return np.log(x / (1 - x))


def show(s): print(s, flush=True)


show("=" * 82)
show(f"env: {sys.version.split()[0]} | numpy {np.__version__}  | g=0.6")
show("=" * 82)

for N in [12, 24]:
    div = divisors(N); M = len(div)
    show(f"\n{'#'*72}\nN={N}: divisor set {div} (M={M})\n{'#'*72}")
    # ensemble
    E, MN, TR, CO = [], [], [], []
    seen = set(); tries = 0
    while len(E) < 90 and tries < 5000:
        tries += 1
        hi = int(rng.integers(M + 1, 4 * M + 1))
        s = tuple(sorted(rng.choice(np.arange(1, hi + 1), size=M, replace=False).tolist()))
        if s in seen or list(s) == div:
            continue
        seen.add(s)
        e, mn, t, c = observe(s, seeds=25)
        E.append(e); MN.append(mn); TR.append(t); CO.append(c)
    E = np.array(E); MN = np.array(MN); TR = np.array(TR, float); CO = np.array(CO)

    # named sets (more seeds)
    named = {'divisor': div, '{1..M}': list(range(1, M + 1)),
             'sub-div(2N)': sorted(rng.choice(divisors(2 * N), size=M, replace=False).tolist())}
    obs = {k: observe(v, seeds=60) for k, v in named.items()}

    X = np.column_stack([np.ones(len(E)), TR, CO])
    for label, y, link in [("LINEAR entropy", E, lambda z: z), ("SATURATING logit(entropy)", logit(E), logit)]:
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        rstd = np.std(y - X @ beta)
        show(f"\n  {label}: fit on ensemble (n={len(E)}, triads {TR.min():.0f}-{TR.max():.0f})")
        for k, (e, mn, t, c) in obs.items():
            pred = beta @ np.array([1.0, t, c])
            z = (link(e) - pred) / rstd
            show(f"     {k:12s} entropy={e:.3f} triads={t:2d} -> residual z = {z:+.2f}  "
                 f"{'(< -1.5: anomalously coherent)' if z < -1.5 else '(~tie)'}")

    # recurrence (time-min entropy): commensurate vs random ensemble
    show(f"\n  RECURRENCE (time-MIN 2nd-half entropy; LOWER = energy re-concentrates = near-integrable):")
    show(f"     random ensemble min-entropy: mean {MN.mean():.3f} +/- {MN.std():.3f}")
    for k, (e, mn, t, c) in obs.items():
        # z of this set's recurrence vs the ensemble min-entropy distribution
        zmn = (mn - MN.mean()) / MN.std()
        show(f"     {k:12s} min-entropy={mn:.3f}  (z vs ensemble = {zmn:+.2f}  "
             f"{'recurs MORE than random' if zmn < -1.0 else 'like random'})")

show("\n" + "=" * 82)
show("READ: FIX1 — if the divisor & {1..M} residuals shrink toward 0 under the")
show("SATURATING fit, the linear-model ceiling made the lean (artifact, not physics).")
show("FIX2 — if commensurate sets (divisor, {1..M}) show LOWER min-entropy (more")
show("recurrence) than the random ensemble, there IS a near-integrability effect the")
show("time-avg metric was blind to — but note it is a COMMENSURATE-CLASS effect, and")
show("divisors are not privileged over {1..M} within it.")
show("=" * 82)
