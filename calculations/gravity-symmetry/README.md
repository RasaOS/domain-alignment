---
topic: gravity-symmetry
title: "Is two-body gravity attraction+repulsion & size-selective, or mutual attraction with a symmetric force?"
question: "Does 'Earth falls into the Sun but the Sun doesn't fall into us' show gravity repels as well as attracts, and is size-selective like magnetism? And where does real gravitational repulsion come from?"
date: 2026-07-26
logged: 2026-07-26
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation)]
status: complete
version-context: "v0.24.0 (run) — dialogue arbiter; no canon change"
scripts: [gravity_symmetry.py]
runs: [run-2026-07-26.txt]
requires: [python3]
ground-truth: ["Newton's 3rd law symmetry (F equal both ways, machine zero)", "Sun-Earth barycenter inside the Sun / Sun-Jupiter barycenter outside it (known astronomy)", "a-ratio = inverse mass ratio"]
verdict: "Two-body gravity is MUTUAL ATTRACTION with a symmetric force: the Sun DOES fall toward Earth (a=1.78e-8 m/s², nonzero), Earth falls 332,944× faster only because a=F/m. Both accelerations point inward — no repulsion. Gravity scales with mass (amount) but is material-BLIND (equivalence principle, 1e-15) — the opposite of magnetism's material/charge selectivity. Real gravitational repulsion exists but requires NEGATIVE PRESSURE (dark energy; ρ+3p<0), not size and not the two-body case. Settles the dialogue claim: 'the Sun falls too' is right; 'attraction+repulsion, size-selective like magnetism' is not."
canon: ["dialogue 2026-07-26 (magnetism-vs-gravity thread)", "calculations/gravitoelectromagnetism (the companion: the real gravity↔EM structural parallel)"]
register: rigorous (numerical validation)
---

# Is two-body gravity attraction+repulsion & size-selective?

## Question

From the magnetism-vs-gravity dialogue: the claim was that "Earth falls into
the Sun but the Sun doesn't fall into us" shows gravity (a) both attracts and
repels, and (b) is size-selective like a magnet. Compute the two-body case and
find where real gravitational repulsion actually comes from.

## Method

Newton's law for the Sun–Earth and Sun–Jupiter systems (IAU constants):
force each way, barycenter position, per-body acceleration; a material-
independence check (force depends only on mass); and the GR Friedmann source
(ρ + 3p/c²) for the sign of cosmic acceleration.

## Ground truth & validation

- **Newton's 3rd law:** |F(Earth→Sun) − F(Sun→Earth)| = 0 exactly. PASS.
- **Barycenters:** Sun–Earth = 449 km from the Sun's centre (inside R_sun =
  695,700 km); Sun–Jupiter = 1.067 R_sun (**outside** the Sun — the known
  fact that the Sun orbits a point above its own surface). PASS.
- **a_Earth/a_Sun = 332,944 = M_Sun/M_Earth** exactly. PASS.

## Key results

- **The Sun does fall toward Earth** — a_Sun = 1.78×10⁻⁸ m/s² (nonzero);
  Earth's a is 332,944× larger *only* because a = F/m. The force is identical
  both ways. **Both point inward → mutual attraction, no repulsion.** (Earth
  stays in orbit because of its ~30 km/s sideways velocity, not the Sun's size.)
- **Material-blind:** two 1 kg masses give the same force regardless of
  "material"; gravity depends on *amount* (mass), not *kind* — opposite of
  magnetism. (Equivalence principle, 1e-15.)
- **The one real repulsion:** ρ + 3p/c² flips sign only for negative pressure
  (dark energy, p = −ρc² → −2ρ → repel). Needs negative **pressure**, not size,
  and not the two-body case.

## Interpretation

Settles the dialogue precisely, both ways: the intuition that **"the Sun falls
too"** is *correct* (it does, by the symmetric force). The inference that this
shows **attraction + repulsion, size-selective like magnetism** is *not*: it's
mutual attraction, symmetric force, small-body-moves-more (a = F/m), material-
blind. Real gravitational repulsion is a negative-pressure (dark-energy) effect
— genuine, but cosmological and pressure-driven, not a size or two-body effect.
None of it makes gravity behave like magnetism. **What this does NOT address:**
the *structural* gravity↔EM parallel (that's the companion topic,
`gravitoelectromagnetism`), which is where the real resemblance lives.

## Canon disposition

No `content/` change — a dialogue arbiter. Pairs with
`calculations/gravitoelectromagnetism` (the honest home of "magnetism is
gravity": structural parallel, not identity).

## Reproduce

```
python3 calculations/gravity-symmetry/gravity_symmetry.py
```
