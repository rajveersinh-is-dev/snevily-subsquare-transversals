"""Regression tests for the verification scripts.

These are FAST (small ranges) and assert the structural facts that the project's
write-ups rely on.  They test the SOFTWARE, not the mathematics: a passing run says
nothing about any theorem on an infinite family.

Run:  python experiments/tests/test_all.py
"""

from __future__ import annotations

import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "src")
sys.path.insert(0, SRC)

from verify_conjecture import (  # noqa: E402
    count_transversals,
    is_even_coset_pair,
    is_periodic,
    subgroups_even_order,
)
from transversal_search import count_transversals as count_transversals2  # noqa: E402


def even_subgroups(n: int):
    return subgroups_even_order(n)


def test_count_transversals_agrees_between_implementations():
    """The two independent implementations must agree."""
    for n in range(2, 9):
        for k in range(1, min(n, 4) + 1):
            for A in itertools.combinations(range(n), k):
                for B in itertools.combinations(range(n), k):
                    c1 = count_transversals(A, B, n)
                    c2 = count_transversals2(A, B, lambda a, b, _n=n: (a + b) % _n)
                    assert c1 == c2, (n, k, A, B, c1, c2)


def test_cyclic_conjecture_small():
    """Snevily's cyclic conjecture for even n <= 12, k <= 3."""
    for n in range(2, 13):
        if n % 2:
            continue
        t = n // 2
        for k in range(1, min(n, 3) + 1):
            for A in itertools.combinations(range(n), k):
                for B in itertools.combinations(range(n), k):
                    has = count_transversals(A, B, n) > 0
                    if not has:
                        # obstruction must be a translate of an even-order subgroup
                        assert is_even_coset_pair(frozenset(A), frozenset(B), n), (n, k, A, B)
                        # and both sets are invariant under the involution
                        assert frozenset((x + t) % n for x in A) == frozenset(A)
                        assert frozenset((x + t) % n for x in B) == frozenset(B)
                        # and both are periodic
                        assert is_periodic(frozenset(A), n)
                        assert is_periodic(frozenset(B), n)


def test_odd_order_always_has_transversal():
    """Odd k never yields a transversal-free subsquare (small range)."""
    for n in range(2, 13):
        if n % 2:
            continue
        for k in (1, 3):
            for A in itertools.combinations(range(n), k):
                for B in itertools.combinations(range(n), k):
                    assert count_transversals(A, B, n) > 0, (n, k, A, B)


def test_order_two_obstruction_count():
    """The number of transversal-free 2-subsquares is exactly (n/2)^2."""
    for n in range(2, 13, 2):
        cnt = 0
        for A in itertools.combinations(range(n), 2):
            for B in itertools.combinations(range(n), 2):
                if count_transversals(A, B, n) == 0:
                    cnt += 1
        assert cnt == (n // 2) ** 2, (n, cnt)


def test_order_three_always_has_transversal():
    """Theorem T1, checked for Z_n with n <= 14."""
    for n in range(2, 15):
        for A in itertools.combinations(range(n), 3):
            for B in itertools.combinations(range(n), 3):
                assert count_transversals(A, B, n) > 0, (n, A, B)


def test_caesar_obstruction_has_no_transversal():
    """A translate of the order-2 subgroup really is an obstruction."""
    for n in range(2, 13, 2):
        t = n // 2
        H = {0, t}
        for a in range(n):
            for b in range(n):
                A = frozenset((a + h) % n for h in H)
                B = frozenset((b + h) % n for h in H)
                assert count_transversals(sorted(A), sorted(B), n) == 0, (n, a, b)


def test_hall_type_lemma_prime_modulus():
    """Lemma L3 (paper, Lem. 4.3) holds for prime n.

    For A,B in Z_n, |A|=|B|=k, X' subset A with |X'|=s and any set F of s-1
    symbols, the cells of A x B whose symbol lies outside F contain a matching
    saturating X'.
    """
    for n in (2, 3, 5, 7, 11):
        for k in range(1, min(n, 3) + 1):
            for A in itertools.combinations(range(n), k):
                for B in itertools.combinations(range(n), k):
                    AB = sorted({(a + b) % n for a in A for b in B})
                    for Xp in itertools.combinations(A, min(k, 2)):
                        s = len(Xp)
                        if s < 1:
                            continue
                        for F in itertools.combinations(AB, s - 1):
                            F = set(F)
                            # bipartite graph: Xp x B, edge if a+b not in F
                            adj = {a: [b for b in B if (a + b) % n not in F] for a in Xp}
                            assert _has_matching_saturating(Xp, adj, n), (n, k, A, B, Xp, F)


def _has_matching_saturating(rows, adj, n):
    """Backtracking search for a matching saturating `rows`."""
    used = set()

    def rec(i):
        if i == len(rows):
            return True
        a = rows[i]
        for b in adj[a]:
            if b in used:
                continue
            used.add(b)
            if rec(i + 1):
                return True
            used.remove(b)
        return False

    return rec(0)


def test_hall_type_lemma_counterexample_composite():
    """The composite-modulus version of Lemma L3 is FALSE.

    Z_4, A = B = {0,1,2}, X' = A (s = 3), F = {0,2} (|F| = s-1): rows 0 and 2
    each have only column 1 available, so no matching saturates X'.
    """
    n, A, B = 4, (0, 1, 2), (0, 1, 2)
    F = {0, 2}
    adj = {a: [b for b in B if (a + b) % n not in F] for a in A}
    assert not _has_matching_saturating(A, adj, n)


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except AssertionError as exc:
            failed += 1
            print(f"FAIL  {t.__name__}: {exc}")
    print()
    print(f"{len(tests) - failed}/{len(tests)} tests passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
