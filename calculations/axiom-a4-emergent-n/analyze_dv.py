"""axiom-a4-emergent-n: post-processing of the run-3 families (families-2026-10-27b.json).

Q: under Dv (Fourier support of k-tilde inside {0} U +-Div(N)), is the feasible-N set of each reading
exactly the no-rule family cut by a threshold on the size of the allowed spectrum, i.e.
N feasible  <=>  N in the no-rule family  and  m(N) >= t  for one t?
m(N) = number of real basis functions with spectrum in +-Div(N) (parity E: cos classes; O: cos + sin),
the same count a4_families.basis() uses. Also: is Dv_sub == Dv_eq in every reading?
Item #18 additions: (d) theorist-2's conjecture "P9 E Zf A6 Dv_sub family = {even N <= 400 : tau(N) >= 9}"
(tau = number of divisors) tested as an exact set comparison on every JSON given; the threshold tally split into
trivial readings (family inside {9}) and non-trivial ones, with t refitted per reading; the same law for the
literal complex reading DvC and for the A2-filtered families when present.
Usage: python3 analyze_dv.py [families.json ...]   (the last file is the one the threshold tables use)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from a4_families import basis_spec, div_set, pred as r3_pred  # noqa: E402


def parse(r):
    out = set()
    for part in r.strip("{}").split(","):
        if not part:
            continue
        if ".." in part:
            a, b = map(int, part.split(".."))
            out.update(range(a, b + 1))
        else:
            out.add(int(part))
    return out


def tau(N):
    return sum(1 for d in range(1, N + 1) if N % d == 0)


def tau_test(path):
    fam = json.load(open(path))
    fam = {k: {int(N): parse(v) for N, v in f.items()} for k, f in fam.items()}
    conj = {N for N in range(9, 401) if N % 2 == 0 and tau(N) >= 9}
    print(f"\n# (d) tau conjecture on {os.path.basename(path)}: family == {{even N <= 400 : tau(N) >= 9}} "
          f"({len(conj)} N)")
    for emb in ("P9iso", "P9ind"):
        for div in ("Dv_sub", "Dv_sub_A2"):
            key = f"{emb}|E|Zf|A6|{div}"
            if key not in fam:
                continue
            f = fam[key]
            got = set(f)
            miss = sorted(conj - got)
            extra = sorted(got - conj)
            half = all(f[N] == {N // 2} for N in got)
            print(f"  {key}: {len(got)} N; in conjecture but not family {miss}; in family but not conjecture {extra}; "
                  f"d* == {{N/2}} at every N: {half}")


def main():
    paths = sys.argv[1:] or [os.path.join(HERE, "families-2026-10-27b.json")]
    for p in paths:
        tau_test(p)
    path = paths[-1]
    print(f"\n# threshold tables below use {os.path.basename(path)}")
    fam = json.load(open(path))
    fam = {k: {int(N): parse(v) for N, v in f.items()} for k, f in fam.items()}
    m = {(N, par): len(basis_spec(N, div_set(N), par)) for N in range(9, 401) for par in "EO"}
    keys = sorted({tuple(k.split("|")[:4]) for k in fam})
    for kind in ("Dv", "DvC"):
        if not any(k.endswith(f"|{kind}_sub") for k in fam):
            continue
        if kind == "DvC":
            # literal complex reading: m(N) = number of complex basis functions
            for N in range(9, 401):
                Sp = sorted({d % N for d in range(1, N + 1) if N % d == 0})
                m[(N, "O")] = len(Sp)
                m[(N, "E")] = sum(1 for n in Sp if (N - n) % N in Sp and n <= (N - n) % N)
        print(f"\n# {kind}: reading | {kind}_sub == {kind}_eq | threshold law: N in family <=> N in no-rule family and m(N) >= t")
        tally = law_table(fam, keys, kind, m)
        print(f"  {kind}: non-trivial readings (family not inside {{9}}): {tally[0]}; exact threshold fits among them: "
              f"{tally[1]} (t refitted per reading); trivial readings: {tally[2]}")
    print("\n# m(N) at selected N (E, O), real Dv basis:", {N: (len(basis_spec(N, div_set(N), 'E')),
          len(basis_spec(N, div_set(N), 'O'))) for N in (12, 16, 18, 24, 36, 60, 120, 180, 240, 360)})
    pred_check(fam, keys)
    a2_effect(fam, keys)


def law_table(fam, keys, kind, m):
    n_nt = n_ex = n_tr = 0
    for k in keys:
        emb, par, zero, a6 = k
        sub = fam.get("|".join(k + (f"{kind}_sub",)), {})
        eq = fam.get("|".join(k + (f"{kind}_eq",)), {})
        base = fam.get("|".join(k + ("none",)), {})
        same = sub == eq
        best = None
        for t in range(1, 60):
            pred = {N for N in base if m[(N, par)] >= t}
            exc = pred ^ set(sub)
            if best is None or len(exc) < len(best[1]):
                best = (t, exc)
        t, exc = best if best else (None, set())
        sub_in_base = all(N in base and sub[N] <= base[N] for N in sub)
        trivial = set(sub) <= {9} and set(base) <= {9}
        if trivial:
            n_tr += 1
        else:
            n_nt += 1
            n_ex += int(not exc)
        print(f"{emb:6s} {par} {zero} {a6:3s} | sub==eq {same} | subset of no-rule family {sub_in_base} | "
              f"{'TRIVIAL (family inside {9}) ' if trivial else ''}best t = {t}, exceptions {len(exc)}: "
              f"{sorted(exc)[:12]}{' ...' if len(exc) > 12 else ''}")
    return n_nt, n_ex, n_tr


def pred_check(fam, keys):
    """R3 sec 3.2/3.4 predictions (Div = none), only at N where the reading has an embedding; split into
    readings checked at several N and single-N checks (N = 9)."""
    print("\n# R3 sec 3.2/3.4 predictions (Div = none), only at N where the reading has an embedding")
    exists = {"I": {9}, "M": {9}, "R4": {9}, "S": set(range(9, 401, 9)), "P9iso": set(range(16, 401)),
              "P9ind": set(range(10, 401))}
    n_full = n_ok = n_single = 0
    for k in keys:
        emb, par, zero, a6 = k
        base = fam.get("|".join(k + ("none",)), {})
        Ns = [N for N in exists[emb] if r3_pred(emb, par, zero, a6, N) is not None]
        if not Ns:
            print(f"  {emb:6s} {par} {zero} {a6:3s}: no prediction given")
            continue
        n_full += 1
        n_single += int(len(Ns) == 1)
        bad = [N for N in Ns if r3_pred(emb, par, zero, a6, N) != base.get(N, set())]
        n_ok += int(not bad)
        print(f"  {emb:6s} {par} {zero} {a6:3s}: predicted at {len(Ns)} N, mismatches {len(bad)} {bad[:5]}")
    print(f"  readings with a prediction: {n_full}; matching at every embedded N: {n_ok}; of these, single-N checks "
          f"(N = 9): {n_single}, multi-N: {n_full - n_single}")


def a2_effect(fam, keys):
    """Which readings A2 changes, N that leave a family, minima, unique-d* N, and N = 360."""
    if not any(k.endswith("_A2") for k in fam):
        return
    print("\n# A2 (K PSD) effect per reading and kind (sub families)")
    for kind in ("Dv", "DvC"):
        for k in keys:
            f = fam.get("|".join(k + (f"{kind}_sub",)), {})
            g = fam.get("|".join(k + (f"{kind}_sub_A2",)), {})
            nrem = sum(len(f[N] - g.get(N, set())) for N in f)
            if not nrem:
                continue
            gone = sorted(set(f) - set(g))
            uniq = {N: sorted(g[N])[0] for N in g if len(g[N]) == 1}
            mn = min(g) if g else None
            print(f"  {kind} {'|'.join(k)}: entries removed {nrem}; N leaving the family {gone}; "
                  f"min (N, d*) before {min(f)}:{sorted(f[min(f)])} after {mn}:{sorted(g[mn]) if mn else None}; "
                  f"unique d* after A2 at {uniq}; d* at N=360 before==after {f.get(360) == g.get(360)}; "
                  f"N where 7 is removed {sorted(N for N in f if 7 in f[N] and 7 not in g.get(N, set()))[:20]}")
    tot = sum(1 for kind in ("Dv", "DvC") for k in keys
              if fam.get("|".join(k + (f"{kind}_sub",)), {}) != fam.get("|".join(k + (f"{kind}_sub_A2",)), {}))
    print(f"  readings x kinds changed by A2 (sub): {tot}")


if __name__ == "__main__":
    main()
