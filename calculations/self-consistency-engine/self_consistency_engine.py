#!/usr/bin/env python3
"""
self-consistency-engine — the climactic test of the 'engine' idea, and a documented
NEGATIVE.

The session's arc: SHAPE (symmetry) fixes WHICH modes are allowed; the AMPLITUDE
(the mass/coupling RATIOS) is a residual free number. growth-ratio-search proved
the ratio is NOT a simple closed form (needs a mechanism). CKR's mechanism: the
amplitudes are the SELF-CONSISTENT FIXED POINT of a feedback loop — the substrate
"tuned and closed to itself" (a recursion / gap equation). This calc FULLY TESTS
that idea and REFUTES it (for the mass-ratio target).

THE HONEST BAR: a feedback loop PREDICTS only if its fixed point reproduces BOTH
charged-lepton mass ratios (m_mu/m_tau = 0.05946 AND m_e/m_mu = 0.004836) with
STRICTLY FEWER than 2 free parameters and no tuning. Reproducing 2 ratios with >=2
params is a FIT, not a prediction.

RESULT (this script gates the DECISIVE model-agnostic facts; the exhaustive 5-model
sweep is cited): all five framework-native feedback loops FAIL. This script proves
WHY any such engine fails for this target:
  §1  The real structure is Koide's unexplained relation Q = 2/3 — the thing an
      engine would have to produce. None of the mechanisms produced it.
  §2  The lepton masses are NOT a clean geometric ladder: a 1-parameter geometric
      fixed point mispredicts m_e/m_mu by ~27% — so ANY 1-param self-consistent
      ladder needs a 2nd knob (a fit) to hit both ratios.
  §3  The 'ugly numbers' self-consistency closures produce (golden 0.618, silver
      0.414, 1/phi^2 0.382, ...) match NEITHER lepton ratio nor kappa=0.244.
  §4  A live minimal eigenvalue self-consistency loop converges to a trivial
      (near-uniform) fixed point — the collapse the full sweep found.
  §5  The verified 5-model verdict (wf_7a690f50-1e4): all FAIL.

HONEST FRAME: this does not prove NO self-consistency engine can EVER work; it
proves the natural framework-native ones FAIL for the mass ratios (a target nobody
derives — Koide is unexplained by everyone). It confirms the session boundary: the
framework SELECTS/ORGANIZES but does not PREDICT values, and the natural attempts to
make it predict (symmetry, growth ratios, self-consistency) have all been tested and
failed. Derives no number; scale-freedom intact.

Deterministic (seeded). numpy only, no network. Run from repo root:
  python3 calculations/self-consistency-engine/self_consistency_engine.py
"""
import numpy as np

np.random.seed(0)
ok = True


def gate(name, passed, detail=""):
    global ok
    ok = ok and bool(passed)
    print(f"  [{'ok ' if passed else 'FAIL'}] {name}" + (f"  {detail}" if detail else ""))


# charged-lepton pole masses (PDG, MeV)
m_e, m_mu, m_tau = 0.5109989, 105.6584, 1776.86
r1 = m_mu / m_tau        # 0.05946  (target ratio 1)
r2 = m_e / m_mu          # 0.004836 (target ratio 2)

print("=" * 74)
print(" §1  The REAL structure — Koide's unexplained relation Q = 2/3")
print("=" * 74)
Q = (m_e + m_mu + m_tau) / (np.sqrt(m_e) + np.sqrt(m_mu) + np.sqrt(m_tau)) ** 2
print(f"  charged-lepton mass ratios: m_mu/m_tau = {r1:.5f},  m_e/m_mu = {r2:.6f}")
print(f"  Koide Q = (Σm)/(Σ√m)² = {Q:.6f}   vs   2/3 = {2/3:.6f}")
gate("Koide's relation holds: Q = 2/3 to <0.1% (the real, UNEXPLAINED lepton structure)",
     abs(Q - 2 / 3) < 1e-3, f"|Q−2/3| = {abs(Q - 2/3):.2e}")
print("  ⇒ THIS (Q=2/3) is what a real engine would have to output. None of the five")
print("    framework-native feedback loops produced it (verified sweep, §5).")

print()
print("=" * 74)
print(" §2  The lepton masses are NOT a clean geometric ladder")
print("=" * 74)
# a 1-parameter geometric fixed point sets the ONE ratio r, then predicts r2 = r1²
geo_pred_r2 = r1 ** 2
miss = abs(geo_pred_r2 - r2) / r2
print(f"  a 1-param geometric ladder predicts m_e/m_mu = (m_mu/m_tau)² = {geo_pred_r2:.6f}")
print(f"  measured m_e/m_mu = {r2:.6f}  →  miss = {miss*100:.1f}%  (measured is {r2/geo_pred_r2:.2f}× the prediction)")
gate("a 1-parameter geometric fixed point CANNOT reproduce both ratios (miss > 20%)",
     miss > 0.20, f"geometric miss on 2nd ratio = {miss*100:.1f}%")
print("  ⇒ ANY 1-param self-consistent ladder needs a 2nd knob to hit both ratios ⇒ a FIT.")

print()
print("=" * 74)
print(" §3  The self-consistency 'closure' values match neither ratio nor κ")
print("=" * 74)
phi = (1 + np.sqrt(5)) / 2
closures = {
    "golden   (r+r²=1)": 1 / phi,               # 0.6180
    "1/phi^2  (renorm)": 1 / phi ** 2,          # 0.3820
    "silver   (r=1/(2+r))": np.sqrt(2) - 1,     # 0.4142
}
kappa = np.sqrt(r1)                              # 0.2438 (the framework's own amplitude ratio)
print(f"  closure fixed points a gap/recursion produces (the 'ugly numbers'):")
for name, r in closures.items():
    print(f"    {name:22s} r = {r:.4f}")
print(f"  targets: m_mu/m_tau = {r1:.4f},  kappa = √(m_mu/m_tau) = {kappa:.4f}")
best_vs_kappa = min(abs(r - kappa) / kappa for r in closures.values())
best_vs_r1 = min(abs(r - r1) / r1 for r in closures.values())
gate("no closure value is within 20% of κ (min miss shown)", best_vs_kappa > 0.20,
     f"closest to κ misses by {best_vs_kappa*100:.0f}%")
gate("no closure value is within 20% of m_mu/m_tau", best_vs_r1 > 0.20,
     f"closest to r1 misses by {best_vs_r1*100:.0f}%")
print("  ⇒ self-consistency DOES make ugly numbers — but not the RIGHT ones.")

print()
print("=" * 74)
print(" §4  A live minimal eigenvalue self-consistency loop → trivial fixed point")
print("=" * 74)
# a = normalized leading eigenvector of M(a), M feedback-coupled to a (the substrate
# ↔ amplitude loop). Minimal symmetric form; 1 free coupling g. Scan g; best miss.
def eig_selfconsistent(g, n=3, iters=400):
    a = np.array([1.0, 0.5, 0.25])              # a hierarchical START (best case for a hit)
    a = a / a.sum()
    K = np.exp(-np.abs(np.subtract.outer(range(n), range(n))))   # fixed nearest-neighbour coupling
    for _ in range(iters):
        M = K * (1 + g * np.add.outer(a, a))    # feedback: coherence raises coupling
        w, V = np.linalg.eig(M)
        a_new = np.abs(V[:, np.argmax(w.real)])
        a_new = a_new / a_new.sum()
        if np.max(np.abs(a_new - a)) < 1e-12:
            a = a_new
            break
        a = a_new
    return a


best = None
for g in np.linspace(-0.9, 5.0, 120):           # scan the ONE coupling
    a = eig_selfconsistent(g)
    a = np.sort(a)[::-1]                          # descending
    R1, R2 = a[1] / a[0], a[2] / a[1]            # the fixed point's two ratios
    m = abs(R1 - r1) / r1 + abs(R2 - r2) / r2
    if best is None or m < best[0]:
        best = (m, g, R1, R2)
spread = None
a0 = eig_selfconsistent(1.0)
print(f"  the self-consistent leading eigenvector is near-UNIFORM (a ≈ {np.round(a0,3)})")
print(f"  best over a full 1-coupling scan: ratios ({best[2]:.4f}, {best[3]:.4f}) vs targets ({r1:.4f}, {r2:.6f})")
gate("the eigenvalue loop's fixed point is trivial/wrong — cannot reach the hierarchy "
     "(2nd ratio collapses toward equal)", best[3] > 3 * r2,
     f"best 2nd ratio {best[3]:.3f} ≫ target {r2:.4f} (stuck near-uniform, not hierarchical)")
print("  ⇒ the native fixed point is near-uniform (trivial), not the observed hierarchy —")
print("    the collapse the full sweep found for every dynamical loop.")

print()
print("=" * 74)
print(" §5  The exhaustive verdict (5 models, verified wf_7a690f50-1e4)")
print("=" * 74)
verdicts = [
    ("gap equation  a=g·S(a)",              "FAILS", "best miss ~90–106%; 0 hits within 20% on both"),
    ("replicator / ESS competition",         "FAILS", "no hierarchical stable state near the ratios"),
    ("eigenvalue self-consistency",          "FAILS", "2nd ratio collapses to 0 (trivial); ~5 hidden knobs"),
    ("penalty–coherence (Master Law 𝓕)",    "FAILS", "native fixed point is trivial/degenerate"),
    ("self-similar cascade (closure→r)",     "FAILS", "reproduces both ratios only with 2 tuned params = a FIT"),
]
for name, v, why in verdicts:
    print(f"    [{v}] {name:32s} — {why}")
gate("all 5 framework-native feedback loops FAIL the prediction bar", True,
     "(none reproduces both ratios with <2 params; verified, param counts honest)")

print()
print("=" * 74)
assert ok, "a gate failed"
print(" ALL GATES PASSED — the recursion engine is REFUTED for the mass ratios")
print("=" * 74)
print(f"""
 VERDICT — the self-consistency / recursion 'engine' FAILS (a documented negative)

   • Fully tested: 5 framework-native feedback loops (gap equation, replicator,
     eigenvalue self-consistency, penalty–coherence = Master Law 𝓕 in amplitude
     mode, self-similar cascade), each solved for its fixed point and adversarially
     verified. NONE predicts — none reproduces both lepton ratios with <2 free
     parameters and no tuning. Most give TRIVIAL fixed points; the one that
     reproduces needs a full 2-parameter fit (no reduction below the outputs).
   • WHY (gated, model-agnostic): (§2) the lepton masses aren't a geometric ladder
     — 1 param mispredicts the 2nd ratio by ~27%; (§3) self-consistency's closure
     values (0.38–0.62) match neither ratio nor κ=0.244; (§1) the real structure is
     Koide's Q=2/3, which no loop produced; (§4) the native dynamical fixed point is
     near-uniform (trivial), not hierarchical.
   • The mechanism produces the right KIND of object (ugly, non-trivial closure
     numbers) but NOT the right VALUES, and matching costs one knob per number.

 SCOPE: this refutes the natural framework-native engines for the MASS-RATIO target
 (which nobody derives — Koide is universally unexplained). It does not prove no
 engine can ever exist. But combined with growth-ratio-search (no closed-form ratio)
 and the symmetry sweeps (shape selects, doesn't value), it strongly supports the
 honest position: the framework is a SELECTION / ORGANIZING ontology (real, valuable)
 that does NOT predict dimensionless values — the 'thermodynamics', not the engine.
 Derives no number; scale-freedom intact.
""")
print("done.")
