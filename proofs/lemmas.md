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

## Lemma 1 (Cauchy–Davenport for prime cyclic groups) — CORRECTED

For a **prime** $p$ and nonempty $X,Y\subseteq\Z_p$,
$$\lvert X+Y\rvert \;\ge\; \min\bigl(p,\ \lvert X\rvert+\lvert Y\rvert-1\bigr).$$

**Status: established fact (classical, Cauchy–Davenport 1896).**

**Correction made during the review phase.** An earlier draft of this file asserted
the same bound for *all* cyclic groups $\Z_n$. **That is false**: the bound
$|X+Y|\ge\min(n,|X|+|Y|-1)$ holds in $\Z_n$ only when $X+Y$ is *aperiodic*.
The general statement is Kneser's theorem: with $H$ the stabiliser of $X+Y$,
$$|X+Y|\ \ge\ |X+H|+|Y+H|-|H|,$$
and this recovers the Cauchy–Davenport value only when $H=\{0\}$. Concrete
counterexample to the false version: in $\Z_4$, $X=Y=\{0,2\}$ gives
$|X+Y|=2<3=\min(4,2+2-1)$. The defect was found by the proof-auditor review
(`docs/adversarial_reviews.md`, D1) and is the reason Lemma 3 below is now stated
for prime moduli only.

## Lemma 2 (Hall's marriage theorem — used as a black box)

A bipartite graph with vertex classes $X,Y$ has a matching saturating $X$ if and only
if $\lvert N(S)\rvert\ge\lvert S\rvert$ for every $S\subseteq X$.

**Status: established fact (classical).**

## Lemma 3 (Hall-type hypothesis check for subsquares of PRIME cyclic group tables)

*This is L3 in the paper. An earlier draft stated it for all $\Z_n$; that version
was **false** (see the counterexample below) and is retracted.*

Let $n$ be a **prime**, $A,B\subseteq\Z_n$ with $|A|=|B|=k$; let $X'\subseteq A$ with
$\lvert X'\rvert=s\geq1$; and let $F\subseteq A+B$ be any set of $s-1$ symbols. Let
$\Gamma$ be the bipartite graph with parts $X'$ and $B$ in which $a\in X'$ is joined to
$b\in B$ iff $a+b\notin F$. Then $\Gamma$ has a matching saturating $X'$.

**Proof.** By Lemma 2 it is enough to show: for every $S\subseteq X'$, the
neighbourhood
$N(S)=\{b\in B:\exists a\in S \text{ with } a+b\notin F\}$
satisfies $|N(S)|\geq|S|$. Suppose $|N(S)|<|S|$; put $s'=|S|$ and
$B'=B\setminus N(S)\neq\emptyset$ (non-empty because $|N(S)|<s'\leq|B|$). Every
$a\in S$, $b\in B'$ has $a+b\in F$, so $S+B'\subseteq F$ and
$|S+B'|\leq s-1$. By Lemma 1 (prime modulus), $|S+B'|\geq\min(p,s'+|B'|-1)$; if
$s'+|B'|-1\geq p$ this contradicts $|S+B'|\leq s-1$ directly, otherwise
$s'+|B'|-1\leq s-1$, i.e.\ $|B'|\leq s-s'$. Hence
$|N(S)|=k-|B'|\geq k-s+s'\geq s'$ (as $k\geq s$), contradicting $|N(S)|<s'$. $\square$

**Counterexample to the composite-modulus version.** In $\Z_4$ take
$A=B=\{0,1,2\}$, $X'=A$ ($s=3$) and $F=\{0,2\}$ ($|F|=s-1$): row $0$ and row $2$
each have only column $1$ available, so no matching saturates $X'$. The failure is
exactly the periodic case (Remark 3.5 of the paper).

**Status: proved for prime $n$ from Lemma 1 (established) and Lemma 2
(established). The composite-modulus version is retracted as false. The lemma is used
in no proof of T1, T2 or the involution criterion; it is the hypothesis-verification
step of the route proposed in the paper's Section 5.**
