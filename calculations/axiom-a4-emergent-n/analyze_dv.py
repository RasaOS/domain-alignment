"""axiom-a4-emergent-n: post-processing of the run-3 families (families-2026-10-27b.json).

Q: under Dv (Fourier support of k-tilde inside {0} U +-Div(N)), is the feasible-N set of each reading
exactly the no-rule family cut by a threshold on the size of the allowed spectrum, i.e.
N feasible  <=>  N in the no-rule family  and  m(N) >= t  for one t?
m(N) = number of real basis functions with spectrum in +-Div(N) (parity E: cos classes; O: cos + sin),
the same count a4_families.basis() uses. Also: is Dv_sub == Dv_eq in every reading?
Usage: python3 analyze_dv.py [families.json]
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


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "families-2026-10-27b.json")
    fam = json.load(open(path))
    fam = {k: {int(N): parse(v) for N, v in f.items()} for k, f in fam.items()}
    m = {(N, par): len(basis_spec(N, div_set(N), par)) for N in range(9, 401) for par in "EO"}
    keys = sorted({tuple(k.split("|")[:4]) for k in fam} | {tuple(k.split("|")[:4]) for k in fam})
    print("# reading | Dv_sub == Dv_eq | threshold law: N in Dv family <=> N in no-rule family and m(N) >= t")
    for k in keys:
        emb, par, zero, a6 = k
        sub = fam.get("|".join(k + ("Dv_sub",)), {})
        eq = fam.get("|".join(k + ("Dv_eq",)), {})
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
        print(f"{emb:6s} {par} {zero} {a6:3s} | sub==eq {same} | Dv subset of no-rule family {sub_in_base} | "
              f"best t = {t}, exceptions {len(exc)}: {sorted(exc)[:12]}{' ...' if len(exc) > 12 else ''}")
    # prediction check restricted to N where the embedding exists (pred() returns the empty set elsewhere)
    print("\n# R3 sec 3.2/3.4 predictions vs run 3 (Div = none), only at N where the reading has an embedding")
    exists = {"I": {9}, "M": {9}, "R4": {9}, "S": set(range(9, 401, 9)), "P9iso": set(range(16, 401)),
              "P9ind": set(range(10, 401))}
    n_full = n_ok = 0
    for k in keys:
        emb, par, zero, a6 = k
        base = fam.get("|".join(k + ("none",)), {})
        Ns = [N for N in exists[emb] if r3_pred(emb, par, zero, a6, N) is not None]
        if not Ns:
            print(f"  {emb:6s} {par} {zero} {a6:3s}: no prediction given")
            continue
        n_full += 1
        bad = [N for N in Ns if r3_pred(emb, par, zero, a6, N) != base.get(N, set())]
        n_ok += int(not bad)
        print(f"  {emb:6s} {par} {zero} {a6:3s}: predicted at {len(Ns)} N, mismatches {len(bad)} {bad[:5]}")
    print(f"  readings with a prediction: {n_full}; matching at every embedded N: {n_ok}")
    print("\n# m(N) at selected N (E, O):", {N: (m[(N, 'E')], m[(N, 'O')]) for N in (12, 16, 18, 24, 36, 60, 120, 180, 240, 360)})


if __name__ == "__main__":
    main()
