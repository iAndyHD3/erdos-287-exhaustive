# RESEARCH_EVIDENCE — Erdős Problem #287: experiments, reviews, status

## 4. Experiments (session 1)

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

## 5. Adversarial reviews (session 1)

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
64 \(a=16\) task files. It agreed the core result and novelty/submission
conclusion. It could not re-run the full \(a=16\) split end-to-end within its
time budget and did not re-fetch external URLs. Objections fixed:
1. [MEDIUM] exact chain bound off-by-one (`>` vs `>=`): fixed to
   \(n_1\ge39\,943\,925\,344\,138\,028\,689\) (now superseded by session 2).
2. [MEDIUM] PATTERN mode silence on preamble candidates: now counts and aborts
   explicitly; \(a=16\) candidates have length \(\ge31>7\), unaffected.
3. [LOW–MED] Lemma 6 wording (`M<2p-2<4q`, mod-\(q\) step): fixed to
   \(M<2p-2\le4q\) and the precise \(6L\), \(L/q\) argument.
4. [LOW] stale `check_contract.py` docstring: fixed.
5. [LOW] placeholder/unpublished state: fixed and published.
6. [LOW] silent `MAXM` cap: \(A>79\) now rejected explicitly.

## 6. Session 2: unconditional certificates and chain extension

Full details are in `RESEARCH_EXTENSION.md`. Summary:

* Complete recursive Pocklington certificates (`src/make_pocklington_cert.py`,
  `results/pocklington_roots.json` + `results/pocklington_cert_part{1,2,3}.json`,
  86 nodes \(>2^{32}\), 40 roots, 8,203 bytes, 0.34 s) now prove the three old chain primes \(>2^{64}\)
  unconditionally, plus the 23 new chain primes \(p_{67},\dots,p_{89}\) and
  their 14 companions \(q=(p+1)/2\).
* Independent standard-library verifier `src/verify_pocklington.py` checks
  factorization completeness, leaf trial division, recursive Pocklington
  congruences and roots in 0.13 s; it rejects tampered certificates.
* Deterministic Miller-Rabin below \(2^{64}\), certified nodes above, and
  exact rational enclosures for \(e^2\) in `src/verify_chain_forum.py` give
  chain length 89, \(p_{89}=618970019642649975912213541\),
  \(M\le1\,237\,940\,039\,285\,299\,951\,824\,427\,079\), and
  \(n_1\ge167\,536\,965\,846\,619\,511\,818\,703\,514\) unconditionally.
* Search cost (`src/search_good_prime_extension.py`): 23 new primes,
  19,976 odd integers screened, 0.19–0.34 s across runs (recorded log 0.34 s);
  total search+certification+verification
  under 1 s. Single-step doubling is impossible (the threshold is
  \(2p_{66}-3\), divisible by 5); \(p_{68}=295147905179333676347\) first
  reaches the double \(79\,887\,850\,688\,276\,058\,383\); \(p_{69},\dots,p_{89}\)
  push the range a further factor \(4.19\cdot10^6\).
* Novelty: spot checks (thread as fetched; exact web searches for \(p_{67},p_{68}\)
  only) did not find these primes. Public pending Lean claims from below
  (\(M\le3.74\cdot10^{60}\), \(M\le3.21\cdot10^{958}\)) dominate this finite
  range; the Wang interval near \(10^{1096}\) does not by itself exclude
  smaller \(M\). The method is known: not a new frontier result; no submission.
  Session 2 adversarial review found no mathematical error and all eight
  objections were fixed; details in `RESEARCH_EXTENSION.md` §4.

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
8. Certified primality above \(2^{64}\): resolved in session 2 with complete
   recursive Pocklington certificates and an independent verifier.
9. Pushing the chain by brute force is cheap per step (search ~2000 odd
   integers; factorization ~0.3 s for 86 nodes up to 89 bits), but remains a
   finite bound dominated by public Lean claims; it cannot prove the full
   statement without infinitely many good primes or a new global obstruction.

## 8. Status and next steps

Unconditionally established (subject to session 2 review): Lemmas 1–6; no
counterexample with \(n_1\le15\) or \(a=16\); full 89-entry good-prime chain,
covering \(M\le1.238\cdot10^{27}\), hence \(n_1\ge1.675\cdot10^{26}\) for any
counterexample with \(n_1\ge12\); old 66-entry bound
\(n_1\ge3.994\cdot10^{19}\) now unconditional; doubling reached at \(p_{68}\).
Not established: novelty/frontier advance (no; public pending from-below Lean
claims up to \(M\le3.21\cdot10^{958}\) dominate), full conjecture, asymptotic
densities. Next: (1) exceed public finite bounds (even \(M>3.74\cdot10^{60}\)
requires a certified chain to \(p\sim10^{60}\), far beyond a hand certificate;
formal verification or a new method is needed);
(2) full statement: infinitely many good primes in dyadic intervals (open,
Sophie Germain-type) or a new global obstruction; (3) independent review of
the new certificates (session 2). No submission was sent.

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
