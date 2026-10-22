"""Test a candidate criterion for the existence of a Latin transversal in a
subsquare A x B of the Cayley addition table of Z_n.

Candidate criterion ("sum criterion"):
    A x B has a transversal  <=>  there is a k-element subset S of A+B with
    sum(S) == sum(A) + sum(B)   (mod n).

For the FULL table (A = B = Z_n) this reduces to Marshall Hall's classical
necessary-and-sufficient condition for abelian group tables,
    2*sum(Z_n) == sum(Z_n)  <=>  sum(Z_n) == 0,
so it is the natural generalisation of Hall's theorem to subsquares.

This script compares, for every (A,B) with |A|=|B|=k in Z_n (n even):
    has_transversal(A,B)   vs   sum_criterion(A,B)
and reports any disagreement, together with counterexamples to the
"sum condition is sufficient" hypothesis.

Usage: python experiments/src/sum_criterion_test.py --nmax 12 --kmax 4
"""

from __future__ import annotations

import argparse
import itertools
from typing import Sequence


def has_transversal(A: Sequence[int], B: Sequence[int], n: int) -> bool:
    for perm in itertools.permutations(B):
        vals = [(a + b) % n for a, b in zip(A, perm)]
        if len(set(vals)) == len(vals):
            return True
    return False


def sum_criterion(A: Sequence[int], B: Sequence[int], n: int) -> bool:
    """Is there a k-subset S of A+B with sum(S) == sum(A)+sum(B) (mod n)?"""
    AB = sorted({(a + b) % n for a in A for b in B})
    k = len(A)
    target = (sum(A) + sum(B)) % n
    for S in itertools.combinations(AB, k):
        if sum(S) % n == target:
            return True
    return False


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=12)
    ap.add_argument("--kmax", type=int, default=4)
    args = ap.parse_args()

    disagreements = []
    total = 0
    for n in range(2, args.nmax + 1):
        if n % 2 != 0:
            continue
        for k in range(1, args.kmax + 1):
            if k > n:
                continue
            subs = list(itertools.combinations(range(n), k))
            bad = []
            for A in subs:
                for B in subs:
                    total += 1
                    t = has_transversal(A, B, n)
                    s = sum_criterion(A, B, n)
                    if t != s:
                        bad.append((A, B, t, s))
            disagreements.extend((n, k) + b for b in bad)
            print(f"  Z_{n:2d} k={k}: pairs={len(subs) ** 2:8d}  disagreements={len(bad):6d}")

    print()
    print(f"total pairs tested: {total}")
    print(f"total disagreements: {len(disagreements)}")
    for row in disagreements[:20]:
        n, k, A, B, t, s = row
        print(f"   n={n} k={k} A={list(A)} B={list(B)} transversal={t} sum_criterion={s}")


if __name__ == "__main__":
    main()
