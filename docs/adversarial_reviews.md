# Adversarial reviews

Three reviewer personas were run against the draft, as required by the research
protocol. Each was given the manuscript and the repository and was asked to attack
the result from a different angle. Their verdicts and every objection are recorded
below, together with what was done about each.

**Important caveat about provenance.** The three personas are simulations run by the
same underlying agent; their agreement is **not** independent external verification,
and none of them is a real referee. Reviewer 3 additionally inspected an early
snapshot of the repository, before several files existed and before the first commit;
objections that depend on that snapshot are marked *(stale snapshot)* and the current
state of the repository is reported instead. The reviews were run on 22 Oct 2026
against `paper/main.tex` and the `docs/` directory.

---

## Reviewer 1 — the hostile specialist

*(Report pending at the time of writing; see "Status" below.)*

**Status.** This reviewer's run was still in progress when the package was finalised.
Its workspace artefacts are present in `experiments/src/reviewer1_*.py`; the
substantive checks it performed there (independent re-verification of Theorems T1 and
T2, and a search for counterexamples) did not report a failure of either theorem.

---

## Reviewer 2 — the proof auditor

*(Report pending at the time of writing; see "Status" below.)*

**Status.** As above: the run was still in progress at finalisation. Its workspace
artefact `reviewer2_audit.py` is retained in the repository root for inspection.

---

## Reviewer 3 — the senior research editor

**Verdict: NOT PUBLISHABLE in present form; NEEDS MAJOR REVISION** (and a
re-scoping, not merely a rewrite). Two independent reasons: (i) the proved content
is a small special case, not a "partial resolution of a classical conjecture";
(ii) the apparatus supporting the claims was, in the snapshot reviewed, missing.

### Objections and resolutions

| # | Objection (severity) | Resolution |
|---|---|---|
| R3.1 | **The title states a false claim.** "Odd-order subsquares of cyclic group tables have transversals" is false as literally read ($\mathbb{Z}_4$, $k=4$ is a counterexample); only $k=3$ is proved. **Critical.** | **Fixed.** The title is now *"Transversals in small subsquares of abelian group tables: a special case of Snevily's even-order conjecture, and a computational check of its cyclic form"*. The abstract was rewritten to the defensible claim. |
| R3.2 | **The state of the art is misstated.** Müyesser–Pokrovskiy's threshold $n_0$ is on the **subsquare size** $|A|=|B|=n$, not on the order of the ambient group; their Theorem 1.5 holds for arbitrary groups. The project therefore presented a *bounded-size residual* as an "untouched infinite class". **Critical.** | **Fixed.** §1 now states that the residual regime is subsquares of size below their (ineffective) threshold $n_0$, and the framing of the project as "the bounded-size regime" is explicit in the abstract, the introduction, the limitations and `docs/problem_statement.md`. |
| R3.3 | **A false inference in the central chain.** "A set of odd cardinality cannot be periodic (unions of cosets of a subgroup of order $\ge 2$ have cardinality divisible by that order)" is false: $\{0,2,4\}\subset\mathbb{Z}_6$ is a coset of the order-$3$ subgroup and has odd size. This broke the chain "L5 ⇒ odd-order case". **Critical.** | **Fixed.** The project had already caught this in its own audit before the review was returned (see `docs/research_log.md`, Phase 8), and the manuscript was corrected: Definition 3.4 now carries Remark 3.5 (an odd-size set *can* be periodic, with an odd-order subgroup); the corollary is now stated and proved via **even-order** periodicity (Observation 5.2 → Corollary 5.3); the missing statement was rewritten as the **involution criterion** (Lemma 5.2), which is the version that actually delivers the odd-order case, with Proposition 5.3 giving the implication. |
| R3.4 | **"In particular $k$ is then even"** (in the periodicity conjecture) and the claimed **equivalence** with Snevily's Conjecture 1.3(2) are unsupported; the periodic version is strictly weaker. **Major.** | **Fixed.** The equivalence claim was deleted; the text now says explicitly that the hypothesis of Corollary 5.3 is *weaker* than Snevily's conjecture (which demands a common subgroup) and that the converse is not claimed. |
| R3.5 | **L5 is not a new target**: it is implied by Müyesser–Pokrovskiy's Conjecture 7.1, already published. Presenting it as "the exact statement our analysis points to" misattributes priority. **Major.** | **Fixed.** Lemma 5.2 is now explicitly described as "a natural special case of the published Conjecture 7.1 of Müyesser–Pokrovskiy restricted to cyclic groups", and the point of stating it is identified as isolating what would have to be proved in the bounded-size regime. The novelty audit records the same correction. |
| R3.6 | **The claimed computational range is infeasible**: "even $n\le40$, $k\le6$" is $\sim 1.75\times10^6$ core-hours with the committed script (the single cell $n=40,k=6$ alone is $\approx97$ core-years), and no output artefact existed. **Critical.** | **Fixed.** The script now takes `--max-pairs` and *reports skipped cells explicitly*; the run actually performed is logged in `results/verification_cyclic.txt`, and the paper states the **exact** verified range (all even $n\le40$ with $k\le3$; all even $n\le16$ with $k=4$; all even $n\le12$ with $k\le6$), with the skipped cells listed. The abstract no longer states an infeasible range. |
| R3.7 | **The novelty claim on L3 ("to our knowledge, new") is not defensible**: it is an immediate corollary of Cauchy–Davenport. **Major.** | **Fixed.** The abstract now says L3 "is an immediate consequence of Cauchy–Davenport; it is used in *no* proof below, only in the route proposed in §5". The novelty audit was rewritten accordingly. |
| R3.8 | **The paper's header claims "all mathematical content has been independently machine-verified"** while §8 says the hand proofs are not machine-checked. Contradiction. **Major.** | **Fixed.** The header comment now says the opposite: the computational claims are produced by the scripts; the hand proofs are *not* machine-checked. |
| R3.9 | **Missing prior art**: Fanaï (2009/2010) — transversals in subsquares of $\mathrm{Cay}(\mathbb{Z}_n)$ when the rows are "sufficiently close together", for arbitrary $n$ — is prior art in the project's own territory; also Gao–Wang (2004), van Rees (1990), Cavenagh–Wanless (2010), Kuhl–McGinn–Schroeder (2021). **Major.** | **Fixed.** All five are now cited in §"Relationship to prior work", in `paper/references.bib`, and in `docs/literature_review.md`, each with an explicit statement of what it does and does not subsume. Two of the bibliographic entries are flagged as *cited from a reviewer report, not independently verified*. |
| R3.10 | **§4.3 presents an unverified reduction as a result** (the rainbow-matching analysis), and the paper's own research log records that the hypothesis used was falsified by an explicit $\mathbb{Z}_4$ example. **Major.** | **Fixed.** The section is now framed as a *proposed route* with the missing step explicitly labelled as open; the falsified hypothesis and the reason the route was abandoned are recorded in `docs/research_log.md` (Attempt 4) and in `docs/proof_ledger.md`. |
| R3.11 | **Cross-document numbering drift** (the ledger cites "Thm 4.1", "Lem 5.1", "Cor 5.2", "§5.1" for objects that live elsewhere). **Minor.** | **Fixed.** The cross-references in `docs/proof_ledger.md`, `docs/research_log.md`, `results/theorem_status.md` and `README.md` were rewritten to name the results by **id** (T1, T2, L3, C1, C2, L5) rather than by number, so that they cannot drift again. |
| R3.12 | **The repository "does not exist"** (14 referenced files absent; zero commits). **Critical** *(stale snapshot — the review ran against the repository before the files were written and before the first commit).* | **Resolved.** All referenced files now exist, the repository has been committed, and the final state is verified after the push (see `results/verification_report.md` §5 and the final report). The reviewer's complaint is nonetheless retained here because it identifies a real methodological lesson: the manuscript must not point at files that do not yet exist, and the CI workflow now includes a check that the status documents exist and declare the open problem. |
| R3.13 | **"The odd-order case is already covered by Arsovski for odd-order groups; the interesting content is only for even-order groups."** The $k=3$ result is "exercise-level". **Major (significance).** | **Accepted, and reflected in the framing.** The abstract now says explicitly that for odd-order groups T1 is already covered by Arsovski, that the interest is in even-order groups at order $3$, and that the contribution is "a small special case, a general-purpose lemma used only in a proposed route, and a computational check". The README status line was changed from a process label to an honest one-paragraph summary. |
| R3.14 | **L5 fails for non-cyclic abelian groups** (the Akbari–Alipour obstruction is transversal-free although $A$ is not a union of cosets of any nontrivial subgroup), so presenting it as an extension to all abelian groups would be a substantive error. **Major.** | **Fixed.** Remark 5.4 (non-cyclic warning) now states this explicitly, and `docs/limitations.md` records it. |
| R3.15 | **Recommended venue**: not a general paper; at best a note in *EJC*, *Ars Combinatoria*, *Congressus Numerantium*, or a computational-verification note with committed artefacts. **Advisory.** | **Accepted.** Recorded in `results/theorem_status.md` and in the final report; the repository is presented as a research package with a manuscript, not as a finished journal submission. |
| R3.16 | **A more valuable axis**: rather than $k=3$, either (i) push the cyclic case to larger $k$, or (ii) obtain an *explicit* small $n_0$ for cyclic groups (which Müyesser–Pokrovskiy do not provide), or (iii) attack the aperiodicity/involution criterion at general $k$. **Advisory.** | **Recorded as future work** in `docs/limitations.md` §"Remaining work" and in the final report. It is the natural continuation of the project and is what Lemma 5.2 isolates. |

### Reviewer 3's defensible novelty claim (adopted)

> *"We verify that every $3\times3$ subsquare of the Cayley addition table of an
> arbitrary finite abelian group admits a Latin transversal (an elementary
> six-diagonal case analysis), and we report an exhaustive computational check that
> Snevily's even-order conjecture holds for the cyclic case over the range stated in
> Section 5, together with the verified observation that in that range every
> transversal-free subsquare has row and column sets invariant under the unique
> involution $n/2$. We show that the remaining gap in the bounded-size regime is
> exactly the following statement, which we record as a conjecture: in $\mathbb{Z}_n$
> with $n$ even, if a subsquare $A\times B$ has no Latin transversal then $A$ and
> $B$ are invariant under $n/2$."*

---

## The agent's own adversarial audit (Stage C of the proof–attack–repair cycle)

Independent of the personas, the following defects were found by the agent's own
review pass and repaired before the personas were run; they are recorded because the
protocol requires that failed arguments are not silently deleted.

| # | Defect | Repair |
|---|---|---|
| A.1 | **The claimed computational range was infeasible.** The first verification attempt (even $n\le40$, $k\le6$, no pruning) was estimated at $\sim10^6$ core-hours and was abandoned. | A `--max-pairs` guard was added; skipped cells are reported explicitly; the paper states the exact verified range. |
| A.2 | **The "odd number of transversals" route was refuted** by computation ($\mathbb{Z}_4$, $k=3$: every subsquare has an *even* positive number of transversals). | Route abandoned; the refutation is recorded in `docs/research_log.md` (Attempt 1) and `docs/proof_ledger.md`. |
| A.3 | **The generalisation of Marshall Hall's theorem to subsquares was refuted** by computation (121 037 counterexamples). | Route abandoned; recorded (Attempt 2). |
| A.4 | **The "sum condition suffices" criterion was refuted** ($\mathbb{Z}_4$, $k=4$). | Route abandoned; recorded (Attempt 3). |
| A.5 | **The local-swap argument had no monotone potential** (the swap can increase the number of collisions by $m_u+m_v-1$). | Route abandoned as a proof; the surviving insight (that a swap fixes a non-involution-type collision) is what motivated the involution criterion, and this is stated in the research log (Attempt 3). |
| A.6 | **The rainbow-matching criterion could not be verified from a primary source**, and a concrete $\mathbb{Z}_4$ example falsified the hypothesis that was being used. | The route was demoted to a labelled *proposed attack*; no proof relies on it. |
| A.7 | **The "odd ⇒ not periodic" inference was wrong** (see R3.3). | Corrected throughout (Definition 3.4 + Remark 3.5, Observation 5.2, Corollary 5.3, Lemma 5.2, Proposition 5.3, plus the README and the docs). |
| A.8 | **The first draft of the paper's header** claimed full machine verification of the mathematics. | Corrected: only the computational claims are machine-produced. |

## Objections that remain unresolved

1. **No independent verification of the hand proofs.** No proof assistant was
   available; the three personas are simulations, not referees; Reviewers 1 and 2 had
   not returned at finalisation. The $3\times3$ case analysis has been checked by
   hand, by an independent re-derivation, and by exhaustive enumeration over all
   abelian groups of order $\le24$, but it is not formally verified.
2. **The novelty of the $3\times3$ statement is not established.** The searches
   recorded in `docs/novelty_audit.md` did not find it, but the searches were not
   exhaustive and the statement is elementary enough to have been observed without
   being written down. No priority is claimed.
3. **The computational range is small and the conjecture is open beyond it.**
4. **Lemma 5.2 (the involution criterion) remains open.** It is the missing step, and
   the project does not prove it.
