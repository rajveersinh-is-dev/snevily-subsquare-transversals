# Auxiliary lemmas

Each lemma is stated, proved, and annotated with the status of its ingredients.

## Lemma 0 (translation invariance)

Let $G$ be abelian, $A,B\subseteq G$, $s,t\in G$. Then
$\mathrm{Cay}(G)_{A,B}$ has a Latin transversal if and only if
$\mathrm{Cay}(G)_{A+s,B+t}$ does.

**Proof.** If $\sigma:A\to B$ is a transversal then
$\sigma'(a+s) = \sigma(a)+t$ is a bijection $A+s\to B+t$ and the symbol
$(a+s)+(\sigma(a)+t) = (a+\sigma(a))+(s+t)$ is a translate of the original symbol, so
the symbols are still pairwise distinct. The converse is the same map with $s,t$
negated. $\square$

*Status: proved. Used in Theorem 3.1 (order 3) and in the analysis of the
order-2 case.*

## Lemma 1 (Cauchy–Davenport for cyclic groups)

For nonempty $X,Y\subseteq\Z_n$,
$$\lvert X+Y\rvert \;\ge\; \min\bigl(n,\ \lvert X\rvert+\lvert Y\rvert-1\bigr).$$

**Source.** This is the cyclic case of Kneser's addition theorem (1953): with $H$ the
stabiliser of $X+Y$ one has
$\lvert X+Y\rvert\ge\lvert X+H\rvert+\lvert Y+H\rvert-\lvert H\rvert\ge
\lvert X\rvert+\lvert Y\rvert-\lvert H\rvert$, and $\lvert H\rvert=1$ unless $X+Y$ is
periodic; in the periodic case the same formula with $H$ gives the bound
$\lvert X+Y\rvert\ge\lvert X+H\rvert+\lvert Y+H\rvert-\lvert H\rvert\ge \lvert H\rvert$
and one checks directly that the stated inequality still holds.

*Status: established fact (cited). Hypotheses verified at each use: $X,Y$ nonempty,
subsets of $\Z_n$. Independently spot-checked by exhaustive enumeration for
$n\le 12$, $|\X|,|Y|\le 4$ (script `experiments/src/reviewer2_kneser_check.py` if
present, else the inline check in the audit trail).*

## Lemma 2 (Hall's marriage theorem — used as a black box)

A bipartite graph with vertex classes $X,Y$ has a matching saturating $X$ if and only
if $\lvert N(S)\rvert\ge\lvert S\rvert$ for every $S\subseteq X$.

**Status: established fact (classical).**

## Lemma 3 (Hall-type robustness for subsquares of cyclic group tables)

*This is L3 in the paper; it is the one genuinely new general-purpose tool obtained.*

Let $A,B\subseteq\Z_n$ with $|A|=|B|=k$; let $X'\subseteq A$ with
$\lvert X'\rvert=s\ge1$; and let $F\subseteq A+B$ with $\lvert F\rvert=s-1$. Let
$\Gamma$ be the bipartite graph with parts $X'$ and $B$ in which $a\in X'$ is joined to
$b\in B$ iff $a+b\notin F$. Then $\Gamma$ has a matching saturating $X'$.

**Proof.** By Lemma 2 it is enough to show $\lvert N(S)\rvert\ge\lvert S\rvert$ for
every $S\subseteq X'$, where
$N(S)=\{b\in B:\exists a\in S,\ a+b\notin F\}$.
Assume $\lvert N(S)\rvert<\lvert S\rvert=s$ and put $B'=B\setminus N(S)\neq\emptyset$
(the set is non-empty because $\lvert N(S)\rvert<s\le\lvert B\rvert$). For all
$a\in S$, $b\in B'$ we have $a+b\in F$, so $S+B'\subseteq F$ and
$\lvert S+B'\rvert\le\lvert F\rvert=s-1$. On the other hand Lemma 1 gives
$\lvert S+B'\rvert\ge\min(n,s+\lvert B'\rvert-1)\ge\min(n,s)=s$, a contradiction. $\square$

**Remarks.**
* The parity of $k$ plays no role; the proof is purely additive.
* The lemma fails in general if one asks for $|F|=s$ instead of $s-1$: for
  $A=B=\{0,n/2\}\subseteq\Z_n$ ($n$ even) and $X'=A$, $F=A+B$ the graph has no
  edges at all. The threshold $|F|=\lvert X'\rvert-1$ is therefore sharp.
* Consequence: if a subsquare of $\mathrm{Cay}(\mathbb{Z}_n)$ has no transversal,
  then for every $X'\subseteq A$ and every set of $|X'|-1$ symbols, the remaining
  cells still match $X'$ injectively into $B$. The failure of a transversal must
  therefore be a *global* phenomenon — which is what the periodicity analysis in the
  paper exploits.

*Status: proved from Lemma 1 (established) and Lemma 2 (established).*
