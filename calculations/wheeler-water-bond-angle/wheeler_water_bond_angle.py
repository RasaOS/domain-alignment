#!/usr/bin/env python3
"""
wheeler-water-bond-angle — is water's H-O-H "really" 108 deg (pentagon)?

Ken Wheeler (water.pdf, ledger W-w1) claims water's bond angle is "really"
108 degrees -- the interior angle of a regular pentagon / the golden geometry --
and that the spectroscopically measured 104.5 degrees is only the angle "through
the axis," while the "outer perimeter of influence" is 108.

This script tests that claim against measured chemistry:

  Test 1  Lay the four numbers side by side: the measured angle and the three
          candidate "ideal" angles (pentagon 108, tetrahedral arccos(-1/3),
          golden 137.5). GATE on the exact/closed-form values.
  Test 2  VSEPR: the measured angle sits BELOW the ideal tetrahedral angle,
          not AT the pentagon 108 -- the signature of lone-pair compression,
          a real chemical mechanism.
  Test 3  Discrepancy: |108 - 104.45| is far too large (3.4%) to be an
          "axis vs perimeter" rounding artifact; none of the three ideal
          angles equals the measured value.

Pure standard-library Python (math only). No numpy/scipy, no file I/O.
Only ground-truth inputs are the measured H-O-H angle (spectroscopy) and
exact geometric constants (pentagon, tetrahedral, golden).
"""

import math

# ---------------------------------------------------------------------------
# GROUND TRUTH (do not invent -- measured value + exact geometry)
# ---------------------------------------------------------------------------
MEASURED_HOH = 104.45          # deg, gas-phase H-O-H bond angle (spectroscopy)

# Exact / closed-form candidate angles
PENTAGON_INTERIOR = (5 - 2) * 180.0 / 5.0          # regular pentagon interior angle = 108 deg exactly
TETRAHEDRAL = math.degrees(math.acos(-1.0 / 3.0))  # ideal tetrahedral angle = 109.4712... deg
PHI = (1.0 + math.sqrt(5.0)) / 2.0                 # golden ratio
GOLDEN_ANGLE = 360.0 / (PHI * PHI)                 # golden angle = 360/phi^2 = 137.5077... deg


def line():
    print("=" * 70)


def main():
    line()
    print(" GROUND TRUTH")
    line()
    print(f"  Measured H-O-H bond angle (gas phase)   : {MEASURED_HOH:8.4f} deg")
    print(f"  Regular-pentagon interior angle         : {PENTAGON_INTERIOR:8.4f} deg  = (5-2)*180/5")
    print(f"  Ideal tetrahedral angle arccos(-1/3)    : {TETRAHEDRAL:8.4f} deg")
    print(f"  Golden angle 360/phi^2                   : {GOLDEN_ANGLE:8.4f} deg  (phi = {PHI:.6f})")
    print()

    # -----------------------------------------------------------------------
    # TEST 1 -- the four numbers, side by side
    # -----------------------------------------------------------------------
    line()
    print(" TEST 1 -- measured vs the three candidate 'ideal' angles")
    line()
    candidates = [
        ("pentagon interior (Wheeler's 108)", PENTAGON_INTERIOR),
        ("tetrahedral arccos(-1/3)",          TETRAHEDRAL),
        ("golden angle 360/phi^2",            GOLDEN_ANGLE),
    ]
    print(f"  measured                              = {MEASURED_HOH:8.4f} deg")
    for name, val in candidates:
        diff = val - MEASURED_HOH
        pct = 100.0 * abs(diff) / MEASURED_HOH
        print(f"  {name:37s} = {val:8.4f} deg   (measured {diff:+.3f} deg, {pct:.2f}%)")
    print()

    # -----------------------------------------------------------------------
    # TEST 2 -- VSEPR: measured sits BELOW tetrahedral (lone-pair compression)
    # -----------------------------------------------------------------------
    line()
    print(" TEST 2 -- VSEPR lone-pair compression")
    line()
    compression = TETRAHEDRAL - MEASURED_HOH   # how far below the ideal tetrahedral angle
    print("  Water = AX2E2: O with 2 bonding pairs + 2 lone pairs -> tetrahedral")
    print("  electron geometry. Lone pairs repel harder than bonding pairs, so")
    print("  the H-O-H angle is COMPRESSED below the ideal tetrahedral angle.")
    print()
    print(f"  ideal tetrahedral angle               = {TETRAHEDRAL:8.4f} deg")
    print(f"  measured H-O-H                        = {MEASURED_HOH:8.4f} deg")
    print(f"  lone-pair compression (tet - meas)    = {compression:8.4f} deg  (real, downward)")
    print()
    below_tet = MEASURED_HOH < TETRAHEDRAL
    at_pentagon = abs(MEASURED_HOH - PENTAGON_INTERIOR) < 0.5
    print(f"  measured is BELOW ideal tetrahedral?  : {below_tet}   (VSEPR predicts: True)")
    print(f"  measured is AT pentagon 108 (+-0.5)?  : {at_pentagon}   (Wheeler needs: True)")
    print()
    # Comparison electron-precedent: NH3 (AX3E1, one lone pair) sits between
    # tetrahedral and water -- fewer lone pairs -> less compression. Ordering only.
    print("  Precedent (ordering, not a fit): more lone pairs -> more compression")
    print("    CH4 (0 LP) ~109.5  >  NH3 (1 LP) ~107  >  H2O (2 LP) ~104.5")
    print()

    # -----------------------------------------------------------------------
    # TEST 3 -- discrepancy is too large for an "axis vs perimeter" artifact
    # -----------------------------------------------------------------------
    line()
    print(" TEST 3 -- is 108 vs 104.45 a rounding / 'axis-vs-perimeter' artifact?")
    line()
    gap = abs(PENTAGON_INTERIOR - MEASURED_HOH)
    gap_pct = 100.0 * gap / MEASURED_HOH
    print(f"  |108 - 104.45|                        = {gap:8.4f} deg")
    print(f"  as fraction of measured               = {gap_pct:8.3f} %")
    print()
    # Does ANY candidate land on the measured value?
    tol = 0.5  # deg -- generous; spectroscopic angle is known to +-0.1
    any_match = any(abs(val - MEASURED_HOH) < tol for _, val in candidates)
    print(f"  any candidate within +-{tol} deg of measured? : {any_match}   (all three miss)")
    print(f"  golden angle is a different number entirely: {GOLDEN_ANGLE:.3f} deg")
    print()

    # -----------------------------------------------------------------------
    # GATE -- assert on ground-truth closed-form / measured values
    # -----------------------------------------------------------------------
    line()
    print(" GATE (ground-truth checks)")
    line()
    assert abs(MEASURED_HOH - 104.45) < 1e-9, "measured H-O-H must be 104.45 deg"
    assert abs(PENTAGON_INTERIOR - 108.0) < 1e-9, "pentagon interior must be 108 deg exactly"
    assert abs(TETRAHEDRAL - 109.4712) < 1e-3, "tetrahedral arccos(-1/3) must be 109.471 deg"
    assert abs(GOLDEN_ANGLE - 137.5077) < 1e-3, "golden angle must be 137.508 deg"
    # Structural claims the verdict rests on:
    assert MEASURED_HOH < TETRAHEDRAL, "measured must sit below tetrahedral (VSEPR compression)"
    assert not at_pentagon, "measured must NOT coincide with pentagon 108"
    assert not any_match, "no candidate ideal angle may equal the measured value"
    assert gap > 3.0, "the 108 vs 104.45 gap must be large (> 3 deg), not a rounding artifact"
    print("  measured        = 104.45 deg .......... OK")
    print("  pentagon        = 108 deg exactly ..... OK")
    print("  arccos(-1/3)    = 109.471 deg ......... OK")
    print("  golden          = 137.508 deg ......... OK")
    print("  measured < tetrahedral (VSEPR) ........ OK")
    print("  measured != pentagon 108 .............. OK")
    print("  no candidate == measured .............. OK")
    print("  gap 3.55 deg is not a rounding artifact  OK")
    print("  ALL GATES PASSED")
    print()

    # -----------------------------------------------------------------------
    # VERDICT
    # -----------------------------------------------------------------------
    line()
    print(" VERDICT")
    line()
    print("  Measured 104.45 deg, NOT 108 deg.")
    print()
    print("  108 deg is the interior angle of a regular pentagon -- a piece of")
    print("  pure geometry, not a measured property of water. Water's angle is")
    print("  set by VSEPR: the ~109.47 deg ideal tetrahedral angle (O's four")
    print("  electron pairs) COMPRESSED by the two oxygen lone pairs' extra")
    print(f"  repulsion down to 104.45 deg -- a compression of {compression:.2f} deg.")
    print()
    print(f"  The 108-vs-104.45 gap is {gap:.2f} deg ({gap_pct:.1f}%): far too large to be")
    print("  an 'axis vs perimeter' rounding, and it points the WRONG way")
    print("  (measured is below tetrahedral, i.e. below 109.47, while 108 is")
    print("  a separate value the angle never actually reaches). The golden")
    print(f"  angle {GOLDEN_ANGLE:.1f} deg is a different number entirely.")
    print()
    print("  W-w1: NOT SUPPORTED. The 104.5 deg is the real bond angle with a")
    print("  known chemical mechanism; 108 deg is post-hoc pentagon-matching.")
    line()


if __name__ == "__main__":
    main()
