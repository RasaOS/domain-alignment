"""
Do the four concentric rings of f57v encode an astronomical constant in
their radii?

Question B (radial): if the wheel is an instrument whose rings inter-
convert scales (an astrolabe/volvelle), the ring RADII should stand in a
ratio fixed by a real constant -- obliquity of the ecliptic (~23.5°), the
astrolabe tropic ratio, 15° = 1 hour, etc. Measure the ring radii from
the radial ink profile and test every pairwise ratio against a FIXED,
pre-declared list of constants -- then compare the hit-count against a
Monte-Carlo null of random rings, because with enough ratios x constants
a few "hits" are guaranteed by chance.

This is the anti-overfitting guard (the /calc discipline): a positive
result must beat chance, not merely exist.
"""
import os, math
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "f57v-source.png")

CENTER_FX, CENTER_FY = 0.41079, 0.41049
R_LO_FX, R_HI_FX = 0.02452, 0.34335          # radial scan range, fraction of W
TOL = 0.02                                   # 2% relative match window
SEED = 20260806
NTRIAL = 4000

# candidate constants -- declared BEFORE looking at the radii
EPS = math.radians(23.5)                      # obliquity of the ecliptic, ~1400 CE
CANDS = {
    "obliquity tropic ratio tan(45+e/2)/tan(45-e/2)": math.tan(math.pi/4 + EPS/2) / math.tan(math.pi/4 - EPS/2),
    "1/cos(obliquity)": 1 / math.cos(EPS),
    "sqrt2": math.sqrt(2), "sqrt3": math.sqrt(3), "golden phi": 1.6180339887,
    "3/2": 1.5, "4/3": 4/3, "5/3": 5/3, "5/4": 1.25, "2": 2.0, "pi/2": math.pi/2,
}


def ring_radii(A, W, H):
    cx, cy = CENTER_FX * W, CENTER_FY * H
    angs = np.linspace(0, 2*math.pi, 720, endpoint=False)
    ca, sa = np.cos(angs), np.sin(angs)
    lo, hi = int(R_LO_FX * W), int(R_HI_FX * W)
    prof = np.zeros(hi)
    for r in range(lo, hi):
        xs = (cx + r*ca).astype(int); ys = (cy + r*sa).astype(int)
        ok = (xs >= 0) & (xs < W) & (ys >= 0) & (ys < H)
        prof[r] = np.mean(255 - A[ys[ok], xs[ok]]) if ok.any() else 0.0
    ps = np.convolve(prof, np.ones(7)/7, "same")
    seg = ps[lo+10:hi-10]
    th = seg.mean() + 0.4 * seg.std()
    rings = []
    for r in range(lo+10, hi-10):
        if ps[r] > th and ps[r] >= ps[r-1] and ps[r] > ps[r+1]:
            if not rings or r - rings[-1] > 18:
                rings.append(r)
    return rings, lo, hi


def count_hits(radii):
    hits = []
    n = len(radii)
    for i in range(n):
        for j in range(i+1, n):
            val = radii[j] / radii[i]
            for cn, cv in CANDS.items():
                if abs(val - cv) / cv < TOL:
                    hits.append(("r%d/r%d" % (j+1, i+1), val, cn, cv))
    npairs = n*(n-1)//2
    return hits, npairs


def main():
    A = np.asarray(Image.open(IMG).convert("L"), dtype=np.float32)
    H, W = A.shape
    rings, lo, hi = ring_radii(A, W, H)
    print("detected ring radii (px):", rings)
    print("as fraction of W:", [round(r/W, 3) for r in rings])

    print("\nadjacent-ring ratios (outer/inner):")
    for i in range(1, len(rings)):
        print("  r%d/r%d = %.3f" % (i+1, i, rings[i]/rings[i-1]))

    hits, npairs = count_hits(rings)
    print("\nratio matches within %d%% (EXPLORATORY):" % int(TOL*100))
    for name, val, cn, cv in hits:
        print("  %s = %.3f ~ %s (%.3f)" % (name, val, cn, cv))
    ncomp = npairs * len(CANDS)
    print("  observed hits: %d   across %d ratios x %d constants = %d comparisons"
          % (len(hits), npairs, len(CANDS), ncomp))

    # Monte-Carlo null: random rings in the same radial range, same test
    rng = np.random.default_rng(SEED)
    null = np.zeros(NTRIAL, dtype=int)
    n = len(rings)
    for t in range(NTRIAL):
        rr = np.sort(rng.uniform(lo, hi, n))
        h, _ = count_hits(list(rr))
        null[t] = len(h)
    mu, sd = null.mean(), null.std()
    z = (len(hits) - mu) / sd if sd > 0 else float("nan")
    frac_ge = np.mean(null >= len(hits))
    print("\nMonte-Carlo null (%d trials, %d random rings each):" % (NTRIAL, n))
    print("  expected hits by chance: %.1f +/- %.1f" % (mu, sd))
    print("  observed %d  ->  z = %+.2f   P(random >= observed) = %.2f" % (len(hits), z, frac_ge))
    verdict = "NO astronomical-constant signal (observed <= chance)" if len(hits) <= mu \
        else "possible signal -- needs a pre-registered single constant to confirm"
    print("  VERDICT:", verdict)


if __name__ == "__main__":
    main()
