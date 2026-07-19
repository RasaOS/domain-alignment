# CODE-AUDIT — does `Yukawa-Emergence` DERIVE masses / delta_CP from kappa, or fit them?

*Companion to `yukawa-hierarchy/README.md` (Audit A). Where the script shows
**mathematically** that the single coupling kappa cannot make the hierarchy
(three O(1) eigenvalues on {1,2,5}), this record checks the **author's own
code** for how masses, delta_CP, and the eV scale are actually produced.*

- **date:** 2026-07-19
- **session:** claude/alignment-tattoo-ideas-rmuxk9
- **direction:** CKR (Audit A — "resonant truth only": is it derived or fit?)
- **repo:** `github.com/ChazzCoin/Yukawa-Emergence` @ `main`
- **method:** source read via web fetch of raw files
  (`raw.githubusercontent.com/.../main/...`) on 2026-07-19; line-context
  reproduced, not a local clone. Cross-referenced with the earlier audit in
  `calculations/flavor-transport/CODE-AUDIT.md` (same repo, mixing/θ₂₃ surface).
- **register:** source audit (provenance, like `reference/`) — not a script run.
- **verdict:** the mass **ratios** the code emits are O(1) (not a real
  hierarchy); the physical hierarchy and delta_CP enter through free
  Yukawa-texture / VEV parameters and (for mixing) explicit scoring against
  measured PDG angles — **fit, not derived from kappa**.

## Files examined for Audit A

| File | Role | Finding |
|---|---|---|
| `v5/pipelines/alignment_v5.py` | kappa-kernel → Yukawa textures → SVD masses; PDG angles + Type-I seesaw | kappa=0.24, sites=[1,2,5] fixed; **mass ratios come out O(1)** (top=1.0, charm≈0.775, up≈0.565) — nothing like the real 4–5 decade hierarchy |
| `FE/yukawa.py` | generation-space Yukawa builder (QR bases, kernel textures) | masses = singular values of hand-built textures; the spread lives in the **texture patterns**, not in kappa |
| `v3/pipe/geometry.py` | the geometric spectral triple (divisor projectors, Fourier Dirac) | pure geometry construction; **no masses, no delta, no scale** — the hierarchy is not here |
| `FE/misalignment.py` | phase-harmonic relaxation energy | the "alignment" that is minimized; **no mixing angles, no targets** |
| `v3/Calculator-6.py` *(via flavor-transport audit)* | pmns scans | **`pmns_score(...target=(33.4, 8.6, 45.0)...)`** — mixing scored against measured PDG angles |
| `flavor/v1/triadic-kernel-5.py` *(via flavor-transport audit)* | triadic kernel search | **`THETA23_TARGET = 45.0`**, cost `((theta23 - 49)/sig)^2` |

## Load-bearing anchors

**1. kappa + sites are hardcoded, not derived.**
```python
# alignment_v5.py  (fixed configuration)
kappa = 0.24
sites = [1, 2, 5]
# K_ij = kappa ** d(i,j)   ("power" mode), d = cyclic_distance(sites_i, sites_j, 360)
```
This is exactly the corpus's `(D_F)_ij = kappa^{|n_i-n_j|}` on {1,2,5}.

**2. The code's OWN mass ratios are O(1) — the smoking gun for "no hierarchy from kappa."**
```python
# alignment_v5.py  (mass_ratios block, normalized to largest singular value)
"mass_ratios": {
    "up":   [float(su[0]/su[0]), float(su[1]/su[0]), ...],   # ~ [1.0, 0.775, 0.565]
    "down": [...],
    "lep":  [...],
}
```
Normalized so the heaviest = 1.0, the code reports the next states at
**≈0.775 and ≈0.565** — three O(1) numbers within a factor ~2. The real
up-sector spans ~5 decades (u/t ≈ 1e-5). **The kappa-kernel does not
manufacture a hierarchy** — it manufactures an O(1) cluster, precisely what
the script reproduces analytically ({0.760, 1.000, 1.241} on {1,2,5}).

**3. delta_CP is *extracted* from a unitary that is built from free inputs.**
```python
# alignment_v5.py  (pdg_angles_and_delta)
# "Extract PDG-like mixing angles (θ12,θ23,θ13) and δ from a unitary U ...
#  δ = arg(-U_{e1} U_{μ3} U*_{e3} U*_{μ1})"
inv   = -U[0,0]*U[1,2]*np.conj(U[0,2])*np.conj(U[1,0])
delta = wrap_pi(cmath.phase(inv))
```
`delta` is a Jarlskog-style invariant **read off** whatever unitary the
Yukawa textures produce — and those textures carry the free complex VEV
phases. So delta_CP is a *function of free phase inputs*, not a number the
geometry pins. (Matches the script's finding: δ = φ12+φ23−φ13 is uniform on
the circle; −87° is a choice.)

**4. Where mixing IS made to match data, it is SCORED against PDG targets.**
(from `flavor-transport/CODE-AUDIT.md`, same repo — the mixing/θ₂₃ surface)
```python
# Calculator-6.py
def pmns_score(theta12, theta13, theta23, target=(33.4, 8.6, 45.0), weights=(1.0, 2.0, 1.0)):
    ...
valid.sort(key=lambda r: r["score"])     # rank by closeness to MEASURED angles
# triadic-kernel-5.py
THETA23_TARGET = 45.0
TH23_EXP       = 49.0
c23 = w23 * ((theta23 - TH23_EXP) / sig23) ** 2   # penalize deviation from 49 deg
```
The measured angles are the **targets**; the search ranks configurations by
closeness to them. That is a fit, by definition.

**5. No file derives the eV scale or 0.058 eV from kappa.** The seesaw
(`typeI_seesaw_mnu(Ynu, MR, v)`) sets neutrino masses via `mν = −v² Yν MR⁻¹ Yνᵀ`
— i.e. through the VEV `v` and a **free right-handed mass matrix `MR`** supplied
in config. The absolute 0.058 eV is set by those scale inputs, not by geometry.

## Ruling (proposed to CKR — not applied here)

The distilled spectral-triple.md §5 / EQUATIONS.md "sets **all** the Yukawa
mass hierarchies" from "one geometric coupling κ_A" is an **overclaim**, on the
same footing as the §4/Thm-3 correction already made in v0.20.1. The code shows
kappa fixes only an O(1) kernel; the hierarchy magnitude, the eV scale, and the
CP phase are carried by free Yukawa-texture / VEV / seesaw parameters, and where
mixing meets data it is scored against measured PDG values. **Recommend the same
"consistency/fit construction" language be applied to §5** (see the README's
canon-flag). Theorems / axioms in §2 are untouched by this (separately verified).

## What this does NOT claim

- It does not fault the §2 ten-axiom pass (that is a genuine NCG result).
- It does not claim the construction is *wrong physics* — reproducing masses and
  a CP phase from a textured Yukawa sector is legitimate; it is simply **not the
  parameter-free "one coupling sets all hierarchies" derivation** the §5 wording
  implies.
- It is a read of public `main` on 2026-07-19, not an execution of every branch.
