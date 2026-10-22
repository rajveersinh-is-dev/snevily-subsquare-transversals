"""Comprehensive verification for Snevily's even-order conjecture (cyclic case).

For every even n <= NMAX and every k <= KMAX, enumerate all pairs (A,B) with
|A| = |B| = k and check three things:

  (1) EXISTENCE: does A x B admit a Latin transversal?
  (2) CONJECTURE (Snevily 1999, cyclic case):
        A x B has NO transversal  <=>  A and B are translates of a common
        subgroup of Z_n of EVEN order.
  (3) STRUCTURAL LEMMA (candidate):
        A x B has NO transversal  =>  A + t = A and B + t = B,
        where t = n/2 is the unique element of order 2 of Z_n.

Usage: python experiments/src/verify_conjecture.py --nmax 40 --kmax 6
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from typing import Iterator, Sequence


def count_transversals(A: Sequence[int], B: Sequence[int], n: int) -> int:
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


def subgroups_even_order(n: int) -> list[frozenset[int]]:
    """All subgroups of Z_n of even order (as frozensets of residues)."""
    if n in _SUBGROUP_CACHE:
        return _SUBGROUP_CACHE[n]
    out, seen = [], set()
    for d in range(n):
        H = frozenset((d * i) % n for i in range(n))
        if len(H) % 2 == 0 and H not in seen:
            seen.add(H)
            out.append(H)
    _SUBGROUP_CACHE[n] = out
    return out


_SUBGROUP_CACHE: dict[int, list[frozenset[int]]] = {}


def is_even_coset_pair(A: frozenset[int], B: frozenset[int], n: int) -> bool:
    """A and B are translates of a common even-order subgroup of Z_n."""
    for H in subgroups_even_order(n):
        for a0 in A:
            if frozenset((x - a0) % n for x in A) == H:
                for b0 in B:
                    if frozenset((x - b0) % n for x in B) == H:
                        return True
    return False


def is_periodic(S: frozenset[int], n: int) -> bool:
    """S is a union of cosets of some nontrivial subgroup of Z_n.

    Definition (paper, Def. 2.2): A is H-periodic if A is a union of cosets of H.
    Equivalently S + h = S for every h in H.
    """
    for d in range(1, n):
        H = frozenset((d * i) % n for i in range(n))
        if len(H) < 2:
            continue
        # S must be a union of H-cosets: S + h = S for all h in H
        if all(frozenset((x + h) % n for x in S) == S for h in H):
            return True
    return False


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=40)
    ap.add_argument("--kmax", type=int, default=6)
    ap.add_argument("--json", type=str, default="")
    ap.add_argument("--max-pairs", type=int, default=4_000_000,
                    help="skip (n,k) whose number of (A,B) pairs exceeds this")
    args = ap.parse_args()

    report = []
    failures = []
    lemma_fail = []
    periodic_fail = []
    t = None
    total_pairs = 0
    skipped = 0
    for n in range(2, args.nmax + 1):
        if n % 2:
            continue
        t = n // 2
        for k in range(1, args.kmax + 1):
            if k > n:
                continue
            subs = list(itertools.combinations(range(n), k))
            if len(subs) ** 2 > args.max_pairs:
                skipped += 1
                print(f"  Z_{n:2d} k={k}: SKIPPED (would examine {len(subs) ** 2} pairs > "
                      f"--max-pairs={args.max_pairs})", flush=True)
                continue
            no_trans = 0
            for A in subs:
                for B in subs:
                    total_pairs += 1
                    c = count_transversals(A, B, n)
                    if c == 0:
                        no_trans += 1
                        fa, fb = frozenset(A), frozenset(B)
                        if not is_even_coset_pair(fa, fb, n):
                            failures.append((n, k, list(A), list(B)))
                        if frozenset((x + t) % n for x in fa) != fa or \
                           frozenset((x + t) % n for x in fb) != fb:
                            lemma_fail.append((n, k, list(A), list(B)))
                        if not (is_periodic(fa, n) and is_periodic(fb, n)):
                            periodic_fail.append((n, k, list(A), list(B)))
            row = {"n": n, "k": k, "pairs": len(subs) ** 2, "no_transversal": no_trans}
            report.append(row)
            print(f"  Z_{n:2d} k={k}: pairs={row['pairs']:8d} no_transversal={no_trans:5d} "
                  f"(coset-obstruction expected: {'yes' if no_trans else 'no'})", flush=True)

    print()
    print(f"cells skipped (above --max-pairs): {skipped}")
    if skipped:
        print("NOTE: the claimed range was NOT fully covered; see the 'SKIPPED' lines above.")
    print(f"pairs examined: {total_pairs}")
    print(f"violations of Snevily's cyclic conjecture: {len(failures)}")
    print(f"violations of the t-invariance structural lemma: {len(lemma_fail)}")
    print(f"violations of the periodicity criterion: {len(periodic_fail)}")
    for row in failures[:10]:
        print("   conjecture violation:", row)
    for row in lemma_fail[:10]:
        print("   lemma violation:", row)
    for row in periodic_fail[:10]:
        print("   periodicity violation:", row)

    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump({"report": report,
                       "conjecture_violations": failures,
                       "lemma_violations": lemma_fail,
                       "periodicity_violations": periodic_fail,
                       "pairs_examined": total_pairs}, fh, indent=2)
        print(f"wrote {args.json}")

    sys.exit(1 if (failures or lemma_fail or periodic_fail) else 0)


if __name__ == "__main__":
    main()
