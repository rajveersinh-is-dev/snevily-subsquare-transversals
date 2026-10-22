"""Lightweight static sanity check of the LaTeX source.

No LaTeX toolchain is available in this environment, so this performs the checks
that can be done with the standard library:
  * brace balance
  * environment begin/end matching
  * every \\cite{...} key present in paper/references.bib
  * no \\cite of a missing key
  * presence of the required structural commands

Usage: python experiments/tests/check_tex.py
"""

from __future__ import annotations

import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
TEX = os.path.join(ROOT, "paper", "main.tex")
BIB = os.path.join(ROOT, "paper", "references.bib")


def strip_comments(src: str) -> str:
    out = []
    for line in src.splitlines():
        out.append(re.sub(r"(?<!\\)%.*", "", line))
    return "\n".join(out)


def main() -> int:
    src = strip_comments(open(TEX, encoding="utf-8").read())
    problems = []

    depth = 0
    for ch in src:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                problems.append("unbalanced closing brace")
                break
    if depth != 0:
        problems.append(f"brace depth ends at {depth}")

    begins = Counter(re.findall(r"\\begin\{([A-Za-z*]+)\}", src))
    ends = Counter(re.findall(r"\\end\{([A-Za-z*]+)\}", src))
    if begins != ends:
        problems.append(f"environment mismatch: {begins - ends} / {ends - begins}")

    bibkeys = set(re.findall(r"@\w+\{([^,]+),", open(BIB, encoding="utf-8").read()))
    cites = set()
    for group in re.findall(r"\\cite\{([^}]*)\}", src):
        cites.update(c.strip() for c in group.split(","))
    missing = sorted(c for c in cites if c not in bibkeys)
    if missing:
        problems.append(f"citations missing from references.bib: {missing}")

    for needed in (r"\documentclass", r"\begin{document}", r"\end{document}",
                   r"\begin{abstract}", r"\begin{thebibliography}"):
        if needed not in src:
            problems.append(f"missing {needed}")

    n_thm = len(re.findall(r"\\begin\{theorem\}", src))
    n_lem = len(re.findall(r"\\begin\{lemma\}", src))
    n_cor = len(re.findall(r"\\begin\{corollary\}", src))
    print(f"file            : {TEX}")
    print(f"brace depth     : {depth}")
    print(f"environments    : {dict(begins)}")
    print(f"theorems/lemmas/corollaries: {n_thm}/{n_lem}/{n_cor}")
    print(f"citations used  : {len(cites)} (all present in references.bib: {not missing})")
    print()
    if problems:
        for p in problems:
            print("PROBLEM:", p)
        return 1
    print("All static checks passed.")
    print("NOTE: this does NOT typeset the document; no LaTeX toolchain is available here.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
