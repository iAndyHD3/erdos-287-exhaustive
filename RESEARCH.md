# RESEARCH — Erdős Problem #287

Last updated: 2026-12-27.

## 1. Goal and exact problem

Task: choose an open problem of Paul Erdős, fix its exact statement, attempt an
original proof or disproof, and submit the result for external review.

Chosen problem: **Erdős Problem #287** (Erdős–Graham, *Old and New Problems and
Results in Combinatorial Number Theory*, p. 33; also Guy / Várallyai).

Statement, with every quantifier:

> Let \(k\ge 2\). Is it true that, for any distinct integers
> \(1<n_1<\cdots<n_k\) such that \(\sum_{i=1}^k 1/n_i=1\), we must have
> \(\max_{1\le i<k}(n_{i+1}-n_i)\ge 3\)?

Formal Conjectures file: `FormalConjectures/ErdosProblems/287.lean`.
Community database status at access: `open`, updated 2025-12-05.
The example \(1=1/2+1/3+1/6\) shows the constant \(3\) is best possible.
Erdős (1932) proved the bound with \(2\) instead of \(3\). The page on
erdosproblems.com states that the conjectured bound would follow for all but
finitely many exceptions from the existence, for all large \(N\), of a prime
\(p\in[N,2N]\) with \((p+1)/2\) also prime (a Sophie Germain prime in short
intervals, open).

## 2. Why this problem

* Clean, self-contained, falsifiable: a counterexample is an explicit finite
  set of integers, checkable with exact rational arithmetic.
* Gap condition \(\{1,2\}\) makes the object finite for each fixed minimum
  denominator, so an exhaustive verification is rigorous and reproducible.
* Fewer attempted claims on the tracker than on the heavily worked problems.
* It was **not** found to be solved at selection time. (See the status audit
  below for the problems I rejected because the database status was stale.)

## 3. Status audit — why several other "open" problems were rejected

While selecting a problem I checked the live record and found that the
community database lags recent literature; the tracker itself marks some of
these as closed on its own pages. Examples (accessed 2026-12-27). **Caveat:**
this table is background noted during selection, not part of the verified
result here; entries marked "claimed" were not independently re-proved and
should be rechecked against primary sources before being relied on:

Links: erdosproblemaday.com/day/488-gessel-counterexample-refereed-and-made-explicit;
erdosproblemaday.com/problem/551; erdosproblemaday.com/problem/617;
erdosproblemaday.com/day/1020-erdos-matching-conjecture-computer-assisted-lean-checked;
erdosproblems.ai/wiki/problems/diophantine_problems/E0324;
arXiv:2610.07943; erdosproblems.ai/wiki/problems/integer_sequences/E0208.

| Problem | Database state | What the public record shows |
|---|---|---|
| #324 | open | M. Guillabert, Lean proof registered Dec 2026; also Tao / erdosproblems.ai |
| #488 | open (falsifiable) | Declan Gessel counterexample (Lean), Sept 2026; `erdosproblemaday.com/day/488-...` |
| #551 | open | OpenAI internal model, Lean proof, Oct 2026 |
| #617 | open (falsifiable) | Hexagon preprint 2612.03219, Lean, Dec 2026 (claimed) |
| #742 | open | Das–Fox proved Murty–Simon conjecture (2026) |
| #993 | open (falsifiable) | Forest unimodality claimed proved Oct 2026 (`arXiv:2610.07943`; Zhang–Li) |
| #1020 | open (falsifiable) | R. Hjulskov computer-assisted Lean proof, Dec 2026 |
| #208 | open, no tracker attempt | Guillabert / P. Liu / A. Sutherland claims, Lean, Dec 2026 |
| #364, #416, #684, #848 | open/proved variants | solved or essentially solved by recent work (OpenAI 2026, Bae 2026, Sawhney) |

This is a real practical obstacle: choosing a problem requires checking the
live arXiv/GitHub record, not only the database status.

## 4. Known partial results on #287 (published before this work)

* Erdős (1932): \(1\) is not a sum of reciprocals of consecutive integers.
* Reader submissions on erdosproblemaday.com (Dec 2026):
  * Ecam70, *Note on exceptional gap patterns* (`github.com/Ecam70/erdos-287-notes`):
    for a uniformly random admissible pattern of width \(s\), the probability
    that a modular root exists at every prime \(2s<p\le3s\) is \(O(\log s/s)\).
  * D. Pardal, *A many-prime sieve for gap patterns*: probability bound
    \(\exp(-c(\log s)^2/(\log\log s\,\log\log\log s))\).
  * Guillerblues: common-start sieve, certified bounds at width 2000
    (probabilities \(\le10^{-20}\)), with a Lean certificate.
  These bound the density of admissible patterns; none settles existence.
* Related preprints on unit fractions and gap patterns exist on Zenodo
  (Dec 2026); they were not compared in detail.

Our work is deterministic and complementary: it exhausts **all** candidate
sets (not a random pattern model) with minimum denominator at most 15.

## 5. Definitions and rigorous reduction

Let \(S=\{n_1<\cdots<n_k\}\), \(a=n_1\), \(M=n_k\), and assume
\(n_{i+1}-n_i\in\{1,2\}\).

For fixed \(a\) and \(M\) define \(B(a,M)\) to be the minimum of
\(\sum_{x\in S}1/x\) over all such sets with minimum \(a\) and maximum \(M\).

**Lemma 1.** Let \(d=M-a\).
* If \(d\) is even, \(B(a,M)=\sum_{j=0}^{d/2}\frac1{a+2j}\) (steps all equal 2).
* If \(d\) is odd, \(B(a,M)=\sum_{j=0}^{(d-1)/2}\frac1{a+2j}+\frac1M\)
  (all gaps 2 except the last gap equal to 1).

*Proof.* A set with minimum \(a\), maximum \(M\), and \(k\) elements has
\(M-a=\sum_{i=1}^{k-1}(n_{i+1}-n_i)\le 2(k-1)\), so
\(k\ge\lceil d/2\rceil+1\) (equivalently \(k\ge\lfloor d/2\rfloor+1\), and when
\(d\) is odd this makes \(k\ge(d+3)/2\)). Since \(\sum 1/n_i\) decreases when
any \(n_i\) is increased, a minimiser uses the fewest possible elements and the
largest possible values subject to the gap constraints. If \(d\) is even every
gap must be 2. If \(d\) is odd exactly one gap is 1 and the rest are 2; moving
that gap earlier strictly decreases an intermediate element and increases the
sum, so the minimum has the gap 1 last, giving \(a,a+2,\dots,M-1,M\). ∎

**Corollary 2 (finite range).** If \(\sum_{x\in S}1/x=1\) then \(B(a,M)\le1\).
Since \(B(a,2k+a)=\sum_{j=0}^k 1/(a+2j)\to\infty\), for each fixed \(a\) only
finitely many \(M\) satisfy \(B(a,M)\le1\). Define
\[
M_{\max}(a)=\max\{M\ge a: B(a,M)\le1\}.
\]
For \(a=2,\dots,15\):
\[
M_{\max}(a)=6,13,20,27,36,43,50,57,64,73,80,87,94,101.
\]

**Lemma 3 (marginal bound used for pruning).** Suppose the last chosen element
is \(L\), and the remaining required sum is \(R>0\). Any continuation with gaps
in \(\{1,2\}\) ending at \(M>L\) has remaining sum at least
\[
C_{L}(M):=
\begin{cases}
\sum_{j=1}^{(M-L)/2}\frac1{L+2j}, & M-L\text{ even},\\[2mm]
\sum_{j=1}^{(M-L-1)/2}\frac1{L+2j}+\frac1M, & M-L\text{ odd}.
\end{cases}
\]
If \(M-L\) is odd, then \(C_L(M)>C_L(M+1)\) (the even endpoint \(M+1\) has
smaller minimal sum), so the largest feasible \(M\) always has the same parity
as \(L\). Consequently it is the largest \(M=L+2k\) with
\(\sum_{j=1}^k 1/(L+2j)\le R\). This yields the adaptive cap \(M\le M_{\max}(a)\)
and a necessary upper bound \(\sum_{i=\text{next}}^{M}1/i\ge R\) on the
remaining reciprocal mass.

These are the only pruning rules. Both are necessary conditions; floating
point is used only to test them and to detect candidates, with margin
\(\varepsilon=10^{-11}\) (sums have at most ~100 terms and are evaluated in
double precision, error \(\ll10^{-13}\)).

## 6. Experiments

### 6.1 Positive control

Compiling a variant whose target is \(13/12\) instead of \(1\) makes the
program report the candidate `CAND 2 3 4`, whose exact sum is
\(1/2+1/3+1/4=13/12\). This confirms that the recursion does find admissible
sets and that candidate output works.

### 6.2 Main exhaustive run

`src/search287 15 results/candidates_a15.txt` (gcc -O3, x86-64):

| a | DFS nodes | near-zero candidates |
|---|---|---|
| 2 | 4 | 0 |
| 3 | 24 | 0 |
| 4 | 138 | 0 |
| 5 | 727 | 0 |
| 6 | 3,951 | 0 |
| 7 | 21,590 | 0 |
| 8 | 118,416 | 0 |
| 9 | 650,735 | 0 |
| 10 | 3,581,301 | 0 |
| 11 | 19,731,772 | 0 |
| 12 | 108,799,930 | 4 |
| 13 | 600,267,343 | 23 |
| 14 | 3,313,311,036 | 106 |
| 15 | 18,295,222,465 | 543 |

Total: 22,341,709,432 nodes, 676 candidates, 0 candidates with exact sum 1
(`src/verify_exact.py`, recomputed by `src/validate_results.py`). Closest
approach to \(1\):
\[
\left|\sum_{x\in S}\frac1x-1\right|=\frac{2697727}{5122755874363327200}
\approx 5.27\cdot 10^{-13}
\]
at
\(S=\{15,16,17,18,19,21,23,25,27,28,30,31,32,33,35,36,38,40,42,44,46,47,49,51,53,55,57,59,60,62,63,65\}\),
whose sum is \(1-2697727/5122755874363327200\) (below 1). (This is a near
miss, not a counterexample.)

### 6.3 Independent cross-check

`src/verify_independent.py 8` enumerates with exact `Fraction` arithmetic, a
global bound \(M_{\max}(a)\), and no adaptive cap: no solution for \(a\le8\)
(189,807 nodes). This uses no shared code with the C program.

## 7. Failed attempts / lessons

1. **Naive DFS blows up.** Global bound \(M\le\lceil ae^2\rceil\) without an
   adaptive cap gives ~\(5.5^a\) nodes; Python reached only \(a=12\) in
   minutes.
2. **A wrong pruning rule was caught by the control.** The first adaptive cap
   used \(B(L,M)\le R\), but \(B(L,M)\) includes \(1/L\), already accounted
   for; it pruned every branch at \(a=2\) (output `a=2 nodes=1`). The positive
   control (`13/12 -> {2,3,4}`) failed and exposed the bug. Fixed rule:
   \(\sum_{j\ge1}1/(L+2j)\le R\).
3. **\(B(a,M)\) is not monotone in \(M\).** For odd \(M-a\), the forced final
   gap of 1 makes \(B(a,M)>B(a,M+1)\); binary search over all \(M\) would be
   unsafe. We binary-search only the even-offset subsequence, which is
   monotone; the odd case is dominated (Lemma 3).
4. **Floating point is not used for the decision.** It only triggers safe
   necessary pruning with a large margin; every near-zero leaf is rechecked in
   exact rationals.

### 6.4 Adversarial review

An adversarial review sub-agent was asked to break the result. It re-derived
Lemma 1 and the parity argument, re-ran the search through \(a=14\) (node and
candidate counts matched), re-verified all 676 candidates exactly, re-ran the
positive control, and re-ran the independent exact verifier through \(a=9\)
(no solution). It found no gap in the core claim but found documentation
errors, all fixed here: (i) the node total is 22,341,709,432, not
23,292,319,697; (ii) the closest near-miss lies below 1, not above
(script `src/validate_results.py` now recomputes both facts from the stored
files); (iii) the Lemma 1 proof was tightened; (iv) a log filename mismatch and
dead code/artifacts were removed; (v) the status-audit table is marked as
unverified background.

## 8. What is established and what is not

Established by proof + exhaustive computation:

* Lemma 1–3 (elementary).
* No counterexample to #287 with \(\min_i n_i\le15\).
* The closest near-miss among these has distance \(5.27\cdot10^{-13}\) from 1.

NOT established:

* Any statement about \(\min_i n_i\ge16\).
* Any disproof or proof of the full conjecture.
* Any statement about asymptotic density of admissible patterns.

## 9. Next concrete steps

1. Push the exhaustive range to \(a\le18\) in C with a faster inner loop and
   add the 2-adic count condition (if \(e=\max v_2(n)\) then the number of
   elements attaining it is even when \(e\ge1\); if all denominators are odd
   then the set size is odd) as a sound pruning rule.
2. Implement a deterministic finite-width search with modular-root filtering
   (as in Ecam70 / Pardal) to exclude all widths up to a concrete \(S\), which
   would complement the probabilistic bounds by a finite certificate.
3. To settle the problem one would need either an infinite family of admissible
   patterns avoiding the local obstructions, or a proof that no such pattern
   can sum to exactly 1 (the known route is the Sophie Germain prime
   condition on erdosproblems.com).

## 10. References

* P. Erdős, *On a Diophantine equation*, (1932) — no reciprocal sum of
  consecutive integers is 1.
* P. Erdős, R. L. Graham, *Old and New Problems and Results in Combinatorial
  Number Theory* (1980), p. 33.
* Erdős Problems #287: https://www.erdosproblems.com/287
* Erdős Problem a Day #287: https://erdosproblemaday.com/problem/287
* Tracker submissions: `y4m3gx`, `nqjhwq`, `zjgd29` (Dec 2026).
* Community database: https://github.com/teorth/erdosproblems
* Formal Conjectures: `FormalConjectures/ErdosProblems/287.lean`
