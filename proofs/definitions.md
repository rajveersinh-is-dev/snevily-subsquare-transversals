# Definitions and notation

Throughout this project:

* $\mathrm{Cay}(G)$ — the **Cayley addition table** of a finite abelian group $G$
  written additively: the $G\times G$ array whose entry in row $g$ and column $h$ is
  $g+h$. It is a Latin square.
* $\mathrm{Cay}(G)_{A,B}$ — the **subsquare** with row set $A$ and column set $B$, for
  $A,B\subseteq G$ with $|A|=|B|=k$. Cell $(a,b)$ carries the symbol $a+b$.
* **Diagonal** of $\mathrm{Cay}(G)_{A,B}$ — a bijection $\sigma:A\to B$; its
  **symbols** are the $k$ elements $a+\sigma(a)$, counted with multiplicity. (This is
  the usual "diagonal" terminology of Wanless's survey; a Latin square's "transversal"
  is a diagonal with pairwise distinct symbols.)
* **Latin transversal** — a diagonal whose $k$ symbols are pairwise distinct.
  Equivalently: a bijection $\sigma:A\to B$ for which $a\mapsto a+\sigma(a)$ is
  injective. We also write $\varphi$ instead of $\sigma$ in places.
* **Symbol set** of a diagonal $\sigma$ — $S_\sigma=\{a+\sigma(a):a\in A\}$.
* $\Z_n$ — the cyclic group $\mathbb{Z}/n\mathbb{Z}$; arithmetic is modulo $n$.
* $t=n/2$ — for even $n$, the unique element of order $2$ of $\Z_n$ (the *involution*).
* $H\leq G$ — a subgroup; $a+H$ — a coset.
* **$H$-periodic** set — a set that is a union of cosets of $H$.
  **Aperiodic** — a set that is not $H$-periodic for any nontrivial $H$.
* $A+B=\{a+b:a\in A,\ b\in B\}$ — the sumset; $A-B=\{a-b:a\in A,b\in B\}$.
* $\mathrm{Trans}(A,B)$ — the number of Latin transversals of $\mathrm{Cay}(G)_{A,B}$.

## Two conventions worth stating

1. **Independent translation.** Replacing $A$ by $A+s$ and/or $B$ by $B+t$ shifts every
   symbol of every diagonal by $s+t$ (resp. $s$), so the property "has a Latin
   transversal" is invariant. This licenses the normalisation $A=\{0,x,y\}$,
   $B=\{0,u,v\}$ used in the proof of Theorem 3.1.
2. **Diagonals are indexed by bijections.** For $|A|=|B|=3$ there are exactly six
   diagonals, listed explicitly in the proof of Theorem 3.1.
