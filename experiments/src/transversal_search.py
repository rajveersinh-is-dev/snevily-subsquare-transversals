"""Fast backtracking enumeration of Latin transversals in subsquares of
Cayley tables (cyclic Z_n and elementary abelian 2-groups).

A transversal of A x B (rows A, columns B, symbol at (a,b) = op(a,b)) is a
bijection phi: A -> B such that the values op(a, phi(a)) are pairwise distinct.

Backtracking with symmetry breaking:
  - rows are processed in a fixed order,
  - for each row we try columns in increasing order,
  - we count all solutions.

Usage: python experiments/src/transversal_search.py --mode cyclic --nmax 16 --kmax 4
"""

from __future__ import annotations

import argparse
import itertools
from collections import Counter
from typing import Callable, Sequence


def count_transversals(A: Sequence[int], B: Sequence[int], op: Callable[[int, int], int]) -> int:
    k = len(A)
    used_cols: set[int] = set()
    used_syms: set[int] = set()
    total = 0

    def rec(i: int) -> None:
        nonlocal total
        if i == k:
            total += 1
            return
        a = A[i]
        for j, b in enumerate(B):
            if b in used_cols:
                continue
            s = op(a, b)
            if s in used_syms:
                continue
            used_cols.add(b)
            used_syms.add(s)
            rec(i + 1)
            used_cols.remove(b)
            used_syms.remove(s)

    rec(0)
    return total


def cyc_op(n: int):
    return lambda a, b: (a + b) % n


def scan_cyclic(n: int, kmax: int) -> dict[int, Counter]:
    out = {}
    op = cyc_op(n)
    for k in range(1, kmax + 1):
        if k > n:
            continue
        parity = Counter()
        fails = 0
        subs = list(itertools.combinations(range(n), k))
        for A in subs:
            for B in subs:
                c = count_transversals(A, B, op)
                parity[c % 2] += 1
                if c == 0:
                    fails += 1
        out[k] = parity
        print(f"  Z_{n:2d} k={k}: no-transversal pairs={fails:5d} | "
              f"odd count={parity[1]:7d}  even count={parity[0]:7d}")
    return out


def scan_elem2(d: int, kmax: int):
    G = list(range(1 << d))
    op = lambda a, b: a ^ b
    for k in range(1, kmax + 1):
        if k > len(G):
            continue
        parity = Counter()
        fails = 0
        examples = []
        for A in itertools.combinations(G, k):
            for B in itertools.combinations(G, k):
                c = count_transversals(A, B, op)
                parity[c % 2] += 1
                if c == 0:
                    fails += 1
                    if len(examples) < 4:
                        examples.append((list(A), list(B)))
        print(f"  (Z_2)^{d} k={k}: no-transversal pairs={fails:5d} | "
              f"odd count={parity[1]:7d}  even count={parity[0]:7d}")
        for A, B in examples[:3]:
            print(f"        no-transversal example: A={A} B={B}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["cyclic", "elem2"], default="cyclic")
    ap.add_argument("--nmax", type=int, default=16)
    ap.add_argument("--kmax", type=int, default=4)
    ap.add_argument("--dmax", type=int, default=3)
    args = ap.parse_args()

    if args.mode == "cyclic":
        print("=== cyclic groups Z_n (n even) ===")
        for n in range(2, args.nmax + 1):
            if n % 2 == 0:
                scan_cyclic(n, args.kmax)
    else:
        print("=== elementary abelian 2-groups ===")
        for d in range(1, args.dmax + 1):
            scan_elem2(d, args.kmax)


if __name__ == "__main__":
    main()
