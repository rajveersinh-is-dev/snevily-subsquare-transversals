# Novelty audit

Date of audit: 22 Oct 2026. Method: targeted literature search on the primary
sources for the problem family, plus a full read of the two most relevant survey /
research papers. **Caveat stated up front:** an exhaustive novelty audit is not
possible in one session. The claims below are what the searches actually support, and
the language is deliberately weaker than "nobody has ever proved this".

## 1. What is being claimed as new

| ID | Claim | Novelty evidence gathered | Residual risk |
|---|---|---|---|
| T1 | Every $3\times3$ subsquare of the Cayley addition table of a finite abelian group has a Latin transversal | (a) Wanless's survey §10 (read in full) lists the known results on subsquares of group tables: Arsovski (odd-order ambient groups), Gao–Wang (small order relative to the smallest prime divisor), Fanaï ("rows sufficiently close together"), Akbari–Alipour (the 2-group exception). No $3\times3$ statement for even-order ambient groups appears. (b) Müyesser–Pokrovskiy (2025) §1.1.1 states: *"as far as the authors are aware, no partial progress has been reported on the second case of the conjecture"* (the even case). (c) Direct web searches for "Snevily" + small subsquare / $3\times3$ / "odd order subsquare transversal" returned no such theorem. | The result is elementary enough that it could plausibly have been observed without being published, or could appear in a paper not surfaced by these searches. It is a *small* case of a classical conjecture, so it is more likely to be "known but unremarked" than "deep". |
| T2 | $2\times2$ classification: no transversal iff translates of a common order-$2$ subgroup | Same surveys; the $2\times2$ case does not appear as a stated theorem. Note that the *content* is largely forced by Marshall Hall's sum criterion (for $H$ of order $2$, the sum of its elements is the involution $\neq0$), so an expert would immediately see it; the contribution is the explicit statement and proof. | Low risk of being wrong; moderate risk of being "known". |
| L3 | Hall-type hypothesis check for subsquares of **prime** cyclic group tables | **Not claimed as new**, and now restricted to prime $n$: the composite-modulus version stated in an earlier draft was **false** (refuted by the proof-auditor review: in $\mathbb{Z}_4$ with $A=B=\{0,1,2\}$, $X'=A$, $F=\{0,2\}$ there is no matching saturating $X'$). It is used in no proof. | Effectively known/folklore; presented as a remark, not a contribution. The earlier draft's version was wrong and has been retracted. |
| T4 | Machine-verified range of Snevily's cyclic conjecture (13,779,371 pairs, over the ranges in `results/verification_report.md`) and the periodicity criterion | Computations are new by construction; the *range* is not a literature claim and is not competitive with Müyesser–Pokrovskiy's asymptotic theorem, which is far stronger for large $n$. Its value is as evidence for the involution criterion. | None (self-produced). |
| L5 | The **involution criterion** as the sharp missing lemma | **Not claimed as new.** It is implied by the published Conjecture 7.1 of Müyesser–Pokrovskiy (2025) and is a concrete special case of it for cyclic groups. Its value here is that it is (a) stated in a form that delivers the odd-order case, and (b) located precisely in the bounded-size regime that the published theorem leaves open. | The content is conjectural and is a well-posed instance of known open work; the framing is the contribution, not the statement. |

## 2. Closest prior results, and the exact difference

| Prior result | What it establishes | What it does **not** establish | Difference of this work |
|---|---|---|---|
| Snevily (1999), Conj. 1 | the even-order cyclic conjecture | any case of it | T1/T2 settle two small cases of it |
| Arsovski (2011) / Wanless (2010) Thm 10.9 | transversals in subsquares of **odd-order** abelian group tables | odd-order subsquares of **even-order** tables | T1 addresses exactly the latter (order 3) |
| Gao–Wang (2004) | subsquares of order $<\sqrt p$ in abelian groups, $p$ = smallest prime divisor of $\lvert G\rvert$ | subsquares of even order in even-order groups | different regime |
| Fanaï (2010/2025) | transversals in subsquares of $\mathrm{Cay}(\mathbb{Z}_n)$ when the selected rows are "sufficiently close together" | arbitrary row sets | different hypothesis (metric, not parity) |
| Akbari–Alipour (2004) | the second obstruction family, in $(\mathbb{Z}_2)^k$ | cyclic groups | our cyclic setting has only the even-subgroup obstruction |
| Müyesser–Pokrovskiy (2025) Thm 1.4 | full classification for abelian groups of order $\ge n_0$ (ineffective $n_0$) | small orders | L5 targets precisely the small-order regime |
| Marshall Hall Jr. (1952) | diagonal with prescribed symbols in the **full** Cayley table | subsquares; prescribed symbols in subsquares | L3 is a subsquare analogue of a Hall-type condition (different: matching vs. prescribed symbols) |
| **Fanaï (2010)** | a transversal exists in any square submatrix of the addition table of $\mathbb{Z}_n$ (**arbitrary** $n$) when the selected rows lie "sufficiently close together" relative to $n$ | arbitrary row sets; the order-$3$ case for arbitrary $A,B$ | This is the closest prior art in the project's territory; it was **missed in the first draft** and is now cited and differentiated. A metric ("closeness") hypothesis is not the same as the parity/periodicity description used here. |
| Gao–Wang (2004) | subsquares of order $<\sqrt p$ in abelian groups ($p$ = smallest prime divisor of $\lvert G\rvert$) | subsquares of order $\ge\sqrt p$ in even-order groups | different regime; the order-$3$ case lies inside their range for many groups |
| Kézdy–Snevily (2002) / Grüttmüller (2003) | completing partial transversals in $\mathrm{Cay}(\mathbb{Z}_n)$, odd $n$ | even $n$; subsquares | complementary problem |

## 3. Searches performed (22 Oct 2026)

| Query | Purpose | Outcome |
|---|---|---|
| "Snevily conjecture even order subsquare odd order transversal" | find small-order results | only the Müyesser–Pokrovskiy paper and the surveys; no small-order results |
| "transversal subsquare of odd order of Cayley table abelian group theorem" | same | no such theorem found; retrieved Wanless's survey §10 instead |
| "Wanless survey transversals in Latin squares subsquare group table odd order" | primary source | **read the survey PDF**; §6, §10 extracted the exact theorems used and the open statement |
| arXiv:2204.09666 (Müyesser–Pokrovskiy) | primary source | **read the HTML**; Theorem 1.4, Conjecture 1.3, Conjecture 7.1, §7 discussion extracted |
| "Hall–Paige" / "Snevily" literature | context | no conflict found |
| erdosproblems.com #2/#107/#184/#242 | alternative targets | see `docs/literature_review.md` §2 |

## 4. Claims encountered that are **not** results

Listed so that a reader does not mistake them for prior art:

* OpenAI mathematics release (6 Oct 2026) — 372 proof claims including ones touching
  Erdős problems #3, #90, #120, #138, #148, #172, #174, #181, #184, #293, #304, #371,
  #416, #431, #508, #551, #604, #802, #821, #952, #968, #970, #986, #1083, #1150.
  **Unrefereed, unverified.** The curator's own summary (erdosproblems.com blog,
  8 Oct 2026) treats them as "claims". None of them concerns Snevily's conjecture.
* Claimed proofs of the Erdős–Straus conjecture (Alomari 2023; Dyachenko
  arXiv:2511.07465; Bradford arXiv:2602.11774) — unrefereed; not verified here.
* Claimed proof of the Harary–Hill conjecture (openai/math preprint, Sept 2026) —
  unrefereed; EuroCG 2026 still treats the conjecture as open.
* Claimed proof of the Erdős–Gallai cycle decomposition (O(n) instead of
  $O(n\log^* n)$) — unrefereed.

## 5. Honest statement of the novelty position

> The literature search did not identify a prior proof of the $3\times3$ statement made
> here. The $2\times2$ result is the classical description of intercalates in abelian
> group tables (Wanless's survey treats intercalates), and the Hall-type lemma (L3) is
> a three-line consequence of Cauchy–Davenport; **no novelty is claimed for either**,
> and the manuscript says so. The $3\times3$ result is an elementary special case of a
> classical open conjecture; the search that failed to find it is not exhaustive, so
> **no priority is claimed** either. The genuinely non-routine content of this project
> is the **structural conclusion** — that in the bounded-size residual regime the
> obstruction in the cyclic even-order case is exactly *invariance under the
> involution* — together with the reduction of the remaining gap to the single
> involution criterion (L5) and the accompanying exhaustive verification. Müyesser and
> Pokrovskiy's Conjecture 7.1 already implies L5; the point of stating L5 is to isolate
> exactly what would have to be proved in the regime their threshold leaves open.
