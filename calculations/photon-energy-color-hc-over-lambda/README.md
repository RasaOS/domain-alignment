---
topic: photon-energy-color-hc-over-lambda
title: "Wheeler’s visible photon energies via E=hc/λ — does he affirm the photon he denies?"
question: "Wheeler (ledger J2/J4) denies the photoelectric electron yet lists photon energies 2.95–1.77 eV. Do they follow E=hc/λ, and is that self-contradictory?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [photon_energy_color_hc_over_lambda.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["hc=1239.842 eV·nm; E=hc/λ", "2.95/2.64/2.34/2.14/2.00/1.77 eV → 420/470/530/579/620/700 nm", "photoelectrons measured (stopping potential; Millikan K_max=hf−W)"]
verdict: "Correct numbers, self-contradictory stance: all six energies map via E=hc/λ to the right visible colors in order (2.95 eV→420 nm … 1.77 eV→700 nm) — Wheeler affirms the exact photon relation he calls a lie; and photoelectrons are directly detected/energy-analyzed (stopping potential, Millikan K_max=hf−W)."
canon: ["content/reference/external/wheeler/CLAIMS.md (J2/J4)"]
register: rigorous (CODATA/closed-form gated) — external-source test
---

# Wheeler’s visible photon energies via E=hc/λ — does he affirm the photon he denies?

## Question

In *Uncovering the Missing Secrets of Magnetism* (3rd ed. 2014), Wheeler
denies the reality of the photoelectric electron — the standard (Einstein)
account of photoemission is dismissed as fabrication (ledger rows J2/J4).
Yet in the same discussion he concedes the threshold law E = hf and lists a
table of visible-light photon energies:

    2.95, 2.64, 2.34, 2.14, 2.00, 1.77 eV.

Two questions follow. (1) Do those six numbers actually follow the standard
photon relation E = hc/λ, mapping to the correct visible colors in the
correct spectral order? (2) If so, is Wheeler affirming the exact quantized
photon relation he elsewhere calls "a lie"?

## Method

Pure-Python, one ground-truth constant (`hc = 1239.841984 eV·nm`, the
CODATA-consistent product giving E[eV] = hc / λ[nm]). No numpy/scipy, no
file I/O.

- **Test 1 — E → λ → color.** For each Wheeler eV value, compute
  λ = hc/E, round to the nearest nm, and assign a color from standard
  visible-spectrum bins.
- **Test 2 — round-trip.** Invert from the canonical color wavelengths
  (E = hc/λ) and compare back to Wheeler’s eV list, quantifying the
  discrepancy. This shows his numbers *are* the E = hc/λ photon energies
  (and E = hf ⇔ E = hc/λ via c = fλ).
- **Test 3 — the electron is measured.** State the photoelectric equation
  K_max = hf − W and the stopping-potential identity V_stop[V] = K_max[eV],
  with a clearly-flagged illustrative work function (sodium ~2.28 eV — a
  material property, **not** a gated constant) to show a concrete measurable
  kinetic energy. This is context, not part of the assert gate.

## Ground truth & validation

- **Constant:** hc = 1239.841984 eV·nm (E[eV] = hc / λ[nm]).
- **Visible band:** ~380–700 nm.
- **Expected mapping (validated by the gate):** 2.95→420 (violet),
  2.64→470 (blue), 2.34→530 (green), 2.14→579 (yellow), 2.00→620 (orange),
  1.77→700 (red).
- **Physical anchor (not computed, cited):** photoelectrons are directly
  detected as a current, counted, and energy-analyzed via stopping
  potential; Millikan (1916) confirmed K_max = hf − W and measured h.

The assert gate fires on: each rounded λ equals its canonical value; each λ
lies in 380–700 nm; colors match the expected sequence; wavelengths strictly
increase (violet→red) as energy decreases; and the round-trip E = hc/λ
reproduces Wheeler’s numbers to < 0.01 eV. All passed (exit 0).

## Key results

| Wheeler E (eV) | λ = hc/E (nm) | rounded (nm) | color | round-trip \|ΔE\| (eV) |
|---:|---:|---:|:--|---:|
| 2.95 | 420.29 | 420 | violet | 0.0020 |
| 2.64 | 469.64 | 470 | blue | 0.0020 |
| 2.34 | 529.85 | 530 | green | 0.0007 |
| 2.14 | 579.37 | 579 | yellow | 0.0014 |
| 2.00 | 619.92 | 620 | orange | 0.0003 |
| 1.77 | 700.48 | 700 | red | 0.0012 |

Max round-trip discrepancy: **0.0020 eV** — within Wheeler’s own 2–3 sig-fig
precision. All six colors land in correct spectral order.

## Interpretation

Wheeler’s six energies are exactly the standard E = hc/λ photon energies of
visible light, reproducing the right colors in the right order to the last
quoted digit. So in the very act of tabulating them he **affirms the
quantized photon relation E = hf = hc/λ** that he elsewhere calls a lie — a
direct self-contradiction, not a physics dispute. Separately, the "no
electrons are emitted" claim is empirically false: photoelectrons are
collected as a measurable current whose stopping potential yields K_max, and
Millikan’s measurement of K_max = hf − W (and of h) is the historical
confirmation.

**What this does NOT show.** It does not test, endorse, or refute Wheeler’s
broader aether/dielectric picture of light, nor does it independently
re-derive quantum electrodynamics; it does not measure a work function or
run a real photoemission experiment (the Test-3 sodium value is illustrative
only). It shows one thing precisely: the numbers Wheeler concedes are the
E = hc/λ photon energies, so his denial of that relation is internally
inconsistent, and the "no electrons" assertion contradicts routine
measurement.

## Canon disposition

No CKR-canon change. This is a third-party-source test: it feeds the Wheeler
claims-ledger row (J2/J4) at `content/reference/external/wheeler/CLAIMS.md`.
It neither adds to nor amends Alignment Theory canon.

## Reproduce

```
python3 photon_energy_color_hc_over_lambda.py
```

Exit 0 with `GATE PASSED`. The committed capture is `run-2026-07-27.txt`.
