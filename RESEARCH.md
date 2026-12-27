# RESEARCH — Erdős Problem #287

Last updated: 2026-12-27 (session 2: unconditional chain extension).

## 1. Problem and goal

**Erdős Problem #287** (ErdE�s 1950, Mat. Lapok 1, p. 194; Erdős–Graham 1980,
pp. 33–34; Guy 1991, 91:17; Várallyai 1999, 1.15). For distinct integers
\(1<n_1<\cdots<n_k\) with \(\sum_{i=1}^k1/n_i=1\), must
\(\max_i(n_{i+1}-n_i)\ge3\)? The example \(1=1/2+1/3+1/6\) shows 3 is best
possible; Erdős (1932) excludes reciprocal sums of arithmetic progressions
being integers. This project did **not** solve the problem.

## 2. Literature and novelty check (refreshed 2026-12-27)

**Conclusion: our finite results are NOT a new frontier result and must
not be submitted as an advance.** Public thread
https://www.erdosproblems.com/forum/thread/287 (unreviewed posts):

* **5 May 2026, jvallverdu**: exact search \(n_1\le12\), 287,110,935 nodes at
  \(n_1=12\), no solution. **5 May 2026, Woett**: good-prime mechanism and
  \(2n_1\le M\le8n_1\) for \(n_1\ge12\).
* **18–28 May 2026**: good-prime chain to \(p_{66}=147573952589666836319\),
  giving \(n_1\ge39\,943\,925\,344\,138\,028\,689\approx3.994\cdot10^{19}\)
  conditional on Pocklington certificates for three entries \(>2^{64}\);
  KentaKitamura's GitHub repo verifies the chain and the \(e^2\) sharpening.
* **26 Aug 2026, tylersatchelorden**: exhaustive \(n_1\le15\) (no solution);
  on 7 Sep 2026 noted the May chain dominates it.
* **Aug–Sep 2026, Pr_Huang/Ramji**: pending Lean claims excluding maximum
  denominator \(M\le3.7393\cdot10^{60}\) (Pr_Huang, 10 Sep 2026,
  `RexHannes/erdos-287-proof-search`) and \(M\le3.209\cdot10^{958}\) (Ramji,
  21 Sep 2026, `Zed-Rez/erdos-287-lean`); the wiki also lists a Dec 2026 Wang
  interval around \(10^{1096}\), which by itself does not exclude smaller
  \(M\). The 1 Dec 2026 Hexagon preprint 2612.00039 claims a finite reduction
  (AI-generated, not peer-reviewed).

**What this session adds.** The three old chain primes \(>2^{64}\) are now
certified unconditionally here, and the chain is extended by 23 new certified
good primes \(p_{67},\dots,p_{89}\) (see `RESEARCH_EXTENSION.md`), giving
unconditional \(n_1\ge167\,536\,965\,846\,619\,511\,818\,703\,514\) and
\(M\le1.238\cdot10^{27}\). Spot checks (the public thread as fetched; exact web searches for \(p_{67}\)
and \(p_{68}\) only) did not find these entries, but the method is known and
the range is far below the public pending Lean bounds from below above
(Pr_Huang and Ramji). So this is a reproducible unconditional extension of a
known finite certificate, **not** a new scientific advance.

## 3. Definitions and rigorous reduction

Let \(S=\{n_1<\cdots<n_k\}\), \(a=n_1\), \(M=n_k\), gaps in \(\{1,2\}\), and
let \(B(a,M)\) be the minimum of \(\sum_{x\in S}1/x\) over admissible sets
with minimum \(a\), maximum \(M\).

**Lemma 1.** Let \(d=M-a=2m\) if even, \(2m+1\) if odd. If \(d\) is even,
\(B(a,M)=\sum_{j=0}^{m}1/(a+2j)\); if odd,
\(B(a,M)=\sum_{j=0}^{m}1/(a+2j)+1/M\).

*Proof.* Gaps \(\le2\) give \(x_i\le a+2i\); \(M-a\le2(k-1)\) gives
\(k-1\ge d/2\). For even \(d\), \(k-1\ge m\) and
\(\sum1/x_i\ge\sum_{j=0}^{m}1/(a+2j)\). For odd \(d\), \(k-1\ge m+1\), so
\(x_m\) and \(x_{k-1}=M\) are distinct, giving the extra \(1/M\); equality
holds iff \(k=m+2\) and \(x_i=a+2i\) for \(i\le m\). ∎

**Corollary 2.** If \(\sum_{x\in S}1/x=1\), then \(B(a,M)\le1\), so
\(M_{\max}(a)=\max\{M:B(a,M)\le1\}\) is finite. For \(a=2,\dots,16\):
\(6,13,20,27,36,43,50,57,64,73,80,87,94,101,108\).

**Lemma 3 (marginal bound).** If the last chosen element is \(L\) and the
remaining sum needed is \(R>0\), every continuation ending at \(M>L\) has
remaining sum at least \(C_L(M)=\sum_{j=1}^{(M-L)/2}1/(L+2j)\) for even
\(M-L\), and \(\sum_{j=1}^{(M-L-1)/2}1/(L+2j)+1/M\) for odd \(M-L\). For odd
\(M-L\), \(C_L(M)>C_L(M+1)\), so the largest feasible \(M\) has the same
parity as \(L\), i.e. \(M=L+2k\) with \(\sum_{j=1}^{k}1/(L+2j)\le R\).

Code contract: `PRUNE=1e-8` cuts only branches provably outside
\([1-10^{-8},1+10^{-8}]\) (rounding error \(\sim10^{-14}\)); `RECORD=1e-9`
records every leaf with \(|\text{sum}-1|\le10^{-9}\). Evidence and reviews
are in `RESEARCH_EVIDENCE.md`; proofs of Lemmas 4–6 are in
`RESEARCH_THEORY.md`; certificates and chain extension are in
`RESEARCH_EXTENSION.md`.

## 4. Unconditional good-prime chain bound (summary)

For \(n_1\ge12\), gaps in \(\{1,2\}\), Lemmas 4–6 give \(2n_1\le M<e^2n_1\)
and every good prime \(p\) (both \(p\) and \((p\pm1)/2\) prime) covers
\(p+1\le M\le2p-3\). A chain \(p_1=13<\cdots<p_m\) with \(p_{j+1}\le2p_j-3\)
therefore gives \(n_1>(2p_m-3)/e^2\).

The chain is now certified to length 89 with \(p_{89}=618970019642649975912213541\):
complete recursive Pocklington certificates (86 nodes \(>2^{32}\), full
factorizations of \(p-1\), independent verifier) prove all entries above
\(2^{64}\) unconditionally; deterministic Miller-Rabin handles entries below
\(2^{64}\); exact rational enclosures for \(e^2\) give
\[
 n_1\ge167\,536\,965\,846\,619\,511\,818\,703\,514.
\]
The old 66-prime chain is a subset, so its bound
\(n_1\ge39\,943\,925\,344\,138\,028\,689\) is now also unconditional. The
doubling threshold was reached at \(p_{68}=295147905179333676347\); see
`RESEARCH_EXTENSION.md`.
