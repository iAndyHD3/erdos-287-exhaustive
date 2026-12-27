# RESEARCH_THEORY — Erdős Problem #287: growth and good-prime lemmas

## Theory: behavior as \(n_1\) grows

**Growth.** For even \(M=a+2k\),
\(B(a,M)=\frac12(\psi(k+1+a/2)-\psi(a/2))=\frac12\ln(M/a)+O(1/a)\), so
\(M_{\max}(a)=e^2a(1+O(1/a))\) (ratios 6.0 at \(a=4\), 6.67 at \(a=12\),
6.75 at \(a=16\), limit \(e^2=7.389\ldots\)). Gap-\(\{1,2\}\) sets of width
\(s=M-a\) are compositions into 1s and 2s: at most \(F_{s+1}\approx\varphi^s\)
patterns for fixed endpoints, about \(21.6^a\) with \(s\approx6.39a\). Safe
pruning reduces this; observed node ratio converges to \(\approx5.52\)
(5.51 at \(a=11\), 5.523 at \(a=16\)). Thus \(a=17\) costs \(\sim5.5\times\),
\(a=20\) \(\sim5{,}000\times\) the \(a=15\) work (about 10 days at \(10^8\)
nodes/s). Reaching \(n_1\approx10^{26}\) by exhaustive search is impossible.

**Lemma 4 (\(p\)-adic top layer).** If finite \(S\) has
\(\sum_{n\in S}1/n\in\mathbb Z\), then for every prime \(p\) with
\(e=\max_{n\in S}v_p(n)\ge1\), the set \(\{n\in S:v_p(n)=e\}\) does not have
size 1.

*Proof.* Put \(L=\operatorname{lcm}(S)\), multiply by \(L\). Terms with
\(v_p(n)<e\) are divisible by \(p\); terms with \(v_p(n)=e\) are not. A unique
top term makes the left side not divisible by \(p\), while the right side is.
∎

**Lemma 5.** If \(n_1\ge12\) and all gaps are in \(\{1,2\}\), then
\(2n_1\le M<e^2n_1\).

*Proof.* Upper: \(1=\sum_i1/n_i\ge\sum_{i=0}^{k-1}1/(a+2i)>
\int_a^{a+2k}\frac{dx}{2x}=\frac12\ln\frac{a+2k}{a}>\frac12\ln\frac Ma\),
so \(\ln(M/a)<2\). Lower: if \(M<2a\), then
\(1\le\sum_{n=a}^{2a-1}1/n<\int_{a-1}^{2a-1}\frac{dx}{x}
=\ln\frac{2a-1}{a-1}<1\) for \(a\ge12\), contradiction. ∎

**Lemma 6 (good primes).** Let \(n_1\ge12\), gaps in \(\{1,2\}\), \(M=n_k\),
and let \(p\in(M/2+1,M)\) be prime with \((p-1)/2\) or \((p+1)/2\) prime.
Impossible.

*Proof.* If \(p\in S\), it is the only multiple of \(p\) in \(S\) (\(2p>M\)),
contradicting Lemma 4. If \(p\notin S\), then both \(p-1\) and \(p+1\) are in
\(S\) (otherwise a gap \(\ge3\) around \(p\); \(p-1>M/2\ge n_1\),
\(p+1\le M\)). Write \(2q\in\{p-1,p+1\}\) with \(q\) prime; \(p\ge17\) gives
\(q\ge11\). Since \(M<2p-2\le4q\) and \(q^2>M\), the \(q\)-divisible
denominators lie in \(\{q,2q,3q\}\), with \(2q\) present; Lemma 4 needs one of
\(q,3q\) present too. Let \(L=\operatorname{lcm}(S)\) and multiply
\(\sum_{n\in S}1/n=1\) by \(6L\). The right side and terms with \(q\nmid n\)
are divisible by \(q\); terms with \(q\mid n\) equal
\((L/q)\cdot(6q/n)\). Since \(L/q\) is invertible mod \(q\), the coefficients
\(6q/n\in\{6,3,2\}\) (for \(n=q,2q,3q\)) must sum to \(0\bmod q\), and 3 (for
\(2q\)) is present. Subset sums are 3, 5, 9, 11. For \(q\ge13\) these are
positive and \(<q\); for \(q=11<n_1\), \(q\notin S\), leaving 3 or 5. All are
nonzero mod \(q\). Contradiction. ∎

A good prime \(p\) rules out all \(M\) with \(p+1\le M\le2p-3\). A chain
\(p_1=13<\cdots<p_m\) with \(p_{j+1}\le2p_j-3\) covers
\(M\in[14,2p_m-3]\); with Lemma 5, a counterexample with \(n_1\ge12\) has
\(n_1>(2p_m-3)/e^2\).

**Current certified endpoint.** The chain has been extended from \(p_{66}\) to
\(p_{89}=618970019642649975912213541\) by 23 new good primes
\(p_{67},\dots,p_{89}\). All primes above \(2^{64}\) are proved by complete
recursive Pocklington certificates (`results/pocklington_roots.json` and
`results/pocklington_cert_part*.json`, verified independently by
`src/verify_pocklington.py`); primes below \(2^{64}\)
use deterministic Miller-Rabin. Exact rational bounds for \(e^2\) give
\[
(2p_{89}-3)/e^2=167\,536\,965\,846\,619\,511\,818\,703\,513.5\ldots,
\]
so unconditionally \(n_1\ge167\,536\,965\,846\,619\,511\,818\,703\,514\) and
\(M\le1\,237\,940\,039\,285\,299\,951\,824\,427\,079\). The old endpoint
\(p_{66}=147573952589666836319\) gives
\(n_1\ge39\,943\,925\,344\,138\,028\,689\), now also unconditional. The
doubling threshold was reached at \(p_{68}=295147905179333676347\)
(\(n_1\ge79\,887\,850\,688\,276\,058\,383\)).

The full statement still needs infinitely many good primes in dyadic
intervals (a Sophie Germain-type hypothesis, open) or a new global
obstruction; this is the real blockage, not this finite computation. Details
of the extension, cost and novelty check are in `RESEARCH_EXTENSION.md`.
