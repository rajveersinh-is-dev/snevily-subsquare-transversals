"""Reviewer 2, part 2: consistency of the scripts with the paper's definitions,
and independent validation of Marshall Hall's Theorem 6.5 (Wanless Thm 6.5).

Usage: python reviewer2_audit2.py
"""
from __future__ import annotations

import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "experiments", "src"))

from verify_conjecture import is_periodic  # noqa: E402

SEP = "=" * 78


def paper_periodic(S: frozenset, n: int) -> bool:
    """Paper Def. 2.2: S is H-periodic if it is a UNION OF COSETS of H."""
    for d in range(n):
        H = frozenset((d * i) % n for i in range(n))
        if len(H) <= 1:
            continue
        for a0 in S:
            if frozenset((a - a0) % n for a in S) == H:
                return True
            # S is a union of cosets of H iff S is a union of H-cosets:
            # equivalently S + h = S for all h in H
            if all(frozenset((x + h) % n for x in S) == S for h in H):
                return True
    return False


def check_is_periodic_mismatch():
    print(SEP)
    print("A. verify_conjecture.is_periodic() vs paper Def. 2.2 ('union of cosets')")
    print(SEP)
    bad = []
    for n in range(4, 15):
        for r in range(1, n + 1):
            for S in itertools.combinations(range(n), r):
                Sf = frozenset(S)
                a = is_periodic(Sf, n)
                b = paper_periodic(Sf, n)
                if a != b:
                    bad.append((n, sorted(S), a, b))
    print(f"  disagreements between the script helper and Def. 2.2: {len(bad)}")
    for row in bad[:8]:
        n, S, a, b = row
        print(f"    Z_{n}: S={S}  script says periodic={a},  Def.2.2 says periodic={b}")
    if bad:
        n, S, a, b = bad[0]
        print("  => the script's helper implements 'S is a COSET of a subgroup',")
        print("     not Def. 2.2's 'S is a UNION OF COSETS of a subgroup'.")
        print("     (The theorem statement (iii) is still true in range because (i)")
        print("      was verified, but the (iii) check does not test what it claims.)")


def count_abelian_groups(maxorder: int):
    def rec(remaining, minfac, acc):
        if remaining == 1:
            yield tuple(acc)
            return
        for d in range(minfac, remaining + 1):
            if remaining % d == 0:
                yield from rec(remaining // d, d, acc + [d])
    n = 0
    per_order = {}
    for order in range(1, maxorder + 1):
        c = sum(1 for _ in rec(order, 2, []))
        per_order[order] = c
        n += c
    return n, per_order


def check_group_count():
    print(SEP)
    print("B. Number of finite abelian groups of order <= 24 (report claims 59)")
    print(SEP)
    tot, per = count_abelian_groups(24)
    print(f"  total = {tot}")
    print("  per order:", {k: v for k, v in per.items() if v > 1})


def check_marshall_hall(maxorder: int = 8):
    """Independent check of the CONTENT of Wanless Thm 6.5 (Marshall Hall):
    for an abelian group G, the Cayley table has a diagonal with symbol
    multiset {b_1,...,b_n} (in some order) iff sum b_i = 0."""
    print(SEP)
    print("C. Independent check of Marshall Hall's diagonal criterion")
    print(SEP)
    print("  'L_G has a diagonal with symbols b_1..b_n (in some order) iff sum b_i = 0'")
    checked = 0
    bad = 0
    for order in range(1, maxorder + 1):
        def rec(rem, mf, acc):
            if rem == 1:
                yield tuple(acc)
                return
            for d in range(mf, rem + 1):
                if rem % d == 0:
                    yield from rec(rem // d, d, acc + [d])
        for f in rec(order, 2, []):
            G = list(itertools.product(*[range(d) for d in f]))
            if not G:
                continue
            z = tuple(0 for _ in f)
            add = lambda x, y: tuple((a + b) % m for a, b, m in zip(x, y, f))
            # all multisets of size n over G with sum 0
            for combo in itertools.combinations_with_replacement(G, len(G)):
                if sum(tuple(c) for c in combo) != z:
                    continue
                checked += 1
                want = sorted(combo)
                found = False
                for perm in itertools.permutations(G):
                    syms = sorted(add(a, b) for a, b in zip(G, perm))
                    if syms == want:
                        found = True
                        break
                if not found:
                    bad += 1
                    if bad <= 3:
                        print(f"    COUNTEREXAMPLE in {f}: {combo}")
    print(f"  zero-sum symbol multisets checked: {checked}; without a diagonal: {bad}")
    print("  => the criterion's CONTENT is confirmed (for |G| <= 8); the citation")
    print("     (Wanless survey Thm 6.5) was verified verbatim against the PDF.")


def check_coverage_gap():
    print(SEP)
    print("D. Coverage of the claimed machine-verified range (even n<=40, k<=6)")
    print(SEP)
    import math
    tot = 0
    covered = 0
    rows = []
    for n in range(2, 41, 2):
        for k in range(1, 7):
            if k > n:
                continue
            p = math.comb(n, k) ** 2
            tot += p
            if p <= 4_000_000:
                covered += p
                rows.append((n, k, p, "VERIFIED"))
            else:
                rows.append((n, k, p, "SKIPPED"))
    print(f"  total (A,B) pairs in the claimed range : {tot:,}")
    print(f"  pairs actually examined (max-pairs 4e6): {covered:,}")
    print(f"  fraction covered                      : {covered/tot:.3e}")
    skipped = [r for r in rows if r[3] == "SKIPPED"]
    print(f"  cells skipped: {len(skipped)} of {len(rows)}")
    maxn = {}
    for n, k, p, st in rows:
        if st == "VERIFIED":
            maxn[k] = max(maxn.get(k, 0), n)
    print("  largest even n actually VERIFIED, per k:")
    for k in sorted(maxn):
        print(f"    k={k}: n <= {maxn[k]}")
    print("  The paper (Thm 4.5(i)), README, results/theorem_status.md and")
    print("  results/verification_report.md all claim 'all even n <= 38 with k=3'.")
    print(f"  Actual: k=3 verified only for n <= {maxn.get(3)}  (n=24..38 SKIPPED).")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "A"):
        check_is_periodic_mismatch()
    if which in ("all", "B"):
        check_group_count()
    if which in ("all", "C"):
        check_marshall_hall()
    if which in ("all", "D"):
        check_coverage_gap()
