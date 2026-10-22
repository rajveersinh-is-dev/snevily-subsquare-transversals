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
| L3 | Hall-type robustness for subsquares of cyclic group tables (see `proofs/lemmas.md`) | **Proved theorem** (new contribution) | Proof from Kneser (1953) + Hall's theorem; sharpness of the $\|F\|=\|X'\|-1$ threshold exhibited |
| C1 | Snevily's cyclic conjecture $\Longleftrightarrow$ "no transversal $\Rightarrow$ $A,B$ periodic" | **Proved theorem** (reformulation) | `paper/main.tex` §5.1; uses Marshall Hall's diagonal criterion for the converse |
| C2 | If C1 holds then every odd-order subsquare of $\mathrm{Cay}(\mathbb{Z}_n)$ ($n$ even) has a transversal | **Proved theorem** (conditional corollary) | `paper/main.tex` Cor. 5.2 |
| T4 | Snevily's cyclic conjecture verified for all even $n$ in the computed range and all $k\le 6$; every transversal-free subsquare in that range has periodic row and column sets, and is invariant under the involution $n/2$ | **Computational evidence** | `results/verification_report.md`, raw output in `results/verification_cyclic.txt` / `.json` |
| T5 | For every finite abelian group of order $\le 24$ and $k=3$, every subsquare has a transversal | **Computational evidence** | `results/verification_abelian.txt` |
| L5 | "If $A$ is aperiodic then $\mathrm{Cay}(\mathbb{Z}_n)_{A,B}$ has a transversal" | **CONJECTURE — open** | Stated as the missing step; the strongest result this project reaches towards it |
| — | Snevily's even-order conjecture in general | **Open (pre-existing)** | Not solved here; see `docs/literature_review.md` |

## What a reader may and may not cite

**May cite as results of this project:** T1, T2, L3, C1, C2 (with C2 clearly stated as
conditional on C1), and T4/T5 as computational verifications with the stated ranges.

**May not cite as results:** the odd-order case in general (open), the aperiodicity
lemma L5 (conjectural), anything about even orders $k\ge4$ (unproved), and any claim
of priority for the elementary small cases (see `docs/novelty_audit.md` §5).

## Known gaps

See `docs/limitations.md` for the full list, including the absence of formal
verification and of a LaTeX toolchain.
