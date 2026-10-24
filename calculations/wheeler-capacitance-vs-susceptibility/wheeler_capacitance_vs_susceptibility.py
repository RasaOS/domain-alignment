#!/usr/bin/env python3
"""
wheeler-capacitance-vs-susceptibility
=====================================
Testing Ken Wheeler (ledger W-A5/H5): bismuth is the universe's "most
dielectric / highest capacitance" (most diamagnetic) element, allegedly
caused by "dielectric inertia / neutron excess", such that a "programmed"
cast disk levitates higher.

THIRD-PARTY-source test feeding the Wheeler claims ledger. NOT a change to
CKR / Alignment canon.

Operationalization: Wheeler's "most dielectric / highest capacitance / most
diamagnetic" is the physically measurable quantity that actually governs
diamagnetic levitation -- the volume magnetic susceptibility chi_v
(dimensionless SI). Everything in the GATE uses ONLY the measured
ground-truth chi_v values supplied for this topic. Nuclear-composition
integers (Z, A) are standard periodic-table facts (not physical constants),
used ONLY to test the "neutron excess" mechanism claim.

Pure Python: math only, no numpy/scipy, no file I/O, no hardcoded paths.
"""

# --- GROUND TRUTH -----------------------------------------------------------
# Volume magnetic susceptibility chi_v (dimensionless SI), quoted x10^-6.
# Sign negative => diamagnetic. Larger magnitude => more strongly diamagnetic.
CHI_V_1e6 = {
    "pyrolytic graphite (perp planes)": -450.0,
    "bismuth":                          -166.0,
    "gold":                              -34.0,
    "copper":                             -9.6,
    "water":                              -9.0,
}

# Standard nuclide composition of the relevant material (known integers,
# NOT physical constants). N = A - Z; neutron excess = N - Z = A - 2Z.
# graphite = carbon-12 (the element that BEATS bismuth). Water is molecular
# and omitted from the nuclide analysis.
NUCLIDE = {
    # material:                         (Z,  A)
    "pyrolytic graphite (perp planes)": (6,  12),    # carbon-12
    "bismuth":                          (83, 209),   # bismuth-209
    "gold":                             (79, 197),   # gold-197
    "copper":                           (29, 63),    # copper-63
}

METALS = {"bismuth", "gold", "copper"}   # water=molecular, graphite=C semimetal


def rule(title):
    print("=" * 70)
    print(title)
    print("=" * 70)


def main():
    print("TOPIC: wheeler-capacitance-vs-susceptibility")
    print("CLAIM (W-A5/H5): bismuth is the universe's most diamagnetic / 'most")
    print("dielectric, highest capacitance' element, caused by 'dielectric")
    print("inertia / neutron excess'.")
    print()

    # -- TEST 1 : rank by |chi_v| ------------------------------------------
    rule("TEST 1 -- rank materials by diamagnetic strength |chi_v|")
    ranked = sorted(CHI_V_1e6.items(), key=lambda kv: abs(kv[1]), reverse=True)
    print(f"  {'rank':<5}{'material':<34}{'chi_v (x10^-6)':>16}")
    for i, (name, chi) in enumerate(ranked, 1):
        print(f"  {i:<5}{name:<34}{chi:>16.1f}")
    print()

    chi_graph = CHI_V_1e6["pyrolytic graphite (perp planes)"]
    chi_bi    = CHI_V_1e6["bismuth"]
    chi_au    = CHI_V_1e6["gold"]
    chi_cu    = CHI_V_1e6["copper"]
    chi_water = CHI_V_1e6["water"]

    # most diamagnetic among common METALS
    metal_items = [(k, v) for k, v in CHI_V_1e6.items() if k in METALS]
    top_metal = max(metal_items, key=lambda kv: abs(kv[1]))
    print(f"  Most diamagnetic common METAL : {top_metal[0]} "
          f"(chi_v = {top_metal[1]:.1f}e-6)")
    print(f"  Overall most diamagnetic       : {ranked[0][0]} "
          f"(chi_v = {ranked[0][1]:.1f}e-6)")
    print(f"  graphite/bismuth |chi| ratio   : {abs(chi_graph)/abs(chi_bi):.2f}x")
    print("  => Bi is the strongest diamagnet among common metals, and IS the")
    print("     standard choice for diamagnetic levitation -- but pyrolytic")
    print("     graphite (a carbon allotrope) exceeds it, so 'most in the")
    print("     universe' is false.")
    print()

    # -- TEST 2 : is the cause 'neutron excess'? ---------------------------
    rule("TEST 2 -- does diamagnetism track neutron excess? (mechanism test)")
    print("  Diamagnetism is the orbital-electron response (Larmor precession /")
    print("  Landau term). The Langevin molar susceptibility is")
    print()
    print("      chi_molar = -(mu0 * N_A * e^2 / 6 m_e) * sum_i <r_i^2>")
    print()
    print("  Its ONLY inputs are the electron count (Z) and the electronic mean-")
    print("  square radii <r^2>. No neutron number N appears anywhere. Hence all")
    print("  isotopes of one element share the same molar chi (a measured fact).")
    print("  'Neutron excess' cannot be the cause.")
    print()
    print(f"  {'material':<34}{'Z':>4}{'A':>5}{'N=A-Z':>7}{'excess N-Z':>12}"
          f"{'|chi_v|':>9}")
    rows = []
    for name, (Z, A) in NUCLIDE.items():
        N = A - Z
        excess = N - Z
        chi = abs(CHI_V_1e6[name])
        rows.append((name, Z, A, N, excess, chi))
        print(f"  {name:<34}{Z:>4}{A:>5}{N:>7}{excess:>12}{chi:>9.1f}")
    print()

    by_chi    = [r[0] for r in sorted(rows, key=lambda r: r[5], reverse=True)]
    by_excess = [r[0] for r in sorted(rows, key=lambda r: r[4], reverse=True)]
    print(f"  order by |chi_v|      : {' > '.join(by_chi)}")
    print(f"  order by neutron excess: {' > '.join(by_excess)}")
    carbon = next(r for r in rows if r[0].startswith("pyrolytic"))
    bism   = next(r for r in rows if r[0] == "bismuth")
    print()
    print(f"  Counterexample: the STRONGEST diamagnet (carbon-12) has neutron")
    print(f"  excess = {carbon[4]} (N=Z=6), yet |chi_v|={carbon[5]:.0f} -- larger than")
    print(f"  bismuth's |chi_v|={bism[5]:.0f} despite bismuth's excess = {bism[4]}.")
    print("  The two orderings are inverted at the top => neutron excess does")
    print("  NOT drive diamagnetism. 'Dielectric inertia / neutron excess' fails.")
    print()

    # -- TEST 3 : the true kernel ------------------------------------------
    rule("TEST 3 -- the real kernel Wheeler lands on")
    print("  TRUE : bismuth is an outlier diamagnet -- the strongest among common")
    print("         metals -- and is the textbook material for room-temperature")
    print("         diamagnetic levitation (pyrolytic graphite is the other).")
    print("  FALSE: 'most dielectric in the universe' (graphite beats it), and")
    print("         'caused by neutron excess' (mechanism is orbital electrons).")
    print("  Superconductors are PERFECT diamagnets (chi = -1) via a different")
    print("  (Meissner) mechanism -- another way 'most diamagnetic' fails.")
    print()

    # -- GATE --------------------------------------------------------------
    rule("GATE -- assertions against supplied ground truth")
    checks = []

    c1 = abs(chi_graph) > abs(chi_bi) > abs(chi_au) > abs(chi_cu)
    checks.append(("|chi_graphite| > |chi_Bi| > |chi_Au| > |chi_Cu|", c1))

    c2 = abs(chi_bi) > abs(chi_water)
    checks.append(("|chi_Bi| > |chi_water| (Bi beats water)", c2))

    c3 = top_metal[0] == "bismuth"
    checks.append(("Bi is the most diamagnetic common metal", c3))

    c4 = abs(chi_graph) > abs(chi_bi)
    checks.append(("pyrolytic graphite exceeds Bi ('not even the max')", c4))

    # neutron-excess mechanism refuted: strongest diamagnet has LESS excess
    c5 = (carbon[5] > bism[5]) and (carbon[4] < bism[4])
    checks.append(("strongest diamagnet (C) has LESS neutron excess than Bi", c5))

    for label, ok in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}")
    print()

    assert c1, "chi_v ranking chain broken"
    assert c2, "Bi should beat water"
    assert c3, "Bi should be top metal"
    assert c4, "graphite should exceed Bi"
    assert c5, "neutron-excess mechanism refutation failed"

    # -- VERDICT -----------------------------------------------------------
    rule("VERDICT")
    print("  Real kernel, wrong mechanism, and not even the maximum.")
    print()
    print("  Bismuth IS the most diamagnetic common metal (chi_v ~ -166e-6, the")
    print("  standard levitation material), but pyrolytic graphite is more")
    print("  diamagnetic (chi_v ~ -450e-6), so 'most in the universe' is false.")
    print("  Diamagnetic susceptibility is the orbital-electron (Larmor/Landau)")
    print("  response -- chi proportional to <r^2>, independent of neutron number")
    print("  (isotopes share chi) -- so 'dielectric inertia / neutron excess' is")
    print("  not the cause. True outlier, standard mechanism.")
    print()
    print("  GATE: PASS (5/5)")


if __name__ == "__main__":
    main()
