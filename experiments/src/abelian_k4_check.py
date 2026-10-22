"""Refined check of the k=4 case for finite abelian groups.

Prediction (refinement of Snevily's conjecture): a 4x4 subsquare of Cayley(G)
has no transversal iff its row set and column set are translates of a common
CYCLIC order-4 subgroup of G.  (A non-cyclic order-4 subgroup, i.e. Z_2 x Z_2,
must NOT be an obstruction, because the Cayley table of Z_2 x Z_2 does have a
transversal by the Hall-Paige condition.)

Usage: python experiments/src/abelian_k4_check.py [--maxorder 12]
"""

from __future__ import annotations

import argparse
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from abelian_scan import abelian_groups, count_transversals, group_add  # noqa: E402


def translate(S, c, factors):
    """{x - c : x in S}  (the translate of S by -c)."""
    neg = tuple((-v) % m for v, m in zip(c, factors))
    return frozenset(group_add(x, neg, factors) for x in S)


def cyclic_order4_subgroups(G, factors):
    """All subgroups of G isomorphic to Z_4."""
    zero = tuple(0 for _ in factors)
    out = []
    for g in G:
        if g == zero:
            continue
        g2 = group_add(g, g, factors)
        g3 = group_add(g2, g, factors)
        if g3 == g:            # order divides 3
            continue
        if g2 == zero:         # order 2
            continue
        if group_add(g3, g, factors) != zero:   # order > 4
            continue
        H = frozenset([zero, g, g2, g3])
        if H not in out:
            out.append(H)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--maxorder", type=int, default=12)
    args = ap.parse_args()

    total = 0
    unexplained = 0
    for factors, order in abelian_groups(args.maxorder):
        G = list(itertools.product(*[range(d) for d in factors]))
        k = 4
        if k > order:
            continue
        subs4 = cyclic_order4_subgroups(G, factors)
        fails = 0
        bad = []
        for A in itertools.combinations(G, k):
            for B in itertools.combinations(G, k):
                if count_transversals(A, B, factors) == 0:
                    fails += 1
                    fa, fb = frozenset(A), frozenset(B)
                    ok = False
                    for H in subs4:
                        if any(translate(fa, a0, factors) == H for a0 in fa) and \
                           any(translate(fb, b0, factors) == H for b0 in fb):
                            ok = True
                            break
                    if not ok:
                        bad.append((list(A), list(B)))
        total += fails
        unexplained += len(bad)
        print(f"  Z_{factors} (order {order}) k=4: transversal-free pairs = {fails:5d} "
              f"| explained by cyclic order-4 coset obstruction: {len(bad) == 0}", flush=True)
        for row in bad[:3]:
            print("        UNEXPLAINED:", row)
    print()
    print(f"total transversal-free 4x4 pairs: {total}")
    print(f"pairs NOT explained by the cyclic order-4 coset obstruction: {unexplained}")


if __name__ == "__main__":
    main()
