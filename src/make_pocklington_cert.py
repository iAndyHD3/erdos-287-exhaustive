#!/usr/bin/env python3
"""Generate complete Pocklington certificates for the chain primes > 2^32.

For each prime p in the closure of the roots, the certificate stores the
complete factorization of p-1 and a witness a such that

    a^(p-1) == 1 (mod p)
    gcd(a^((p-1)/q) - 1, p) == 1   for every prime q | p-1.

This is Pocklington's criterion with F = p-1 > sqrt(p), so it proves that p
is prime.  Prime factors q > 2^32 get their own recursive certificate; prime
factors q <= 2^32 are checked by trial division in the independent verifier
(src/verify_pocklington.py, which uses only the Python standard library).

The roots are p_64, p_65, p_66 (last three entries of the May 2026 public
chain) and the 23 new certified good-prime extensions p_67, ..., p_89 found in
this project.  The certificate is deterministic: factorint gives the prime
factorization and the witness is the smallest integer that passes the
Pocklington tests.
"""
import json
import math
import sys
import time
from pathlib import Path

import sympy as sp

LIMIT = 1 << 32
ROOTS = [
    ("p_64", 36893488147419100019),
    ("p_65", 73786976294837987927),
    ("p_66", 147573952589666836319),
    ("p_67", 295147905179333672267),
    ("p_68", 295147905179333676347),
    ("p_69", 590295810358667351797),
    ("p_70", 1180591620717334703377),
    ("p_71", 2361183241434669403573),
    ("p_72", 4722366482869338806423),
    ("p_73", 9444732965738677612463),
    ("p_74", 18889465931477355223993),
    ("p_75", 37778931862954710444997),
    ("p_76", 75557863725909420888863),
    ("p_77", 151115727451818841777453),
    ("p_78", 302231454903637683552959),
    ("p_79", 604462909807275367103053),
    ("p_80", 1208925819614550734204953),
    ("p_81", 2417851639229101468408513),
    ("p_82", 4835703278458202936816917),
    ("p_83", 9671406556916405873633653),
    ("p_84", 19342813113832811747257621),
    ("p_85", 38685626227665623494514999),
    ("p_86", 77371252455331246989029533),
    ("p_87", 154742504910662493978053963),
    ("p_88", 309485009821324987956107267),
    ("p_89", 618970019642649975912213541),
    # companions q=(p+1)/2 for the p == 1 (mod 4) good primes
    ("q_69", 295147905179333675899),
    ("q_70", 590295810358667351689),
    ("q_71", 1180591620717334701787),
    ("q_74", 9444732965738677611997),
    ("q_75", 18889465931477355222499),
    ("q_77", 75557863725909420888727),
    ("q_79", 302231454903637683551527),
    ("q_80", 604462909807275367102477),
    ("q_81", 1208925819614550734204257),
    ("q_82", 2417851639229101468408459),
    ("q_83", 4835703278458202936816827),
    ("q_84", 9671406556916405873628811),
    ("q_86", 38685626227665623494514767),
    ("q_89", 309485009821324987956106771),
]
RESULTS = Path(__file__).resolve().parent.parent / "results"
ROOTS_FILE = RESULTS / "pocklington_roots.json"
PART_FILES = [RESULTS / f"pocklington_cert_part{i}.json" for i in (1, 2, 3)]


def find_witness(n, factors):
    """Smallest a satisfying the Pocklington conditions for n (prime)."""
    for a in range(2, 100000):
        if pow(a, n - 1, n) != 1:
            continue
        ok = True
        for q in factors:
            if math.gcd(pow(a, (n - 1) // q, n) - 1, n) != 1:
                ok = False
                break
        if ok:
            return a
    raise RuntimeError(f"no witness found for {n}")


def main():
    t0 = time.time()
    nodes = {}
    factor_time = 0.0

    def visit(n):
        nonlocal factor_time
        if n <= LIMIT or n in nodes:
            return
        t = time.time()
        fac = sp.factorint(n - 1)
        factor_time += time.time() - t
        items = [(int(q), int(e)) for q, e in sorted(fac.items())]
        if math.prod(q ** e for q, e in items) != n - 1:
            raise RuntimeError(f"incomplete factorization for {n}")
        nodes[n] = {"p": n, "f": items, "w": find_witness(n, fac)}
        for q, _ in items:
            if q > LIMIT:
                visit(q)

    for _, p in ROOTS:
        visit(p)

    # compact keys: roots are chain primes p_64..p_89 plus the 14 good
    # companions q=(p+1)/2 for p == 1 (mod 4); f = factorization of p-1,
    # w = Pocklington witness.  Leaves <= 2^32 are checked by trial
    # division in verify_pocklington.py.  The certificates are split into
    # three small files so they are easy to inspect and copy.
    RESULTS.mkdir(parents=True, exist_ok=True)
    ROOTS_FILE.write_text(json.dumps({"roots": [p for _, p in ROOTS]}, separators=(",", ":")) + "\n")
    certs = [nodes[p] for p in sorted(nodes)]
    for idx, path in enumerate(PART_FILES):
        part = certs[idx::len(PART_FILES)]
        path.write_text(json.dumps({"certificates": part}, separators=(",", ":")) + "\n")
    print(f"nodes {len(nodes)}, roots {len(ROOTS)}, factor_time {factor_time:.4f}s, "
          f"total_time {time.time() - t0:.4f}s, written {ROOTS_FILE.name} and 3 part files")


if __name__ == "__main__":
    sys.exit(main())
