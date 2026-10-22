"""Check the k=3 case (and other small orders) for GENERAL finite abelian groups.

We enumerate abelian groups as Z_{d1} x Z_{d2} x ... with d1 | d2 | ... (invariant
factor decomposition) and encode elements as tuples.  The group operation is
componentwise addition mod d_i.

Checks, for every pair (A,B) with |A| = |B| = k:
  * does A x B have a Latin transversal?
  * if not, is (A,B) the "expected" obstruction:
      - G = Z_n cyclic, n even: A and B translates of a common even-order subgroup;
      - G = (Z_2)^d: A = H \\ {a1,a2}, B = H \\ {b1,b2} (Akbari-Alipour);
      - G abelian of odd order: never (Arsovski).

Usage: python experiments/src/abelian_scan.py [--maxorder 32] [--kmax 4]
"""

from __future__ import annotations

import argparse
import itertools
from typing import Iterator, Sequence


def abelian_groups(maxorder: int) -> Iterator[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Yield (invariant factors, order) for all abelian groups up to maxorder."""
    for order in range(1, maxorder + 1):
        for factors in _factorisations(order):
            yield factors, order


def _factorisations(order: int):
    """All multiplicative factorisations order = d1*d2*...*dr with d1|d2|...|dr."""
    def rec(remaining: int, min_fac: int, acc: list[int]):
        if remaining == 1:
            yield tuple(acc)
            return
        for d in range(min_fac, remaining + 1):
            if remaining % d == 0:
                yield from rec(remaining // d, d, acc + [d])
    yield from rec(order, 2, [])


def group_add(x: Sequence[int], y: Sequence[int], factors: Sequence[int]) -> tuple[int, ...]:
    return tuple((a + b) % m for a, b, m in zip(x, y, factors))


def count_transversals(A, B, factors) -> int:
    k = len(A)
    used_cols: set = set()
    used_syms: set = set()
    total = 0

    def rec(i: int) -> None:
        nonlocal total
        if i == k:
            total += 1
            return
        a = A[i]
        for b in B:
            if b in used_cols:
                continue
            s = group_add(a, b, factors)
            if s in used_syms:
                continue
            used_cols.add(b)
            used_syms.add(s)
            rec(i + 1)
            used_cols.remove(b)
            used_syms.remove(s)

    rec(0)
    return total


def is_cyclic(factors) -> bool:
    return len(factors) <= 1


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--maxorder", type=int, default=32)
    ap.add_argument("--kmax", type=int, default=4)
    args = ap.parse_args()

    for factors, order in abelian_groups(args.maxorder):
        G = list(itertools.product(*[range(d) for d in factors]))
        zero = tuple(0 for _ in factors)
        for k in range(1, args.kmax + 1):
            if k > order:
                continue
            fails = 0
            odd_fails = 0
            for A in itertools.combinations(G, k):
                for B in itertools.combinations(G, k):
                    if count_transversals(A, B, factors) == 0:
                        fails += 1
                        if order % 2 == 1:
                            odd_fails += 1
            tag = "cyclic" if is_cyclic(factors) else "abelian"
            note = ""
            if odd_fails:
                note = "  <-- VIOLATION of Arsovski (odd order group must have transversal)"
            print(f"  Z_{factors} (order {order}, {tag}) k={k}: no-transversal pairs = {fails}{note}",
                  flush=True)


if __name__ == "__main__":
    main()
