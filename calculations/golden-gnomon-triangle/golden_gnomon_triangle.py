#!/usr/bin/env python3
"""
Wheeler ledger (Pythagoreanism.pdf, Fig 6/10): the "1-1-Φ Pythagorean
triangle" (golden gnomon) is labeled with FIVE golden attributes at once —
sloping legs = 1, base = φ, vertical (height) = 1/φ, area = 0.5, apex = 108°
(base angles 36°). Are those self-consistent, and which are the true values?

The golden gnomon is the 36-36-108 isosceles triangle with base/leg = φ.
Method: closed-form trig; assert against exact golden-ratio ground truth.

Ground truth:
  - unit-leg isosceles, apex θ:  base = 2·sin(θ/2), height = cos(θ/2),
    area = ½·sin(θ).
  - φ = (1+√5)/2 ; 1/φ = 0.6180340 ; sin54° = φ/2 ; ½·sin108° = 0.4755283.
"""
import math

phi = (1 + 5**0.5) / 2
inv_phi = 1 / phi

APEX = 108.0            # Wheeler's apex angle (deg)
half = APEX / 2         # 54°
legs = 1.0             # Wheeler: sloping lengths = 1

# --- true values of the unit-leg 108-36-36 golden gnomon ---
base_true   = 2 * legs * math.sin(math.radians(half))     # 2·sin54°
height_true = legs * math.cos(math.radians(half))          # cos54°
area_true   = 0.5 * legs**2 * math.sin(math.radians(APEX)) # ½·sin108°

# --- Wheeler's Fig-6 claimed values ---
base_W, height_W, area_W = phi, inv_phi, 0.5

def rel(a, b): return abs(a - b) / abs(b)
def line(name, true, claim):
    ok = "MATCH" if rel(true, claim) < 1e-6 else f"OFF {rel(true,claim)*100:.2f}%"
    print(f"  {name:22s} true={true:.7f}   Wheeler={claim:.7f}   [{ok}]")

print("=" * 70)
print(" GROUND TRUTH — the unit-leg 108-36-36 golden gnomon")
print("=" * 70)
print(f"  φ = {phi:.7f}   1/φ = {inv_phi:.7f}")
print(f"  base   = 2·sin54° = {base_true:.7f}")
print(f"  height = cos54°   = {height_true:.7f}")
print(f"  area   = ½·sin108°= {area_true:.7f}")
g1 = rel(base_true, phi) < 1e-12
g2 = rel(area_true, 0.5 * math.sin(math.radians(108))) < 1e-12
print(f"  gates: base==φ? {g1}   area==½sin108°? {g2}")

print()
print("=" * 70)
print(" WHEELER'S FIVE LABELS vs the true gnomon (legs=1, apex=108°)")
print("=" * 70)
line("base = φ",        base_true,   base_W)
line("height = 1/φ",    height_true, height_W)
line("area = 0.5",      area_true,   area_W)
print(f"  angles 108-36-36        true=108/36/36        Wheeler=108/36/36   [MATCH]")
print(f"  sloping legs = 1        true=1                Wheeler=1           [MATCH]")

print()
print("=" * 70)
print(" THE OVER-DETERMINATION — the five labels cannot all hold")
print("=" * 70)
# (a) area=0.5 with legs=1 forces sin(apex)=1 -> apex=90°, NOT 108°
apex_for_area_half = math.degrees(math.asin(min(1.0, 2 * area_W / legs**2)))
print(f"  (a) area=0.5 with legs=1  ->  ½·sin(apex)=0.5  ->  apex={apex_for_area_half:.1f}°"
      f"  (needs 90°, contradicts 108°)")
# (b) base=φ AND height=1/φ forces legs and apex off their labels
legs_b = math.hypot(phi / 2, inv_phi)
apex_b = 2 * math.degrees(math.atan((phi / 2) / inv_phi))
print(f"  (b) base=φ AND height=1/φ  ->  legs={legs_b:.5f} (not 1),"
      f"  apex={apex_b:.2f}° (not 108°); its area = ½·φ·(1/φ) = 0.5 exactly")
print(f"      so 'area 0.5' + 'height 1/φ' describe a DIFFERENT triangle"
      f" (legs {legs_b:.3f}, apex {apex_b:.2f}°).")

assert g1 and g2, "ground-truth gate failed"
assert rel(height_true, inv_phi) > 0.04 and rel(area_true, 0.5) > 0.04, "expected ~5% misses"
assert abs(apex_for_area_half - 90) < 1e-6 and abs(legs_b - 1.0181) < 1e-3

print()
print("=" * 70)
print(" VERDICT")
print("=" * 70)
print("  Partly right, over-determined. Wheeler's base (φ) and angles")
print("  (108-36-36) are EXACTLY correct for the golden gnomon. But its")
print("  true height is cos54° = 0.5878 (not 1/φ = 0.618) and its true area")
print("  is ½·sin108° = 0.4755 (not 0.5) — both ~4.89% off. The five golden")
print("  labels {legs=1, base=φ, height=1/φ, area=0.5, apex=108°} cannot")
print("  coexist: area=0.5 (legs=1) needs a 90° apex, and height=1/φ with")
print("  base=φ needs legs=1.018 / apex=105.25°. Same over-determination as")
print("  the field-formula (C1): individually-meaningful φ values pinned")
print("  onto one figure whose constraints conflict.")
print("done.")
