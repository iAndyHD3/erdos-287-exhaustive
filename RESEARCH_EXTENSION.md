# RESEARCH_EXTENSION — unconditional certificates and new chain primes

Date: 2026-12-27 (session 2).

## 1. Unconditional primality of the chain primes above \(2^{64}\)

Pocklington's theorem: if \(n-1=F R\), \(F>\sqrt n\), the complete
factorization of \(F\) is known, and for every prime \(q\mid F\) there is an
integer \(a\) (one witness can be shared) such that
\[
 a^{n-1}\equiv1\pmod n,\qquad \gcd(a^{(n-1)/q}-1,n)=1,
\]
then \(n\) is prime. We use \(F=n-1\) (complete factorization).

`src/make_pocklington_cert.py` builds the recursive closure for the roots:
the old chain primes \(p_{64}=36893488147419100019\),
\(p_{65}=73786976294837987927\), \(p_{66}=147573952589666836319\); the new
chain primes \(p_{67},\dots,p_{89}\); and the 14 companions \(q=(p+1)/2\) for
new primes \(p\equiv1\pmod4\). For every node \(>2^{32}\) the JSON certificate
`results/pocklington_roots.json` and three `results/pocklington_cert_part{1,2,3}.json`
files store the complete factorization of
\(p-1\) and the smallest witness \(a\) (maximum witness used: 19). Prime
factors \(q>2^{32}\) are nodes; leaves \(q\le2^{32}\) are checked by trial
division. Result: 86 nodes, 40 roots, 8,203 bytes total across four files.
Generation took 0.34 s (0.33 s in `factorint`); the largest node has 89 bits.

`src/verify_pocklington.py` is independent of the generator and uses only the
Python standard library: it loads the roots file and the three parts and
checks that the factors multiply to \(p-1\),
primality of leaves by trial division, that each large factor has a smaller
verified node, and the Pocklington congruences with `pow` and `gcd`. It took
0.13 s. It rejects tampered witnesses or invalid roots (tested: exit 1).

`src/verify_chain_forum.py` checks the full 89-entry chain. All entries below
\(2^{64}\) use deterministic Miller-Rabin with the seven bases
\((2,325,9375,28178,450775,9780504,1795265022)\); all entries above \(2^{64}\)
(all 26 chain entries \(p_{64},\dots,p_{89}\)) are in the certified node set.
It also checks the good-prime condition for each entry (companions
\(q>2^{64}\) are certified roots), strict increase and \(p_{j+1}\le2p_j-3\). The
bound uses exact rational enclosures for \(e^2=\sum_{k\ge0}2^k/k!\)
(Taylor lower bound plus geometric tail upper bound), so no floating-point
floor is trusted. Output in `results/chain_verification.log` (0.14 s).

## 2. Search for new good primes and measured cost

A prime \(p\) is good if \((p-1)/2\) or \((p+1)/2\) is prime. Above 5 (and
\(p\equiv1,3\pmod4\)), the odd half is the only possible prime companion.
`src/search_good_prime_extension.py` uses sympy BPSW screening (certificates
prove primality afterwards):

* \(p_{67}\): scan odd integers downward from \(T=2p_{66}-3=295147905179333672635\)
  for the first good prime; found \(p_{67}=295147905179333672267\) after 185
  odd integers (0.002 s).
* \(p_{68}\): scan upward from \(p_{67}+2\); found
  \(p_{68}=295147905179333676347\) after 2,040 odd integers (0.029 s). This is
  the smallest chain step that reaches \(n_1\ge2\cdot39\,943\,925\,344\,138\,028\,689\);
  the proven bound at \(p_{68}\) is \(79\,887\,850\,688\,276\,058\,383\).
  Single-step doubling is impossible: the threshold
  \(\lfloor(2p-3)/e^2\rfloor+1\ge2\cdot\text{old}\) first holds at odd
  \(p=T=295147905179333672635\), which is divisible by 5.
* \(p_{69},\dots,p_{89}\): for each current \(p\), scan downward from
  \(2p-3\) for the first good prime (each step roughly doubles \(p\) and the
  covered \(M\)-range). All values are recorded in
  `results/good_prime_search.log`.

Total: 23 new primes, 19,976 odd integers scanned, 0.19–0.34 s across timed
runs (recorded log: 0.3398 s). The last prime is
\(p_{89}=618970019642649975912213541\), with companion
\(q_{89}=309485009821324987956106771\) (\(p_{89}\equiv1\pmod4\)).

Chain: \(p_1=13<\cdots<p_{89}\), \(p_{j+1}\le2p_j-3\). Covered range:
\[
 M\in[14,\,1\,237\,940\,039\,285\,299\,951\,824\,427\,079].
\]
Exact floor via rational enclosures:
\(\lfloor(2p_{89}-3)/e^2\rfloor=167\,536\,965\,846\,619\,511\,818\,703\,513\),
hence every counterexample with \(n_1\ge12\) satisfies
\[
 n_1\ge167\,536\,965\,846\,619\,511\,818\,703\,514\approx1.675\times10^{26}.
\]
This is \(4.19\times10^6\) times the old \(3.994\times10^{19}\) chain bound;
the old bound at \(p_{66}\) is now unconditional too.

**Cost comparison.** The full chain search, factorization and certificate
verification cost under 1 s total. Exhaustive search in \(n_1\) to reach
\(10^{26}\) is impossible: it would need \(n_1\sim10^{26}\) and costs
\(\approx5.52^{n_1}\) nodes (already \(a=16\) was \(1.01\times10^{11}\) nodes).
So the good-prime chain is the feasible route for finite bounds. Continuing it
further is cheap while factorizations stay smooth, but any finite endpoint
stays far below the public finite claims below; no alternative theoretical
route to the full statement was found (the infinite chain needs infinitely
many good primes in dyadic intervals, a Sophie Germain-type open problem).

## 3. Novelty check for this extension

Refreshed 2026-12-27. The public erdosproblems.com #287 thread (May 2026)
stops at \(p_{66}\) and reports \(n_1>3.994\times10^{19}\) conditional on
Pocklington certificates. Spot checks (the thread as fetched, which was
truncated, and exact web searches for \(p_{67},p_{68}\) only) did not find
these entries; they are new certified entries for this chain, but this is not
a complete literature search. Public pending Lean claims already claim much
larger finite exclusions of maximum denominator from below:
\(M\le3.7393\times10^{60}\) (Pr_Huang, 10 Sep 2026) and
\(M\le3.209\times10^{958}\) (Ramji, 21 Sep 2026). The wiki also lists a Dec
2026 Wang interval near \(10^{1096}\); an interval certificate does not by
itself exclude smaller \(M\), so it is not used as domination. By Lemma 5,
excluding \(M\le X\) implies \(n_1>X/e^2\), so the two from-below claims
dominate our \(M\le1.238\times10^{27}\) and \(n_1\ge1.675\times10^{26}\)
(these claims are unreviewed and not independently verified here). Therefore
the extension is **unconditional and reproducible, but not new at the
frontier and not a new scientific advance**; the method is the known
good-prime chain. No submission was sent.

## 4. Adversarial review (session 2)

A fresh independent sub-agent reviewed the certificates, verifiers, search,
cost and novelty without being given a verdict. It reproduced the generator
byte-identically (0.347 s), reproduced the same 23 primes and 19,976 scanned
odd integers, confirmed the rigorous floor and bound, confirmed the
single-step doubling obstruction, and confirmed tampering is rejected (wrong
factor product, bad witness, missing node, composite root). It found **no
mathematical error** (no HIGH objection). Its eight objections were fixed:

1. [MEDIUM] `RESEARCH_EXTENSION.md` said five chain primes above \(2^{64}\);
   corrected to 26 (\(p_{64},\dots,p_{89}\)).
2. [MEDIUM] `SUBMISSION.md` had a logical contradiction and review was still
   marked pending: rephrased and this review section filled before publishing.
3. [MEDIUM] Wang interval was grouped as domination: removed from domination
   claims and explicitly caveated (an interval is not a from-below exclusion).
4. [MEDIUM] novelty search scope overstated: now says spot checks, thread
   fetch truncated, exact web searches only for \(p_{67},p_{68}\).
5. [LOW–MED] `verify_chain_forum.py` did not check strict increase or
   \(p_1=13\): added both checks.
6. [LOW] `verify_pocklington.py` docstring was stale and root set was not
   enforced: docstring/print corrected; the verifier checks every listed root
   is a certified node, and the chain verifier checks the chain entries
   separately (root labels are not stored in the compact certificate).
7. [LOW] frontier wording in `RESEARCH_EVIDENCE.md` was inconsistent: aligned
   with the pending from-below claims \(M\le3.74\times10^{60}\) and
   \(M\le3.21\times10^{958}\).
8. [LOW] minor cleanup: duplicate search JSON/log removed (script now writes
   one log); unused `roots` return value removed in the chain verifier;
   "spreadsheets" typo corrected. Prime constants remain intentionally
   duplicated in generator/verifier/search for independence and are checked
   for consistency by the chain verifier.

No open objections remain. Documented limitations: external public Lean
claims were not independently verified; the thread fetch was truncated; exact
web searches covered only \(p_{67},p_{68}\); the session-1 full \(a=16\) split
was not independently rerun (see `RESEARCH_EVIDENCE.md`).
