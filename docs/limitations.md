# Limitations — what is NOT proved

This file exists so that no reader can mistake the scope of the result. It is
deliberately blunt.

## Not proved

1. **Snevily's even-order conjecture is not solved.** The cyclic case remains open
   in general; this project proves two small cases (orders $2$ and $3$) and
   verifies a finite range computationally.
2. **The odd-order case in general is not proved.** "Every odd-order subsquare of
   $\mathrm{Cay}(\mathbb{Z}_n)$ has a Latin transversal" is *not* established. It is
   proved for order $3$ (Theorem T1, and only for $3$ — order $5$ and above are open),
   and verified computationally for all even $n\le40$ with $k\le2$, all even $n\le38$ with $k=3$, all even $n\le16$ with $k=4$, all even $n\le12$ with $k\in\{5,6\}$.
3. **Lemma L5 (the involution criterion) is open.** It is stated as the missing step,
   not as a result. If it were proved, the odd-order case would follow for all
   subsquare sizes;
   nothing in this repository proves it.
4. **Even orders $k\ge4$ are not classified.** The conjectured classification (the only
   obstruction is a translate of the subgroup of order $k$, which requires $k\mid n$) is
   supported by computation but not proved, even for $k=4$.
5. **Non-cyclic abelian groups are not treated**, except that Theorem T1 holds for
   *all* finite abelian groups at order $3$. The general non-cyclic case has the extra
   Akbari–Alipour obstruction and is the content of Müyesser–Pokrovskiy's Conjecture 7.1.
6. **The rainbow-matching route is not carried out.** The paper's §5.3 identifies the
   periodic configuration a proof would have to exclude, but the rainbow-matching
   criterion it would need was not verified against a primary source and is therefore
   *not* used in any proof here.

## Verification status

7. **No formal verification.** No proof assistant (Lean, Coq, Isabelle) was available
   in the environment. The three hand proofs are therefore "checked by reading", not
   machine-checked. They were cross-checked against exhaustive enumeration for small
   parameters, which is corroboration, not verification.
8. **The manuscript has not been typeset.** No LaTeX distribution was available;
   `paper/main.tex` is source only and has been reviewed by eye.

## Computations: what they do and do not establish

9. The scripts in `experiments/src/` enumerate finite instances. A successful run
   establishes only that the enumerated instances behave as reported. It does **not**
   establish any theorem about infinitely many objects. In particular, the
   machine-verified range is *evidence* for the involution criterion, not a proof
   of it.
10. The computations are exhaustive over the stated ranges, but the ranges are small;
    the conjecture holds for *all* $n$ and $k$, and no extrapolation is claimed.

## Novelty caveats

11. The novelty audit (`docs/novelty_audit.md`) is based on targeted searches, not on
    an exhaustive review of all literature. The $3\times3$ result is elementary
    enough that it may well have been observed before without being written down; no
    priority is claimed.
12. Unrefereed 2026 "AI proof" claims of unrelated theorems were located during the
    search; none of them bears on this problem, and none is treated as a result.

## Reviewer objections that remain unresolved

See `docs/adversarial_reviews.md` for the full list and the status of each objection.
