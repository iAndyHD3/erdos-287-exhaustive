# Erdős Problem #287 — exhaustive verification for \(n_1\le 15\) and \(n_1=16\)

**Status: partial result. Not a solution. Not new. Not submitted.**

The range \(n_1\le15\) was already reported on the public erdosproblems.com #287
thread (tylersatchelorden, 26 Aug 2026); \(n_1\le12\) was reported earlier
(jvallverdu, 5 May 2026). Public good-prime chain certificates (May 2026) claim
\(n_1\ge39\,943\,925\,344\,138\,028\,689\approx3.994\times10^{19}\) for any
counterexample (conditional on primality certificates for three chain entries
above \(2^{64}\)); Lean developments claim the gap bound up to largest
denominator \(3.21\times10^{958}\) (Ramji) / \(3.74\times10^{60}\) (Pr_Huang),
and a Hexagon preprint (Dec 2026) claims a finite reduction. This repository is
a **reproducible computation and independent check**, not an advance; it was
**not** submitted to erdosproblemaday.com. Details: `RESEARCH.md`, `RESEARCH_EVIDENCE.md`, `RESEARCH_THEORY.md`, `SUBMISSION.md`.

## Problem

For distinct integers \(1<n_1<\cdots<n_k\) with \(\sum 1/n_i=1\), must
\(\max_i(n_{i+1}-n_i)\ge3\)? Equivalently, is there no gap-\(\{1,2\}\) set
with reciprocal sum \(1\)? The example \(1=1/2+1/3+1/6\) shows 3 is best possible.

## Verified finite theorem

No gap-\(\{1,2\}\) set with reciprocal sum \(1\) has \(2\le n_1\le15\), nor
\(n_1=16\). For fixed \(a=n_1\), Lemma 1 bounds \(M=n_k\); for
\(a=2,\dots,16\), \(M_{\max}(a)=6,13,20,27,36,43,50,57,64,73,80,87,94,101,108\).
The DFS cuts a branch only when its final sum is provably farther than
\(10^{-8}\) from \(1\) and records **every** leaf with \(|\text{sum}-1|\le10^{-9}\);
all candidates are checked with exact `Fraction` arithmetic.

| range | nodes | candidates \((\pm10^{-9})\) | exact |
|---|---:|---:|---:|
| \(a\le15\) | 22,341,735,116 | 2,817 | 0 |
| \(a=16\) | 101,050,756,516 | 14,284 | 0 |
| total | 123,392,491,632 | 17,101 | 0 |

Closest \(a\le15\) near-miss:
\(2697727/5122755874363327200\approx5.27\cdot10^{-13}\) below 1, at
\(\{15,16,17,18,19,21,23,25,27,28,30,31,32,33,35,36,38,40,42,44,46,47,49,51,53,55,57,59,60,62,63,65\}\).
Closest \(a=16\) near-miss:
\(6276527/771558483897277876800\approx8.13\cdot10^{-15}\) below 1, at
\(\{16,18,19,20,21,23,24,25,26,28,29,30,31,33,35,37,39,40,42,44,46,48,50,51,53,55,56,58,60,61,62,64,66,67\}\).

The open conjecture (all \(n_1\)) remains open. Growing \(n_1\) by exhaustive
search costs \(\approx5.52^{n_1}\) nodes and cannot reach \(4\times10^{19}\);
the real obstruction is the good-prime chain (Lemma 6 in `RESEARCH_THEORY.md`).

## Reproduce

```bash
gcc -O3 -march=native -fopenmp -o src/search287 src/search287.c -lm
./src/search287 15 results/candidates_a15.txt | tee results/search_a15.log
./src/search287 16 results/candidates_a16.txt 1 16 | tee results/search_a16.log
# optional resumable split of a=16 into 64 subtrees:
# python3 src/run_tasks_a16.py && python3 src/assemble_a16.py
python3 src/verify_exact.py results/candidates_a15.txt
python3 src/verify_exact.py results/candidates_a16.txt
python3 src/validate_results.py
python3 src/verify_independent.py 8
python3 src/check_contract.py results/candidates_a15.txt
python3 src/check_contract.py results/candidates_a16.txt
python3 src/verify_chain_forum.py
```

Positive control: `./src/search287 4 /tmp/control.txt 13/12` must write
`CAND 2 3 4`.

* `src/search287.c` — DFS (C, OpenMP; `PRUNE=1e-8`, `RECORD=1e-9`; optional
  target; PATTERN split mode aborts if a candidate ends in the preamble;
  fixed tables reject \(A>79\)).
* `src/verify_exact.py`, `src/verify_independent.py`, `src/validate_results.py`,
  `src/check_contract.py`, `src/verify_chain_forum.py` — exact/structural
  checks, independent exact search for \(a\le8\) (189,807 nodes), summary
  recomputation, regression contract, chain re-check (BPSW for three entries
  \(>2^{64}\); Pocklington certificates are reported on the forum, not
  verified here).
* `src/run_tasks_a16.py`, `src/assemble_a16.py`, `src/run_tasks_a16.sh` —
  checkpointed 64-subtree split of \(a=16\), validated on \(a=14\) (identical
  totals and candidate set to the full run).
* `results/search_a15.log`, `results/search_a16.log`, `results/summary.txt` —
  recorded outputs. `results/candidates_a15.txt` (2,817 lines) and
  `results/candidates_a16.txt` (14,284 lines) are regenerated and omitted.

Two independent adversarial reviews inspected the reduction, code, exact checks
and novelty conclusion; their objections (documentation, one exact-bound
inequality, PATTERN preamble guard, table cap) were fixed and are recorded in
`RESEARCH_EVIDENCE.md` §5.

The problem and literature are not mine. Reduction, programs, checks,
computation and report were produced in this project with AI assistance
(Freebuff / Buffy) under the direction of iAndyHD3.
