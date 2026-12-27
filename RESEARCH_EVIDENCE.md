# RESEARCH_EVIDENCE — Erdős Problem #287: experiments, reviews, status

## 4. Experiments

Positive control: `./src/search287 4 /tmp/control.txt 13/12` writes
`CAND 2 3 4`.

| a | nodes | candidates \((\le10^{-9})\) |
|---|---:|---:|
| 2–10 | 4,374,773 | 0 |
| 11 | 19,731,787 | 2 |
| 12 | 108,800,036 | 10 |
| 13 | 600,267,886 | 67 |
| 14 | 3,313,314,788 | 422 |
| 15 | 18,295,243,731 | 2,316 |
| 16 | 101,050,756,516 | 14,284 |

Totals: \(a\le15\): 22,341,735,116 nodes, 2,817 candidates, 0 exact (219.7 s,
\(\approx102\)M nodes/s); \(a\le16\): 123,392,491,632 nodes, 17,101 candidates,
0 exact. `verify_exact.py` checks all candidates with exact `Fraction`
arithmetic (exit 2 exact, 1 invalid structure); `validate_results.py`
recomputes the summary; `check_contract.py` checks the window, structure and
regression paths. Closest \(a\le15\):
\(2697727/5122755874363327200\approx5.27\cdot10^{-13}\) below 1, at
\(\{15,16,17,18,19,21,23,25,27,28,30,31,32,33,35,36,38,40,42,44,46,47,49,51,53,55,57,59,60,62,63,65\}\).
Closest \(a=16\):
\(6276527/771558483897277876800\approx8.13\cdot10^{-15}\) below 1, at
\(\{16,18,19,20,21,23,24,25,26,28,29,30,31,33,35,37,39,40,42,44,46,48,50,51,53,55,56,58,60,61,62,64,66,67\}\).

The old candidate list (676 lines) pruned at \(10^{-11}\) while claiming
\(10^{-9}\) completeness; it missed \((12,14,\dots,58)\) (sum
\(1-1.03988\cdot10^{-10}\)). The above-1 regression \((11,13,\dots,53)\) has
sum \(1+9.02575\cdot10^{-10}\); both are recorded now.

**The \(a=16\) split.** Runner restarts killed the full run, so \(a=16\) was
split into 64 subtrees by the first 6 gaps (`src/run_tasks_a16.py`, sequential
alternative `src/run_tasks_a16.sh`; combined by `src/assemble_a16.py`).
Preamble 63 + task nodes 101,050,756,453 = 101,050,756,516 nodes, 14,284
candidates (candidate set identical to the full run). The split was validated
on \(a=14\): preamble 7 + task nodes 3,313,314,781 = 3,313,314,788 nodes, 422
candidates, same candidate set as the full run.

**Independent checks.** `verify_independent.py 8` enumerates with exact
`Fraction` arithmetic, dynamic exact \(M_{\max}(a)\), no adaptive pruning:
189,807 nodes, no solution. The first reviewer's independent C enumerator
(global \(M_{\max}\), long double, no harmonic pruning) visited
48,390,204,299 nodes at \(a=15\), 0 exact; its overshoot cutoff
\(1+10^{-12}\) missed above-1 near misses in \((1+10^{-12},1+10^{-9})\), so it
is not a full \(\pm10^{-9}\) window check, but "no exact solution" stands.

## 5. Adversarial reviews

**First review (2026-12-27).** Independent sub-agent reproduced the old run
byte-for-byte, re-derived Lemma 1, ran an independent enumerator, re-checked
candidates and control. Core partial theorem stood; all five objections fixed:
(HIGH) false \(10^{-9}\) completeness claim (pruning \(10^{-11}\), missed
\((12,14,\dots,58)\), \(+770\) sets): symmetric margins and full rerun;
(MEDIUM) `verify_exact.py` could hide invalid structure: structural checks and
exit codes; (LOW–MED) silent cap in `verify_independent.py`: dynamic exact
\(M_{\max}\); (LOW) proof gaps: Corollary 2 and Lemma 3 clarified; (LOW)
control not executable: target argument tested.

**Second review (after fixes).** Fresh sub-agent re-ran \(a=14\) and \(a=15\)
(counts match), re-read all 17,101 candidates (0 exact, 0 invalid, 0
duplicates), checked \(M_{\max}\), controls, exit codes, chain script and the
64 \(a=16\) task files (preamble 63 + task nodes 101,050,756,453; 14,284
candidates, same order as assembled file; minimum candidate length \(31>7\),
no preamble candidate). It agreed the core result and novelty/submission
conclusion. It could not re-run the full \(a=16\) split end-to-end within its
time budget and did not re-fetch external URLs. Objections and fixes:
1. [MEDIUM] exact chain bound off-by-one in four statements (`>` vs `>=`):
   fixed to \(n_1\ge39\,943\,925\,344\,138\,028\,689\).
2. [MEDIUM] PATTERN mode silently dropped preamble candidates (shown with
   target \(13/12\), pattern `111`): now counts candidates and aborts with an
   explicit error; \(a=16\) candidates have length \(\ge31>7\), so unaffected.
3. [LOW–MED] Lemma 6 wording (`M<2p-2<4q`, mod-\(q\) step): fixed to
   \(M<2p-2\le4q\) and the precise \(6L\), \(L/q\) argument.
4. [LOW] stale `check_contract.py` docstring: fixed.
5. [LOW] placeholder/unpublished state: fixed and published.
6. [LOW] silent `MAXM` cap: \(A>79\) now rejected explicitly.

Remaining limits (full \(a=16\) not independently rerun; chain entries
\(>2^{64}\) BPSW-only; external URLs not re-fetched) are documented, not open
mathematical objections.

## 6. Theory (summary; full proofs in `RESEARCH_THEORY.md`)

For even \(M=a+2k\), \(B(a,M)=\frac12\ln(M/a)+O(1/a)\), so
\(M_{\max}(a)=e^2a(1+O(1/a))\) (ratio 6.75 at \(a=16\); limit \(e^2\)).
Gap-\(\{1,2\}\) sets of width \(s\approx6.39a\) give about \(21.6^a\)
patterns; observed node ratio converges to \(\approx5.52\) (5.523 at
\(a=16\)), so \(a=20\) costs about 10 days at \(10^8\) nodes/s and reaching
\(n_1>3.994\cdot10^{19}\) by exhaustive search is impossible.

* **Lemma 4 (\(p\)-adic top layer).** If \(\sum_{n\in S}1/n\in\mathbb Z\),
  no prime \(p\) has a unique element of maximal \(v_p\)-valuation in \(S\).
* **Lemma 5.** For \(n_1\ge12\) and gaps in \(\{1,2\}\):
  \(2n_1\le M<e^2n_1\).
* **Lemma 6 (good primes).** If \(n_1\ge12\), \(p\in(M/2+1,M)\) is prime
  and \((p-1)/2\) or \((p+1)/2\) is prime, no admissible set exists.
  Hence a good-prime chain \(p_1=13<\cdots<p_m\) with
  \(p_{j+1}\le2p_j-3\) covers \(M\le2p_m-3\); with Lemma 5,
  \(n_1>(2p_m-3)/e^2\). For \(p_m=147573952589666836319\) this gives
  \(n_1\ge39\,943\,925\,344\,138\,028\,689\) (Pocklington
  certificates for the last three primes are reported on the forum; our
  script verifies them as BPSW probable primes only).

The full statement would need infinitely many such good primes (Sophie
Germain-type, open) or a new global obstruction; this is the real blockage,
not computation.

## 7. Failed attempts and lessons

1. Naive DFS without adaptive cap in Python reached only \(a=12\).
2. Wrong pruning \(B(L,M)\le R\) double-counted \(1/L\) and pruned everything
   at \(a=2\); control \(13/12\to\{2,3,4\}\) exposed it. Correct rule:
   \(\sum_{j\ge1}1/(L+2j)\le R\).
3. \(B(a,M)\) is not monotone in \(M\) (odd \(M-a\) forces final gap 1);
   binary search only on even offsets.
4. Recording contract mismatch (pruning \(10^{-11}\) vs claimed \(10^{-9}\)):
   fixed with symmetric margins and full rerun.
5. First reviewer's cutoff \(1+10^{-12}\) missed above-1 near misses in
   \((1+10^{-12},1+10^{-9})\); new contract records them with regressions.
6. OpenMP speed-up is modest (\(\approx102\)M nodes/s vs \(\approx96\)M
   single-threaded earlier); do not rely on threads for large gains.
7. Extending \(n_1\) by brute force is the wrong strategy: the chain already
   covers \(n_1<3.994\cdot10^{19}\). The project stops at \(a=16\).
8. Certified primality above \(2^{64}\): PARI/GP/Sage unavailable; sympy gives
   BPSW probable primes only. Pocklington/ECPP checks for the last three chain
   primes remain an open verification item.

## 8. Status and next steps

Established (subject to reviewed code): Lemmas 1–3; no counterexample with
\(n_1\le15\) or \(a=16\) (101,050,756,516 nodes, 14,284 candidates, 0 exact,
closest \(8.13\cdot10^{-15}\) below 1). Not established: novelty (no),
anything about \(n_1\ge17\) beyond the standard chain argument, full
conjecture, certified primality above \(2^{64}\), asymptotic densities.
Next: (1) certify the three chain primes \(>2^{64}\) with Pocklington/ECPP
(still a finite bound); (2) extend the good-prime chain by certified good
primes in \((p_m,2p_m-3)\), each step roughly doubling the covered \(M\)-range;
(3) for the full statement, prove infinitely many good primes in dyadic
intervals (open) or find a new global obstruction; (4) p-adic forced-skip
pruning could make \(a=17/18\) feasible but is dominated by (2). No submission
was sent.

## 9. References

Erdős (1932), *Egy Kürschák-féle elemi számelméleti tétel általánosítása*;
Erdős (1950), Mat. Lapok 1, 192–210, p. 194; Erdős–Graham (1980), pp. 33–34;
Guy (1991), 91:17. https://www.erdosproblems.com/287 ;
https://www.erdosproblems.com/forum/thread/287 ;
https://erdosproblems.ai/wiki/problems/unit_fractions/E0287 ;
https://erdosproblemaday.com/problem/287 ;
https://github.com/KitaKen1/erdos-287-good-prime-chain ;
https://github.com/RexHannes/erdos-287-proof-search ;
https://github.com/Zed-Rez/erdos-287-lean ;
https://hexagonmath.org/2612.00039 (not peer-reviewed).
