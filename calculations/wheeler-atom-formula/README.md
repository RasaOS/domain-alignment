---
topic: wheeler-atom-formula
title: "Does Ken Wheeler's atom formula P = fC³ hold up dimensionally and numerically?"
question: "Wheeler's 'formula for fundamental matter/hydrogen', P = fC³ (P=proton/hydrogen, f=frequency, C=aether induction rate = speed of light). Is it dimensionally consistent, internally consistent, and does it reproduce any real hydrogen/proton number?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source claim test; feeds the Wheeler ledger, not CKR canon"
scripts: [wheeler_atom_formula.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["CODATA: proton rest energy 938.272 MeV", "proton Compton frequency m_p c²/h = 2.2687e23 Hz", "13.6 eV → Rydberg frequency 3.290e15 Hz", "C=C³ ⇒ C∈{0,±1}"]
verdict: "FAILS as written; collapses to a real relation. P=fC³ is dimensionally inconsistent (fC³=m³·s⁻⁴ with C=c, f=Hz — not mass/energy/frequency) and self-collapsing (Wheeler's own C=C³ and f=P each force C=1, and f=C³ forces f∈{0,1}) — three independent routes pin the system to unity, leaving P=f with C³ inert. The surviving content P=f IS the real mass↔frequency (Compton) relation E=hf — matter as standing-wave light — but Wheeler neither derives it nor gives C³ any work. No charitable reading (natural units, C-as-count, P-as-power, C³-as-3D-mode-factor) makes C³ produce a real number; the 3D-mode steelman even points at ν³/c³ (c³ in the denominator), structurally backwards from Wheeler's f¹·c³."
canon: ["content/reference/external/wheeler/CLAIMS.md (W-A1 row — the atom formula)", "cross-ref calculations/trapped-light-mass + calculations/compton-clock (the real kernel P=f = E=hf)", "cross-ref calculations/aether-elasticity-density-G (same failure shape: right kernel, dead symbol)"]
register: rigorous (dimensional + closed-form consistency + CODATA-gated) — external-source test
---

# Does Wheeler's atom formula P = fC³ hold up?

## Question

Ken Wheeler, *The Accurate Model of the Atom* (atom.pdf p.14, © 11-2022),
gives a "formula for fundamental matter or hydrogen as capacitance limit
of E.M.R.": **P = fC³**, with P = the proton/hydrogen ("0-hysteresis EMR,
maximum capacitance, a spherical frequency"), f = frequency, and C = "the
aether induction rate" — which the same document repeatedly equates with
the speed of light. Does it survive a dimensional check, does it stay
internally consistent with Wheeler's own auxiliary statements, and does it
reproduce any measured hydrogen/proton quantity?

## Method

Pure dimensional analysis (SI exponent vectors over [m, kg, s]) plus
closed-form consistency algebra and a CODATA-gated numerical check. The
script (1) computes the dimension of f·C³ with C = c, f = Hz; (2) asks
what C must be for P to be a "spherical frequency"; (3) solves Wheeler's
own equations "C = C³", "f = P", "f = C³" for C; (4) evaluates the
charitable natural-units reading (C = 1 ⇒ P = f) against the proton
Compton frequency; (5) plugs the literal form for a real proton to show
what "f" it demands.

## Ground truth & validation

CODATA constants reproduced first: proton rest energy 938.272 MeV
(1e-4), proton Compton frequency 2.2687×10²³ Hz (1e-3), 13.6 eV →
3.290×10¹⁵ Hz (1e-3); the algebraic gate C = C³ ⇒ C ∈ {0, ±1}. All PASS
before any verdict is drawn.

## Key results

| Test | Result |
|------|--------|
| Dimensions, C=c, f=Hz | f·C³ = **m³·s⁻⁴** — not mass, energy, or frequency. Inconsistent. |
| P as "spherical frequency" | requires C³ dimensionless ⇒ C is a pure number, not c. Contradicts Wheeler's own C=speed-of-light. |
| Internal (his own eqns) | "C=C³" ⇒ C=1; "f=P"+"P=fC³" ⇒ C³=1 ⇒ C=1; "f=C³"+"P=fC³"+"f=P" ⇒ f∈{0,1}. **Over-determined to unity; C³ inert.** |
| Charitable (C=1 ⇒ P=f) | = the real Compton relation E=hf; proton-as-frequency = 2.2687×10²³ Hz. Real, but not original and C³ does nothing. |
| Literal numeric (C=c) | f = P/C³ = 5.6×10⁻³⁶ in nonsense units; matches no hydrogen frequency. |

## Interpretation

The formula fails two independent ways (dimensions; self-collapse to
unity) and reproduces no measured number. **What it does NOT show:** that
the underlying *intuition* is wrong. Strip the inert C³ and P = f is the
genuine mass↔frequency relation — matter as a standing / non-propagating
light state (zero group velocity, nonzero rest energy). That kernel is
real and well-instantiated: the Compton clock (Lan et al. 2013), the
photon-in-a-box invariant mass, and Wilczek's "mass without mass" (~99% of
the proton's mass is confined gluon-field energy). This is the same
failure shape as Wheeler's gravity formula (`aether-elasticity-density-G`):
a correct physical kernel wearing a broken equation, with one symbol doing
no honest work. Honest caveats: P=f must not be laundered into a Wheeler
*derivation* (he asserts it; standard physics owns E=hf), and "proton =
hydrogen" silently drops the electron and the 13.6 eV binding (fine to
~0.05% by mass, strictly wrong).

## Canon disposition

No CKR-canon change. This is a third-party-source test; it feeds the
**Wheeler claims-ledger** (`content/reference/external/wheeler/CLAIMS.md`,
row W-A1), not the Alignment framework. The real kernel it isolates is
already in canon via `framework/particles-duality.md` (standing-wave
matter) and the lab topics `trapped-light-mass` + `compton-clock`.

## Reproduce

```
python3 calculations/wheeler-atom-formula/wheeler_atom_formula.py
```
