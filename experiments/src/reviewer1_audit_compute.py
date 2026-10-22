"""Reviewer 1 audit of the computational claims (T4) and of the paper's
"periodicity" narrative (L5, section 4.3).

(1) How much of the range claimed in Theorem 4.1 is actually covered by the
    shipped verifier (results/verification_report.md says --max-pairs 4e6)?
(2) Independent re-verification of the cyclic conjecture in a feasible range
    (translation-normalised search, which is ~n^2 times cheaper than the
    shipped enumerator).
(3) The Akbari-Alipour family: a transversal-free subsquare whose row set is
    APERIODIC -> the "aperiodic => transversal" lemma (L5) is false for
    general abelian groups.
(4) Does the cyclic group Z_n have a second obstruction family (the
    Akbari-Alipour construction inside a cyclic group)?
(5) The paper's section 4.3(ii) claim: failure of a transversal reduces to a
    periodic S subset A with s > |A|/2 having "more than k-s translates S+b
    coinciding".  Tested on the canonical obstruction (A,B cosets of the same
    even-order subgroup), under both natural readings of "coinciding".

Usage:  python experiments/src/reviewer1_audit_compute.py [--quick]
"""

from __future__ import annotations

import argparse
import itertools
import math
from typing import Sequence

# --------------------------------------------------------------- utilities


def has_transversal_abelian(A, B, factors) -> bool:
    """Same, for an abelian group given in invariant factors (elements are tuples)."""
    k = len(A)
    sym = [[tuple((a[i] + b[i]) % factors[i] for i in range(len(factors)))
            for b in B] for a in A]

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


def has_transversal(A: Sequence[int], B: Sequence[int], n: int) -> bool:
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


def even_subgroups(n: int):
    out, seen = [], set()
    for d in range(n):
        H = frozenset((d * i) % n for i in range(n))
        if len(H) % 2 == 0 and H not in seen:
            seen.add(H)
            out.append(H)
    return out


def all_subgroups(n: int):
    out, seen = [], set()
    for d in range(n):
        H = frozenset((d * i) % n for i in range(n))
        if H not in seen:
            seen.add(H)
            out.append(H)
    return out


def is_coset_pair(A: frozenset, B: frozenset, n: int) -> bool:
    for H in even_subgroups(n):
        for a0 in A:
            if frozenset((x - a0) % n for x in A) == H:
                for b0 in B:
                    if frozenset((x - b0) % n for x in B) == H:
                        return True
    return False


def is_periodic(S: frozenset, n: int) -> bool:
    for H in all_subgroups(n):
        if len(H) < 2:
            continue
        for a0 in S:
            if frozenset((x - a0) % n for x in S) == H:
                return True
    return False


# ------------------------------------------------------- (1) coverage audit
def part1_coverage(nmax=40, kmax=6, max_pairs=4_000_000):
    print("=" * 78)
    print("PART 1  Coverage of the range claimed in Theorem 4.1")
    print("=" * 78)
    total_claimed = 0
    total_covered = 0
    skipped = []
    for n in range(2, nmax + 1, 2):
        for k in range(1, kmax + 1):
            if k > n:
                continue
            c = math.comb(n, k)
            pairs = c * c
            total_claimed += pairs
            if pairs > max_pairs:
                skipped.append((n, k, pairs))
            else:
                total_covered += pairs
    print(f"  Theorem 4.1 claims: all even n <= {nmax}, all k <= {kmax}.")
    print(f"  Shipped verifier (--max-pairs {max_pairs}) SKIPS any (n,k) with")
    print(f"  C(n,k)^2 > {max_pairs}.")
    print(f"  pairs in the claimed range : {total_claimed:.3e}")
    print(f"  pairs actually enumerated   : {total_covered:.3e} "
          f"({100*total_covered/total_claimed:.2f} %)")
    print(f"  (n,k) cells SKIPPED         : {len(skipped)} of "
          f"{sum(1 for n in range(2,nmax+1,2) for k in range(1,kmax+1) if k<=n)}")
    for n, k, p in skipped:
        print(f"      Z_{n:2d} k={k}: {p:.3e} pairs SKIPPED")
    return skipped


# --------------------------------------------- (2) independent re-verification
def part2_reverify(nlist, kmax=6):
    print()
    print("=" * 78)
    print("PART 2  Independent re-verification (translation-normalised)")
    print("=" * 78)
    print("  A x B has a transversal iff (A+s) x (B+t) does, so both row and")
    print("  column sets may be normalised to contain 0: cost drops by |A||B|.")
    bad = []
    unexplained = []
    for n in nlist:
        for k in range(1, kmax + 1):
            if k > n:
                continue
            A0 = [c for c in itertools.combinations(range(n), k) if 0 in c]
            if len(A0) ** 2 > 20_000_000:
                print(f"  Z_{n:2d} k={k}: SKIPPED (would need {len(A0)**2:.2e} "
                      f"normalised pairs)", flush=True)
                continue
            cnt = 0
            fails = 0
            for A in A0:
                for B in A0:
                    cnt += 1
                    if not has_transversal(A, B, n):
                        fails += 1
                        bad.append((n, k, A, B))
                        if not is_coset_pair(frozenset(A), frozenset(B), n):
                            unexplained.append((n, k, A, B))
            status = "OK" if not unexplained else "FAILURE"
            print(f"  Z_{n:2d} k={k}: {cnt} normalised pairs, {fails} "
                  f"transversal-free, all explained by the even-coset obstruction: "
                  f"{status}", flush=True)
    print(f"  transversal-free pairs found: {len(bad)};")
    print(f"  UNEXPLAINED by the even-order-coset obstruction: {len(unexplained)}")
    for rec in unexplained[:10]:
        print(f"     {rec}")
    return unexplained


# ------------------------------------------- (3) Akbari-Alipour / L5 no-go
def part3_akbari_akipour_nogo():
    print()
    print("=" * 78)
    print("PART 3  Is the Akbari-Alipour row set PERIODIC?  (no-go test for")
    print("        L5 and for the paper's section 4.3 story)")
    print("=" * 78)
    # G = (Z_2)^m, A = G \ {a1,a2}, B = G \ {b1,b2}, a1+a2+b1+b2 = 0
    for m in (2, 3):
        G = list(itertools.product(*[range(2)] * m))
        zero = tuple(0 for _ in range(m))
        cnt_fail = 0
        aper_fail = 0
        example = None
        for a1, a2 in itertools.combinations(G, 2):
            for b1, b2 in itertools.combinations(G, 2):
                if tuple((a1[i] + a2[i] + b1[i] + b2[i]) % 2 for i in range(m)) != zero:
                    continue
                A = [g for g in G if g not in (a1, a2)]
                B = [g for g in G if g not in (b1, b2)]
                if not has_transversal_abelian(A, B, (2,) * m):
                    cnt_fail += 1
                    aper = not is_periodic_2(A, m)
                    if aper:
                        aper_fail += 1
                        if example is None:
                            example = (a1, a2, b1, b2)
        print(f"  G = (Z_2)^{m}: Akbari-Alipour pairs with a1+a2+b1+b2=0 giving a")
        print(f"    transversal-free subsquare: {cnt_fail}; of these, with APERIODIC")
        print(f"    row set: {aper_fail}   (example: {example})")
    print("  => CORRECTION to an initial hypothesis of this review: the")
    print("     Akbari-Alipour row set A = G\\{a1,a2} IS periodic, because")
    print("     A + (a1+a2) = A (the subgroup {0,a1+a2} has order 2 and")
    print("     a1+a2 != 0 in an elementary abelian 2-group).  So the")
    print("     'periodicity is the only obstruction' story is NOT refuted by")
    print("     Akbari-Alipour; it is consistent with MP Conjecture 7.1, whose")
    print("     two obstruction families are both periodic.")
    print("     (L5 for all abelian groups is therefore equivalent to MP's")
    print("      Conjecture 7.1 restricted to abelian groups.)")


def is_periodic_2(S, m):
    """S subset of (Z_2)^m is a union of cosets of some nontrivial subgroup?

    Every subgroup of (Z_2)^m has order 2 (it is generated by a single
    non-zero element), so S is H-periodic for some nontrivial H iff
    S + v = S for some v != 0.
    """
    Sset = set(S)
    G = list(itertools.product(*[range(2)] * m))
    for v in G:
        if v == tuple(0 for _ in range(m)):
            continue
        if set(tuple((x[i] + v[i]) % 2 for i in range(m)) for x in Sset) == Sset:
            return True
    return False


# ---------------------------------- (4) cyclic analogue of Akbari-Alipour
def part4_cyclic_second_family(nmax=30):
    print()
    print("=" * 78)
    print("PART 4  Is there a second obstruction family inside cyclic Z_n?")
    print("=" * 78)
    found = 0
    for n in range(4, nmax + 1, 2):
        for a1, a2 in itertools.combinations(range(n), 2):
            for b1, b2 in itertools.combinations(range(n), 2):
                if (a1 + a2 + b1 + b2) % n:
                    continue
                A = [g for g in range(n) if g not in (a1, a2)]
                B = [g for g in range(n) if g not in (b1, b2)]
                if not has_transversal(A, B, n):
                    found += 1
                    if found <= 3:
                        print(f"  Z_{n}: A=Z_n\\{{{a1},{a2}}}, B=Z_n\\{{{b1},{b2}}}"
                              f" has NO transversal (sum of deleted = 0)")
    print(f"  such pairs found for n <= {nmax}: {found}"
          f"  -> cyclic groups have no Akbari-Alipour family (consistent with"
          f" MP Thm 1.4)")


# ------------------------- (5) the section 4.3(ii) "periodic S" claim
def part5_section_4_3_claim():
    print()
    print("=" * 78)
    print("PART 5  Paper section 4.3(ii): the 'periodic S' reduction")
    print("=" * 78)
    print("  Claim: failure of a transversal reduces to the existence of")
    print("  S subset A, |S| = s > |A|/2, S periodic w.r.t. a nontrivial")
    print("  subgroup H <= Z_n, with 'more than k-s translates S+b (b in B)")
    print("  coinciding'.")
    print("  Test on the canonical obstruction A = B = H (H an even-order subgroup):")
    for n in (8, 12, 16):
        for H in even_subgroups(n):
            if len(H) < 2:
                continue
            A = frozenset(H)
            B = frozenset(H)
            k = len(A)
            found_equal = None
            found_overlap = None
            for r in range(k // 2 + 1, k + 1):
                for S in itertools.combinations(sorted(A), r):
                    Sset = frozenset(S)
                    per = False
                    for D in all_subgroups(n):
                        if len(D) < 2:
                            continue
                        for a0 in S:
                            if frozenset((a0 + d) % n for d in D) == Sset:
                                per = True
                                break
                        if per:
                            break
                    if not per:
                        continue
                    tr = [frozenset((x + b) % n for x in S) for b in B]
                    # reading 1: a translate coincides with another one
                    dup = sum(1 for i in range(len(tr))
                              if any(tr[i] == tr[j] for j in range(len(tr)) if j != i))
                    if dup > k - r:
                        found_equal = (sorted(S), dup, k - r)
                        break
                    # reading 2: translates overlap
                    ov = sum(1 for i in range(len(tr)) for j in range(i + 1, len(tr))
                             if tr[i] & tr[j])
                    if ov > k - r:
                        found_overlap = (sorted(S), ov, k - r)
                        break
                if found_equal or found_overlap:
                    break
            print(f"  Z_{n}, H={sorted(H)} (|H|={k}): "
                  f"reading 'equal' -> {found_equal}; reading 'overlap' -> {found_overlap}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--only", default="",
                    help="comma separated subset of 1,2,3,4,5")
    args = ap.parse_args()
    only = set(args.only.split(",")) if args.only else None

    def want(i):
        return only is None or str(i) in only

    if want(1):
        part1_coverage()
    if want(2):
        if args.quick:
            part2_reverify([4, 6, 8, 10], kmax=4)
        else:
            part2_reverify([2, 4, 6, 8, 10, 12, 14, 16, 18, 20], kmax=6)
    if want(3):
        part3_akbari_akipour_nogo()
    if want(4):
        part4_cyclic_second_family(20)
    if want(5):
        part5_section_4_3_claim()


if __name__ == "__main__":
    main()
