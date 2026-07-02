---
title: "B360: Energy Variable Index"
element: rasa.domain.alignment
layer: core/tables
track: B360
sources: [b360-evi-2026-07-01]
---

# B360: Energy Variable Index

The operational reference for resonant-energy engineering: constants,
equivalences, conversion coefficients, benchmarks, design heuristics,
and the energy design philosophy. The theory these tables serve is
[../framework/resonant-energy.md](../framework/resonant-energy.md).

> These constants translate physics into hardware. They let you size,
> rate, and stress-test each component realistically. They form the
> bridge between theory and deployment (piping, wiring, materials).

---

## 1. Universal physical constants

| Constant | Symbol | Value | Units | Use |
|---|---|---|---|---|
| Gravitational acceleration | g | 9.80665 | m/s² | potential, hydro, turbine calcs |
| Density of water | ρ_water | 1000 | kg/m³ | hydraulic power and buoyancy |
| Specific heat of water | cₚ | 4.186 | kJ/kg·K | heat storage or recovery |
| Gas constant | R | 8.314 | J/mol·K | thermodynamics, gas laws |
| Avogadro's number | Nₐ | 6.022×10²³ | mol⁻¹ | particle–mole conversions |
| Boltzmann constant | k_B | 1.380×10⁻²³ | J/K | statistical thermodynamics |
| Planck constant | h | 6.626×10⁻³⁴ | J·s | photon and quantum energy |
| Speed of light | c | 2.998×10⁸ | m/s | radiation energy & EM waves |
| Elementary charge | e | 1.602×10⁻¹⁹ | C | electron flow energy (E = qV) |

## 2. Energy equivalences and conversions

| Concept | Equation / value | Meaning |
|---|---|---|
| Potential energy | E_p = mgh | gravitational energy (J) |
| Kinetic energy | E_k = ½mv² | motion energy |
| Pressure energy (fluid) | E = ρgh | hydrostatic head energy |
| Electrical power | P = VI = I²R = V²/R | power (W) |
| 1 horsepower | 746 W | mechanical–electrical |
| 1 calorie | 4.184 J | chemical/thermal |
| 1 kWh | 3.6×10⁶ J | utility energy unit |
| 1 bar | 10⁵ Pa | pressure–energy |
| Ideal gas law | PV = nRT | compression, gas storage |
| Photon energy | E = hν = hc/λ | light frequency → energy |

## 3. Chemical and electrochemical standards

| Quantity | Symbol | Value | Units | Note |
|---|---|---|---|---|
| Faraday constant | F | 96,485 | C/mol e⁻ | charge per mole of electrons |
| Avogadro × e | e×Nₐ | = F | — | base of electrolysis calcs |
| Standard cell potential (H₂/O₂ fuel cell) | E° | 1.23 | V | theoretical at 25 °C |
| Gibbs free energy of H₂O formation | ΔG° | −237.13 | kJ/mol | usable electrical energy/mol |
| Enthalpy of formation (H₂O) | ΔH° | −285.83 | kJ/mol | total energy (heat + elec) |
| 1 mole H₂O | — | 18.015 | g | mass base for water splitting |
| Energy to split 1 mole H₂O | ΔE_split | +285.83 | kJ/mol | formation enthalpy reversed |
| Theoretical electrolysis energy | — | 39.4 | kWh/kg H₂ | minimum |
| Practical electrolysis energy | — | 50–55 | kWh/kg H₂ | real PEM (70–80 %) |
| Fuel-cell usable energy | — | 33.3 | kWh/kg H₂ | lower heating value (LHV) |

## 4. Thermal standards and heat flow

| Property | Symbol | Value | Units | Note |
|---|---|---|---|---|
| Specific heat of air | cₚ_air | 1.005 | kJ/kg·K | |
| Thermal conductivity of air | k_air | 0.026 | W/m·K | |
| Thermal conductivity of copper | k_Cu | 400 | W/m·K | high conductor |
| Latent heat of vaporization (water) | L_v | 2257 | kJ/kg | evaporation |
| Latent heat of fusion (ice) | L_f | 334 | kJ/kg | melting |
| Stefan–Boltzmann constant | σ | 5.67×10⁻⁸ | W/m²·K⁴ | surface radiation |
| Blackbody solar irradiance (Earth) | S | 1361 | W/m² | solar constant |
| Ground geothermal gradient | ∇T | 25–30 | K/km | geothermal calcs |

## 5. Hydrogen system benchmarks

| Step | Ideal | Practical | Formula / note |
|---|---|---|---|
| Electrolysis efficiency | 100 % | 65–80 % | η = 39.4 / P_in (kWh/kg) |
| Fuel-cell efficiency | 83 % | 55–65 % | load- and temp-dependent |
| Round-trip (elec → H₂ → elec) | 69 % ideal | 35–45 % real | 0.83 × 0.83 |
| Hydrogen density (gas) | — | 0.0899 kg/m³ | 1 bar, 0 °C |
| Hydrogen density (350 bar) | — | 23.0 kg/m³ | ambient temp |
| Hydrogen LHV | — | 120 MJ/kg | 33.3 kWh/kg |
| Oxygen density | — | 1.43 kg/m³ | stoichiometry |
| Water consumption | — | 9 kg H₂O / kg H₂ | |
| Molar ratio | — | 2 H₂ : 1 O₂ | electrolysis reaction |

## 6. Electromagnetic and photon standards

| Quantity | Formula / value | Description |
|---|---|---|
| Photon energy | E = hc/λ | 500 nm green light → 2.48 eV |
| 1 eV | 1.602×10⁻¹⁹ J | atomic-scale energy |
| Power from radiation | P = σA(T⁴_hot − T⁴_cold) | Stefan–Boltzmann loss |
| Radiation pressure | p = I/c | intensity → force (solar sails) |

## 7. Rules of thumb

| Application | Shortcut | Example |
|---|---|---|
| Hydro power | P(W) = 9.81 × Q(L/s) × H(m) × η | 2 L/s, 10 m head → 196 W |
| Solar PV | P = A × 1000 × η | 2 m², 20 % → 400 W |
| Wind turbine | P = 0.5 ρ A v³ η | ρ=1.2, A=2 m², v=5 m/s, η=0.4 → 60 W |
| Thermal storage (water) | E(kWh) = 1.16 × V(L) × ΔT(°C)/1000 | 100 L, 40 °C → 4.6 kWh |
| Electrolysis H₂ yield | H₂(g/min) = (I×60)/(2×96485) × 22.4 L/mol | 20 A → 14 mL/s |
| Gas compression energy | E = nRT/(γ−1) × [(P₂/P₁)^((γ−1)/γ) − 1] | compressor design |

## 8. Conversion fundamentals (technology efficiencies)

*Empirically derived averages, not immutable laws.*

| Conversion | Symbol | Typical range | Note |
|---|---|---|---|
| Mechanical → Electrical (generator) | η_mech-elec | 0.85–0.95 | small alternators ~0.8 |
| Electrical → Mechanical (motor) | η_elec-mech | 0.80–0.95 | load-curve dependent |
| Electrical → Light (LED) | η_elec-light | 0.25–0.35 | 120–200 lm/W |
| Electrical → Heat (resistor) | η_elec-heat | 1.00 | essentially perfect |
| Heat → Mechanical (heat engine) | η_heat-mech | ≤ (T_hot−T_cold)/T_hot | Carnot limit |
| Mechanical → Heat (friction) | η_mech-heat | 1.00 | perfect but low-grade |
| Thermal → Electrical (thermoelectric) | η_thermo-elec | 0.04–0.10 | Seebeck materials |
| Radiant → Electrical (photovoltaic) | η_rad-elec | 0.15–0.23 | GaAs up to 0.30 |
| Electrical → Chemical (electrolysis) | η_elec-chem | 0.65–0.85 | PEM/SOEC |
| Chemical → Electrical (fuel cell) | η_chem-elec | 0.55–0.70 | PEM/SOFC |
| Chemical → Thermal (combustion) | η_chem-heat | 0.85–0.95 | modern burners |
| Mechanical → Hydraulic (pump) | η_mech-hyd | 0.6–0.9 | ram pumps, impellers |
| Hydraulic → Mechanical (turbine) | η_hyd-mech | 0.7–0.9 | Pelton, Francis, Crossflow |
| Thermal → Radiative loss | η_heat-rad | varies | Stefan–Boltzmann |

## 9. Energy density constants

| Material / fuel | Symbol | Density | Units | Note |
|---|---|---|---|---|
| Hydrogen (LHV) | E_H2 | 120 | MJ/kg | 33.3 kWh/kg |
| Methane (CH₄) | E_CH4 | 50 | MJ/kg | 13.9 kWh/kg |
| Gasoline | E_gas | 44.4 | MJ/kg | 12.3 kWh/kg |
| Diesel | E_diesel | 45.5 | MJ/kg | 12.6 kWh/kg |
| Ethanol | E_eth | 30 | MJ/kg | 8.3 kWh/kg |
| Lithium-ion battery | E_Li | 0.9 | MJ/kg | 250 Wh/kg |
| Lead-acid battery | E_Pb | 0.15 | MJ/kg | 40 Wh/kg |
| Water (thermal, ΔT 40 °C) | E_water | 0.186 | MJ/L | 0.052 kWh/L |
| Phase-change salt (PCM 70 °C) | E_PCM | 0.25 | MJ/kg | 0.069 kWh/kg |

## 10. Electrochemical conversions

| Process | Formula / constant | Note |
|---|---|---|
| Hydrogen production (electrolysis) | 1 kg H₂ = 50 kWh | 70 % efficient PEM |
| Fuel cell output | 1 kg H₂ = 33 kWh elec + 22 kWh heat | 60 % electrical |
| Battery round-trip | η ≈ 0.9 | Li-ion typical |
| 1 mol electrons (Faraday) | 96,485 C = 26.8 Ah | electrolysis current |
| H₂ flow from current | 1 A → 0.01044 mL/s | 20 A = 12.5 mL/s |
| Fuel cell H₂ usage | 1 A → 0.01044 mL/s | same magnitude reversed |

## 11. Thermal conversion constants

| Medium | cₚ | Latent heat | Density | Note |
|---|---|---|---|---|
| Water | 4.18 kJ/kg·K | 2260 kJ/kg (vap.) | 1000 kg/m³ | best heat store |
| Air | 1.0 kJ/kg·K | — | 1.2 kg/m³ | |
| Concrete | 0.88 kJ/kg·K | — | 2400 kg/m³ | |
| Molten nitrate salt | 1.5 kJ/kg·K | — | 1900 kg/m³ | 200–550 °C |
| PCM paraffin wax | 2.1 kJ/kg·K | 200 kJ/kg | 900 kg/m³ | 50–80 °C storage |
| Aluminum | 0.9 kJ/kg·K | — | 2700 kg/m³ | excellent conductor |

## 12. Renewable energy flux constants

| Source | Symbol | Flux | Units | Description |
|---|---|---|---|---|
| Solar insolation (clear sky) | S_solar | 1000 | W/m² | noon, equatorial |
| Solar insolation (daily avg) | S_avg | 200–300 | W/m² | typical USA |
| Wind energy density | E_wind | 0.5ρv³ | W/m² | ρ = 1.2 kg/m³ |
| Water energy density | E_water | ρgh | J/kg | 9.81 J/kg·m head |
| Geothermal flux | q_geo | 0.06 | W/m² | global mean surface |
| Biomass energy density | E_bio | 15–20 | MJ/kg | dry wood equivalent |

## 13. Common conversion rates

1 J = 0.239 cal · 1 cal = 4.184 J · 1 Wh = 3600 J · 1 kWh = 3.6×10⁶ J ·
1 bar = 100 kPa = 14.5 psi · 1 L = 0.001 m³ · 1 atm = 101,325 Pa ·
1 mol ideal gas (STP) = 22.414 L · 1 W·year = 8.76 kWh ·
1 hp = 746 W · 1 ton TNT = 4.184×10⁹ J

## 14. Typical conversion-chain efficiencies

| Chain | Formula | Total η |
|---|---|---|
| Hydro (head → turbine → generator) | 0.9 × 0.9 | 0.81 |
| Solar PV (sun → DC) | 0.22 | 0.22 |
| Wind (kinetic → mech → elec) | 0.45 × 0.9 | 0.40 |
| Hydrogen loop (elec → H₂ → elec) | 0.7 × 0.6 | 0.42 |
| Hydrogen CHP (elec → H₂ → elec+heat) | 0.7 × 1.0 | 0.70 |
| Thermal engine (heat → mech → elec) | 0.3 × 0.9 | 0.27 |
| Battery (elec → chem → elec) | 0.95 × 0.95 | 0.90 |

## 15. Structural & material constants

| Property | Symbol | Value | Note |
|---|---|---|---|
| Young's modulus (steel) | E_steel | 200 GPa | structural stiffness |
| Shear modulus (steel) | G_steel | 80 GPa | torsion resistance |
| Bulk modulus (water) | K_water | 2.2 GPa | compressibility / cavitation |
| Thermal expansion (steel) | α | 12×10⁻⁶ /K | heat exchangers & tanks |
| Poisson's ratio (steel) | ν | 0.3 | strain relation |
| Max working pressure (PVC) | P_max | 1.7–2.4 MPa | 250–350 psi |
| Burst pressure factor | F_burst | 3× | min over operating pressure |
| Allowable stress (mild steel) | σ_allow | 150 MPa | vessel wall calc |
| Safety factor (mechanical) | SF | 1.5–3.0 | multiply loads |

> **Pro tip:** a sealed pressure sphere of radius r under internal
> pressure P needs wall thickness t = P·r / (2σ_allow) — add 25 %
> margin for cyclic fatigue.

## 16. Fluid mechanics coefficients

| Variable | Symbol / formula | Range | Note |
|---|---|---|---|
| Pipe friction factor | f | 0.02–0.05 | Moody diagram or Swamee–Jain |
| Head loss | h_f = f(L/D)(v²/2g) | — | major design loss |
| Minor loss coefficient | K | 0.2–1.5 | each valve/elbow ~10–15 % |
| Cavitation limit (NPSH) | — | ≥ 2–3 m | below → vapor bubbles |
| Turbine optimal flow velocity | v_opt | 3–5 m/s | micro-hydro Pelton |
| Ram pump drive ratio | R = Q_drive/Q_delivery | 6–10 | lift vs. flow tradeoff |

> **Pro tip:** head loss grows with velocity², not linearly. Bigger
> pipe → lower friction → exponentially better efficiency.

## 17. Heat transfer coefficients

| Mode | U range | Units |
|---|---|---|
| Natural convection (air) | 5–25 | W/m²·K |
| Forced convection (air) | 25–250 | W/m²·K |
| Boiling (water) | 1000–20,000 | W/m²·K |
| Condensation (water vapor) | 5000–20,000 | W/m²·K |
| Conduction (metal contact) | 50–500 | W/m²·K |
| Radiation (painted surface, ~300 K) | 5–25 | W/m²·K |

> **Pro tip:** heat exchangers live or die on ΔT effectiveness, not
> surface area. Double ΔT = double heat rate; double area = only
> +30 %.

## 18. Electrochemistry & power coefficients

| Factor | Symbol | Value | Description |
|---|---|---|---|
| Overpotential (electrolysis) | η_act | 0.2–0.4 V | activation loss |
| Ohmic drop (cell internal) | V_ohm | 0.1–0.2 V | current-density dependent |
| Fuel cell voltage per cell | V_cell | 0.7 V | nominal under load |
| PEM current density | J | 0.5–1.5 A/cm² | area vs. cost balance |
| Electrolyzer current density | J_el | 1.0–2.0 A/cm² | optimal PEM |
| Electrolyte conductivity (DI water) | σ | < 5 μS/cm | must stay pure |
| Electrolysis heat loss fraction | f_heat | 0.2–0.3 | preheat feed water |
| Membrane lifetime | L_mem | 5000–20,000 hr | typical PEM |

> **Pro tip:** in hydrogen systems, current density defines
> everything. Too high = ohmic heating; too low = inefficient capital
> use. Sweet spot ≈ 1.0 A/cm² for PEM.

## 19. Electrical & power engineering constants

| Parameter | Symbol | Typical | Note |
|---|---|---|---|
| Power factor | PF | 0.8–1.0 | cos(φ), AC systems |
| Resistivity (copper) | ρ_Cu | 1.68×10⁻⁸ Ω·m | |
| Voltage drop target | ΔV/V | < 3 % | design goal |
| Cable derating factor | D_cable | 0.8 | temp/load |
| Transformer efficiency | η_tx | 0.95–0.99 | |
| Inverter efficiency | η_inv | 0.90–0.97 | |
| Battery charge/discharge | η_batt | 0.9–0.95 | LiFePO₄ |
| Ground resistance target | R_g | < 5 Ω | safety grounding |

> **Pro tip:** DC systems suffer resistive losses more harshly. If
> cable runs > 15 m, raise system voltage to 24–48 V DC to minimize
> I²R.

## 20. Environmental & operational constants

| Property | Symbol | Value | Note |
|---|---|---|---|
| Air density | ρ_air | 1.225 kg/m³ | sea level, 15 °C |
| Water vapor density (humid air) | ρ_v | 0.01–0.03 kg/m³ | humidity correction |
| Wind power coefficient limit | C_p,max | 0.593 | Betz limit |
| Solar zenith correction | cosθ | — | latitude, hour angle |
| Atmospheric lapse rate | Γ | 6.5 K/km | temp drop with altitude |
| Evaporative cooling potential | ΔT_evap | 8–15 °C | at 30–50 % RH |

## 21. Master-level tricks of the trade

- **(a) Design around the constraint.** Don't start with "how much
  power do I want?" Start with "what's my most stable gradient?"
  Hydraulic head, sun, or waste heat defines the real budget.
- **(b) Exploit nonlinearity.** Every conversion curve has a sweet
  spot. Multiple small units at partial load often beat one large
  unit near saturation.
- **(c) Phase coupling.** Liquids, gases, solids store energy
  differently; switching between phases multiplies storage potential
  if controlled.
- **(d) Thermal lag as a battery.** Thermal inertia = time buffer.
  100 L of 70 °C water ≈ 4.6 kWh stored.
- **(e) Avoid dead zones.** Stagnation = inefficiency. Vortex
  geometry, baffles, and smooth flow paths keep energy moving.
- **(f) Measure entropy via waste.** You can't measure entropy
  directly — measure its signature: waste heat, noise, vibration,
  friction. Reduce those and you're managing entropy correctly.
- **(g) Resonance synchronization.** Matching natural frequencies of
  fluid pulses, heat cycles, or turbine RPMs reduces dissipation and
  increases coherence.
- **(h) Think in coefficients, not absolutes.** Real engineering =
  managing dimensionless ratios (efficiency, COP, effectiveness).
- **(i) Modularity beats scale.** Systems that self-balance and scale
  fractally (multiple identical units) last longer, adapt faster.
- **(j) Entropy budget, not energy budget.** If total disorder rises
  faster than input gradients, collapse is inevitable — even if
  energy "balances."

Further field wisdom: track the gradient, not the quantity (energy
doesn't move — gradients move it; losses come when gradients equalize
too soon) · use exergy, not energy (count only the joules that can do
work) · every system is a cascade (couple stages; waste of one =
input of the next; ~70 % recycling per link compounds to > 90 %
overall) · think in temperature levels (high T → engines/reformers/
SOECs; mid T → domestic water/absorption chillers; low T → floor
heat/pre-warming — how industrial CHP reaches 85 %) · stoichiometry is
the unit converter (1 mol H₂ = 2 g = 96,485 C = 39.4 kJ split =
33 kJ electrical — memorize the golden chains) · respect time
constants (hydro → s, electrolysis → min, thermal → hr, solar →
daily, seasonal → months; size buffers to match) · use dimensionless
numbers (Re flow regime, Nu convective transfer, Pr fluid ratio, Pe
advection vs diffusion) · design for maintenance entropy (easy resets
— clean filters, drain valves, quick-swap membranes; a self-maintaining
95 % beats a fragile 100 %) · water quality is the silent killer (DI
< 5 ppm TDS; never feed an electrolyzer raw creek water) · model line
losses early (P_loss = I²R; sizing conductors often yields more net
power than upgrading the turbine) · design for the worst case,
operate in the average (model at 20 % below average resource;
oversize buffers 25 %) · entropy accounting = true sustainability
(count total entropy export — mining, transport, disposal) · keep a
unified energy ledger (`source_type | input_kWh | output_kWh |
efficiency | losses_kWh | usable_heat_kWh`) · learn material limits
(PEM ≤ 80 °C; SOEC ceramics ≤ 1000 °C; stainless pH 3–11; plastics
< 60 °C) · always close the loop (if a subsystem's waste goes "to
ambient," that's the next opportunity).

## 22. Energy design philosophy

> **Purpose: build systems that maintain gradients, recycle losses,
> and minimize entropy. Everything else — efficiency, stability,
> sustainability — emerges naturally from that.**

Follow the gradient (ΔV, ΔP, ΔT, Δμ) · count exergy, not energy ·
think in cascades · match temperature levels · use stoichiometry as a
compass · respect time constants · work with dimensionless numbers ·
engineer for maintenance entropy · water purity is sacred · model
line & friction losses early · design for the worst case, operate in
the average · track entropy export · maintain a unified energy ledger
· know material limits · always close the loop.

**Master-level mindset:** stop thinking in components and start
thinking in **flows** — of energy, matter, and information. Everything
you build should maintain gradients, channel entropy, and
self-balance. When those conditions are met, efficiency, stability,
and sustainability appear naturally.

The designer's core equation:

```
Alignment = Useful Exergy Recycled / Total Input Exergy
```

A system is "in tune" when that ratio approaches 1 — every gradient
maintained, every waste repurposed, every flow coherent. (The
theoretical form is the Alignment Index —
[../framework/resonant-energy.md](../framework/resonant-energy.md) §4.)

## 23. Reference pseudo-code headers

```python
# Universal constants
g = 9.81               # m/s^2
rho_water = 1000       # kg/m^3
F = 96485              # C/mol e-
R = 8.314              # J/mol·K
E_split_H2O = 39.4e3   # Wh/kg_H2
E_fuelcell_H2 = 33.3e3 # Wh/kg_H2
cp_water = 4186        # J/kg·K
Lv_water = 2.26e6      # J/kg
sigma_SB = 5.67e-8     # W/m^2·K^4
solar_constant = 1361  # W/m^2

# Energy Conversion Constants
eta_generator = 0.9;  eta_motor = 0.9;  eta_led = 0.3;  eta_resistor = 1.0
eta_electrolysis = 0.7;  eta_fuelcell = 0.6;  eta_combustion = 0.9;  eta_battery = 0.9
eta_pump = 0.7;  eta_turbine = 0.85
eta_thermoelectric = 0.08;  eta_solar_collector = 0.6
E_H2 = 33.3e3   # Wh/kg
E_CH4 = 13.9e3  # Wh/kg
E_water_thermal_per_L_per_dT = 1.16  # Wh/L/°C
J_per_Wh = 3600;  kWh_per_MJ = 0.2778;  Wh_per_kJ = 0.2778

# ENGINEERING CONSTANTS LIBRARY
f_friction = 0.03
U_conv_air = 25      # W/m2K
U_boiling = 8000     # W/m2K
V_cell = 0.7
J_PEM_opt = 1.0      # A/cm2
rho_cu = 1.68e-8
eta_inverter = 0.95
PF = 0.9
sigma_allow = 150e6  # Pa
SF = 2.0
```
