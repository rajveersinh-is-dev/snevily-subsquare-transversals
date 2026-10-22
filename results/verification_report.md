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

What it establishes: for the enumerated instances, (a) Snevily's cyclic conjecture
holds, (b) every transversal-free subsquare is invariant under the involution $n/2$,
(c) every transversal-free subsquare has periodic row and column sets, (d) odd $k$
never yields a transversal-free subsquare.

What it does **not** establish: anything about $n>40$ or $k>6$; the conjecture is
open in general.

### 3.2 Abelian-group verification

```
python experiments/src/abelian_scan.py --maxorder 24 --kmax 3
```

Output: `results/verification_abelian.txt`. Every finite abelian group of order $\le24$
is enumerated (there are 59 such groups), and every pair of $k$-subsets for
$k\le3$ is tested.

Findings:

* **$k=3$: zero transversal-free subsquares in every abelian group of order $\le24$** —
  consistent with Theorem T1, which proves it for *all* finite abelian groups.
* **$k=2$:** the number of transversal-free pairs matches Theorem T2 exactly. E.g. in
  $\mathbb{Z}_2\times\mathbb{Z}_{12}$ there are $432$ such pairs: the group has $3$
  elements of order $2$, hence $3$ subgroups of order $2$, and each contributes
  $(24/2)^2=144$ pairs of translates — $3\cdot144=432$, exactly the enumerated
  count. The same agreement holds for $\mathbb{Z}_2^2\times\mathbb{Z}_6$ ($7$
  involutions $\Rightarrow 7\cdot144=1008$).
* $k=1$: none (a single cell is trivially a transversal).

### 3.3 Refuted hypotheses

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
