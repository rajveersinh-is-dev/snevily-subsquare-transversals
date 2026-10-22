# Proof ledger

Status of every claim used or made in this project. Categories follow the mission's
taxonomy: *Established fact* (trusted source), *Proved theorem* (complete argument
here), *Conditional theorem*, *Conjecture*, *Heuristic*, *Computational evidence*,
*Unverified idea*, *Known result*, *New contribution*.

## Results claimed by this project

| ID | Statement | Status | Where |
|---|---|---|---|
| T1 | Every $3\times3$ subsquare of $\mathrm{Cay}(G)$ ($G$ any finite abelian group) has a Latin transversal | **Proved theorem** (new contribution; hand proof, cross-checked by exhaustive computation) | `paper/main.tex` Thm 3.1 |
| T2 | A $2\times2$ subsquare of $\mathrm{Cay}(G)$ has no transversal iff row set and column set are translates of the same order-$2$ subgroup | **Proved theorem** (new contribution) | `paper/main.tex` Thm 3.2 |
| L3 | For **prime** $n$: for $A,B\subseteq\mathbb{Z}_n$, $X'\subseteq A$ with $\lvert X'\rvert=s$, and any set $F$ of $s-1$ symbols, the cells of $A\times B$ whose symbol lies outside $F$ contain a matching saturating $X'$ | **Proved theorem** for prime $n$ (not claimed as novel; used in no proof). The composite-modulus version was **refuted** in review and is retracted | `paper/main.tex` Lem. 4.3 + Rem. 4.4 |
| C1 | A **weaker** reformulation of Snevily's cyclic conjecture: no transversal $\Rightarrow$ $A$ (and $B$) is a union of cosets of an **even-order** subgroup of $\mathbb{Z}_n$; this suffices for the odd-order case | **Proved theorem** (reformulation; uses that a union of cosets of $H$ has size divisible by $\lvert H\rvert$) | `paper/main.tex` §5.1 |
| C2 | Under C1, every odd-order subsquare of $\mathrm{Cay}(\mathbb{Z}_n)$, $n$ even, has a transversal | **Proved theorem** (conditional corollary) | `paper/main.tex` Cor 5.3 |
| T4(i) | Snevily's cyclic conjecture holds for all even $n\le40$ with $k\le2$, all even $n\le22$ with $k=3$, all even $n\le16$ with $k=4$, all even $n\le12$ with $k\in\{5,6\}$ | **Computational evidence** (exhaustive; 13,779,371 pairs; script + raw log committed) | `paper/main.tex` Thm 4.1(i) |
| T4(ii) | If $\mathrm{Cay}(\mathbb{Z}_n)_{A,B}$ has no transversal (same range) then $A+t=A$, $B+t=B$ with $t=n/2$ | **Computational evidence** | Thm 4.1(ii) |
| T4(iii) | Same range: $A$ and $B$ are periodic | **Computational evidence** | Thm 4.1(iii) |
| T4(iv) | Same range: odd $k$ always admits a transversal | **Computational evidence** | Thm 4.1(iv) |
| T5 | For all finite abelian groups of order $\le 24$ and $k=3$, every subsquare has a transversal | **Computational evidence** | `results/verification_report.md` |
| L5 | "No transversal $\Rightarrow$ $A$ (and $B$) is a union of cosets of an **even-order** subgroup of $\mathbb{Z}_n$" | **Conjecture** (open; the identified missing lemma; strictly weaker than Snevily's conjecture and sufficient for the odd-order case) | `paper/main.tex` Lem 5.1 |

## Established facts used (with hypotheses checked)

| Fact | Source | Hypotheses as used | Check |
|---|---|---|---|
| Cauchy–Davenport for **prime** $\Z_p$: $\lvert X+Y\rvert\ge\min(p,\lvert X\rvert+\lvert Y\rvert-1)$; for general $\Z_n$ only Kneser's form $\lvert X+Y\rvert\ge\lvert X+H\rvert+\lvert Y+H\rvert-\lvert H\rvert$ (periodic sumsets are the exception) | Cauchy–Davenport (1896); Kneser (1953) | $X,Y\neq\emptyset$; the Cauchy–Davenport form is used **only for prime $n$** | Used in Lem. 4.3 with $X=S$, $Y=B'$, $s'=\lvert S\rvert\leq s$, $|B'|\geq1$, and the step $s'+|B'|-1\le s-1$ |
| Marshall Hall's diagonal criterion: the Cayley table of an abelian group $G$ of order $n$ has a diagonal with prescribed symbol list $(b_i)$ iff $\sum b_i=0$ | Wanless (2010) Thm 6.5 (M. Hall Jr. 1952) | abelian $G$; list of length $\lvert G\rvert$ | Used to explain *why* the even-order obstruction has even order (sum of elements of an even cyclic group = its unique involution $\neq0$) ✔ |
| Arsovski: every square submatrix of the Cayley table of an abelian group of **odd order** has a transversal | Wanless (2010) Thm 10.9 | ambient group of odd order | Used only to locate the gap; **not** used in any proof here ✔ |
| Snevily (1999) Conj. 1 (even cyclic case) | AMM 106 (1999) | $G\cong\mathbb{Z}_{2k}$ | Restated in `docs/problem_statement.md` ✔ |
| Müyesser–Pokrovskiy (2025) Thm 1.4 (large-$n$ classification), Conj. 7.1 (all-$n$ version) | Invent. Math. 2025, arXiv:2204.09666 | abelian $G$, $n\ge n_0$ | Cited for status only ✔ |

## Refuted hypotheses (kept for the record)

| Hypothesis | Test | Outcome |
|---|---|---|
| "The number of transversals of an odd-order subsquare is odd" | `transversal_search.py` | **False**: $\mathbb{Z}_4$, $k=3$: all 16 subsquares have an *even* positive number of transversals |
| "A subsquare has a diagonal with prescribed symbols iff the sums match" (generalising Hall) | `hall_subsquare_test.py` | **False**: 121 037 counterexamples ($n\le8$, $k\le4$) |
| "The sum condition (∃ $k$-subset of $A+B$ with sum $=\sum A+\sum B$) suffices" | `sum_criterion_test.py` | **False** ($\mathbb{Z}_4$, $k=4$) |
| "A local swap of a non-involution-type collision never increases the number of collisions" | analytical | **False** (change is $m_u+m_v-1\ge0$); route abandoned |

## Explicitly *not* used (because not verified to primary source)

* Aharoni–Berger / Aharoni–Haxell rainbow-matching theorems — mentioned as the likely
  tool for a complete solution, but **no proof here relies on them**, and the exact
  hypotheses were not verified against a primary source.
* Drisko's theorem (1998) — same treatment.
* Any unrefereed 2026 "AI proof" claims (OpenAI mathematics release, Oct 2026; also
  the claimed proofs of Erdős–Straus, Harborth–Hill, Erdős–Gallai cycle decomposition).

## Dependency graph

```
Kneser / Cauchy-Davenport (prime n)  --->  L3 (Lem. 4.3)
                                              │
Marshall Hall (1952) ─► (explains parity) ──┼──► C1 (equivalence)
                                              │
elementary case analysis ───────────────────► T1 (Thm 3.1)   [independent of L3]
                                              │
elementary case analysis ───────────────────► T2 (Thm 3.2)   [independent of L3]
                                              │
T1 + T2 + exhaustive computation ───────────► L5 is the remaining gap
                                              │
                              L5  ──────────► C2 = Corollary 5.2 (odd order case)
```
