#!/usr/bin/env python3
"""Check the public "good-prime chain" certificate discussed on the
erdosproblems.com #287 thread (May 2026) and recompute the resulting lower
bound on n_1 for any counterexample.

The chain is due to forum users (robertboy18, KentaKitamura and others) and is
NOT a result of this project.  We verify it independently to compare our
exhaustive n_1 <= 15 computation with the state of the art.

Definitions.  A prime p is "good" if (p-1)/2 or (p+1)/2 is prime.  If for
n_1 >= 12 a counterexample has largest denominator M = n_k, then
    2 n_1 <= M < e^2 n_1
(see RESEARCH.md, Lemma 5).  A good prime p with p > M/2 + 1 and p < M forces
one of p-1, p, p+1 to be a denominator; the p-adic top-layer obstruction rules
out p, and the q-adic obstruction rules out p-1 and p+1 (where {p-1,p+1} contains
2q with q prime), for q >= 7.  Hence every good prime p covers all
    p + 1 <= M <= 2p - 3.
A chain p_1=13 < p_2 < ... < p_m with p_{j+1} <= 2 p_j - 3 therefore covers
every M in [14, 2 p_m - 3], giving
    n_1 > (2 p_m - 3) / e^2
for any counterexample with n_1 >= 12.

Primality testing note: entries below 2^64 use deterministic Miller-Rabin
(sympy.isprime is deterministic there).  The last three entries exceed 2^64;
sympy.isprime uses BPSW (probable prime, no known counterexample) for them.
The forum thread reports Pocklington certificates for those three.  Thus the
bound below is conditional on those certificates for the last three primes.
"""
import sys
import sympy as sp

CHAIN = [
    13, 23, 37, 61, 107, 193, 383, 757, 1487, 2963, 5879,
    11701, 23399, 46679, 93287, 186481, 372901, 745753,
    1491493, 2982899, 5965643, 11930987, 23861687, 47723279,
    95446487, 190892903, 381785617, 763571173, 1527142237,
    3054283703, 6108566567, 12217132813, 24434264783,
    48868528993, 97737057793, 195474115453, 390948230557,
    781896460979, 1563792921721, 3127585843007, 6255171685921,
    12510343371563, 25020686743033, 50041373485547,
    100082746969523, 200165493939001, 400330987877123,
    800661975753803, 1601323951507417, 3202647903014447,
    6405295806027973, 12810591612055513, 25621183224110701,
    51242366448219263, 102484732896437053, 204969465792873143,
    409938931585745593, 819877863171490597, 1639755726342979307,
    3279511452685958219, 6559022905371915361, 13118045810743829821,
    18446744073709550147, 36893488147419100019, 73786976294837987927,
    147573952589666836319,
]
LIMIT64 = 1 << 64


def main():
    ok = True
    n_over = 0
    for i, p in enumerate(CHAIN):
        if p % 2 == 0 or not sp.isprime(p):
            print("NOT PRIME:", p)
            ok = False
        q1 = (p - 1) // 2 if (p - 1) % 2 == 0 else None
        q2 = (p + 1) // 2 if (p + 1) % 2 == 0 else None
        good = (q1 is not None and sp.isprime(q1)) or (q2 is not None and sp.isprime(q2))
        if not good:
            print("NOT GOOD:", p)
            ok = False
        if p > LIMIT64:
            n_over += 1
        if i + 1 < len(CHAIN):
            nxt = CHAIN[i + 1]
            if nxt > 2 * p - 3:
                print("CHAIN GAP:", p, nxt, "max allowed", 2 * p - 3)
                ok = False
    pm = CHAIN[-1]
    import mpmath as mp
    mp.mp.dps = 80
    bound = (2 * pm - 3) / mp.e ** 2
    bound_int = int(mp.floor(bound))
    print(f"chain length: {len(CHAIN)}")
    print(f"first prime: {CHAIN[0]}, last prime: {pm}")
    print(f"entries above 2^64 (BPSW probable prime only): {n_over}")
    print(f"chain conditions verified: {ok}")
    print(f"covered M interval: [14, {2 * pm - 3}]")
    print(f"n_1 > (2*p_m - 3)/e^2 = {mp.nstr(bound, 15)}")
    print(f"n_1 >= {bound_int + 1} for any counterexample with n_1 >= 12")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
