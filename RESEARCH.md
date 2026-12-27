# RESEARCH — Erdős Problem #287

Last updated: 2026-12-27.

## 1. Problem and goal

**Erdős Problem #287** (Erdős 1950, Mat. Lapok 1, p. 194; Erdős–Graham 1980,
pp. 33–34; Guy 1991, 91:17; Várallyai 1999, 1.15). For distinct integers
\(1<n_1<\cdots<n_k\) with \(\sum_{i=1}^k1/n_i=1\), must
\(\max_i(n_{i+1}-n_i)\ge3\)? Equivalently, is there no gap-\(\{1,2\}\) set
with reciprocal sum \(1\)? The example \(1=1/2+1/3+1/6\) shows 3 is best
possible; Erdős (1932) excludes reciprocal sums of arithmetic progressions
being integers, giving the weaker bound 2. This project did **not** solve the
problem.

## 2. Literature and novelty check (2026-12-27)

**Conclusion: our finite result is NOT new and is dominated by public work.
It must not be presented as an advance; it was not submitted to
erdosproblemaday.com.**

Public thread https://www.erdosproblems.com/forum/thread/287 (unreviewed
posts, quoted as claims):

* **5 May 2026, jvallverdu**: exact gap-\(\{1,2\}\) search \(n_1\le12\);
  287,110,935 nodes at \(n_1=12\), no solution; closest below 1 has gap
  \(182145367/19973395835321728800\approx9.119\cdot10^{-12}\).
* **5 May 2026, Woett**: "good-prime" mechanism (Lemma 6) and
  \(2n_1\le M\le8n_1\) for \(n_1\ge12\), \(M=n_k\).
* **18–28 May 2026, robertboy18, catsflowers5544, KentaKitamura, Woett,
  old-bielefelder**: good-prime chain to \(p_m=147573952589666836319\),
  giving \(n_1\ge39\,943\,925\,344\,138\,028\,689\approx3.994\cdot10^{19}\)
  and \(k\ge68\,634\,921\,076\,157\,089\,631\). Three chain entries exceed
  \(2^{64}\); the thread reports Pocklington certificates for them.
* **26 Aug 2026, tylersatchelorden**: exhaustive window search found no
  gap-\(\{1,2\}\) representation with smallest denominator \(\le15\) (and
  none among the 199 representations with denominators \(\le30\)); on
  7 Sep 2026 the same author noted the May chain already dominates
  \(n_1\le15\).
* **Aug–Sep 2026, Pr_Huang/Ramji**: Lean exclusions for largest denominator
  \(M\le3.7393\cdot10^{60}\) (Pr_Huang) and \(M\approx3.21\cdot10^{958}\)
  (Ramji). **1 Dec 2026, Xuyang Peng (Hexagon 2612.00039)**: claimed finite
  reduction with Lean; AI-generated, not peer-reviewed. Dec 2026
  erdosproblemaday.com submissions give probabilistic/sieve partial bounds;
  the page also mentions a project claiming \(n_k<10^{1113}\).

Thus \(n_1\le15\) was already public (26 Aug 2026; \(n_1\le12\) earlier), and
the chain dominates our \(n_1\le16\) check. Our contribution is an independent
reproducible verification and extension to \(a=16\), not novelty.
`src/verify_chain_forum.py` re-checks the 66-prime chain, good-prime property
and interval covering, reproducing the bound (BPSW probable primes for the
three entries \(>2^{64}\); Pocklington proofs are reported on the forum, not
verified here).

## 3. Definitions and rigorous reduction

Let \(S=\{n_1<\cdots<n_k\}\), \(a=n_1\), \(M=n_k\), gaps in \(\{1,2\}\). Let
\(B(a,M)\) be the minimum of \(\sum_{x\in S}1/x\) over admissible sets with
minimum \(a\), maximum \(M\).

**Lemma 1.** Let \(d=M-a=2m\) if even, \(2m+1\) if odd. If \(d\) is even,
\(B(a,M)=\sum_{j=0}^{m}1/(a+2j)\); if odd,
\(B(a,M)=\sum_{j=0}^{m}1/(a+2j)+1/M\).

*Proof.* Gaps \(\le2\) give \(x_i\le a+2i\); \(M-a\le2(k-1)\) gives
\(k-1\ge d/2\). For even \(d\), \(k-1\ge m\) and
\(\sum 1/x_i\ge\sum_{i=0}^{m}1/x_i\ge\sum_{j=0}^{m}1/(a+2j)\), equality iff
\(k=m+1\), \(x_i=a+2i\). For odd \(d\), \(k-1\ge m+1\), so \(x_m\) and
\(x_{k-1}=M\) are distinct; the same bound plus \(1/M\) applies, equality iff
\(k=m+2\), \(x_i=a+2i\) for \(i\le m\). ∎

**Corollary 2.** If \(\sum_{x\in S}1/x=1\) then \(B(a,M)\le1\). Both parities
have \(B(a,M)\to\infty\), so \(M_{\max}(a)=\max\{M:B(a,M)\le1\}\) is finite.
For \(a=2,\dots,16\): \(6,13,20,27,36,43,50,57,64,73,80,87,94,101,108\).

**Lemma 3 (marginal bound).** If the last chosen element is \(L\) and the
remaining sum needed is \(R>0\), every continuation ending at \(M>L\) has
remaining sum at least \(C_L(M)=\sum_{j=1}^{(M-L)/2}1/(L+2j)\) for even
\(M-L\), and \(\sum_{j=1}^{(M-L-1)/2}1/(L+2j)+1/M\) for odd \(M-L\). For odd
\(M-L\), \(C_L(M)>C_L(M+1)\), so the largest feasible \(M\) has the same
parity as \(L\), i.e. \(M=L+2k\) with \(\sum_{j=1}^{k}1/(L+2j)\le R\). If
\(C_L(M)\le R\), prefix + minimal continuation is admissible from \(a\) to
\(M\) with total \(\le(1-R)+R=1\), so \(M\le M_{\max}(a)\).

Code contract: `PRUNE=1e-8` cuts only branches provably outside
\([1-10^{-8},1+10^{-8}]\) (rounding error \(\sim10^{-14}\)); `RECORD=1e-9`
records every leaf with \(|\text{sum}-1|\le10^{-9}\).

Evidence (experiments, adversarial reviews, failed attempts, status, references) is in `RESEARCH_EVIDENCE.md`; full theory proofs are in `RESEARCH_THEORY.md`.
