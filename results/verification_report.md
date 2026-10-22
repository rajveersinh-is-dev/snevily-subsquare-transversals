# Verification report

What was actually run, with what code, and what the output was. Reproduce with the
commands in `README.md`. All scripts use only the Python standard library.

## 1. Environment

* Windows, Python 3.14.6 (scripts are 3.9+ compatible; no third-party imports).
* No proof assistant and no LaTeX toolchain were available, so **no formal
  verification** and **no typeset PDF** are part of this package.

## 2. Scripts

| Script | Purpose |
|---|---|
| `experiments/src/verify_conjecture.py` | For even $n$ and $k$: enumerate all pairs $(A,B)$ with $\lvert A\rvert=\lvert B\rvert=k$; count Latin transversals by backtracking; check (a) Snevily's cyclic conjecture, (b) involution invariance $A+t=A$, $B+t=B$ with $t=n/2$, (c) periodicity of $A$ and $B$. |
| `experiments/src/abelian_scan.py` | Enumerate **all** finite abelian groups (invariant-factor decomposition) up to a given order and check the same for $k\le3$. |
| `experiments/src/transversal_search.py` | Backtracking transversal counter with parity statistics (used to *refute* the "odd number of transversals" hypothesis). |
| `experiments/src/snevily_scan.py`, `snevily_scan2.py` | First-pass scans that identified the structure (obstruction = translate of an even-order subgroup; no obstruction at odd $k$). |
| `experiments/src/hall_subsquare_test.py` | Tests and **refutes** the proposed generalisation of Marshall Hall's diagonal theorem to subsquares. |
| `experiments/src/sum_criterion_test.py` | Tests and **refutes** the "sum condition suffices" candidate criterion. |
| `experiments/tests/test_all.py` | Fast regression tests (small ranges) that assert the key structural facts. |

## 3. Runs performed on 22 Oct 2026

### 3.1 Cyclic verification

```
python experiments/src/verify_conjecture.py --nmax 40 --kmax 6 --max-pairs 4000000 \
       --json results/verification_cyclic.json
```

Output: `results/verification_cyclic.txt`; machine-readable summary in
`results/verification_cyclic.json`. The run enumerates every pair $(A,B)$ in the
stated range; pairs whose number would exceed `--max-pairs` are explicitly **skipped
and reported as skipped** (not silently omitted).

**Actual outcome (exit code 0, i.e. no violations):**

```
pairs examined: 13779371
violations of Snevily's cyclic conjecture: 0
violations of the t-invariance structural lemma: 0
violations of the periodicity criterion: 0
```

**Verified range** (all cells outside it were skipped and are listed as skipped in the
log):

| $k$ | verified for |
|---|---|
| $1,2$ | every even $n\le 40$ |
| $3$ | every even $n\le 38$ |
| $4$ | every even $n\le 16$ |
| $5,6$ | every even $n\le 12$ |

The ceiling is imposed by the $O(\binom nk^2)$ cost of the exhaustive enumeration:
the single cell $n=40,k=6$ would require $1.47\times10^{13}$ pairs, i.e. roughly
$10^6$ core-hours with the committed script. An earlier draft of the manuscript
claimed the range "even $n\le40$, all $k\le6$"; that claim was **infeasible** and has
been corrected (see `docs/adversarial_reviews.md`, objection R3.6).

What it establishes: for the enumerated instances, (a) Snevily's cyclic conjecture
holds, (b) every transversal-free subsquare is invariant under the involution $n/2$,
(c) every transversal-free subsquare has periodic row and column sets, (d) odd $k$
never yields a transversal-free subsquare.

What it does **not** establish: anything about $n$ or $k$ outside the table above; the
conjecture is open in general.

### 3.2 Abelian-group verification

```
python experiments/src/abelian_scan.py --maxorder 24 --kmax 3
```

Output: `results/verification_abelian.txt` (exit code 0). Every abelian group
of order $\le24$ is enumerated (53 invariant-factor presentations, which cover the 37
isomorphism classes; the enumeration is deliberately not canonicalised, so some groups
appear more than once), and every pair of $k$-subsets for $k\le3$ is tested.

Findings:

* **$k=3$: zero transversal-free subsquares in every abelian group of order $\le24$**
  \u2014 consistent with Theorem T1, which proves it for *all* finite abelian groups.
* **$k=2$: the enumerated counts agree *exactly* with the prediction of Theorem T2**
  (number of order-$2$ subgroups $\times$ $(|G|/2)^2$ pairs of translates):

  | group | order-2 subgroups | predicted | enumerated |
  |---|---:|---:|---:|
  | $\mathbb{Z}_{24}$ | 1 | 144 | 144 |
  | $\mathbb{Z}_2\times\mathbb{Z}_{12}$ | 3 | 432 | 432 |
  | $\mathbb{Z}_3\times\mathbb{Z}_8$ | 1 | 144 | 144 |
  | $\mathbb{Z}_4\times\mathbb{Z}_6$ | 3 | 432 | 432 |
  | $\mathbb{Z}_2\times\mathbb{Z}_2\times\mathbb{Z}_6$ | 7 | 1008 | 1008 |
  | $\mathbb{Z}_2\times\mathbb{Z}_2\times\mathbb{Z}_2\times\mathbb{Z}_3$ | 7 | 1008 | 1008 |

  This is a non-trivial agreement: the enumeration makes no use of Theorem T2, and
  the identity "number of transversal-free $2\times2$ subsquares = (number of
  order-$2$ subgroups) $\times$ $(|G|/2)^2$" is predicted by the theorem alone.
* $k=1$: none (a single cell is trivially a transversal).

### 3.3 The order-4 case in abelian groups (refinement of the conjecture)

```
python experiments/src/abelian_k4_check.py --maxorder 10
```

Prediction: a $4\times4$ subsquare of $\mathrm{Cay}(G)$ has no transversal **iff** its
row and column sets are translates of a common **cyclic** order-$4$ subgroup. (A
non-cyclic order-$4$ subgroup, $\mathbb{Z}_2\times\mathbb{Z}_2$, must *not* be an
obstruction, because the Cayley table of $\mathbb{Z}_2\times\mathbb{Z}_2$ does have a
transversal by the Hall--Paige condition.)

Result: exactly **13** transversal-free $4\times4$ subsquares over all abelian groups
of order $\le 10$, and **all** of them are explained by the cyclic order-$4$ coset
obstruction:

| group | count | explanation |
|---|---:|---|
| $\mathbb{Z}_4$ | 1 | the whole table (one cyclic order-$4$ subgroup, one coset pair) |
| $\mathbb{Z}_8$ | 4 | 2 cosets of the unique cyclic order-$4$ subgroup |
| $\mathbb{Z}_2\times\mathbb{Z}_4$ | 8 | two cyclic order-$4$ subgroups, 2 cosets each: $2\cdot4=8$ |
| $\mathbb{Z}_2\times\mathbb{Z}_2$, $\mathbb{Z}_2^3$ | 0 | no cyclic order-$4$ subgroup; the non-cyclic ones are not obstructions |

This is a genuine refinement of the conjectural obstruction in the non-cyclic setting
and supports the "periodicity" description of the obstruction.

### 3.4 Refuted hypotheses

| Hypothesis | Script | Outcome |
|---|---|---|
| The number of transversals of an odd-order subsquare is odd | `transversal_search.py` | **False** — in $\mathbb{Z}_4$ all sixteen $3\times3$ subsquares have an *even* positive number of transversals |
| A subsquare has a diagonal with prescribed symbols iff the sums match | `hall_subsquare_test.py` | **False** — 121 037 counterexamples for $n\le8$, $k\le4$ |
| The sum condition suffices for a transversal | `sum_criterion_test.py` | **False** — e.g. $\mathbb{Z}_4$, $k=4$ |

These are recorded because they were load-bearing hypotheses of abandoned approaches
(`docs/research_log.md`, Phases 6).

## 4. Relationship between the computations and the proofs

The two hand proofs (T1, T2) are the mathematical content; the computations
(a) corroborate them on small parameters, (b) confirm the *counts* predicted by T2
exactly, and (c) explore the range in which the conjecture holds. **A passing
computation does not establish any theorem about an infinite family of objects.**

## 5. Raw artefacts

* `results/verification_cyclic.txt` — console log of the cyclic run.
* `results/verification_cyclic.json` — machine-readable per-$(n,k)$ report and the
  (empty) violation lists.
* `results/verification_abelian.txt` — console log of the abelian-group run.
