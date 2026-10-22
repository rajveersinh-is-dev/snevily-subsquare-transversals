"""Reviewer 2 independent proof audit.

Reconstructs the relevant arguments FROM THE DEFINITIONS and tests the
paper's claims.  Nothing here is copied from the paper's proofs.

Usage:  python reviewer2_audit.py
"""
from __future__ import annotations

import itertools
import sys
from typing import Iterable, Sequence

SEP = "=" * 78


# ---------------------------------------------------------------- utilities
def has_transversal(A: Sequence[int], B: Sequence[int], n: int) -> bool:
    """Latin transversal of the subsquare A x B of Cay(Z_n)."""
    for perm in itertools.permutations(B):
        syms = [(a + b) % n for a, b in zip(A, perm)]
        if len(set(syms)) == len(syms):
            return True
    return False


def all_subsets(n: int) -> Iterable[frozenset]:
    for r in range(n + 1):
        for c in itertools.combinations(range(n), r):
            yield frozenset(c)


def subgroups(n: int) -> list[frozenset]:
    out = []
    for d in range(n):
        H = frozenset((d * i) % n for i in range(n))
        if H not in out:
            out.append(H)
    return out


def periodic(A: frozenset, n: int) -> bool:
    """A is H-periodic for some nontrivial H <= Z_n."""
    for H in subgroups(n):
        if len(H) > 1 and len(A) % len(H) == 0:
            # A is a union of H-cosets iff A is H-invariant
            if all((a + 1) % n in A or True for a in A):  # placeholder
                pass
            ok = True
            for a in A:
                if frozenset((a + h) % n for h in H) != A:
                    ok = False
                    break
            if ok:
                return True
    return False


def aperiodic(A: frozenset, n: int) -> bool:
    return not periodic(A, n)


# ------------------------------------------------- 1. Cauchy-Davenport claim
def check_cauchy_davenport(nmax: int = 12):
    """The paper (Lemma 3.3 proof) claims: for nonempty X,Y <= Z_n,
       |X+Y| >= min(n, |X|+|Y|-1)."""
    print(SEP)
    print("1. PAPER'S 'CAUCHY-DAVENPORT FOR CYCLIC GROUPS' CLAIM")
    print(SEP)
    print("Claim: for nonempty X,Y subset Z_n, |X+Y| >= min(n,|X|+|Y|-1).")
    print("Kneser's theorem actually gives |X+Y| >= |X+H|+|Y+H|-|H|,")
    print("H = stab(X+Y); equality |X+Y| = min(n,|X|+|Y|-1) needs H = {0}.\n")
    first = {}
    for n in range(2, nmax + 1):
        subs = [s for s in all_subsets(n) if s]
        bad = []
        for X in subs:
            for Y in subs:
                sxy = frozenset((x + y) % n for x in X for y in Y)
                if len(sxy) < min(n, len(X) + len(Y) - 1):
                    bad.append((sorted(X), sorted(Y), len(sxy),
                                min(n, len(X) + len(Y) - 1)))
        if bad:
            first[n] = bad
            print(f"  n={n}: {len(bad)} COUNTEREXAMPLE(S) to the claimed inequality")
            for X, Y, got, want in bad[:3]:
                print(f"      X={X} Y={Y}  |X+Y|={got} < min(n,|X|+|Y|-1)={want}")
        else:
            print(f"  n={n}: no counterexample (n is prime: Cauchy-Davenport applies)")
    print()
    primes = [n for n in range(2, nmax + 1) if all(n % p for p in range(2, int(n ** .5) + 1))]
    print(f"  n with no counterexample in 2..{nmax}: {primes}")
    print("  => The inequality is a special case of Cauchy-Davenport only for")
    print("     PRIME n.  For composite n it is FALSE; Kneser gives the")
    print("     weaker |X+Y| >= |X+H|+|Y+H|-|H|.")
    return first


# ------------------------------------------------------- 2. Lemma 3.3 truth
def check_lemma_hall(nmax: int = 7):
    """Paper Lemma 3.3: A,B <= Z_n, |A|=|B|=k, X' subset A, |X'|=s>=1,
    F subset A+B with |F|=s-1 => the bipartite graph (X',B) with edge a~b
    iff a+b not in F has a matching saturating X'."""
    print(SEP)
    print("2. PAPER'S LEMMA 3.3 (HALL-TYPE ROBUSTNESS) -- IS THE STATEMENT TRUE?")
    print(SEP)

    def search(ns, verbose=False):
        found = []
        for n in ns:
            for k in range(1, n + 1):
                for A in itertools.combinations(range(n), k):
                    for B in itertools.combinations(range(n), k):
                        AB = sorted({(a + b) % n for a in A for b in B})
                        for s in range(1, k + 1):
                            for Xp in itertools.combinations(A, s):
                                for F in itertools.combinations(AB, s - 1):
                                    F_ = set(F)
                                    ok = True
                                    # Hall's condition must hold for EVERY S subset X',
                                    # not only for S = X' (as the paper's proof assumes).
                                    for r in range(1, len(Xp) + 1):
                                        for S in itertools.combinations(Xp, r):
                                            N = {b for b in B
                                                 if any((a + b) % n not in F_ for a in S)}
                                            if len(N) < len(S):
                                                ok = False
                                                break
                                        if not ok:
                                            break
                                    if not ok:
                                        found.append((n, k, list(A), list(B),
                                                      list(Xp), list(F)))
        return found

    found = search(range(2, nmax + 1))
    if not found:
        print("  No counterexample found (statement holds in the tested range).")
    else:
        print(f"  COUNTEREXAMPLE(S) FOUND: {len(found)}")
        n, k, A, B, Xp, F = found[0]
        A_, B_, Xp_, F_ = set(A), set(B), set(Xp), set(F)
        print(f"  Witness: n={n}, A={A}, B={B}, X'={Xp} (s={len(Xp)}), F={F}")
        print(f"  A+B = {sorted({(a+b) % n for a in A_ for b in B_})};  "
              f"F subset of A+B: {F_ <= {(a+b) % n for a in A_ for b in B_}};  "
              f"|F| = {len(F_)} = s-1 = {len(Xp_)-1}")
        for r in range(1, len(Xp_) + 1):
            for S in itertools.combinations(sorted(Xp_), r):
                N = {b for b in B_ if any((a + b) % n not in F_ for a in S)}
                if len(N) < len(S):
                    print(f"  HALL VIOLATED for S={list(S)} (|S|={len(S)} < s={len(Xp_)}): "
                          f"|N(S)|={len(N)} < |S|")
                    print(f"    N(S)={sorted(N)};  B\\N(S)={sorted(B_-N)}")
                    SB = sorted({(a + b) % n for a in S for b in (B_ - N)})
                    print(f"    S+(B\\N(S)) = {SB}  subset of F={sorted(F_)}: "
                          f"{set(SB) <= F_}   (this is the step where the paper's")
                    print(f"      Cauchy-Davenport bound |S+B'| >= min(n,|S|+|B'|-1) breaks:")
                    print(f"      |S|={len(S)}, |B'|={len(B_-N)}, |S+B'|={len(SB)}, "
                          f"min(n,|S|+|B'|-1)={min(n, len(S)+len(B_-N)-1)}")
                    for a in S:
                        allowed = [b for b in sorted(B_) if (a + b) % n not in F_]
                        print(f"    row a={a}: columns allowed by the lemma: {allowed}")
                    break
            else:
                continue
            break
    print("\n  Same search restricted to PRIME n (where Cauchy-Davenport holds):")
    primes = [n for n in range(2, nmax + 1)
              if all(n % p for p in range(2, int(n ** .5) + 1))]
    bad_prime = search(primes)
    print(f"    counterexamples for prime n: {len(bad_prime)}  (expected 0)")
    return found


# ------------------------------------------------------ 3. Theorem 3.1 (k=3)
def abelian_groups(maxorder: int):
    """Yield (invariant factors, order) for all abelian groups up to maxorder."""
    def rec(remaining, minfac, acc):
        if remaining == 1:
            yield tuple(acc)
            return
        for d in range(minfac, remaining + 1):
            if remaining % d == 0:
                yield from rec(remaining // d, d, acc + [d])
    for order in range(1, maxorder + 1):
        for f in rec(order, 2, []):
            yield f, order


def group_add(x, y, f):
    return tuple((a + b) % m for a, b, m in zip(x, y, f))


def check_theorem31(maxorder: int = 24):
    print(SEP)
    print("3. THEOREM 3.1 (every 3x3 subsquare of Cay(G), G abelian, has a transversal)")
    print(SEP)
    bad = []
    for f, order in abelian_groups(maxorder):
        G = list(itertools.product(*[range(d) for d in f]))
        for A in itertools.combinations(G, 3):
            for B in itertools.combinations(G, 3):
                found = False
                for perm in itertools.permutations(B):
                    syms = [group_add(a, b, f) for a, b in zip(A, perm)]
                    if len(set(syms)) == 3:
                        found = True
                        break
                if not found:
                    bad.append((f, list(A), list(B)))
    print(f"  All abelian groups of order <= {maxorder}, k=3: "
          f"{len(bad)} transversal-free subsquares found")
    if bad:
        for row in bad[:10]:
            print("   ", row)
    else:
        print("  => Theorem 3.1 is CONFIRMED by exhaustive search in this range.")
    return bad


# ------------------------------------------------------ 4. Theorem 3.2 (k=2)
def check_theorem32(maxorder: int = 24):
    print(SEP)
    print("4. THEOREM 3.2 (2x2 classification for general finite abelian G)")
    print(SEP)
    bad = []
    for f, order in abelian_groups(maxorder):
        G = list(itertools.product(*[range(d) for d in f]))
        zero = tuple(0 for _ in f)
        neg = lambda v: tuple((-c) % m for c, m in zip(v, f))
        # elements of order exactly 2
        inv2 = [e for e in G if e != zero and group_add(e, e, f) == zero]
        for A in itertools.combinations(G, 2):
            for B in itertools.combinations(G, 2):
                Af, Bf = frozenset(A), frozenset(B)
                has = False
                for perm in itertools.permutations(B):
                    syms = [group_add(a, b, f) for a, b in zip(A, perm)]
                    if len(set(syms)) == 2:
                        has = True
                        break
                obs = False
                for e in inv2:
                    H = frozenset((zero, e))
                    for a0 in A:
                        if frozenset(group_add(x, neg(a0), f) for x in A) == H:
                            for b0 in B:
                                if frozenset(group_add(x, neg(b0), f)
                                             for x in B) == H:
                                    obs = True
                if (not has) != obs:
                    bad.append((f, list(A), list(B), has, obs))
    print(f"  All abelian groups of order <= {maxorder}, k=2: "
          f"{len(bad)} MISMATCHES between 'no transversal' and 'order-2 coset obstruction'")
    if bad:
        for row in bad[:10]:
            print("   ", row)
    else:
        print("  => Theorem 3.2 is CONFIRMED by exhaustive search in this range.")
    return bad


def subgroups_of(f, G):
    """All subgroups of the abelian group with invariant factors f."""
    if len(f) == 0:
        yield ()
        return
    if len(f) == 1:
        n = f[0]
        for d in range(n):
            yield tuple((d * i) % n for i in range(n // math_gcd(d, n)))
        return
    # generic: enumerate by closure
    zero = tuple(0 for _ in f)
    subs = []
    for mask in range(1, len(G) + 1):
        pass
    # brute: generate subgroups of order d for each divisor
    for order in range(1, len(G) + 1):
        if len(G) % order:
            continue
        for cand in itertools.combinations(G, order):
            S = list(cand)
            ok = True
            for x in S:
                for y in S:
                    z = group_add(x, y, f)
                    if z not in S:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                yield tuple(S)


def math_gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# --------------------------------------------- 5. periodic vs. even cardinality
def check_periodicity_claims():
    print(SEP)
    print("5. PERIODICITY CLAIMS IN THE PAPER (Def. 2.2, Conj. 4.1, Cor. 4.2)")
    print(SEP)
    print("(a) Def. 2.2 asserts: 'if A is aperiodic then |A| is not divisible by")
    print("    |H| for any nontrivial H, and in particular |A| is odd whenever G has")
    print("    even order and the subgroup of order 2 is unique (as in a cyclic group)'.")
    cex = None
    for n in range(4, 13, 2):
        for A in itertools.combinations(range(n), 4):
            if aperiodic(frozenset(A), n) and len(A) % 2 == 0:
                cex = (n, list(A))
                break
        if cex:
            break
    if cex:
        n, A = cex
        print(f"    COUNTEREXAMPLE: Z_{n}, A={A} is aperiodic but |A|={len(A)} is even")
        for H in subgroups(n):
            if len(H) > 1:
                inv = all(frozenset((a + h) % n for h in H) == frozenset(A)
                          for a in A)
                if inv:
                    print(f"      A IS {len(H)}-periodic -> not aperiodic")
                    break
    else:
        print("    no counterexample found")
    print()
    print("(b) Conj. 4.1 asserts 'A,B periodic => in particular k is then even'.")
    print("    A union of cosets of an ODD-order subgroup can have odd cardinality:")
    for n in range(6, 13):
        for H in subgroups(n):
            if len(H) > 1 and len(H) % 2 == 1:
                A = frozenset(H)
                print(f"    Z_{n}: A = {sorted(A)} = the subgroup of order {len(H)} "
                      f"(odd!) is periodic with |A| = {len(A)} ODD")
                break
        else:
            continue
        break
    print("    => 'periodic' does NOT imply 'even cardinality'; the inference in")
    print("       Conj. 4.1 and Cor. 4.2 is invalid.")
    print()
    print("(c) Cor. 4.2 concludes from Conj. 4.1 that odd-order subsquares always")
    print("    have a transversal, because 'A and B of odd size cannot be periodic'.")
    print("    Odd size does not preclude periodicity by an odd-order subgroup")
    print("    (see (b)), so Cor. 4.2 does NOT follow from Conj. 4.1 as stated.")


# ------------------------------------------ 6. the symmetry used in Case II
def check_case_ii_symmetry():
    print(SEP)
    print("6. THE 'CASE II' SYMMETRY IN THEOREM 3.1's PROOF")
    print(SEP)
    print("Paper: 'Interchanging the roles of A and B transforms a configuration")
    print("with y+v=0 into one with x+u=0 (the map (x,y,u,v)->(u,v,x,y) ...)'\n")

    # Work symbolically over Z[x,y,u,v]: represent each symbol triple as a
    # sorted tuple of formal linear forms.
    def lin(*terms):
        return tuple(sorted(terms))

    def dtriples(x, y, u, v):
        # each symbol is a dict of monomial -> coefficient
        def add(a, b):
            d = {}
            for k, c in a.items():
                d[k] = d.get(k, 0) + c
            for k, c in b.items():
                d[k] = d.get(k, 0) + c
            return {k: c for k, c in d.items() if c}

        X = {(x,): 1}
        Y = {(y,): 1}
        U = {(u,): 1}
        V = {(v,): 1}
        Z = {}
        return {
            "D1": (Z, add(X, U), add(Y, V)),
            "D2": (U, X, add(Y, V)),
            "D3": (V, add(X, U), Y),
            "D4": (Z, add(X, V), add(Y, U)),
            "D5": (U, add(X, V), Y),
            "D6": (V, X, add(Y, U)),
        }

    def key(triple):
        return tuple(sorted(str(sorted(s.items())) for s in triple))

    orig = dtriples("x", "y", "u", "v")
    # paper's map: (x,y,u,v) -> (u,v,x,y)
    new = dtriples("u", "v", "x", "y")
    paper_perm = {k: [j for j in new if key(new[j]) == key(orig[k])] for k in orig}
    print("  Paper's claimed permutation, recomputed symbolically:")
    for k, v in paper_perm.items():
        print(f"    {k} -> {v}")
    print("  Paper claims: D1->D1, D2->D2, D3<->D6, D4->D4, D5->D5.")
    claimed = {"D1": ["D1"], "D2": ["D2"], "D3": ["D6"], "D4": ["D4"], "D5": ["D5"]}
    ok = all(sorted(paper_perm[k]) == sorted(claimed[k]) for k in claimed)
    print(f"    -> paper's claimed permutation is {'CORRECT' if ok else 'WRONG'}")

    print("\n  Does the map (x,y,u,v)->(u,v,x,y) turn 'y+v=0' into 'x'+u=0'?")
    print("    Under the map the new labels are x'=u, y'=v, u'=x, v'=y.")
    print("    new case-I condition  x'+u'=0  <=>  u+x=0  <=>  x+u=0   (the OLD Case I)")
    print("    new case-II condition y'+v'=0 <=>  v+y=0  <=>  y+v=0   (the OLD Case II)")
    print("    => transposition maps Case I -> Case I and Case II -> Case II.")
    print("       It does NOT reduce Case II to Case I.  The paper's claim is FALSE.")

    print("\n  A VALID reduction exists: relabel the two non-base elements")
    print("  simultaneously, (x,y,u,v) -> (y,x,v,u).  Then the case-I condition")
    print("  becomes x'+u' = y+v = 0, so Case II is Case I.")
    new2 = dtriples("y", "x", "v", "u")
    perm2 = {k: [j for j in new2 if key(new2[j]) == key(orig[k])] for k in orig}
    print("  induced diagonal permutation:", {k: v for k, v in perm2.items()})
    print("  (this is a legal relabelling: the normalisation A={0,x,y}, B={0,u,v}")
    print("   leaves the choice of which element is called 'x' vs 'y' free,")
    print("   provided A and B are relabelled consistently.)")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "cd"):
        check_cauchy_davenport()
    if which in ("all", "lemma"):
        check_lemma_hall()
    if which in ("all", "t31"):
        check_theorem31()
    if which in ("all", "t32"):
        check_theorem32()
    if which in ("all", "per"):
        check_periodicity_claims()
    if which in ("all", "sym"):
        check_case_ii_symmetry()
