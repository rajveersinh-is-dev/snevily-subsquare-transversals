"""Independent checks run by Reviewer 3 (not part of the original project).

Part A: T1  -- every 3x3 subsquare of Cay(G), G abelian of order <= 24, has a transversal.
Part B: T2  -- 2x2 subsquare classification (rows/cols = cosets of the same order-2 subgroup).
Part C: T4  -- for even n <= 16, k <= 5: (i) Snevily's cyclic conjecture,
              (ii) involution criterion, (iii) periodicity of A and B, (iv) odd k -> transversal.
Part D: feasibility benchmark of experiments/src/verify_conjecture.py in the claimed range.

Usage: python experiments/src/reviewer_check.py
"""

from __future__ import annotations

import itertools
import time
from typing import Sequence


def has_transversal(A: Sequence[int], B: Sequence[int], add) -> bool:
    """True iff some bijection A->B gives pairwise distinct symbols."""
    for perm in itertools.permutations(B):
        syms = {add(a, b) for a, b in zip(A, perm)}
        if len(syms) == len(A):
            return True
    return False


# ---------------------------------------------------------------- Part A / B
def abelian_groups(maxorder: int):
    for order in range(1, maxorder + 1):
        for factors in _factorisations(order):
            yield factors, order


def _factorisations(order: int):
    def rec(remaining: int, min_fac: int, acc: list[int]):
        if remaining == 1:
            yield tuple(acc)
            return
        for d in range(min_fac, remaining + 1):
            if remaining % d == 0:
                yield from rec(remaining // d, d, acc + [d])
    yield from rec(order, 2, [])


def group_add(x, y, factors):
    return tuple((a + b) % m for a, b, m in zip(x, y, factors))


def part_a(maxorder=24):
    print("== Part A: T1 (3x3 subsquares, all abelian G of order <= %d) ==" % maxorder)
    bad = 0
    for factors, order in abelian_groups(maxorder):
        G = list(itertools.product(*[range(d) for d in factors]))
        add = lambda x, y, f=factors: group_add(x, y, f)
        for A in itertools.combinations(G, 3):
            for B in itertools.combinations(G, 3):
                if not has_transversal(A, B, add):
                    bad += 1
                    if bad < 5:
                        print("   NO TRANSVERSAL:", factors, A, B)
        print("   ok Z_{} (order {}): all 3x3 subsquares have transversals".format(factors, order))
    print("   T1 violations:", bad)
    return bad


def part_b(maxorder=24):
    print("== Part B: T2 (2x2 classification, all abelian G of order <= %d) ==" % maxorder)
    bad = 0
    for factors, order in abelian_groups(maxorder):
        G = list(itertools.product(*[range(d) for d in factors]))
        add = lambda x, y, f=factors: group_add(x, y, f)
        zero = tuple(0 for _ in factors)
        invol = [e for e in G if e != zero and group_add(e, e, factors) == zero]
        for A in itertools.combinations(G, 2):
            for B in itertools.combinations(G, 2):
                tr = has_transversal(A, B, add)
                # predicted: no transversal  <=>  A,B are translates of the same order-2 subgroup,
                # i.e. e := A[1]-A[0] is an involution and B[1]-B[0] == e.
                e = group_add(A[1], tuple(-a for a in A[0]), factors)
                f = group_add(B[1], tuple(-b for b in B[0]), factors)
                same_inv = (e != zero and group_add(e, e, factors) == zero and e == f)
                if tr == same_inv:
                    bad += 1
                    if bad < 5:
                        print("   MISMATCH:", factors, A, B, "transversal=", tr)
        print("   ok Z_{}".format(factors))
    print("   T2 violations:", bad)
    return bad


# ---------------------------------------------------------------- Part C
def subgroups_even_order(n: int):
    out, seen = [], set()
    for d in range(n):
        H = frozenset((d * i) % n for i in range(n))
        if len(H) % 2 == 0 and H not in seen:
            seen.add(H)
            out.append(H)
    return out


def is_even_coset_pair(A, B, n) -> bool:
    for H in subgroups_even_order(n):
        for a0 in A:
            if frozenset((x - a0) % n for x in A) == H:
                for b0 in B:
                    if frozenset((x - b0) % n for x in B) == H:
                        return True
    return False


def is_periodic(S, n) -> bool:
    """S is a union of cosets of a nontrivial subgroup of Z_n."""
    for d in range(1, n):
        H = frozenset((d * i) % n for i in range(n))
        if len(H) == n:
            continue
        # S is a union of H-cosets  <=>  S is closed under addition by each h in H
        if all(((s + h) % n) in S for s in S for h in H):
            return True
    return False


def part_c(nmax=16, kmax=5):
    print("== Part C: T4(i)-(iv) for even n <= {}, k <= {} ==".format(nmax, kmax))
    add = lambda a, b: (a + b) % n
    v1 = v2 = v3 = v4 = 0
    for n in range(2, nmax + 1):
        if n % 2:
            continue
        t = n // 2
        for k in range(1, kmax + 1):
            if k > n:
                continue
            subs = list(itertools.combinations(range(n), k))
            for A in subs:
                for B in subs:
                    tr = has_transversal(A, B, add)
                    if not tr:
                        if not is_even_coset_pair(frozenset(A), frozenset(B), n):
                            v1 += 1
                        if frozenset((x + t) % n for x in A) != frozenset(A) or \
                           frozenset((x + t) % n for x in B) != frozenset(B):
                            v2 += 1
                        if not is_periodic(frozenset(A), n) or not is_periodic(frozenset(B), n):
                            v3 += 1
                    if k % 2 == 1 and not tr:
                        v4 += 1
    print("   (i) Snevily-conjecture violations:", v1)
    print("   (ii) involution-criterion violations:", v2)
    print("   (iii) periodicity violations:", v3)
    print("   (iv) odd-k violations:", v4)
    return v1 + v2 + v3 + v4


# ---------------------------------------------------------------- Part D
def part_d():
    print("== Part D: throughput of the repo's verify_conjecture.py inner loop ==")
    def count_transversals(A, B, n):
        k = len(A)
        used_cols, used_syms = set(), set()
        total = 0

        def rec(i):
            nonlocal total
            if i == k:
                total += 1
                return
            a = A[i]
            for b in B:
                if b in used_cols:
                    continue
                s = (a + b) % n
                if s in used_syms:
                    continue
                used_cols.add(b)
                used_syms.add(s)
                rec(i + 1)
                used_cols.remove(b)
                used_syms.remove(s)
        rec(0)
        return total

    import math
    rate = None
    for n, k in [(12, 4), (12, 5), (14, 5), (16, 5)]:
        subs = list(itertools.combinations(range(n), k))
        t0 = time.time()
        cnt = 0
        for A in subs:
            for B in subs:
                count_transversals(A, B, n)
                cnt += 1
                if time.time() - t0 > 6:
                    break
            else:
                continue
            break
        dt = time.time() - t0
        r = cnt / dt
        rate = r if rate is None else min(rate, r)
        print("   n={:2d} k={}: {:7d} pairs in {:.2f}s -> {:8.0f} pairs/s (1 core)".format(n, k, cnt, dt, r))
    print("   conservative rate: {:.0f} pairs/s".format(rate))
    total_core_hours = 0.0
    for n in range(2, 41, 2):
        for k in range(1, 7):
            if k > n:
                continue
            pairs = math.comb(n, k) ** 2
            total_core_hours += pairs / rate / 3600
    print("   projected cost of the claimed run (n<=40, k<=6): {:.3g} core-hours".format(total_core_hours))
    print("   projected cost of the single cell n=40,k=6: {:.3g} core-hours".format(
        math.comb(40, 6) ** 2 / rate / 3600))


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
