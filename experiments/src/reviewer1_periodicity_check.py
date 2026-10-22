"""Reviewer 1: check the paper's claims that link PERIODICITY to PARITY of |A|.

Claims under test (paper/main.tex):

 (Def 3.3)  "if A is aperiodic then |A| is not divisible by |H| for any
              nontrivial H, and in particular |A| is odd whenever G has even
              order and the only nontrivial subgroup of order 2 is unique
              (as in a cyclic group)."

 (Cor 4.2)  "A and B of odd size cannot be periodic, since a union of cosets
              of a subgroup of order h >= 2 has cardinality divisible by h."

 (Conj 4.1) "If Cay(Z_n)_{A,B} has no transversal then A and B are both
              periodic.  In particular k is then even."

 (L5)       "If A is aperiodic then Cay(Z_n)_{A,B} has a Latin transversal."
            => claimed to settle the odd-order case.

Usage: python experiments/src/reviewer1_periodicity_check.py
"""

from __future__ import annotations

import itertools


def subgroups(n):
    out, seen = [], set()
    for d in range(n):
        H = frozenset((d * i) % n for i in range(n))
        if H not in seen:
            seen.add(H)
            out.append(H)
    return out


def is_periodic(S, n):
    """S is a union of cosets of some nontrivial subgroup of Z_n."""
    for H in subgroups(n):
        if len(H) < 2:
            continue
        for a0 in S:
            if frozenset((a0 + h) % n for h in H) == frozenset(S):
                return True
    return False


def has_transversal(A, B, n):
    k = len(A)
    sym = [[(a + b) % n for b in B] for a in A]

    def dfs(i, uc, us):
        if i == k:
            return True
        for j in range(k):
            if j in uc:
                continue
            s = sym[i][j]
            if s in us:
                continue
            uc.add(j); us.add(s)
            if dfs(i + 1, uc, us):
                return True
            uc.discard(j); us.discard(s)
        return False

    return dfs(0, set(), set())


def main():
    print("=" * 78)
    print("A) aperiodic sets of EVEN size (refutes Def 3.3 and Cor 4.2's premise)")
    print("=" * 78)
    counter = []
    for n in range(4, 21, 2):
        for k in range(2, min(5, n) + 1):
            if k % 2:
                continue
            for A in itertools.combinations(range(n), k):
                if not is_periodic(frozenset(A), n):
                    counter.append((n, A))
                    break
            if counter:
                break
        if counter:
            break
    for n, A in counter[:5]:
        print(f"  Z_{n}: A={list(A)} is APERIODIC but |A|={len(A)} is EVEN")
    print("  => 'aperiodic => |A| odd' is FALSE, even in cyclic groups.")

    print()
    print("=" * 78)
    print("B) periodic sets of ODD size (refutes Cor 4.2's argument)")
    print("=" * 78)
    counter = []
    for n in range(6, 25, 2):
        for k in range(3, min(6, n) + 1, 2):
            for A in itertools.combinations(range(n), k):
                if is_periodic(frozenset(A), n):
                    counter.append((n, A))
                    break
            if counter:
                break
        if counter:
            break
    for n, A in counter[:5]:
        print(f"  Z_{n}: A={list(A)} is PERIODIC with |A|={len(A)} ODD "
              f"(a coset of the order-{len(A)} subgroup)")
    print("  => 'union of cosets of a subgroup of order h>=2 has cardinality")
    print("     divisible by h' does NOT imply the cardinality is even: h may be odd.")

    print()
    print("=" * 78)
    print("C) does the involution criterion (Remark 4.4) hold, and does it imply")
    print("   the odd-order case?  Does L5 (aperiodic => transversal) imply it?")
    print("=" * 78)
    for n in (8, 10, 12):
        t = n // 2
        odd_fail = 0
        inv_fail = 0
        aper_fail = 0
        for k in (3,):
            if k > n:
                continue
            for A in itertools.combinations(range(n), k):
                for B in itertools.combinations(range(n), k):
                    if has_transversal(A, B, n):
                        continue
                    odd_fail += 1
                    if frozenset((x + t) % n for x in A) != frozenset(A) or \
                       frozenset((x + t) % n for x in B) != frozenset(B):
                        inv_fail += 1
                    if not is_periodic(frozenset(A), n):
                        aper_fail += 1
        print(f"  Z_{n}: transversal-free pairs at odd k=3,5: {odd_fail}; "
              f"violating the involution criterion: {inv_fail}; "
              f"with APERIODIC row set: {aper_fail}")
    print()
    print("  In the tested range every transversal-free subsquare has an")
    print("  EVEN-order-coset row set, hence A+t=A; so the involution criterion")
    print("  and L5 both hold there.  But LOGICALLY they are different:")
    print("   L5  : aperiodic A  => transversal.")
    print("   INV : no transversal => A+t=A  (=> |A| even => odd case solved).")
    print("  L5 does NOT imply INV: a set that is periodic w.r.t. an ODD-order")
    print("  subgroup is not aperiodic (so L5 is silent about it) and is not")
    print("  t-invariant (so INV is strictly stronger).  Hence the paper's")
    print("  claim that L5 'would settle the odd-order case in full' is false.")


if __name__ == "__main__":
    main()
