"""
Is the repeating ring on Voynich f57v a base-60 graduated dial?

Question A (angular): the isolated-glyph ring (the one whose ~17-glyph
sequence repeats four times) — do its marks sit on a 5° / 72-tooth grid,
the sexagesimal graduation (72 = 6x12 = 2x36 decans, 72 x 5° = 360°)?

Approach: unroll the ring off the scan around a fixed centre, build the
angular ink-density profile P(theta), (1) measure the median spacing
between glyph peaks, (2) comb-fit every candidate tooth-count N and see
which the ink prefers, (3) report the circular autocorrelation (the
four-fold / 90° macro-repeat is expected from the transcription but is
the honest weak point at pixel level on a hand-drawn, eccentric ring).

Geometry is stored as fractions of the image so the script is
resolution-independent. Centre fractions were fitted once by minimising
the ring's vertical wobble in the unwrap (see README, Method).
"""
import os, math
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "f57v-source.png")

# fixed geometry (fractions of image width/height) -- declared, not tuned to outcome
CENTER_FX, CENTER_FY = 0.41079, 0.41049      # circle centre
ISO_RIN_FX, ISO_ROUT_FX = 0.22992, 0.26671   # isolated-ring radial band, as fraction of W
NS = 1440                                     # angular samples (0.25°)


def load():
    A = np.asarray(Image.open(IMG).convert("L"), dtype=np.float32)
    H, W = A.shape
    return A, W, H


def angular_profile(A, W, H):
    cx, cy = CENTER_FX * W, CENTER_FY * H
    rin, rout = ISO_RIN_FX * W, ISO_ROUT_FX * W
    ang = -math.pi / 2 + (np.arange(NS) / NS) * 2 * math.pi   # 0 = 12 o'clock, clockwise
    prof = np.zeros(NS)
    rr = np.arange(int(rin), int(rout))
    for k, a in enumerate(ang):
        xs = (cx + rr * math.cos(a)).astype(int)
        ys = (cy + rr * math.sin(a)).astype(int)
        ok = (xs >= 0) & (xs < W) & (ys >= 0) & (ys < H)
        prof[k] = np.sum(255 - A[ys[ok], xs[ok]]) if ok.any() else 0.0
    # circular smooth
    w = 9
    k = np.ones(w) / w
    prof = np.convolve(np.r_[prof[-w:], prof, prof[:w]], k, "same")[w:-w]
    return prof - prof.min()


def deg(lag):
    return lag * 360.0 / NS


def main():
    A, W, H = load()
    p = angular_profile(A, W, H)

    # (1) median spacing between glyph peaks
    th = p.mean() + 0.15 * p.std()
    peaks = []
    minsep = (NS / 360) * 2.5   # >=2.5° apart
    for i in range(NS):
        if p[i] > th and p[i] >= p[(i - 1) % NS] and p[i] > p[(i + 1) % NS]:
            if not peaks or (i - peaks[-1]) > minsep:
                peaks.append(i)
    gaps = np.diff([deg(x) for x in peaks]) if len(peaks) > 2 else np.array([])
    print("detected glyph-mark clusters:", len(peaks))
    if gaps.size:
        print("angular gap  mean=%.2f°  median=%.2f°   (5.00° <=> 72 marks; 5.29° <=> 68)"
              % (gaps.mean(), np.median(gaps)))

    # (2) comb-fit: which N-tooth graduation best matches the ink?
    grid = np.linspace(0, 2 * math.pi, NS, endpoint=False)
    base = p.mean()
    print("\ncomb-fit score (mean ink under best-phase N-tooth comb):")
    scores = {}
    for N in [36, 60, 66, 68, 70, 71, 72, 73, 74, 84, 90]:
        best = -1.0
        for ph in np.linspace(0, 2 * math.pi, 240, endpoint=False):
            idx = ((np.arange(N) / N) * 2 * math.pi + ph) % (2 * math.pi)
            s = np.interp(idx, grid, p, period=2 * math.pi).mean()
            best = max(best, s)
        scores[N] = best
    mx = max(scores.values())
    for N, s in scores.items():
        bar = "#" * int(40 * (s - base) / (mx - base)) if mx > base else ""
        tag = "  <- divides 360 at exactly 5°" if N == 72 else ("  <- 36 decans (10°)" if N == 36 else "")
        print("  N=%3d  score=%8.1f  %s%s" % (N, s, bar, tag))

    # (3) circular autocorrelation (four-fold check -- honest weak point)
    pm = p - p.mean()
    ac = np.fft.irfft(np.abs(np.fft.rfft(pm)) ** 2, NS)
    ac = ac / ac[0]
    print("\ncircular autocorrelation at key lags (90° = the 4-fold repeat):")
    for d in [5, 10, 30, 36, 45, 60, 72, 90, 120, 180]:
        print("  %3d°: %+0.3f" % (d, ac[int(round(d * NS / 360))]))

    # base-60 divisibility statement
    print("\ndivisibility (the base-60 argument for 72 over 68):")
    for N in [68, 70, 72]:
        print("  N=%2d: 360/%d = %.3f°   exact 5°? %s" % (N, N, 360.0 / N, "YES" if 360 % N == 0 and 360 // N == 5 else "no"))


if __name__ == "__main__":
    main()
