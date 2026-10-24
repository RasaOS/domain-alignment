---
topic: bismuth-proton-neutron-golden-ratio
title: "Is bismuth’s 83p/126n a golden-ratio balance?"
question: "Wheeler (ledger H1) says bismuth (Z=83, N=126) sits at a golden-ratio proton/neutron balance. Do any of its nuclear ratios equal φ or 1/φ, and are the decay-endpoint facts right?"
date: 2026-07-27
logged: 2026-07-27
session: claude/4d-emergent-triadic-closure-2ebb98
authors: [CKR (direction), Claude (implementation), Ken Wheeler (claim under test — third-party source)]
status: complete
version-context: "v0.24.0 (run) — external-source test; feeds the Wheeler ledger, not CKR canon"
scripts: [bismuth_proton_neutron_golden_ratio.py]
runs: [run-2026-07-27.txt]
requires: [python3]
ground-truth: ["Bi-209: Z=83, N=126, A=209", "φ=1.61803, 1/φ=0.61803", "decay endpoints →Pb-206/207/208; Np series→Bi-209/Tl-205"]
verdict: "Nuclear numbers right, golden-ratio balance wrong: Z/N/A correct and decay endpoints accurate, but 126/83=1.518, 83/126=0.659, 209/126=1.659 all miss φ(1.618)/1φ(0.618) by 2.5–6.6%; Po instability is a nuclear Q-value, not dielectric saturation."
canon: ["content/reference/external/wheeler/CLAIMS.md (H1/H3)"]
register: rigorous (CODATA/closed-form gated) — external-source test
---

# Is bismuth’s 83p/126n a golden-ratio balance?

## Question

Ken Wheeler, in *Uncovering the Missing Secrets of Magnetism* (3rd ed.
2014, ledger rows H1/H3), presents bismuth (Z=83, N=126, A=209) as the
last stable element because its proton/neutron population sits at a
**golden-ratio balance** — framed as a "dielectric inertia saturation"
— and adding one more proton (→ polonium, Z=84) tips it into deadly
radioactivity. Two questions, kept separate: (1) does *any* ratio of
bismuth's nucleon counts actually equal φ or 1/φ? and (2) are the
surrounding nuclear facts he leans on — the nucleon counts and the
radioactive-decay-series endpoints — correct?

## Method

Pure closed-form arithmetic, no physical constants invented. The script
takes only the supplied ground truth (Z=83, N=126, A=209; φ=1.6180340,
1/φ=0.6180340) and forms the five candidate ratios N/Z, Z/N, A/N, A/Z,
N/A. Each is compared to *both* φ and 1/φ; the smaller of the two
percent misses is kept, and the overall closest is reported. A
"golden" balance is defined generously as a match within 1%. Two
consistency identities gate the ground truth first — the nucleon
bookkeeping Z+N=A and the golden-ratio algebra φ²=φ+1, 1/φ=φ−1 — so no
verdict is drawn until the inputs are self-consistent. The decay-series
endpoints are printed as accurate context, and polonium's instability
is attributed to its nuclear Q-value rather than to any "dielectric"
term.

## Ground truth & validation

All three gate checks PASS before any claim number is read: Z+N=A
(83+126=209); φ²=φ+1 (2.6180340=2.6180340); 1/φ=φ−1
(0.6180340=0.6180340). The decay endpoints used as context are the
established ones — the thorium (→Pb-208), uranium (→Pb-206), and
actinium (→Pb-207) series all terminate on lead, and the neptunium
series ends at Bi-209 in older treatments / Tl-205 in the modern
refinement.

## Key results

| Ratio | Value | Closest of φ / 1/φ | Miss |
|-------|-------|--------------------|------|
| N/Z = 126/83 | 1.51807 | φ = 1.61803 | 6.18% |
| Z/N = 83/126 | 0.65873 | 1/φ = 0.61803 | 6.58% |
| A/N = 209/126 | 1.65873 | φ = 1.61803 | 2.52% |
| A/Z = 209/83 | 2.51807 | φ = 1.61803 | 55.63% |
| N/A = 126/209 | 0.60287 | 1/φ = 0.61803 | 2.45% |

Closest miss overall: N/A = 0.60287 vs 1/φ, off by **2.45%** — still
more than double the 1% "golden" threshold. **No ratio is golden.**

## Interpretation

The claim splits cleanly into a right half and a wrong half. Right:
bismuth's nucleon counts (Z=83, N=126, A=209) are exactly correct, and
the decay-series endpoints Wheeler cites are accurate — the natural
series do end on lead isotopes and the neptunium series does terminate
at Bi-209/Tl-205. Wrong: the golden-ratio "balance" is not there. The
best any nucleon ratio does is 2.45% off 1/φ, and the two ratios he'd
most plausibly mean (N/Z=1.518, Z/N=0.659) miss by 6.2% and 6.6% — far
outside anything one would call a golden proportion. Polonium's
radioactivity past the N=126 shell closure is fully accounted for by
measured alpha-decay Q-values; "dielectric inertia saturation" adds a
label, not a prediction.

**What it does NOT show:** this does not touch the *general* number
mysticism of proximity — 209/126 and 126/209 land within ~2.5% of the
golden constants, so a loose eye can see "close to φ" if it wants to.
The test only shows that at any honest tolerance (1%) the match fails,
and that bismuth being the heaviest (near-)stable nuclide is standard
shell-model / valley-of-stability physics, independent of φ. It says
nothing about whether golden ratios appear elsewhere in nature; it
rules out only *this specific* bismuth claim.

## Canon disposition

No CKR-canon change. This is a third-party-source test; it feeds the
**Wheeler claims-ledger** (`content/reference/external/wheeler/CLAIMS.md`,
rows H1/H3), not the Alignment framework. Disposition for those rows:
nuclear/decay facts CONFIRMED, golden-ratio balance REFUTED (min miss
2.45% ≫ 1%), "dielectric inertia saturation" NON-EXPLANATORY (relabels
a known Q-value).

## Reproduce

```
python3 calculations/bismuth-proton-neutron-golden-ratio/bismuth_proton_neutron_golden_ratio.py
```
