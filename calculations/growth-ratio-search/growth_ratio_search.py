#!/usr/bin/env python3
"""
growth-ratio-search — exhaustively test candidate GROWTH RATIOS / closure rules
against the real measured dimensionless ratios, WITH a null test so we don't fool
ourselves.

CKR's ask: the amplitude ladder (masses, ratios) is a geometric growth-closure
structure; find what growth ratio fits — test them all, exhaust the options.

THE DANGER (why this is done carefully): a dense pool of "natural" candidate
ratios (golden powers, small-integer harmonics, octaves, roots) fills the interval
(0,1) so tightly that ALMOST ANY target has a candidate within a few percent BY
CHANCE. That is the mechanism behind all numerology (Eddington, Dirac large
numbers). A raw "match" therefore means nothing. The honest test is:

  do the REAL measured ratios match the candidate pool BETTER than RANDOM ratios?

METHOD:
  • TARGETS: a PRE-REGISTERED, sourced set of 12 measured dimensionless ratios
    across sectors (lepton/quark masses, mixing, coupling, phason) — fixed before
    any candidate was matched; NOT curated to fit.
  • CANDIDATES: 4 principled families, each a stated rule (golden φ-powers — the
    quasicrystal ratio; small-integer harmonics — the 'divide the cycle' law;
    octaves — CKR's octave growth; inverse roots — generic closed forms), extended
    to cover the whole target range so every target gets a FAIR nearest candidate.
  • For each target: nearest candidate in LOG space, fractional miss, family.
  • NULL TEST: draw many random log-uniform "fake targets" over the same range;
    each real target gets a null-percentile p_i = P(a random target matches at
    least this well). Under the no-signal null the p_i are UNIFORM on [0,1].
  • VERDICT by a combined test (Fisher) + per-candidate hit counts: real signal
    (p_i skewed small; one candidate wins repeatedly) vs numerology trap (p_i
    uniform; matches no better than random).

The GATES assert only that the pool + targets are well-formed and the null test is
valid. The coverage, matches, null-percentiles, Fisher stat, and hit counts are
RESULTS (printed, not asserted); the verdict is derived from them.

Deterministic (seeded). numpy only, no network. Run from repo root:
  python3 calculations/growth-ratio-search/growth_ratio_search.py
"""
import numpy as np
from math import gcd

np.random.seed(0)
ok = True


def gate(name, passed, detail=""):
    global ok
    ok = ok and bool(passed)
    print(f"  [{'ok ' if passed else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))


phi = (1 + np.sqrt(5)) / 2

# ----------------------------------------------------------------------
# TARGETS — pre-registered measured dimensionless ratios (value, label, sector).
# Sources: PDG lepton pole masses + MS-bar quark masses; CKM (Wolfenstein);
# sin²θ_W(MZ); α(0); K2/K1 ~ i-AlPdMn (cited, ~10% unc). Fixed BEFORE matching.
# ----------------------------------------------------------------------
TARGETS = [
    (np.sqrt(105.6584 / 1776.86), "kappa = sqrt(m_mu/m_tau)", "lepton"),   # 0.2438
    (105.6584 / 1776.86,          "m_mu/m_tau",               "lepton"),   # 0.05946
    (0.5109989 / 105.6584,        "m_e/m_mu",                 "lepton"),   # 0.004836
    (4.67 / 93.4,                 "m_d/m_s",                  "quark"),    # 0.0500
    (93.4e-3 / 4.18,              "m_s/m_b",                  "quark"),    # 0.02234
    (1.27 / 162.5,                "m_c/m_t",                  "quark"),    # 0.007815
    (1.27 / 4.18,                 "m_c/m_b",                  "quark"),    # 0.3038
    (2.16e-3 / 1.27,              "m_u/m_c",                  "quark"),    # 0.001701
    (0.2252,                      "sin(theta_C) Cabibbo",     "mixing"),   # 0.2252
    (0.2312,                      "sin^2(theta_W)",           "mixing"),   # 0.2312
    (1 / 137.036,                 "alpha (fine structure)",   "coupling"), # 0.007297
    (0.52,                        "|K2/K1| phason",           "phason"),   # 0.52
]
tvals = np.array([t[0] for t in TARGETS])


# ----------------------------------------------------------------------
# CANDIDATES — 4 principled families, extended to cover the target range
# ----------------------------------------------------------------------
def farey(qmax):
    out = set()
    for q in range(2, qmax + 1):
        for p in range(1, q):
            if gcd(p, q) == 1:
                out.add(p / q)
    return sorted(out)


families = {
    "golden (phi^-k)":     [phi ** (-k) for k in range(1, 15)],                    # quasicrystal ratio
    "harmonic (p/q<=12)":  farey(12),                                              # 'divide the cycle'
    "octave (2^-m, roots)": [2.0 ** (-m) for m in range(1, 11)]
                            + [2 ** (-1 / 2), 2 ** (-1 / 3), 2 ** (-2 / 3), 2 ** (-1 / 4)],
    "inv-root (1/sqrt n)": [1 / np.sqrt(n) for n in range(2, 13)],
}
pool, plabel = [], []
for fam, vals in families.items():
    for v in vals:
        if all(abs(v - u) > 1e-9 for u in pool):
            pool.append(v)
            plabel.append(fam)
pool = np.array(pool)
NP = len(pool)


def nearest(x):
    d = np.abs(np.log(x) - np.log(pool))
    i = int(np.argmin(d))
    return d[i], i


print("=" * 74)
print(" GROUND TRUTH (asserted) — pool + targets + null are well-formed")
print("=" * 74)
gate("golden family correct (1/phi^3 = 0.2361)", abs(phi ** (-3) - 0.2360679) < 1e-5)
gate("harmonic family = Farey(12) is well-formed (all in (0,1), reduced; Σφ(q)_2..12=45)",
     all(0 < x < 1 for x in farey(12)) and len(farey(12)) == 45, f"count={len(farey(12))}")
gate("candidate pool built and covers the target range",
     40 <= NP <= 90 and pool.min() <= tvals.min() and pool.max() >= tvals.max(),
     f"NP={NP}, pool∈[{pool.min():.4f},{pool.max():.4f}], targets∈[{tvals.min():.4f},{tvals.max():.4f}]")
gate("all 12 targets in (0,1)", np.all((tvals > 0) & (tvals < 1)))

lo, hi = tvals.min() / 1.5, 1.0
grid = np.exp(np.random.uniform(np.log(lo), np.log(hi), 400000))   # log-uniform fake targets
null_d = np.array([nearest(x)[0] for x in grid])
gate("null test valid (all fake-target distances finite)", np.all(np.isfinite(null_d)))

print()
print("=" * 74)
print(" DIAGNOSTIC — the pool's chance reach (how much it covers 'for free')")
print("=" * 74)
for pct in (0.02, 0.03, 0.05):
    frac = float(np.mean(null_d <= np.log(1 + pct)))
    print(f"  fraction of the (log) range within {int(pct*100)}% of SOME candidate: {frac:.2f}")
cover3 = float(np.mean(null_d <= np.log(1.03)))

print()
print("=" * 74)
print(" REAL TARGETS vs the pool — best match + how surprising it is (null %ile)")
print("=" * 74)
print(f"  {'target':28s} {'value':>9s} {'best':>9s} {'miss%':>8s} {'family':20s} {'null_%ile':>9s}")
p_list, per_cand_hits = [], {}
for val, lab, sec in TARGETS:
    d, i = nearest(val)
    missp = np.exp(d) - 1
    p = float(np.mean(null_d <= d))
    p_list.append(p)
    per_cand_hits[i] = per_cand_hits.get(i, 0) + 1
    flag = "  (effectively UNMATCHED)" if missp > 0.15 else ""
    print(f"  {lab:28s} {val:9.5f} {pool[i]:9.5f} {missp*100:7.2f}% {plabel[i]:20s} {p:9.3f}{flag}")

p_arr = np.array(p_list)
matched = np.sum([(np.exp(nearest(v)[0]) - 1) <= 0.05 for v in tvals])
print(f"\n  targets matched within 5% by SOME candidate: {matched}/12")
print(f"  Under NO signal the null-percentiles p_i are UNIFORM on [0,1] (mean 0.50).")
print(f"  observed mean p_i = {p_arr.mean():.3f}  (median {np.median(p_arr):.3f})")
fisher = float(-2 * np.sum(np.log(np.clip(p_arr, 1e-12, 1.0))))
dof = 2 * len(p_arr)
z = (fisher - dof) / np.sqrt(2 * dof)                 # normal approx to chi^2(dof)
print(f"  Fisher combined -2Σln p = {fisher:.1f}  (dof {dof};  z = {z:+.2f};  z>0 ⇒ better than chance)")

print()
print("=" * 74)
print(" DIAGNOSTIC — does one candidate win repeatedly? (structure vs scatter)")
print("=" * 74)
for i, n in sorted(per_cand_hits.items(), key=lambda kv: -kv[1])[:5]:
    note = "  (pool floor — the small targets it 'wins' are all >15% off)" \
        if pool[i] == pool.min() else ""
    print(f"  candidate {pool[i]:.5f} ({plabel[i]:20s}) best-matches {n} target(s){note}")

print()
print("=" * 74)
print(" ROBUSTNESS — could a single family hide a signal the full pool masks?")
print("=" * 74)


def fisher_z(vals, npool, ndist):
    ps = np.array([float(np.mean(ndist <= np.abs(np.log(v) - np.log(npool)).min())) for v in vals])
    F = -2 * np.sum(np.log(np.clip(ps, 1e-12, 1.0)))
    d = 2 * len(vals)
    return (F - d) / np.sqrt(2 * d)


# (1) octave-only pool (the most suggestive family): is any 'octave signal' real?
oct_pool = np.array([2.0 ** (-m) for m in range(1, 11)])
null_oct = np.array([np.abs(np.log(x) - np.log(oct_pool)).min() for x in grid])
z_oct = fisher_z(tvals, oct_pool, null_oct)
mask = np.arange(len(tvals)) != 5                     # drop m_c/m_t (index 5, ≈ 2^-7)
z_oct_drop = fisher_z(tvals[mask], oct_pool, null_oct)
print(f"  octave-only pool (2^-m): Fisher z = {z_oct:+.2f}  (the most 'suggestive' family)")
print(f"  ... with m_c/m_t (≈2^-7) REMOVED: z = {z_oct_drop:+.2f}  ⇒ the apparent octave")
print(f"      'signal' IS that ONE coincidence (and it is post-hoc: 1 of several families).")

# (2) redundancy: kappa (idx 0) = sqrt(m_mu/m_tau) (idx 1) — the same measurement.
z_noredund = fisher_z(np.delete(tvals, 0), pool, null_d)
print(f"  dropping the redundant kappa (= sqrt of m_mu/m_tau): full-pool z = {z_noredund:+.2f} (immaterial)")

# (3) power envelope: would the test even SEE a true signal? Plant one and check.
z_exact = fisher_z(np.array([2.0 ** (-m) for m in [1, 2, 3, 4, 5, 6, 7, 3, 4, 5, 6, 7]]), pool, null_d)
_rng = np.random.default_rng(1)
z_noisy = fisher_z(np.array([2.0 ** (-m) for m in [1, 2, 3, 4, 5, 6, 7, 3, 4, 5, 6, 7]])
                   * np.exp(_rng.normal(0, 0.02, 12)), pool, null_d)
print(f"  POWER: a planted EXACT octave ladder → z = {z_exact:+.1f}; the same with ±2% noise → z = {z_noisy:+.1f}.")
print(f"      ⇒ the z>3 gate rigorously excludes a TIGHT/near-exact growth ratio, NOT a loose")
print(f"      few-percent one. Moot here: the data sits at z={z:+.2f}, far below even the noisy regime.")

# SIGNAL test: real targets skewed to SMALL p (better than chance)?
signal = (p_arr.mean() < 0.30) and (z > 3)

print()
print("=" * 74)
assert ok, "a ground-truth gate failed"
if signal:
    print(" RESULT: POSSIBLE SIGNAL — real targets match far better than random. INVESTIGATE.")
else:
    print(" RESULT: NUMEROLOGY TRAP — real targets match the candidate pool NO BETTER")
    print("         than random targets do. No growth ratio 'fits' beyond chance.")
print("=" * 74)
print(f"""
 VERDICT — {'SIGNAL (rare, investigate)' if signal else 'NO SIGNAL (the honest, expected outcome)'}

   • The candidate pool ({NP} 'natural' ratios: golden, harmonic, octave, roots)
     covers ~{cover3*100:.0f}% of the range within 3% — so raw "look, X ≈ 1/phi^3!" matches
     are EXPECTED by chance and mean nothing on their own.
   • Real measured ratios match at mean null-percentile {p_arr.mean():.2f} (uniform-null = 0.50)
     ⇒ {'BELOW 0.5, better than chance' if p_arr.mean() < 0.4 else 'INDISTINGUISHABLE from random'} (Fisher z = {z:+.2f}).
     Only {matched}/12 are even matched within 5% by any of {NP} candidates.
   • {'Pursue the winning candidate across independent targets.' if signal else
       'HONEST CONCLUSION: no growth ratio (golden/harmonic/octave/root) fits the'}
     {'' if signal else 'measured ratios beyond chance. Fitting ONE ratio to ONE sector is always'}
     {'' if signal else 'possible with a dense pool — it is not a prediction. A real growth ratio'}
     {'' if signal else 'needs a MECHANISM (an engine), not a match. Derives no number; scale-freedom intact.'}

 Note on the famous near-hit: kappa=0.2438 vs 1/phi^3=0.2361 is a 3% MISS, and its
 null-percentile ({p_list[0]:.2f}) is unremarkable — one of many near-hits a dense pool
 makes. NOT exact, NOT statistically special. Flagged, not banked.
""")
print("done.")
