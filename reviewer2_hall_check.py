"""Reviewer 2: independent check of Marshall Hall's diagonal criterion
(content of Wanless survey Theorem 6.5)."""
import itertools


def gadd(x, y, f):
    return tuple((a + b) % m for a, b, m in zip(x, y, f))


def rec(rem, mf, acc):
    if rem == 1:
        yield tuple(acc)
        return
    for d in range(mf, rem + 1):
        if rem % d == 0:
            yield from rec(rem // d, d, acc + [d])


bad = 0
checked = 0
for order in range(1, 9):
    for f in rec(order, 2, []):
        G = list(itertools.product(*[range(d) for d in f]))
        if not G:
            continue
        for combo in itertools.combinations_with_replacement(G, len(G)):
            tot = tuple(sum(c[i] for c in combo) for i in range(len(f)))
            if any(tot[i] % f[i] for i in range(len(f))):
                continue
            checked += 1
            want = sorted(combo)
            found = any(
                sorted(gadd(a, b, f) for a, b in zip(G, perm)) == want
                for perm in itertools.permutations(G))
            if not found:
                bad += 1
                if bad < 4:
                    print("COUNTEREXAMPLE", f, combo)
print("zero-sum symbol multisets checked:", checked,
      " without a diagonal:", bad)
