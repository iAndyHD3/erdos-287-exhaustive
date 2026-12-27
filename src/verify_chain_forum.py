#!/usr/bin/env python3
"""Verify the good-prime chain for Erdos Problem #287 and its rigorous bound.

The first 66 chain entries are from the public erdosproblems.com #287 thread
(May 2026, robertboy18/catsflowers5544/KentaKitamura).  The 23 new certified
entries p_67, ..., p_89 were found in this project (see
src/search_good_prime_extension.py).  For n_1 >= 12, Lemma 5 gives
2 n_1 <= M < e^2 n_1, and Lemma 6 shows that a good prime p covers all
p+1 <= M <= 2p-3.  A chain p_1=13 < ... < p_m with p_{j+1} <= 2p_j-3
therefore covers M <= 2 p_m - 3 and gives

    n_1 > (2 p_m - 3) / e^2.

Primality is now unconditional:
  * every prime < 2^64 is checked by deterministic Miller-Rabin with the
    seven bases below (valid for all n < 2^64);
  * every prime > 2^64 is checked by complete recursive Pocklington
    certificates in results/pocklington_roots.json and
    results/pocklington_cert_part*.json, verified with only pow, gcd and
    trial division by src/verify_pocklington.py.
The numerical bound is checked with exact rational enclosures for e^2.
"""
from fractions import Fraction
from math import factorial
from pathlib import Path
import sys

from verify_pocklington import verify_file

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
    295147905179333672267, 295147905179333676347,
    590295810358667351797, 1180591620717334703377,
    2361183241434669403573, 4722366482869338806423,
    9444732965738677612463, 18889465931477355223993,
    37778931862954710444997, 75557863725909420888863,
    151115727451818841777453, 302231454903637683552959,
    604462909807275367103053, 1208925819614550734204953,
    2417851639229101468408513, 4835703278458202936816917,
    9671406556916405873633653, 19342813113832811747257621,
    38685626227665623494514999, 77371252455331246989029533,
    154742504910662493978053963, 309485009821324987956107267,
    618970019642649975912213541,
]
LIMIT64 = 1 << 64
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime_mr64(n):
    """Deterministic Miller-Rabin for n < 2^64 (seven-base theorem)."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in MR_BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def e2_bounds(n_terms=300):
    """Rational lower/upper bounds for e^2 = sum_{k>=0} 2^k/k!."""
    s = sum(Fraction(2 ** k, factorial(k)) for k in range(n_terms + 1))
    # For k >= n_terms+1, term_{k+1}/term_k = 2/(k+1) <= 2/(n_terms+2).
    first = Fraction(2 ** (n_terms + 1), factorial(n_terms + 1))
    tail = first / (1 - Fraction(2, n_terms + 2))
    return s, s + tail


def main():
    cert_dir = Path(__file__).resolve().parent.parent / "results"
    try:
        verified_nodes, _ = verify_file(cert_dir, verbose=False)
    except Exception as exc:  # noqa: BLE001
        print("CERTIFICATE FAILURE:", exc)
        return 1

    def certified_prime(n):
        if n < LIMIT64:
            return is_prime_mr64(n)
        return n in verified_nodes

    ok = CHAIN[0] == 13
    if not ok:
        print("CHAIN DOES NOT START AT 13:", CHAIN[0])
    n_over = 0
    for i, p in enumerate(CHAIN):
        if p % 2 == 0 or not certified_prime(p):
            print("NOT CERTIFIED PRIME:", p)
            ok = False
        q1 = (p - 1) // 2 if (p - 1) % 2 == 0 else None
        q2 = (p + 1) // 2 if (p + 1) % 2 == 0 else None
        good = (q1 is not None and certified_prime(q1)) or (q2 is not None and certified_prime(q2))
        if not good:
            print("NOT GOOD PRIME:", p)
            ok = False
        if p > LIMIT64:
            n_over += 1
        if i + 1 < len(CHAIN):
            nxt = CHAIN[i + 1]
            if nxt <= p:
                print("CHAIN NOT STRICTLY INCREASING:", p, nxt)
                ok = False
            if nxt > 2 * p - 3:
                print("CHAIN GAP:", p, nxt, "max allowed", 2 * p - 3)
                ok = False

    pm = CHAIN[-1]
    low_e2, high_e2 = e2_bounds()
    # True value x = (2 pm - 3)/e^2 lies in ((2pm-3)/high_e2, (2pm-3)/low_e2).
    lo = Fraction(2 * pm - 3, 1) / high_e2
    hi = Fraction(2 * pm - 3, 1) / low_e2
    fl_lo = lo.numerator // lo.denominator
    fl_hi = hi.numerator // hi.denominator
    if fl_lo != fl_hi:
        print("ENCLOSURE TOO WIDE:", fl_lo, fl_hi)
        return 1
    exact_floor = fl_lo
    bound_int = exact_floor + 1
    # Direct inequality check: (2pm-3) > exact_floor * e^2 (using upper bound).
    if not (Fraction(2 * pm - 3, 1) > exact_floor * high_e2):
        print("RIGOROUS FLOOR CHECK FAILED")
        return 1

    print(f"chain length: {len(CHAIN)}")
    print(f"first prime: {CHAIN[0]}, last prime: {pm}")
    print(f"certified Pocklington nodes (>2^32): {len(verified_nodes)}")
    print(f"chain entries above 2^64: {n_over} (all Pocklington-certified)")
    print(f"chain conditions verified (unconditional): {ok}")
    print(f"covered M interval: [14, {2 * pm - 3}]")
    print(f"n_1 > (2*p_m - 3)/e^2 = {float(lo):.15g}")
    print(f"exact floor via rational e^2 enclosure: {exact_floor}")
    print(f"n_1 >= {bound_int} for any counterexample with n_1 >= 12")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
