# tools/validation — numerical validation of the selection rule

Repo-side research tools (not installed to consumers; outside the
`content/` manifest). Both scripts require `numpy` + `scipy` and run in
seconds:

```
python3 tools/validation/selection_rule_schrodinger.py
python3 tools/validation/selection_rule_known_math.py
```

## `selection_rule_schrodinger.py`

What the projected Schrödinger equation `i∂ₜΨ = P_D Ĥ P_D Ψ` does to a
known problem (particle on a ring; quantum pendulum). Validates the
solver against the closed form (E = n²) and scipy's Mathieu
characteristic values (~10⁻¹¹ agreement), then quantifies P_D₃₆₀'s
consequences: ground state lifts 0 → 1, forbidden momenta deleted,
Mathieu levels shifted, seeded forbidden modes decay under the soft
(§12) rule.

## `selection_rule_known_math.py`

The stress test behind **the emergence pivot** (v0.17.0 — see
`content/reference/sources/emergence-pivot-2026-07-14.md`). Four tests
against known mathematics:

1. **Cauchy interlacing** — any `PĤP` compression must interlace the
   full spectrum. PASS (machinery sound).
2. **Galerkin convergence vs Mathieu** — emergent mode sets converge to
   the known answer; the hard ±D₃₆₀ table plateaus at a permanent error
   floor.
3. **von Neumann criterion** — a projector is a genuine selection rule
   iff [P,H] = 0. Context symmetry decides: cos(Mx) conserves mod-M;
   composed contexts conserve the **gcd**; P_D₃₆₀ commutes with no
   generic context.
4. **Exact-dynamics conservation** — ⟨P_mod2⟩ constant to ~10⁻¹⁶;
   ⟨P_D₃₆₀⟩ leaks immediately even from an all-allowed start.

Canonical statement of the criterion: `content/framework/selection-rule.md`
§13. Registry rows: `content/EQUATIONS.md` §I.

**Scope note:** these validate the *mathematics* and discriminate
hard-table from emergent selection. They do not test whether nature
obeys any particular selection rule — that is the physical experiment
(`selection-rule.md` §9).
