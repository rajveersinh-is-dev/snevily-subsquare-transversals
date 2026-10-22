"""Test a generalisation of Marshall Hall's classical diagonal theorem to
SUBSQUARES of Cayley addition tables.

Marshall Hall's theorem (see Wanless, "Transversals in Latin squares: a
survey", Thm 6.5):
    Let G be a finite abelian group of order n with identity 0, and let
    b_1,...,b_n be a list of (not necessarily distinct) elements of G.
    Then the Cayley table of G has a diagonal whose symbols are
    b_1,...,b_n (in some order)  <=>  sum(b_i) = 0.

Candidate generalisation to a subsquare A x B (|A| = |B| = k):
    A x B has a diagonal with symbols c_1,...,c_k (in some order)
    <=>  sum(c_i) = sum(A) + sum(B)   (mod n),
for every list c_1,...,c_k of elements of A+B.

This script checks the candidate implication
    sum(c_i) == sum(A)+sum(B)  ==>  such a diagonal exists
exhaustively.

Usage: python experiments/src/hall_subsquare_test.py --nmax 8 --kmax 4
"""

from __future__ import annotations

import argparse
import itertools
from collections import Counter


def diagonals_with_symbols(A, B, n):
    """Yield the multiset of symbols of every diagonal of A x B."""
    for perm in itertools.permutations(B):
        yield tuple(sorted((a + b) % n for a, b in zip(A, perm)))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=8)
    ap.add_argument("--kmax", type=int, default=4)
    args = ap.parse_args()

    bad = []
    total = 0
    for n in range(2, args.nmax + 1):
        for k in range(1, args.kmax + 1):
            if k > n:
                continue
            for A in itertools.combinations(range(n), k):
                for B in itertools.combinations(range(n), k):
                    AB = sorted({(a + b) % n for a in A for b in B})
                    target = (sum(A) + sum(B)) % n
                    have = set(diagonals_with_symbols(A, B, n))
                    # all lists of length k from AB (with repetition)
                    for c in itertools.combinations_with_replacement(AB, k):
                        total += 1
                        if sum(c) % n != target:
                            continue
                        if tuple(sorted(c)) not in have:
                            bad.append((n, k, A, B, c))
            print(f"  Z_{n:2d} k={k}: checked")

    print()
    print(f"lists tested: {total}")
    print(f"counterexamples to the sum criterion: {len(bad)}")
    for n, k, A, B, c in bad[:20]:
        print(f"   n={n} k={k} A={list(A)} B={list(B)} c={list(c)} "
              f"(sum(A)+sum(B)={((sum(A) + sum(B)) % n)})")


if __name__ == "__main__":
    main()
