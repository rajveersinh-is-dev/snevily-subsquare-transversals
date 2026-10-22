"""Reviewer 1: cross-check against DKSS (2001) Section 5, Examples 1-3.

DKSS, "Transversals of additive Latin squares", Israel J. Math. 126 (2001), 17-28,
Section 5 explicitly "attempt[s] to attack ... another conjecture of Snevily
[6, Conjecture 2]" (the EVEN-order cyclic case) and gives:

  Example 2 (k=2): "A = (a1,a2) can be a bad sequence in Z_n only if n is even
                    and a2 = a1 + n/2, in which case it is indeed a bad sequence."
  Example 3 (k=3): "A = (a1,a2,a3) is a bad sequence in Z_n if and only if n is
                    divisible by 3, and for some permutation (i,j,k) ... n/3 ..."

This script determines, by exhaustive computation, the exact set of "bad
sequences" (= sets A with NO Latin transversal in the subsquare A x A) of
length 2 and 3 in Z_n, and compares with the DKSS statements and with the
paper's T1/T2.

Usage: python experiments/src/reviewer1_dkss_crosscheck.py
"""

from __future__ import annotations

import itertools


def has_transversal(A, B, n) -> bool:
    k = len(A)
    sym = [[(a + b) % n for b in B] for a in A]

    def dfs(i, used_cols, used_syms):
        if i == k:
            return True
        for j in range(k):
            if j in used_cols:
                continue
            s = sym[i][j]
            if s in used_syms:
                continue
            used_cols.add(j)
            used_syms.add(s)
            if dfs(i + 1, used_cols, used_syms):
                return True
            used_cols.discard(j)
            used_syms.discard(s)
        return False

    return dfs(0, set(), set())


def main():
    print("=" * 78)
    print("Bad sequences (A x A has no transversal) in Z_n, lengths 2 and 3")
    print("=" * 78)
    for n in range(2, 25):
        for k in (2, 3):
            if k > n:
                continue
            bad = [A for A in itertools.combinations(range(n), k)
                   if not has_transversal(A, A, n)]
            # describe them
            desc = []
            for A in bad:
                diffs = sorted({(A[i] - A[0]) % n for i in range(k)})
                desc.append((A, diffs))
            tag = ""
            if k == 2 and bad:
                tag = "  [DKSS Ex.2 predicts: a2 = a1 + n/2]"
            if k == 3 and bad:
                tag = "  [DKSS Ex.3 predicts: coset of the order-3 subgroup]"
            print(f"  Z_{n:2d} k={k}: {len(bad):3d} bad sequences {desc[:4]}{tag}")
    print()
    print("Interpretation:")
    print("  * k=2: the bad sequences are exactly {a, a+n/2} for n even")
    print("    (n odd: none).  This is the paper's Theorem 3.2 in the cyclic case,")
    print("    already published in DKSS (2001), Example 2.")
    print("  * k=3: the list above shows whether any 3-set is bad at all; the")
    print("    paper's Theorem 3.1 (A x B, A != B allowed) predicts none.")


if __name__ == "__main__":
    main()
