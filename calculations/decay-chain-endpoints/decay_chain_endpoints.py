#!/usr/bin/env python3
"""
decay-chain-endpoints — test Ken Wheeler ledger claim H3 (a CORROBORATION).

CLAIM (Wheeler, H3): the four radioactive decay series terminate at
    Th-232 -> Pb-208
    U-238  -> Pb-206
    U-235  -> Pb-207   (actinium series)
    Np-237 -> Bi-209   (older tables) / Tl-205 (modern)

GROUND TRUTH (standard nuclear physics — NOT invented here):
    alpha decay: A changes by -4, Z by -2
    beta-minus:  A changes by  0, Z by +1
  => A mod 4 is INVARIANT along any decay chain.
  The four series are therefore the four residue classes mod 4:
    class 0 (4n)   : thorium     Th-232 -> Pb-208
    class 2 (4n+2) : uranium     U-238  -> Pb-206
    class 3 (4n+3) : actinium    U-235  -> Pb-207
    class 1 (4n+1) : neptunium   Np-237 -> Bi-209 -> Tl-205

Pure-Python; math module only; no file I/O.
This is a THIRD-PARTY-source test feeding the Wheeler claims ledger,
NOT a change to CKR canon.
"""

# ----------------------------------------------------------------------
# GROUND-TRUTH NUCLIDE DATA  (A = mass number, Z = atomic number)
# Stability annotations are given ground truth, not computed here.
# ----------------------------------------------------------------------
# Each series: (name, class_label, start(A,Z,sym), end(A,Z,sym), end_note)
SERIES = [
    ("Thorium  (4n)",   0, (232, 90, "Th"), (208, 82, "Pb"),
     "Pb-208 stable (doubly magic Z=82, N=126)"),
    ("Uranium  (4n+2)", 2, (238, 92, "U"),  (206, 82, "Pb"),
     "Pb-206 stable (magic Z=82)"),
    ("Actinium (4n+3)", 3, (235, 92, "U"),  (207, 82, "Pb"),
     "Pb-207 stable (magic Z=82)"),
    # Neptunium: classic endpoint Bi-209; modern endpoint Tl-205 because
    # Bi-209 is itself very weakly alpha-radioactive (t_1/2 ~ 1.9e19 yr).
    ("Neptunium(4n+1)", 1, (237, 93, "Np"), (209, 83, "Bi"),
     "Bi-209 t_1/2 ~ 1.9e19 yr (effectively stable; older tables)"),
]

# Neptunium's modern terminal step: Bi-209 -> Tl-205 (one further alpha).
NP_MODERN_END = (205, 81, "Tl", "Tl-205 stable (modern neptunium endpoint)")

ALPHA_DA, ALPHA_DZ = -4, -2   # alpha: (dA, dZ)
BETA_DA,  BETA_DZ  =  0, +1   # beta-minus: (dA, dZ)


def sym(A, Z, s):
    return f"{s}-{A}"


def chain_decays(start, end):
    """
    Given start (A,Z) and end (A,Z), solve for the number of alpha and
    beta-minus decays required. Only alpha changes A (by -4), so:
        n_alpha = (A_start - A_end) / 4
    Z bookkeeping then fixes n_beta:
        Z_end = Z_start + n_alpha*(-2) + n_beta*(+1)
        n_beta = Z_end - Z_start + 2*n_alpha
    Returns (n_alpha, n_beta, dA_divisible_by_4).
    """
    As, Zs, _ = start
    Ae, Ze, _ = end
    dA = As - Ae
    divisible = (dA % 4 == 0)
    n_alpha = dA // 4
    n_beta = Ze - Zs + 2 * n_alpha
    return n_alpha, n_beta, divisible


def main():
    print("=" * 70)
    print("DECAY-CHAIN ENDPOINTS — Wheeler ledger H3 (corroboration test)")
    print("=" * 70)
    print()
    print("Conservation law under test:")
    print(f"  alpha decay: dA = {ALPHA_DA:+d}, dZ = {ALPHA_DZ:+d}")
    print(f"  beta-minus : dA = {BETA_DA:+d}, dZ = {BETA_DZ:+d}")
    print("  => only alpha changes A, and always by 4  =>  A mod 4 conserved")
    print()

    # ------------------------------------------------------------------
    # TEST 1 (GATE): start and endpoint share the same A mod 4, and the
    # implied alpha/beta counts are non-negative integers.
    # ------------------------------------------------------------------
    print("-" * 70)
    print("TEST 1 — A mod 4 conserved start->end; integer alpha/beta counts")
    print("-" * 70)
    header = f"{'series':<18}{'start':>8}{'A%4':>5}{'end':>8}{'A%4':>5}{'n_a':>5}{'n_b':>5}{'match':>7}"
    print(header)

    classes_seen = []
    gate_ok = True
    rows = []
    for name, cls, start, end, note in SERIES:
        s_mod = start[0] % 4
        e_mod = end[0] % 4
        n_a, n_b, divisible = chain_decays(start, end)
        match = (s_mod == e_mod) and (s_mod == cls)
        counts_ok = divisible and n_a >= 0 and n_b >= 0
        ok = match and counts_ok
        gate_ok = gate_ok and ok
        classes_seen.append(s_mod)
        rows.append((name, start, end, note, s_mod, n_a, n_b, ok))
        print(f"{name:<18}{sym(*start):>8}{s_mod:>5}{sym(*end):>8}{e_mod:>5}"
              f"{n_a:>5}{n_b:>5}{('YES' if ok else 'NO'):>7}")

    # The four residue classes must be exactly {0,1,2,3} — all distinct,
    # covering every class: the reason there are exactly FOUR series.
    classes_complete = sorted(classes_seen) == [0, 1, 2, 3]
    print()
    print(f"  residue classes covered: {sorted(classes_seen)}  "
          f"(complete {{0,1,2,3}}: {classes_complete})")

    # ------------------------------------------------------------------
    # TEST 2: endpoints are the (near-)stable heavy nuclide of the class.
    # ------------------------------------------------------------------
    print()
    print("-" * 70)
    print("TEST 2 — endpoints are the (near-)stable heavy nuclide of the class")
    print("-" * 70)
    for name, start, end, note, s_mod, n_a, n_b, ok in rows:
        print(f"  {sym(*start):>7}  ->  {sym(*end):>7}   [{note}]")
    # Neptunium modern terminal step
    Am, Zm, Sm, mnote = NP_MODERN_END
    bi_start = (209, 83, "Bi")
    n_a_m, n_b_m, div_m = chain_decays(bi_start, (Am, Zm, Sm))
    print(f"  {'Bi-209':>7}  ->  {sym(Am, Zm, Sm):>7}   [{mnote}]"
          f"  (one further alpha: n_a={n_a_m}, n_b={n_b_m})")
    modern_ok = (div_m and n_a_m == 1 and n_b_m == 0 and Am % 4 == 1)
    print(f"    Bi-209 and Tl-205 both in class 1 (A%4): "
          f"{209 % 4 == 1 and 205 % 4 == 1}; "
          f"single-alpha step consistent: {modern_ok}")

    # ------------------------------------------------------------------
    # GATE — the ground-truth checks that MUST hold.
    # ------------------------------------------------------------------
    print()
    print("=" * 70)
    print("GATE (ground-truth checks)")
    print("=" * 70)
    checks = {
        "each start & endpoint share A mod 4 = series class": gate_ok,
        "four series cover residue classes {0,1,2,3} exactly": classes_complete,
        "Th-232(0)->Pb-208(0)":  232 % 4 == 0 and 208 % 4 == 0,
        "U-238(2)->Pb-206(2)":   238 % 4 == 2 and 206 % 4 == 2,
        "U-235(3)->Pb-207(3)":   235 % 4 == 3 and 207 % 4 == 3,
        "Np-237(1)->Bi-209(1)":  237 % 4 == 1 and 209 % 4 == 1,
        "Bi-209(1)->Tl-205(1) modern single-alpha step": modern_ok,
    }
    for label, val in checks.items():
        print(f"  [{'PASS' if val else 'FAIL'}] {label}")

    assert all(checks.values()), "GATE FAILED — ground-truth check did not hold"
    print()
    print("  GATE PASS — all ground-truth checks hold")

    # ------------------------------------------------------------------
    # VERDICT
    # ------------------------------------------------------------------
    print()
    print("=" * 70)
    print("VERDICT")
    print("=" * 70)
    print("Correct — a genuine Wheeler corroboration. All four series")
    print("endpoints check out (Th-232->Pb-208, U-238->Pb-206,")
    print("U-235->Pb-207, Np-237->Bi-209/Tl-205), and the reason is exact:")
    print("alpha decay changes A by 4 and beta by 0, so A mod 4 is conserved")
    print("— each series is one residue class mod 4 and lands on that class's")
    print("most-stable heavy nuclide. No 'dielectric' content; standard")
    print("nuclear physics, stated accurately.")


if __name__ == "__main__":
    main()
