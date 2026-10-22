# Problem statement

## The conjecture under attack

**Snevily's even-order conjecture (cyclic case)** — Snevily (1999), Conjecture 1;
restated as Conjecture 1.3(2) in Müyesser–Pokrovskiy (2025):

> Let $G \cong \mathbb{Z}_{2k}$ be cyclic of even order, and let $A, B \subseteq G$
> with $|A| = |B| = n$. Then the subsquare $A \times B$ of the Cayley addition table
> of $G$ contains a Latin transversal **unless** there exist $g_1, g_2 \in G$ and an
> even-order cyclic subgroup $H \le G$ with
> $$g_1 + A = g_2 + B = H.$$

*Status at the time of this research (verified 22 Oct 2026):* **OPEN.** Wanless's survey
(2010, §10.9) records it as open; Müyesser–Pokrovskiy (2025, Invent. Math.) prove the
corresponding classification for abelian groups of *sufficiently large* order
(Theorem 1.4) and conjecture the same for all orders (their Conjecture 7.1), writing
that "it would be interesting to reprove them for all $n$ using different methods".
No published treatment of the small-order cases was found (see
`docs/novelty_audit.md`).

## Definitions used throughout

* **Cayley addition table** $\mathrm{Cay}(G)$ of a finite abelian group $G$: the
  $G \times G$ array with entry $g+h$ in row $g$, column $h$.
* **Subsquare** $A \times B$: the subarray on rows $A$, columns $B$, for
  $|A| = |B| = k$.
* **Latin transversal** of $A \times B$: a set of $k$ cells, one per row, one per
  column, with all symbols distinct. Equivalently, a bijection $\varphi : A \to B$ with
  $a \mapsto a + \varphi(a)$ injective.
* **Diagonal**: any bijection $A \to B$ (its symbols may repeat).
* **Periodicity**: $A \subseteq \mathbb{Z}_n$ is *$H$-periodic* if it is a union of
  cosets of $H \le \mathbb{Z}_n$; *aperiodic* if no nontrivial subgroup has this
  property.

## The precise gap addressed here

The obstruction in Snevily's conjecture has **even** order. Consequently the
conjecture implies:

> **(O)** Every subsquare of **odd** order of the Cayley addition table of a cyclic
> group of even order contains a Latin transversal.

(O) is *not* covered by Arsovski's theorem (that is about subsquares of *odd-order
groups*), and it is not covered by Müyesser–Pokrovskiy's large-order theorem, which
leaves $n < n_0$ untouched with an ineffective $n_0$.

## What this project establishes

| # | Statement | Status |
|---|---|---|
| T1 | Every $3\times3$ subsquare of $\mathrm{Cay}(G)$, $G$ any finite abelian group, has a Latin transversal | **Proved** (hand proof) |
| T2 | A $2\times2$ subsquare of $\mathrm{Cay}(G)$ has no transversal iff its row set and column set are translates of the same order-$2$ subgroup | **Proved** (hand proof) |
| L3 | For **prime** $n$: for $A,B\subseteq\mathbb{Z}_n$, $X'\subseteq A$, $|X'| = s \geq 1$, and any $s-1$ forbidden symbols, the cells of $A\times B$ with symbol outside the forbidden set contain a matching saturating $X'$ | **Proved** (from Cauchy–Davenport) for prime $n$; **false for composite $n$** (retracted after review) |
| T4 | Snevily's cyclic conjecture holds for all even n <= 40 with k <= 2; all even n <= 22 with k = 3; all even n <= 16 with k = 4; all even n <= 12 with k in {5,6} (13,779,371 pairs examined); every transversal-free subsquare in that range is invariant under the involution $n/2$ | **Machine-verified** |
| L5 | *Involution criterion*: if $\mathrm{Cay}(\mathbb{Z}_n)_{A,B}$ has no transversal then $A+t=A$ and $B+t=B$ with $t=n/2$ (equivalently: $A$ and $B$ are unions of cosets of the order-$2$ subgroup) | **Open** — the single missing statement; it would settle (O) |

See `results/theorem_status.md` for the authoritative status table and
`docs/proof_ledger.md` for the status of every lemma used.
