# Research log

Chronological record of the project. Written to preserve *failed* approaches as well
as successful ones; see `docs/proof_ledger.md` for the status of each individual
claim.

## 22 Oct 2026 — Phase 1: environment

* Windows workstation; Python 3.14.6 with `sympy` 1.14, `numpy` 2.4.6, `scipy` 1.18;
  `git` 2.53; `node` 24. **No LaTeX toolchain** (so `paper/main.tex` is provided as
  source and cannot be compiled here — recorded honestly in `README.md`).
  **No proof assistant** (Lean/Coq/Isabelle) available; hence no formalisation.
* GitHub CLI `gh` present and authenticated as `daveaddams91-dev` with scopes
  `gist, read:org, repo, user, workflow`. No MCP GitHub server is configured, so the
  repository is created via `gh` CLI rather than MCP tools.
* Working directory `C:\Users\davea\Downloads\c2` was **not** a git repository; a fresh
  repository was initialised in place.

## Phase 2 — candidate discovery and portfolio

Searched broadly (web search + the curated `erdosproblems.com` database + three
parallel reconnaissance agents covering combinatorics/graph theory, number theory,
and Latin-square/group-table theory).

Portfolio scored with the weighted scheme in the mission (significance 25 %,
originality potential 20 %, attack-route plausibility 20 %, conceptual advance 15 %,
clarity 10 %, community relevance 10 %):

| Candidate | Signif. | Attack | Verdict |
|---|---:|---|---|
| Erdős–Szekeres happy ending (#107) | 10 | 2 | rejected: upper bound needs Suk-level breakthrough |
| Erdős–Straus (#242) | 9 | 3 | rejected: covering approach provably incomplete |
| Heilbronn (#507) | 9 | 2 | rejected: needs incidence geometry |
| Erdős–Gallai cycle decomposition (#184) | 8 | 3 | rejected: `log*` removal out of reach |
| Rota's basis conjecture, rank 5 | 8 | 4 | rejected: SAT scale out of reach |
| Covering systems, minimum modulus (#2) | 6 | 5 | rejected: quantitative gap 42 vs 616 000, both directions hard |
| **Snevily even-order conjecture (cyclic)** | **7** | **7** | **selected** |

Rationale for the selection: the conjecture is *classical and still open*, the
statement is short and exactly quantified, the surrounding theory is self-contained
(group theory + Cauchy–Davenport), and — decisively — the even case had **no published
partial progress at all** for small orders, while the odd-order sub-case was
completely untouched. A large amount of the machinery needed (Marshall Hall's
diagonal theorem, Kneser, Akbari–Alipour) was already identified in the survey
literature, so a self-contained partial resolution was realistic.

## Phase 4 — state of the art reconstruction

Read in full: Wanless's survey (§3, §6, §10), Müyesser–Pokrovskiy (Invent. Math.
2025, arXiv:2204.09666v3), Snevily (AMM 1999). Established the precise gap:

* the odd-order case of Snevily's conjecture (Conj. 3) is **solved** (Arsovski 2011);
* the even-order case (Conj. 1) is **open**, with the classification known only for
  "sufficiently large" subsquares (Müyesser–Pokrovskiy 2025, $n_0$ not made
  explicit);
* no published results for small orders in the even case.

## Phase 5–7 — exploratory computation and structure discovery

Scripts written (all in `experiments/src/`):

1. `snevily_scan.py` — for even $n \le 12$, $k \le 4$: enumerate all $(A,B)$ and
   classify transversal-free pairs.
   **Finding:** every transversal-free pair has $A,B$ translates of a common
   even-order subgroup; **no** transversal-free pair occurs at odd $k$.
2. `transversal_search.py` — fast backtracking transversal counter; same finding for
   even $n \le 14$, $k \le 4$, plus the parity distribution of the number of
   transversals. **Finding:** the parity of the number of transversals is *not*
   uniform (e.g. $\mathbb{Z}_4$, $k=3$: all 16 subsquares have an *even* number of
   transversals, all positive). **This killed the "odd number of transversals" route**
   — a parity argument cannot prove existence here.
3. `hall_subsquare_test.py` — tested a candidate generalisation of Marshall Hall's
   theorem to subsquares ("$A\times B$ has a diagonal with prescribed symbol
   multiset iff the sums match"). **Finding:** false (121 037 counterexamples in the
   range tested). Recorded as a **refuted** hypothesis; this is why the final proof
   does not use a "prescribed symbols" criterion.
4. `sum_criterion_test.py` — tested the weaker "there is a $k$-subset of $A+B$ with
   the right sum" criterion. **Finding:** the sum condition is necessary but *not*
   sufficient (fails for $\mathbb{Z}_4$, $k=4$), so it cannot by itself yield a
   transversal.
5. `verify_conjecture.py` — the main verifier: checks Snevily's conjecture, the
   involution criterion and periodicity for the ranges recorded in
   `results/verification_report.md`.
6. `abelian_scan.py` — enumerates **all** finite abelian groups (invariant-factor
   decomposition) up to a given order and checks transversals for $k \le 4$.

## Phase 6 — proof development

### Attempt 1 (failed): parity of the number of transversals
See item 2 above: the parity is not uniform, so this approach cannot distinguish
"has a transversal" from "has an odd number of transversals". **Abandoned.**

### Attempt 2 (failed): Marshall Hall's theorem generalised to subsquares
See item 3 above. **Refuted by exhaustive search; abandoned.** The classical theorem
applies to the *full* table only.

### Attempt 3 (failed): local-search / swap argument for the general odd-$k$ case
Idea: pick a bijection $\varphi : A \to B$ maximising the number of distinct symbols;
if a collision occurs between rows $a,a'$ with $a - a' \neq t$ ($t$ = involution),
swapping $\varphi(a), \varphi(a')$ makes those two symbols distinct (the two new
symbols coincide only if $2(a-a')=0$). **Failure:** the swap can *increase* the total
number of collisions elsewhere: with multiplicities $r\ge2$ of the collided symbol and
$m_u,m_v$ for the two new symbols, the collision count changes by $m_u+m_v-1 \ge 0$,
so no monotone potential was found. The observation itself (that a swap fixes a
non-$t$-type collision) is the reason the *structure* of the obstruction must be
$t$-type, i.e. periodic — this is what motivated the involution criterion.
**Abandoned as a proof technique; retained as motivation.**

### Attempt 4 (failed as stated): the Aharoni–Haxell rainbow-matching route
The plan was: a transversal is a *rainbow* perfect matching in the properly edge-
coloured complete bipartite graph $K_{A,B}$ (edge $(a,b)$ coloured $a+b$); apply a
rainbow-matching criterion; show its hypotheses reduce (via Cauchy–Davenport) to a
periodicity statement about $A$ and $B$.
**Failure:** I could not verify the exact statement and hypotheses of the relevant
rainbow-matching theorem from a primary source, and I found a concrete example
(the Cayley table of $\mathbb{Z}_4$) in which the hypothesis I was using (forbidding
$|X'|-1$ colours) is satisfied while no rainbow perfect matching exists. Rather than
assert an unverified theorem, the route was demoted to a clearly-labelled *proposed
attack* in §5.3 of the paper, with the missing step isolated as Lemma 5.
**Not used in any proof.**

### Attempt 5 (succeeded): order $3$ by complete case analysis
Normalise $A = \{0,x,y\}$, $B = \{0,u,v\}$ (independent translation of $A$ and $B$ is
harmless) and list the six diagonals explicitly. Assuming all six fail, split on how
$D_1 = (0, x+u, y+v)$ fails:
* $x+u = 0$ ⟹ $D_3 = (v,0,y)$ fails ⟹ $v = y$ ⟹ $D_5$ fails ⟹ $2x=-y$ ⟹
  $D_6$ fails ⟹ $2x=y$ ⟹ $2y=0$ ⟹ $D_2 = (-x,x,2y)$ cannot fail ⟹ contradiction;
* $y+v = 0$: symmetric to the previous case;
* $x+u = y+v = s \neq 0$ ⟹ $D_2 = (u,x,s)$ fails ⟹ $u=x$ ⟹ $v=2x-y$ ⟹ $D_3$ fails
  ⟹ $2x=2y$ ⟹ $D_5=(x,3x-y,y)$ fails ⟹ $y=2x$ or $3x=2y$, both contradicting
  $2x=2y$ together with $x,y\neq0$.
The argument uses only commutativity of $G$.

### Attempt 6 (succeeded): order $2$ classification
Two diagonals; both fail iff $2(b_1-b_2)=0$ and $a_1-a_2=b_1-b_2$, i.e. iff $A$ and
$B$ are translates of the same order-$2$ subgroup. (The subagent's report had derived
this; it was re-derived independently and re-verified computationally.)

### Attempt 7 (succeeded): the Hall-type robustness lemma
Claim: for $A,B\subseteq\mathbb{Z}_n$, $X'\subseteq A$ with $|X'|=s$, and any set
$F$ of $s-1$ symbols, the cells with symbol outside $F$ contain a matching saturating
$X'$. Proof by Hall + Cauchy–Davenport (Kneser). This is the one genuinely new
general-purpose tool obtained, and it is what makes the "periodicity is the only
obstruction" story precise.

## Phase 8–9 — generality audit and independent reconstruction

* Every exceptional case was checked explicitly: $k=1$ (trivial, one cell),
  $k=2$ (complete classification), $k=3$ (complete proof), $n=2$ (only $k\le2$),
  $n$ odd (Snevily Conj. 1's odd case is solved by Arsovski; our Theorem 1 covers it
  anyway for $k=3$).
* Theorem 1 was re-derived from the definitions in a different order (by
  "which diagonal fails first" rather than by the case split above) as a check.
* The classification of order-2 obstruction was checked against the general theory
  (Marshall Hall's sum criterion): the sum of the elements of an even-order cyclic
  group is its unique involution, so $\mathrm{Cay}(H)$ has no transversal for even
  $|H|$ — consistent.

## Phase 10–13 — review, novelty audit, manuscript

Three review personas were run against the draft (see `docs/adversarial_reviews.md`);
each objection and its resolution is recorded there. The novelty audit
(`docs/novelty_audit.md`) records the searches performed and the caveats.

### Phase 10 (self-audit) — defects found and repaired before the personas ran

1. **The "odd ⇒ not periodic" inference was false.** An odd-cardinality set *can* be a
   union of cosets of an odd-order subgroup (e.g. $\{0,2,4\}\subset\mathbb{Z}_6$ is a
   coset of the order-$3$ subgroup). The chain "aperiodicity-failure $\Rightarrow$
   periodicity $\Rightarrow$ (odd $\lvert A\rvert$) $\Rightarrow$ contradiction" was
   therefore broken. **Repair:** the odd-order corollary is now derived from *even-order*
   periodicity (Observation 5.2 $\Rightarrow$ Corollary 5.3), and the missing statement
   was rewritten as the **involution criterion** (Lemma 5.2: no transversal
   $\Rightarrow$ $A+t=A$, $B+t=B$ with $t=n/2$), with the implication proved as
   Proposition 5.3.
2. **The claimed computational range was infeasible.** The first attempt (even
   $n\le40$, $k\le6$, no pruning) was estimated at $\sim10^{6}$ core-hours. **Repair:**
   a `--max-pairs` guard was added (skipped cells are *reported*, not silently
   dropped); the verified range is now stated exactly and the raw log committed.
3. **The paper's header comment claimed full machine verification of the
   mathematics**, contradicting the reproducibility section. **Repair:** corrected.

### Phase 10 (reviewer personas) — substantive objections

The senior-editor persona returned a full report (recorded in
`docs/adversarial_reviews.md`) and identified, in addition to the above:

4. **The state of the art was misstated.** Müyesser–Pokrovskiy's threshold $n_0$ is on
   the **subsquare size** $|A|=|B|=n$, not on the order of the ambient group (their
   Theorem 1.5 is even stated for arbitrary groups). The project had presented a
   *bounded-size residual* as an "untouched infinite class". **Repair:** the framing
   was corrected everywhere; the project now presents itself as working in the
   bounded-size regime that the published theorem leaves open.
5. **The title stated a false claim** ("Odd-order subsquares ... have transversals" —
   false for $\mathbb{Z}_4$, $k=4$). **Repair:** retitled, and the abstract rewritten
   to the defensible claim.
6. **The missing lemma was already implied by a published conjecture** (M&P's
   Conjecture 7.1), so presenting it as "the exact statement our analysis points to"
   misattributed priority. **Repair:** the manuscript now says explicitly that L5 is a
   special case of that published conjecture, and the contribution is framed as
   isolating what must be proved in the residual regime.
7. **The novelty claim on the Hall-type lemma (L3) was not defensible** (it is a
   three-line consequence of Cauchy–Davenport and is used in no proof). **Repair:**
   the claim is withdrawn in the abstract, the novelty audit and the prior-work
   section.
8. **Prior art was missing** (Fanaï, Gao–Wang, van Rees, Cavenagh–Wanless,
   Kuhl–McGinn–Schroeder). **Repair:** all five are now cited with explicit
   statements of what they do and do not subsume; two of the bibliographic entries are
   flagged as *cited from a reviewer report and not independently verified*.
9. **The non-cyclic extension of L5 is false** (the Akbari–Alipour obstruction). This
   was already noted in the manuscript, but the editor's argument was sharper and has
   been recorded as Remark 5.4.

The reviewer's remaining objections (no independent verification of the hand proofs;
novelty of the $3\times3$ statement not established; the small computational range)
are recorded as *unresolved* in `docs/adversarial_reviews.md` and in
`docs/limitations.md`.

### Phase 10 (proof auditor) — a false lemma and a false symmetry, both repaired

The proof-auditor persona returned a full report (recorded in
`docs/adversarial_reviews.md`) and found two defects that invalidate statements as
previously written:

1. **Lemma L3 (the Hall-type hypothesis check) was FALSE.** The proof used
   $|X+Y|\ge\min(n,|X|+|Y|-1)$ for cyclic groups; that is the *Cauchy\u2013Davenport*
   bound and is valid only for **prime** $n$ (or for aperiodic sumsets); for general
   $\Z_n$ only Kneser's form holds. The audit supplied the counterexample
   ($\Z_4$, $A=B=\{0,1,2\}$, $X'=A$, $F=\{0,2\}$) and showed that the prime-modulus
   version is true. **Repair:** L3 restricted to prime $n$ with a corrected proof; the
   composite-modulus version retracted; a regression test added that checks the prime
   version and asserts the composite counterexample.
2. **The Case II reduction in the $3\times3$ proof used a false symmetry.** Swapping
   $A$ and $B$ does not turn Case II into Case I. **Repair:** the correct symmetry
   (simultaneous relabelling of the two non-base elements of $A$ and of $B$) is used
   instead, and it was verified symbolically by the auditor.
3. **The "exact verified range" was overstated in six documents** ($k=3$ stops at
   $n=22$, not $n=38$; 49 of 114 cells were skipped). **Repair:** corrected everywhere,
   and the script now reports skipped cells loudly.
4. Smaller defects (algebra slip, ill-typed observation, `is_periodic` implementing a
   different definition from Def. 2.2, wrong group count, cross-reference drift,
   `proofs/`-mirror divergence) were also repaired; see the table in
   `docs/adversarial_reviews.md`.

## Known gaps at the end of the project

* The general odd-$k$ case (Corollary 1.4 of the paper) is **not** proved; it is
  proved for subsquares of order $3$ and verified computationally over the stated
  range.
* Lemma 5.2 (the involution criterion) is **open**; it is the single missing step.
* Even orders $k\ge4$ are not classified.
* No formal verification was performed (no proof assistant in the environment).
* The manuscript has not been typeset (no LaTeX available); the `.tex` source is
  checked by a static checker (`experiments/tests/check_tex.py`) only.
