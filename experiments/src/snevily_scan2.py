"""Larger scan: transversal-free subsquares of Cayley addition tables of
cyclic groups Z_n (n even) and of elementary abelian 2-groups (Z_2)^d.

Goal: test the odd-order case of Snevily's even conjecture:
  for odd k, EVERY k x k subsquare has a Latin transversal;
and, for even k, test whether every transversal-free subsquare is a pair of
translates of a common even-order subgroup (cyclic case) / the known
Akbari-Alipour exception (2-group case).

Also computes the number of transversals (parity) for odd-order subsquares.

Usage: python experiments/src/snevily_scan2.py [--nmax 24] [--kmax 5]
"""

from __future__ import annotations

import argparse
import itertools
from collections import Counter
from typing import Sequence


def has_transversal_count(A: Sequence[int], B: Sequence[int], op) -> int:
    """Number of bijections phi: A->B with a -> op(a, phi(a)) injective."""
    cnt = 0
    for perm in itertools.permutations(B):
        vals = [op(a, b) for a, b in zip(A, perm)]
        if len(set(vals)) == len(vals):
            cnt += 1
    return cnt


def scan_cyclic(n: int, kmax: int):
    op = lambda a, b: (a + b) % n
    for k in range(1, kmax + 1):
        if k > n:
            continue
        fails = 0
        parity = Counter()
        subs = list(itertools.combinations(range(n), k))
        for A in subs:
            for B in subs:
                c = has_transversal_count(A, B, op)
                if c == 0:
                    fails += 1
                parity[c % 2] += 1
        print(f"  Z_{n:2d} k={k}: failures={fails:5d}  "
              f"transversal-count parity: even={parity[0]:6d} odd={parity[1]:6d}")


def scan_elem2(d: int, kmax: int):
    """(Z_2)^d with XOR as the group operation."""
    G = list(range(1 << d))
    op = lambda a, b: a ^ b
    for k in range(1, kmax + 1):
        if k > len(G):
            continue
        fails = 0
        examples = []
        for A in itertools.combinations(G, k):
            for B in itertools.combinations(G, k):
                if has_transversal_count(A, B, op) == 0:
                    fails += 1
                    if len(examples) < 3:
                        examples.append((A, B))
        print(f"  (Z_2)^{d} k={k}: failures={fails:6d}")
        for A, B in examples[:2]:
            print(f"        e.g. A={list(A)} B={list(B)}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=24)
    ap.add_argument("--kmax", type=int, default=5)
    ap.add_argument("--dmax", type=int, default=4)
    args = ap.parse_args()

    print("=== cyclic groups Z_n (n even) ===")
    for n in range(2, args.nmax + 1):
        if n % 2 == 0:
            scan_cyclic(n, args.kmax)

    print()
    print("=== elementary abelian 2-groups ===")
    for d in range(1, args.dmax + 1):
        scan_elem2(d, args.kmax)


if __name__ == "__main__":
    main()
