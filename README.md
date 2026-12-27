# Erdős Problem #287 — exhaustive finite verification (smallest denominator ≤ 15, extended to 16)

**Status: PARTIAL result, not a solution of the open problem.**

**Important — not new, not submitted.** The range \(n_1\le 15\) was already
reported on the public erdosproblems.com #287 thread (tylersatchelorden,
26 Aug 2026); \(n_1\le 12\) was reported earlier (jvallverdu, 5 May 2026).
Moreover, public "good-prime chain" certificates (May 2026) claim
\(n_1>3.994\times10^{19}\) for any counterexample, and Lean developments claim
the gap bound for largest denominators up to about \(3.21\times10^{958}\).
This repository is therefore a **reproducible computation and independent
check**, not an advance, and it was **not** submitted to
erdosproblemaday.com. See `RESEARCH.md` §3–§4 and `SUBMISSION.md`.

## Exact statement (Erdős Problem #287)

Let \(k\ge 2\). Is it true that for any distinct integers
\(1<n_1<n_2<\cdots<n_k\) with
\[
\frac1{n_1}+\frac1{n_2}+\cdots+\frac1{n_k}=1
\]
we must have \(\max_i(n_{i+1}-n_i)\ge 3\)?

Equivalently: is there no set of distinct integers \(>1\) with all gaps between
consecutive elements in \(\{1,2\}\) whose reciprocal sum is \(1\)?

The example \(1=\frac12+\frac13+\frac16\) shows that \(3\) would be best possible.

## Result verified here

**Theorem (finite verification).** There is no finite set
\(S=\{n_1<\cdots<n_k\}\) of integers with \(2\le n_1\le 15\), with
\(n_{i+1}-n_i\in\{1,2\}\) for every \(i\), and with
\(\sum_{n\in S}1/n=1\). The same holds for \(n_1=16\): no such set exists
(101,050,756,516 nodes; 14,284 recorded candidates within \(10^{-9}\); none
exact).

This is a complete exhaustive computation, not a heuristic search:

1. A rigorous reduction (Lemma 1 in `RESEARCH.md`) bounds, for each fixed
   minimum \(a=n_1\), the largest possible element \(M=n_k\): only finitely
   many sets must be checked. For \(a=2,\dots,15,16\) the bounds
   \(M_{\max}(a)\) are
   \(6,13,20,27,36,43,50,57,64,73,80,87,94,101,108\).
2. A depth-first search enumerates every gap-\(\{1,2\}\) set inside these
   bounds. It cuts a branch only when its final sum is provably farther than
   \(10^{-8}\) from \(1\), and it records **every** leaf with
   \(|\)sum\(-1|\le10^{-9}\).
3. Every recorded candidate is checked with exact rational arithmetic
   (`fractions.Fraction`); none sums to \(1\).
4. A second, independent exact-rational implementation cross-checks the search
   for \(a\le8\).
5. Two independent adversarial reviews verified the reduction and the search;
   their objections (documentation, wording and guard code, not the core
   theorem) were fixed. See `RESEARCH.md` §3.

For \(a\le15\) the run visits 22,341,735,116 DFS nodes and records 2,817
near-miss leaves within \(10^{-9}\) of 1 (both below and above 1); none is
exact. The closest near-miss for \(a\le15\) is
\[
\left|\sum_{x\in S}\frac1x-1\right|=\frac{2697727}{5122755874363327200}
\approx 5.27\cdot10^{-13}
\]
below 1, at
\(S=\{15,16,17,18,19,21,23,25,27,28,30,31,32,33,35,36,38,40,42,44,46,47,49,51,53,55,57,59,60,62,63,65\}\).
For \(a=16\): 101,050,756,516 nodes and 14,284 candidates within \(10^{-9}\),
none exact. Its closest near-miss is
\[
\left|\sum_{x\in S}\frac1x-1\right|=\frac{6276527}{771558483897277876800}
\approx 8.13\cdot 10^{-15}
\]
below 1, at
\(S=\{16,18,19,20,21,23,24,25,26,28,29,30,31,33,35,37,39,40,42,44,46,48,50,51,53,55,56,58,60,61,62,64,66,67\}\).
Together, \(a\le16\) visits 123,392,491,632 nodes and records 17,101
candidates, none exact.

The full open conjecture (all \(n_1\)) remains open. In particular this result
does **not** answer Problem #287.

## Reproduce

```bash
gcc -O3 -march=native -fopenmp -o src/search287 src/search287.c -lm
./src/search287 15 results/candidates_a15.txt | tee results/search_a15.log
./src/search287 16 results/candidates_a16.txt 1 16 | tee results/search_a16.log
# optional resumable split of the a=16 run into 64 subtrees:
# python3 src/run_tasks_a16.py && python3 src/assemble_a16.py
python3 src/verify_exact.py results/candidates_a15.txt
python3 src/verify_exact.py results/candidates_a16.txt
python3 src/validate_results.py
python3 src/verify_independent.py 8
python3 src/check_contract.py results/candidates_a15.txt
python3 src/verify_chain_forum.py
```

Positive control (must print `CONTROL_OK` and write `CAND 2 3 4`):

```bash
./src/search287 4 /tmp/control.txt 13/12
grep -qx 'CAND 2 3 4' /tmp/control.txt && echo CONTROL_OK
```

* `src/search287.c` — exhaustive search (C, OpenMP; safe pruning with
  `PRUNE=1e-8`, recording window `RECORD=1e-9`; optional target parameter).
* `src/verify_exact.py` — exact rational check and structural validation;
  exits non-zero on any invalid structure or exact solution.
* `src/verify_independent.py` — second implementation in exact rational
  arithmetic (no floating point) for small \(a\).
* `src/validate_results.py` — recomputes the summary numbers from `results/`.
* `src/check_contract.py` — regression test for the recording contract and
  known near-miss paths (including a set missed by the first candidate list).
* `src/verify_chain_forum.py` — re-checks the public good-prime chain
  certificate and the resulting \(n_1>3.994\times10^{19}\) bound.
* `src/run_tasks_a16.py`, `src/assemble_a16.py` (and sequential alternative
  `src/run_tasks_a16.sh`) — checkpointed 64-subtree split of the \(a=16\) run,
  used because of runner restarts; validated against the full \(a=14\) run
  (word-for-word node and candidate totals, same candidate set).
* `results/search_a15.log`, `results/search_a16.log` — recorded outputs.
* `results/summary.txt` — machine-generated summary of all recorded runs.
* `results/candidates_a15.txt`, `results/candidates_a16.txt` — regenerated
  by the commands above (omitted from git for size); each line is one recorded
  near-miss, checked exactly by `verify_exact.py`.

## Why this is not a new result

* `n1 <= 15` was reported on the erdosproblems.com #287 thread on
  26 Aug 2026 (tylersatchelorden), with an earlier `n1 <= 12` exact search on
  5 May 2026 (jvallverdu).
* Good-prime chain certificates on the same thread (May 2026) give
  \(n_1\ge39\,943\,925\,344\,138\,028\,689\) for any counterexample, modulo
  primality certificates for three chain entries above \(2^{64}\). Our
  `verify_chain_forum.py` re-verifies the chain and bound (BPSW probable-prime
  tests for those three entries).
* Lean developments claim the statement for every representation with
  largest denominator \(n_k\le3.21\times10^{958}\) (Ramji 2026) and
  \(n_k\le3.74\times10^{60}\) (Pr_Huang 2026); a Hexagon preprint
  (Dec 2026) claims a finite reduction to a huge explicit bound on \(n_k\).
* Growing \(n_1\) by exhaustive search is exponentially expensive
  (\(\approx5.52^{n_1}\) nodes) and cannot reach \(4\times10^{19}\); see
  `RESEARCH.md` §8 for the exact obstruction.

## What is mine and what is not

The problem, the statement and the known literature are not mine. The
reduction, programs, exact checks, extended computation and this report were
produced in this project with AI assistance (Freebuff / Buffy) under the
direction of iAndyHD3, and an adversarial review sub-agent inspected the work.
