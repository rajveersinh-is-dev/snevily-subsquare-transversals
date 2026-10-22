# Transversals in small subsquares of abelian group tables

A self-contained study of a small special case of **Snevily's even-order conjecture**
(1999) on Latin transversals of subsquares of Cayley addition tables, together with
an exhaustive computational check of its cyclic form.

> **Status: a modest special case, not a resolution.** The general conjecture is
> **not** solved. What is proved here is the $3\times3$ case (for all finite abelian
> groups) and the complete $2\times2$ classification; what is established by
> computation is the conjecture over a stated finite range. The single statement that
> would settle the remaining gap is identified and recorded as a conjecture.
> See [`results/theorem_status.md`](results/theorem_status.md) for the authoritative
> status of every claim, and [`docs/limitations.md`](docs/limitations.md) for what is
> *not* proved.

## The problem

Let $G$ be a finite abelian group and $A,B\subseteq G$ with $|A|=|B|=k$. The
**subsquare** $A\times B$ of the Cayley addition table of $G$ consists of the rows
indexed by $A$, the columns indexed by $B$, and the symbol $a+b$ in cell $(a,b)$.
A **Latin transversal** is a set of $k$ cells, one per row, one per column, with all
symbols distinct.

**Snevily's conjecture (1999, Conjecture 1, cyclic case).** If $G\cong\mathbb{Z}_{2m}$
has even order then $A\times B$ has a Latin transversal *unless* $A$ and $B$ are
translates of a common even-order subgroup.

This is open. The most recent result (Müyesser–Pokrovskiy, *Invent. Math.* 2025)
proves the classification for subsquares of **size** $|A|=|B|=n\ge n_0$ (their
Theorem 1.5 is even stated for arbitrary finite groups), where $n_0$ is an absolute
constant they do not make explicit; their Conjecture 7.1 asks for the same statement
at all sizes, and their §7 says it *"would be interesting to reprove them for all $n$
using different methods"*. **The open regime is therefore a bounded range of
subsquare sizes**, and that is the regime this project works in.

## What this project establishes

| ID | Result | Status |
|---|---|---|
| **T1** | Every $3\times3$ subsquare of the Cayley addition table of **any** finite abelian group contains a Latin transversal | **Proved** (hand proof) |
| **T2** | A $2\times2$ subsquare of $\mathrm{Cay}(G)$ has no transversal **iff** its row set and column set are translates of the same order-$2$ subgroup | **Proved** (hand proof) |
| **L3** | *Hall-type hypothesis check* for **prime** $n$: for $A,B\subseteq\mathbb{Z}_n$, $X'\subseteq A$ with $\lvert X'\rvert=s$, and any $s-1$ forbidden symbols, the cells of $A\times B$ with symbol outside the forbidden set contain a matching saturating $X'$ | **Proved** (from Cauchy–Davenport) for prime $n$; the composite-modulus version is **false and retracted**; used in **no** proof here |
| **T4** | Snevily's cyclic conjecture holds for all even n <= 40 with k <= 2; all even n <= 22 with k = 3; all even n <= 16 with k = 4; all even n <= 12 with k in {5,6} (13,779,371 pairs examined); every transversal-free subsquare in that range is invariant under the involution $n/2$ and has **periodic** row and column sets | **Machine-verified** |
| **L5** | *The involution criterion*: if $\mathrm{Cay}(\mathbb{Z}_n)_{A,B}$ has no transversal then $A+t=A$ and $B+t=B$ with $t=n/2$ | **OPEN** — the single missing statement (a special case of the published Conjecture 7.1 of Müyesser–Pokrovskiy) |

**Why L5 matters.** The obstruction in Snevily's conjecture has *even* order (a
translate of an even-order subgroup). A set of odd cardinality can never be a union
of cosets of an even-order subgroup (such a union has cardinality divisible by the
even number $|H|$). Hence **L5 would prove that every odd-order subsquare of
$\mathrm{Cay}(\mathbb{Z}_n)$ has a transversal** — for the subsquare sizes below
the published threshold $n_0$, which is where the open regime lies. T1 and T4 are
partial confirmations of this picture.

*Note:* an odd-cardinality set *can* be a union of cosets of an **odd**-order
subgroup (e.g. $\{0,2,4\}\subset\mathbb{Z}_6$ is a coset of the order-$3$ subgroup);
what is excluded is only *even*-order periodicity. This distinction was corrected
during the review phase — see `docs/adversarial_reviews.md`.

## Repository layout

```
README.md                     this file
LICENSE                       MIT
CITATION.cff                  citation metadata
docs/
  problem_statement.md        exact statements, definitions, the gap addressed
  literature_review.md        verified status of every source, with dates
  novelty_audit.md            what is claimed as new, and the searches behind it
  proof_ledger.md             status of every lemma and every refuted hypothesis
  research_log.md             chronological record, including failed approaches
  adversarial_reviews.md      three reviewer personas: objections and resolutions
  limitations.md              what is NOT proved
paper/
  main.tex                    manuscript (source; no LaTeX toolchain in the build env)
  references.bib              bibliography
proofs/
  definitions.md              notation
  lemmas.md                   auxiliary results with proofs
  main_proof.md               the proofs of T1, T2, L3
experiments/
  src/                        verification scripts (Python 3, standard library only)
  tests/                      regression tests for the scripts
results/
  theorem_status.md           authoritative status table
  verification_report.md      what was run, what it printed, what it establishes
```

## Reproducing the computations

Python 3.9+ (tested on 3.14). No third-party packages are required by the scripts in
`experiments/src/`.

```bash
# Full verification of the cyclic conjecture + structural criteria.
# The --max-pairs guard makes the run terminate; skipped cells are reported.
python experiments/src/verify_conjecture.py --nmax 40 --kmax 6 --max-pairs 4000000 \
       --json results/verification_cyclic.json

# Independent re-check of the order-3 theorem over ALL finite abelian groups up to order 24
python experiments/src/abelian_scan.py --maxorder 24 --kmax 3

# The order-4 refinement in abelian groups (cyclic order-4 subgroups only)
python experiments/src/abelian_k4_check.py --maxorder 10

# Regression tests (fast) and the static LaTeX sanity checker
python experiments/tests/test_all.py
python experiments/tests/check_tex.py
```

The manuscript is provided as LaTeX source. **No LaTeX distribution was available in
the research environment, so the paper has not been typeset here**; the mathematical
content is complete and the source has been reviewed by eye only.

## Distinguishing software correctness from mathematical correctness

The scripts in `experiments/` *check finite instances*. A passing run establishes only
that the enumerated instances behave as reported — it does **not** establish any
theorem. The two hand proofs (T1, T2) and the Kneser-based proof (L3) are the
mathematical content; the computations corroborate them and explore the range in which
the conjecture holds.

## Honest summary

This is a **small special case**, not a resolution: the $3\times3$ case of Snevily's
conjecture proved from scratch for all finite abelian groups, the complete $2\times2$
classification, one elementary lemma that is used in no proof, an exhaustive
machine-verified range of 13.8 million subsquares, and a precise identification of the
one missing statement (the involution criterion) that would settle the odd-order
subsquares in the bounded-size regime left open by Müyesser–Pokrovskiy. It is **not**
a resolution of Snevily's conjecture, and the repository says so in every
status-bearing file.

## Licence

MIT — see [`LICENSE`](LICENSE).
