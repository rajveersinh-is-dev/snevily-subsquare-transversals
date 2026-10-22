# Theorem status

**Authoritative status of every claim in this repository.** Anything not listed here as
"proved" or "machine-verified" is *not* a result of this project.

## Overall verdict

**Promising preliminary result / partial resolution.** The general conjecture
(Snevily's even-order conjecture for cyclic groups) is **NOT solved**. This project
proves two small cases from scratch, obtains one new general-purpose lemma, verifies a
finite range exhaustively, and reduces the remaining problem to a single precisely
stated open lemma.

## Claim table

| ID | Claim | Category | Evidence |
|---|---|---|---|
| T1 | Every $3\times3$ subsquare of the Cayley addition table of a **finite abelian group** has a Latin transversal | **Proved theorem** (new contribution) | Hand proof, `paper/main.tex` §3.1 / `proofs/main_proof.md`; cross-checked exhaustively for all abelian groups of order $\le 24$ |
| T2 | A $2\times2$ subsquare of $\mathrm{Cay}(G)$ has no Latin transversal **iff** its row set and column set are translates of the same order-$2$ subgroup | **Proved theorem** (new contribution) | Hand proof, `paper/main.tex` §3.2 / `proofs/main_proof.md`; the predicted counts match the enumeration exactly (e.g. 432 = 3 × 144 for $\mathbb{Z}_2\times\mathbb{Z}_{12}$) |
| L3 | Hall-type hypothesis check for subsquares of **prime** cyclic group tables | **Proved theorem** for prime $n$ (not claimed as novel; used in no proof). The composite-modulus version was refuted in review and is retracted | `paper/main.tex` Lem. 4.3, Rem. 4.4 |
| C1 | A **weaker** reformulation of Snevily's cyclic conjecture: no transversal $\Rightarrow$ $A$ (and $B$) is a union of cosets of an **even-order** subgroup; this suffices for the odd-order case | **Proved theorem** (reformulation + conditional corollary) | `paper/main.tex` §5.1, Obs. 5.2, Cor. 5.3 |
| C2 | Under C1, every odd-order subsquare of $\mathrm{Cay}(\mathbb{Z}_n)$ ($n$ even) has a transversal | **Proved theorem** (conditional corollary) | `paper/main.tex` Cor. 5.3 |
| T4 | Snevily's cyclic conjecture verified for all even n <= 40 with k <= 2; all even n <= 22 with k = 3; all even n <= 16 with k = 4; all even n <= 12 with k in {5,6} (13,779,371 pairs examined); every transversal-free subsquare in that range is invariant under the involution $n/2$ and has periodic row and column sets | **Computational evidence** | `results/verification_report.md`, raw output in `results/verification_cyclic.txt` / `.json` |
| T5 | For every finite abelian group of order $\le 24$ and $k=3$, every subsquare has a transversal (and for $k=2$ the counts match Theorem T2 exactly, e.g. $432 = 3\times144$ in $\mathbb{Z}_2\times\mathbb{Z}_{12}$) | **Computational evidence** | `results/verification_abelian.txt` |
| L5 | The **involution criterion**: no transversal $\Rightarrow$ $A+t=A$ and $B+t=B$ with $t=n/2$ (equivalently: $A$ and $B$ are unions of cosets of the order-$2$ subgroup) | **CONJECTURE — open** | Lemma 5.2 of the paper; a special case of the published Conjecture 7.1 of Müyesser–Pokrovskiy |
| — | Snevily's even-order conjecture in general | **Open (pre-existing)** | Not solved here; see `docs/literature_review.md` |

## What a reader may and may not cite

**May cite as results of this project:** T1, T2, L3, C1, C2 (with C2 clearly stated as
conditional on C1), and T4/T5 as computational verifications with the stated ranges.

**May not cite as results:** the odd-order case in general (open), the involution
criterion L5 (conjectural), anything about even orders $k\ge4$ (unproved), and any claim
of priority for the elementary small cases (see `docs/novelty_audit.md` §5).

## Known gaps

See `docs/limitations.md` for the full list, including the absence of formal
verification and of a LaTeX toolchain.
