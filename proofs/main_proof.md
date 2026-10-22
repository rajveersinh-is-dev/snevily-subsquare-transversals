# Main proofs

The complete proofs of the two hand-proved theorems. The paper
[`paper/main.tex`](../paper/main.tex) contains the same proofs together with the
surrounding discussion; this file is the stand-alone version.

Throughout, $G$ is a finite abelian group written additively; $\mathrm{Cay}(G)_{A,B}$
denotes the subsquare with row set $A$ and column set $B$.

---

## Theorem T1 — order 3

> **Theorem.** Let $G$ be a finite abelian group and let $A,B\subseteq G$ with
> $\lvert A\rvert=\lvert B\rvert=3$. Then $\mathrm{Cay}(G)_{A,B}$ contains a Latin
> transversal.

**Proof.**

*Step 0 (normalisation).* By Lemma 0 (translation invariance) we may translate $A$
and $B$ independently. Choose $a_0\in A$, $b_0\in B$ and replace $A$ by $A-a_0$,
$B$ by $B-b_0$. Thus we may assume
$$A=\{0,x,y\},\qquad B=\{0,u,v\},$$
with $x,y,u,v\neq 0$, $x\neq y$ and $u\neq v$ (these are exactly the distinctness
conditions on $A$ and $B$).

*Step 1 (the six diagonals).* A diagonal is a bijection $A\to B$; writing it as the
triple of symbols obtained from the rows $0,x,y$ in that order, the six diagonals are
$$
\begin{array}{lll}
D_1=(0,\;x+u,\;y+v), & D_2=(u,\;x,\;y+v), & D_3=(v,\;x+u,\;y),\\[2mm]
D_4=(0,\;x+v,\;y+u), & D_5=(u,\;x+v,\;y), & D_6=(v,\;x,\;y+u).
\end{array}
$$
A diagonal is a Latin transversal exactly when its three symbols are pairwise
distinct. Suppose, for contradiction, that all six fail, i.e. each triple has a
repeated entry.

*Step 2 (Case I: $x+u=0$).* Then $u=-x$ and $D_3=(v,0,y)$. Since $v\neq0$ and
$y\neq0$, the repeated entry of $D_3$ can only be $v=y$. Hence
$B=\{0,-x,y\}$; in particular $-x\neq y$, because the elements of $B$ are distinct.

Now $D_5=(-x,x+y,y)$ fails. Its entries $x+y=y$ (which would give $x=0$) and
$-x=y$ (excluded above) are impossible, so $-x=x+y$, i.e.
$$2x=-y. \tag{I.1}$$

Also $D_6=(y,x,y-x)$ fails; here $y=x$ and $y=y-x$ are excluded, so
$$2x=y. \tag{I.2}$$

From (I.1) and (I.2), $2y=0$. Finally $D_2=(-x,x,2y)$ must fail, but:
* $-x=x$ would give $2x=0$, hence $y=2x=0$ by (I.2) — contradicting $y\neq0$;
* $-x=2y=0$ would give $x=0$;
* $x=2y=0$ would give $x=0$.

So $D_2$ does not fail — contradiction. Case I is impossible.

*Step 3 (Case II: $y+v=0$).* Relabel the two non-base elements of $A$ and of $B$
**simultaneously**, i.e.\ replace $(x,y,u,v)$ by $(y,x,v,u)$. This is a legal
re-normalisation: which of the two non-base elements of $A$ is called $x$ is a free
choice, and we make the same choice in $B$; the six diagonals are permuted among
themselves, so the hypothesis "all six fail" is preserved. In the new labels the
Case-I condition is $x'+u'=y+v=0$, i.e.\ Case I, which is impossible. Hence Case II
is impossible.

(Corrected during the review phase: an earlier draft justified this step by
"interchanging the roles of $A$ and $B$", which does **not** map Case II to Case I;
the simultaneous relabelling above is the correct symmetry, as the proof-auditor
review verified symbolically -- see `docs/adversarial_reviews.md`, D2.)

*Step 4 (Case III: $x+u=y+v=:s$).* Cases I and II are excluded, so $s\neq0$. Now
$D_2=(u,x,s)$ fails, so one of $u=x$, $u=s$, $x=s$ holds. The second gives
$u=s=x+u$, i.e. $u=0$, impossible; the third gives $x=s=x+u$, i.e. $u=0$,
impossible. Hence
$$u=x. \tag{III.1}$$
Consequently $s=2x$ and $v=2x-y$.

Now $D_3=(2x-y,2x,y)$ fails; the equalities $2x-y=2x$ and $2x=y$ are excluded (the
first gives $y=0$, the second gives $v=0$), so
$$2x=2y. \tag{III.2}$$

Finally $D_5=(x,3x-y,y)$ fails; $x=y$ is excluded, so either $y=2x$ or $3x=2y$.
If $y=2x$, then (III.2) gives $2x=4x$, i.e. $2x=0$, hence $y=2x=0$, contradiction.
If $3x=2y$, then together with (III.2) we get $3x=2x$, i.e. $x=0$, contradiction.
So Case III is impossible.

*Step 5.* All three cases are impossible, so at least one of $D_1,\dots,D_6$ has
pairwise distinct symbols, i.e. is a Latin transversal of $\mathrm{Cay}(G)_{A,B}$.
$\blacksquare$

**Remarks.**

* The proof uses only the commutativity of $G$; no hypothesis on $|G|$ or its parity.
* The three cases are exhaustive because $D_1=(0,x+u,y+v)$ fails precisely when
  $x+u=0$, $y+v=0$, or $x+u=y+v$.
* Cross-check: exhaustive enumeration over all finite abelian groups of order $\le 24$
  finds no transversal-free subsquare of order $3$ (`experiments/src/abelian_scan.py`).

---

## Theorem T2 — order 2, complete classification

> **Theorem.** Let $G$ be a finite abelian group and let $A,B\subseteq G$ with
> $\lvert A\rvert=\lvert B\rvert=2$. Then $\mathrm{Cay}(G)_{A,B}$ has no Latin
> transversal if and only if there is an element $e\in G$ of order $2$ with
> $$A=a+\{0,e\},\qquad B=b+\{0,e\}$$
> for suitable $a,b\in G$; i.e. $A$ and $B$ are translates of the same order-$2$
> subgroup.

**Proof.**

Write $A=\{a_1,a_2\}$, $B=\{b_1,b_2\}$ with $a_1\neq a_2$, $b_1\neq b_2$. There are
exactly two diagonals, with symbol multisets
$\{a_1+b_1,a_2+b_2\}$ and $\{a_1+b_2,a_2+b_1\}$. Both fail precisely when
$$a_1+b_1=a_2+b_2 \quad\text{and}\quad a_1+b_2=a_2+b_1,$$
that is, when $a_1-a_2=b_2-b_1=b_1-b_2$. Setting $e:=b_1-b_2$ this says
$$2e=0,\qquad a_1-a_2=e.$$
Since $b_1\neq b_2$ we have $e\neq0$, so $e$ has order exactly $2$ and
$\{0,e\}$ is a subgroup of $G$. Moreover $a_2=a_1-e=a_1+e$ (because $2e=0$), whence
$A=a_1+\{0,e\}$; likewise $B=b_1+\{0,e\}$.

Conversely, suppose $A=a+\{0,e\}$ and $B=b+\{0,e\}$ with $e$ of order $2$. The two
diagonals have symbol multisets
$$\{a+b,\;a+b+2e\}=\{a+b,a+b\},\qquad
\{a+b+e,\;a+b+e\},$$
so in each case a symbol is repeated and neither diagonal is a transversal.
$\blacksquare$

**Corollary (cyclic form).** In $\Z_n$ with $n$ even the unique element of order $2$
is $t=n/2$; hence a $2\times2$ subsquare of $\mathrm{Cay}(\Z_n)$ has no transversal
exactly when $A$ and $B$ are translates of $\{0,n/2\}$. In particular the obstruction
has even order, as predicted by Snevily's conjecture.

*Cross-check:* the classification is exactly what
`experiments/src/verify_conjecture.py` reports for $k=2$ over all even $n\le40$ —
there are $(n/2)^2$ transversal-free pairs, namely the pairs of translates of
$\{0,n/2\}$.

---

## Lemma L3 — Hall-type robustness

See [`lemmas.md`](lemmas.md) for the statement and proof.

**Status and consequence.** Lemma 3 is proved for **prime** $n$ only; the
composite-modulus version was retracted as false during the review phase (see
`docs/adversarial_reviews.md`, D1). It is used in **no** proof of T1, T2 or the
involution criterion. Its role is to make explicit the hypothesis-verification step
of the *proposed* route of the paper: for composite $n$ the Kneser form shows that a
failure of the matching condition can only occur when some $S+B'$ is **periodic**,
which is exactly the structural feature of the obstruction (a translate of a
subgroup).
