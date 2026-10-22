# Literature review

Compiled 22 Oct 2026. Every status claim is tied to a source that was actually
retrieved during this project (primary source where available). Items marked
⚠️ could not be verified to the standard of the others and are flagged accordingly.

## 1. The primary line of work

### 1.1 Snevily (1999) — the conjecture

H. S. Snevily, *Unsolved problems: the Cayley addition table of $\mathbb{Z}/n\mathbb{Z}$*,
**American Mathematical Monthly 106** (1999), no. 6, 584–585. Verified by reading the
full text of the paper (PDF mirror of the June/July 1999 issue).

The paper states **four** conjectures (frequently conflated in secondary sources):

* **Conj. 1** (even $n$): any $k\times k$ submatrix of the Cayley addition table of
  $\mathbb{Z}_n$ contains a Latin transversal, provided the submatrix is not a
  subgroup of even order or a translate of such a subgroup.
* **Conj. 2**: the analogous statement for arbitrary abelian groups of even order.
* **Conj. 3**: any $k\times k$ submatrix of the Cayley table of an abelian group of
  **odd** order contains a Latin transversal.
* **Conj. 4**: the Kézdy–Snevily conjecture on restricted sumsets.

Snevily's own paper notes that the case $k = n$ was classical (M. Hall Jr., 1952).

### 1.2 The odd-order case is solved — Arsovski (2011)

**Theorem 10.9** in Wanless's survey: *"Any square submatrix of the Cayley table of an
abelian group of odd order has a transversal."* (Arsovski, *Israel J. Math.* **182**
(2011), 505–508.) Preceded by Alon (2000) for prime-order cyclic groups and
Dasgupta–Károlyi–Serra–Szegedy (2001) for all cyclic groups of odd order.

⚠️ **Critical distinction.** This is about subsquares of **odd-order groups**. It says
nothing about **odd-order subsquares of even-order groups**, which is the gap this
project attacks. Conflating the two is the single most common error in secondary
write-ups of this problem.

### 1.3 The even-order case — the status of Conjecture 1

* Wanless, *Transversals in Latin squares: a survey*, **Designs, Codes and Cryptography
  57** (2010), 11–79, §10.9: *"He also conjectured that in Cayley tables of cyclic
  groups of even order, the only submatrices without a transversal are subgroups of
  even order or 'translates' of such subgroups. This conjecture (which remains
  open)…"* (Verified: full PDF of the survey read, including §10 and the
  bibliography.)
* Müyesser–Pokrovskiy, *A random Hall–Paige conjecture*, **Invent. Math.** (2025),
  arXiv:2204.09666: Conjecture 1.3 restates Snevily's conjecture; **Theorem 1.4**
  proves the classification for abelian groups with $|A|=|B|=n\ge n_0$; **Theorem 1.5**
  is stated for *arbitrary finite groups*; **Conjecture 7.1** conjectures the same for
  all $n$. The paper states: *"no partial progress has been reported on the second
  case of the conjecture"* (i.e. on the even case) as of their writing.

  > **Correction of an earlier statement in this file (and in the manuscript).**
  > The threshold $n_0$ is on the **subsquare size** $n=|A|=|B|$, *not* on the order
  > of the ambient group. Consequently the even-order case is already settled for
  > every subsquare of size $n\ge n_0$ (in groups of arbitrary order, by Theorem 1.5),
  > and the residual open regime is a **bounded range of subsquare sizes**. This
  > project works in that residual regime. An earlier draft of the manuscript
  > described the gap as "odd-order subsquares of even-order groups, untouched by the
  > literature", which overstated the size of the untouched class; see
  > `docs/adversarial_reviews.md`, objection R3.2.
* No paper was found that treats subsquares of small order in the even case. The
  literature treats the even case only in the abstract "sufficiently large $n$" form.
  ⚠️ This is a negative literature statement based on the searches recorded in
  `docs/novelty_audit.md`, not an exhaustive classification of all literature.

### 1.3b Adjacent work that must be differentiated

These were added after the senior-editor review flagged them as omissions.

* **Fanaï (2009/2010)** — "Existence of partial transversals", *Linear Algebra Appl.*
  **432** (2010), 2608–2614 (bibliographic details as reported in Wanless's
  bibliography; ⚠️ not independently verified). Per Wanless's survey, p. 28:
  *"Fanaï showed that there is a transversal in any square submatrix of the addition
  table of $\mathbb{Z}_n$ (for arbitrary $n$), provided the rows selected to form the
  submatrix are sufficiently close together relative to $n$."* **This is the closest
  prior art to the present project's setting** (a metric condition on the row set,
  for even $n$, for arbitrary $n$), and it is not subsumed by the results here.
* **Gao–Wang (2004)**, *Additive Latin transversals and group rings*, *Israel J. Math.*
  **140** (2004), 375–380: Snevily's conjecture for subsquares of order $<\sqrt p$,
  where $p$ is the smallest prime divisor of $|G|$. (Verified: cited in Wanless's
  survey §10 and in Feng–Sun–Xiang's introduction.)
* **van Rees (1990)**, *Subsquares and transversals in Latin squares*, *Ars Combin.*
  **29B** (1990), 193–204 ⚠️ (cited from a reviewer report; not independently
  verified): the paper on subsquares and transversals in general Latin squares.
* **Cavenagh–Wanless (2010)**, *Discrete Appl. Math.* **158** (2010), 136–146 ⚠️
  (cited from a reviewer report): the closest competing work on transversal-free
  squares.
* **Kuhl–McGinn–Schroeder (2021)**, *Completing partial transversals of Cayley tables
  of abelian groups*, *Electron. J. Combin.* **28**(3) (2021), P3.60: settles
  Grüttmüller's conjecture for $k=2,3$ in Cayley tables of abelian groups of **odd**
  order — an adjacent (not competing) problem, and a model of how small-$k$ results
  in this area are actually written up.

### 1.4 The second family of obstructions — Akbari–Alipour (2004)

**Theorem 10.8** of Wanless's survey: for an elementary abelian $2$-group $G$ of order
$2^m > 4$ and distinct $a,b \in G$, the $(2^m-2)$-order submatrix obtained by deleting
rows and columns $a,b$ has no transversal. Müyesser–Pokrovskiy generalise this: for
$G = (\mathbb{Z}_2)^k$, $a_1+a_2+b_1+b_2 = 0$, the subsquare
$(G\setminus\{a_1,a_2\}) \times (G\setminus\{b_1,b_2\})$ has no transversal.

**Consequence for this project.** These obstructions have order $|H|-2$, which is even,
and live in elementary abelian $2$-groups. They therefore do **not** occur in cyclic
groups, where the only obstruction should be a translate of an even-order subgroup.

> ⚠️ Naming correction: the second author is **Alipour** (publisher record,
> MathSciNet MR2079255). The spellings "Alireza" in Wanless's bibliography and in
> Müyesser–Pokrovskiy's reference list are errors.

### 1.5 The classical engine: Marshall Hall's diagonal theorem

**Theorem 6.5** of Wanless's survey (attributed to M. Hall Jr., 1952): let $L_G$ be the
Cayley table of a finite abelian group $G$ of order $n$ with identity $0$, and let
$b_1,\dots,b_n$ be a list of (not necessarily distinct) elements of $G$. Then $L_G$
possesses a diagonal whose symbols are $b_1,\dots,b_n$ (in some order) **iff**
$\sum_i b_i = 0$.

Consequences used in this project:
* the sum of the elements of an even-order cyclic group $H$ is its unique involution,
  which is nonzero, so $\mathrm{Cay}(H)$ has no transversal for even $|H|$ — this is
  exactly why Snevily's obstruction has even order;
* the Akbari–Alipour obstruction follows at once, since the sum of all but two elements
  of an elementary abelian $2$-group is never the identity.

### 1.6 Other machinery

* Kneser's theorem (1953): for finite abelian $G$ and nonempty $X,Y$,
  $|X+Y| \ge |X+H| + |Y+H| - |H|$ with $H$ the stabiliser of $X+Y$; in a cyclic group
  this yields $|X+Y| \ge \min(n, |X|+|Y|-1)$.
* Drisko (1998) / Aharoni–Berger (1999): rainbow matchings in bipartite graphs.
  ⚠️ We did **not** use these in a proof; they are mentioned only as the tool that a
  complete solution would most plausibly need, and we deliberately avoided asserting
  an exact statement we had not verified against the primary literature.

## 2. Adjacent problems considered and rejected as targets

| Problem | Why rejected |
|---|---|
| Erdős–Szekeres "happy ending" ($ES(n)=2^{n-2}+1$, Erdős problem #107) | Genuinely open and famous, but the open part is the *upper* bound; Suk (2017) gives $2^{n+o(n)}$, Holmsen–Mojarrad–Pach–Tardos (2020) give $2^{n+O(\sqrt{n\log n})}$. $ES(7)$ is open (33 ≤ ES(7) ≤ 113) and needs SAT-scale computation. No plausible attack in the available time. |
| Erdős–Straus ($4/n$ as three unit fractions, #242) | Open; verified for $n \le 10^{18}$ (Mihnea–Dumitru 2025); the residue-class covering approach is provably incomplete (Mordell: $n \equiv 1$ cannot be covered by polynomial identities). |
| Heilbronn's triangle problem (#507) | Best bounds: $(\log n)/n^2 \ll \alpha(n) \ll n^{-7/6+o(1)}$ (KPS 1982; Cohen–Pohoata–Zakharov 2024–25). Closing the log gap requires incidence geometry beyond this session. |
| Heilbronn–Nelson / chromatic number of the plane (#508) | Open; the Oct 2026 OpenAI release *claims* $\chi(\mathbb{R}^2) \ge 6$, unverified. |
| Erdős–Gallai cycle decomposition (#184) | Open (best known $O(n\log^* n)$, Bucić–Montgomery 2022). Out of reach. |
| Roth–Erdős–Turán additive bases (#28) | Open; even $r_A(n) \le k$ for all $n$ is open. |
| Rota's basis conjecture, rank 5 | Rank ≤ 4 settled (Kirchweger–Scheucher–Szeider, SAT/DRAT 2022); rank 5 remains open only for girth 2, 3 matroids, which timed out in that work (days of CPU). Not reachable here. |
| Grüttmüller's conjecture (completing partial transversals in $\mathrm{Cay}(\mathbb{Z}_n)$, $k=4$) | Open, but the machinery (iterative chain construction) is not accessible in the time budget. |

## 3. Sources consulted for status verification

* `erdosproblems.com` problem pages #2, #107, #184, #242, #507, #508 (fetched 22 Oct 2026).
* erdosproblems.com blog: "Top 10 Erdős Problems" (16 Apr 2026);
  "Erdős problems in the OpenAI proofs" (8 Oct 2026) — used **only** as a map of where
  unverified 2026 claims exist, never as a status oracle.
* Wanless's survey `https://users.monash.edu.au/~iwanless/papers/transurveyBCC.pdf`
  (read in full for §3, §6, §10).
* Müyesser–Pokrovskiy arXiv:2204.09666 v3 (HTML read).
* Snevily (1999) AMM paper (PDF read in full).
* Unpublished/AI-generated claims of Oct 2026 (OpenAI mathematics release; Harborth–Hill;
  Erdős–Straus "proofs" by Alomari, Dyachenko, Bradford) were located and are recorded
  in `docs/novelty_audit.md` as **claims**, not results.
