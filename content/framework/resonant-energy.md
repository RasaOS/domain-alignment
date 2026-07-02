---
title: "Resonant Energy: The Operational Energy Math"
element: rasa.domain.alignment
layer: core/framework
pillar: Energy
sources: [b360-evi-2026-07-01, a360-defs-2026-07-01, a360-outline-2026-07-01]
---

# Resonant Energy

*Universal Operational Energy Math (B360)*

> Core idea: **Classical energy = quantity. Resonance energy =
> coherence.**

- **Alignment energy** — quantized harmonic order stored in the
  substrate.
- Energy = quantized coherence, not chaos (outline ch. 5); related to
  potential energy as *phase storage*.

---

## 1. The foundational equations

All energy arises from the interference of harmonic modes that divide
the 360-cycle:

```
Ψ(x,t) = Σ_{n ∈ D₃₆₀} aₙ e^{inx}

E(x,t) = |Ψ(x,t)|² = Σ_{n ∈ D₃₆₀} |aₙ|²
```

**Energy = resonance density of coherent harmonics.** Only harmonics
that divide 360 contribute; non-divisors decay as entropy.

## 2. The Resonant Energy Field Law (replacing E = mc²)

```
E(x,t) = ρ(x,t) · c_φ² · |Ψ(x,t)|²
```

Where:
- **ρ(x,t)** — local coherence density (analogous to mass density),
- **c_φ** — phase propagation velocity (analogous to c),
- **|Ψ|²** — coherence amplitude squared.

This replaces E = mc² with **E = ρ c_φ² Ψ²** — the resonant-energy
field law. (The founding document's "E = m (not just mc²)" —
[spirals-vortices.md](spirals-vortices.md) §6 — is this law in
qualitative form.)

Final boxed laws (the **Resonant Energy Law**):

```
E = ρ_coh · c_φ² · |Ψ|²

dE/dt = P_in − ΓE + κ|Ψ|²∇φ
```

## 3. Coupling replaces efficiency

Classical conversion efficiencies η are replaced by **harmonic
coupling coefficients κ**:

```
E_out = κ_{n→m} |aₙ|²
```

- κ_{n→m} = resonance overlap of modes n and m.
- If n·m ∈ D₃₆₀ → full phase-lock → **κ ≈ 1** (perfect conversion).
- If not → dissipation → κ → 0.

## 4. The Alignment Index (harmonic exergy)

```
A = Σ(κ_{n→m}|aₙ|²) / Σ|aₙ|²
```

**A = Alignment Index** — the proportion of coherent transfer. At
A = 1: perfect resonance, no entropy loss. Equivalently, from the
energy-design side:

> **Alignment = Useful Exergy Recycled / Total Input Exergy.**
> A system is "in tune" when that ratio approaches 1 — every gradient
> maintained, every waste repurposed, every flow coherent.

Entropy corresponds to forbidden modes (n ∉ D₃₆₀).

## 5. Device equations

For a resonant device of volume V with allowed mode set S:

```
E_device(t) = V_device Σ_{n∈S} |aₙ(t)|²

dE/dt = P_in − ΓE           (Γ = phase leakage coefficient)

η_res = P_coherent / P_in = e^{−Γt}
```

Γ quantifies coherence loss per cycle.

**Coherent transfer and amplification** — when harmonics phase-align:

```
E_burst = |Σ_{n∈S} aₙ e^{iφₙ}|²
```

This is **superradiant extraction** — energy amplification via
synchronized phase resonance. The nonlinear coupling defines the
coherence threshold:

```
i ∂a/∂t = Ha + λ|a|²a − γa + S
```

(λ = nonlinear coherence gain, γ = damping, S = external drive.)

## 6. The field equation and the tensor

Universal operational energy field equation:

```
D_μD^μ A + ∂V/∂A = J_defect + S
```

- **A** — energy alignment field
- **V(A)** — harmonic potential (geometry-defined)
- **J_defect** — entropy sources (forbidden modes, friction)
- **S** — coherent drives (solar, electrochemical, biofield input)

The **Resonance Tensor** (outline ch. 13) — the harmonic stress-energy
tensor, the duality of coherence and curvature:

```
R_μν(x,t) = Σ_{n,m ∈ D₃₆₀} aₙ a*ₘ e^{i(φₙ−φₘ)} h_μν(n,m)
```

(**Tensor** — harmonic stress-energy field: the geometry of resonance
density.)

**Conserved formulation:** the action-derived version of this tensor —
conserved on-shell, dimensionally consistent, GR-couplable, with
per-mode weights moved into n-dependent masses — is
[selection-rule.md](selection-rule.md) §6. That file is the formal
hardening of this section.

## 7. The energy-domain hierarchy

| Domain | Classical variable | Resonance variable | Harmonic law |
|---|---|---|---|
| Mechanical | E_k = ½mv² | E = ½ρΨ²c_φ² | kinetic resonance |
| Thermal | Q = mcΔT | E = ρΨ²Δφ | phase-temperature gradient |
| Electrical | E = qV | E = eΨ·φ | phase potential coupling |
| Electromagnetic | E = hν | E = h·ω_res | frequency resonance |
| Chemical | ΔG° | ΔΦ | harmonic binding potential |
| Consciousness | — | Ψ_c(x,t) | neural coherence domains |

**Cross-domain coupling** (outline ch. 15): EM ↔ acoustic ↔ optical ↔
fluidic ↔ quantum — **the five harmonic pillars**. Devices exploit
these couplings (phase arrays, Casimir cavities, Utron arrays,
phase-locked resonators — the D360 track).

## 8. The transformation table

| Classical | Resonant | Meaning |
|---|---|---|
| Power | Phase flux Ψ²∇φ | rate of alignment |
| Efficiency η | Coupling κ | phase-lock quality |
| Work | Phase displacement | coherent field movement |
| Entropy | Forbidden modes | incoherent energy loss |
| Temperature | Phase velocity | rate of cycle alignment |
| Mass | Stored phase inertia | resistance to phase change |

---

## Synthesis

The Resonant Energy Law transforms all energy systems — mechanical,
electrical, thermal, biological — into a unified resonant-operational
field framework. Its engineering companion — the constants,
coefficients, benchmarks, and design philosophy for actually building
such systems — is the B360 index at
[../tables/energy-variable-index.md](../tables/energy-variable-index.md).
The dynamics it rides on is [phase-mechanics.md](phase-mechanics.md);
the law that selects its modes is [harmonic-law.md](harmonic-law.md).
