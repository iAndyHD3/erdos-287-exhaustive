# Erdős Problem #287 — exhaustive check \\(n_1\\le16\\) and certified good-prime chain extension

**Status: partial result. Not a solution. Not new (dominated by public claims). Not submitted.**

The finite check \\(n_1\\le15\\) was already public (erdosproblems.com #287 thread,
tylersatchelorden 26 Aug 2026; \\(n_1\\le12\\), jvallverdu 5 May 2026). The public
good-prime chain (May 2026) ended at \\(p_{66}=147573952589666836319\\) and claimed
\\(n_1\\ge39\\,943\\,925\\,344\\,138\\,028\\,689\\) conditional on Pocklington
certificates for its three entries \\(>2^{64}\\). **This update makes that chain
unconditional and extends it to 89 entries** by 23 new certified good primes
\\(p_{67},\\dots,p_{89}\\), giving unconditionally
\\[
 n_1\\ge167\\,536\\,965\\,846\\,619\\,511\\,818\\,703\\,514\\approx1.675\\times10^{26}
\\]
for any counterexample with \\(n_1\\ge12\\), and covering \\(M=n_k\\le 1\\,237\\,940\\,039\\,285\\,299\\,951\\,824\\,427\\,079\\).
The doubling threshold was reached at \\(p_{68}=295147905179333676347\\).

**Novelty warning.** Spot checks (the public thread as fetched, and exact web
searches for \\(p_{67},p_{68}\\) only) did not find these entries, but the method is
the known good-prime chain and the resulting finite range is dominated by
public pending Lean claims from below: \\(M\\le3.74\\times10^{60}\\)
(Pr_Huang, 10 Sep 2026) and \\(M\\le3.21\\times10^{958}\\) (Ramji, 21 Sep 2026).
The wiki also lists a Dec 2026 Wang interval near \\(10^{1096}\\); an interval
does not by itself exclude smaller \\(M\\), so it is not used as domination. This
is not a scientific advance and was **not** submitted to erdosproblemaday.com.
Details: `RESEARCH.md`, `RESEARCH_EXTENSION.md`, `RESEARCH_EVIDENCE.md`,
`RESEARCH_THEORY.md`, `SUBMISSION.md`.

## Problem

For distinct integers \\(1<n_1<\\cdots<n_k\\) with \\(\\sum1/n_i=1\\), must
\\(\\max_i(n_{i+1}-n_i)\\ge3\\)? The example \\(1=1/2+1/3+1/6\\) shows 3 is best possible.

## Verified finite theorem (unchanged)

No gap-\\(\\{1,2\\}\\) set with reciprocal sum \\(1\\) has \\(2\\le n_1\\le15\\), nor
\\(n_1=16\\). For fixed \\(a=n_1\\), Lemma 1 bounds \\(M=n_k\\); for
\\(a=2,\\dots,16\\), \\(M_{\\max}(a)=6,13,20,27,36,43,50,57,64,73,80,87,94,101,108\\).
The DFS cuts only branches provably outside \\([1-10^{-8},1+10^{-8}]\\) and
records every leaf with \\(|\\text{sum}-1|\\le10^{-9}\\); exact `Fraction` checks
give 0 solutions.

| range | nodes | candidates \\((\\pm10^{-9})\\) | exact |
|---|---:|---:|---:|
| \\(a\\le15\\) | 22,341,735,116 | 2,817 | 0 |
| \\(a=16\\) | 101,050,756,516 | 14,284 | 0 |
| total | 123,392,491,632 | 17,101 | 0 |

Closest \\(a=16\\) near-miss: \\(6276527/771558483897277876800\\approx8.13\\cdot10^{-15}\\)
below 1, at \\(\\{16,18,19,20,21,23,24,25,26,28,29,30,31,33,35,37,39,40,42,44,46,48,50,51,53,55,56,58,60,61,62,64,66,67\\}\\).

## Unconditional certified chain extension

* `src/make_pocklington_cert.py` generates `results/pocklington_roots.json`
  and three `results/pocklington_cert_part{1,2,3}.json` files (8,203 bytes
  total): 86 nodes \\(>2^{32}\\), complete factorizations of \\(p-1\\) and
  Pocklington witnesses, closing 40 roots (chain primes \\(p_{64},\\dots,p_{89}\\)
  and the 14 companions \\(q=(p+1)/2\\) for \\(p\\equiv1\\pmod4\\)); leaves \\(\\le2^{32}\\)
  are checked by trial division.
* `src/verify_pocklington.py` is an independent standard-library verifier
  (no sympy): it checks the complete factorization, leaf trial division,
  recursive Pocklington conditions with `pow`/`gcd`, and roots (0.13 s).
* `src/verify_chain_forum.py` checks all 89 primes (deterministic Miller-Rabin
  below \\(2^{64}\\), certificates above) and the good-prime condition, and proves
  the bound with exact rational enclosures for \\(e^2\\).
* `src/search_good_prime_extension.py` reproduces the search for
  \\(p_{67},\\dots,p_{89}\\): 19,976 odd integers screened, 0.19–0.34 s total
  across timed runs (recorded log: 0.34 s).

Certificate generation costs 0.34 s (factor time 0.33 s); verification costs
0.14 s. By contrast, exhaustive \\(n_1\\)-search would need \\(n_1\\sim10^{26}\\)
and costs \\(\\approx5.52^{n_1}\\) nodes, so the chain route is the only feasible
finite push. The full statement still needs infinitely many good primes
(Sophie Germain-type, open) or a new global obstruction.

## Reproduce

```bash
gcc -O3 -march=native -fopenmp -o src/search287 src/search287.c -lm
./src/search287 15 results/candidates_a15.txt | tee results/search_a15.log
./src/search287 16 results/candidates_a16.txt 1 16 | tee results/search_a16.log
python3 src/verify_exact.py results/candidates_a15.txt
python3 src/verify_exact.py results/candidates_a16.txt
python3 src/validate_results.py
python3 src/verify_independent.py 8
python3 src/check_contract.py results/candidates_a15.txt
python3 src/check_contract.py results/candidates_a16.txt
python3 src/make_pocklington_cert.py
python3 src/verify_pocklington.py
python3 src/search_good_prime_extension.py
python3 src/verify_chain_forum.py
```

Positive control: `./src/search287 4 /tmp/control.txt 13/12` must write
`CAND 2 3 4`. `results/candidates_a15.txt` and `candidates_a16.txt` are
regenerated and omitted. `results/pocklington_roots.json`,
`results/pocklington_cert_part{1,2,3}.json`,
`results/pocklington_verification.log`, `results/good_prime_search.log` and
`results/chain_verification.log` are committed. Earlier two adversarial
reviews and the new review of this extension are recorded in
`RESEARCH_EVIDENCE.md` and `RESEARCH_EXTENSION.md`.

The problem and literature are not mine. Reduction, programs, checks,
computation and report were produced in this project with AI assistance
(Freebuff / Buffy) under the direction of iAndyHD3.
