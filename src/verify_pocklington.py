#!/usr/bin/env python3
"""Independent verifier for results/pocklington_roots.json and the three
results/pocklington_cert_part*.json files (or another results directory).

Uses only the Python standard library (no sympy).  For every stored p it
checks the complete factorization p-1 = prod q^e, checks that each prime
factor q is prime (trial division if q <= 2^32, otherwise recursively via a
stored certificate with q < p), and checks one witness a with

    a^(p-1) == 1 (mod p),
    gcd(a^((p-1)/q) - 1, p) == 1   for every prime q | p-1.

Since F = p-1 > sqrt(p), Pocklington's theorem proves p prime.  The roots
stored in the certificate are the 40 certified values (the 26 chain primes
p_64, ..., p_89 and the 14 companions q=(p+1)/2 for p == 1 mod 4); every
listed root is checked to be a certified node.  This verifier does not enforce
a particular expected root set (the chain list itself is checked separately by
verify_chain_forum.py).  Exit status 0 on success, 1 on any failed check.
"""
import json
import math
import sys
from pathlib import Path

LIMIT = 1 << 32
DEFAULT_DIR = Path(__file__).resolve().parent.parent / "results"
ROOTS_NAME = "pocklington_roots.json"
PART_NAMES = tuple(f"pocklington_cert_part{i}.json" for i in (1, 2, 3))


def is_prime_trial(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def verify_file(path=None, verbose=True):
    directory = Path(path) if path is not None else DEFAULT_DIR
    roots_data = json.loads((directory / ROOTS_NAME).read_text())
    certs = []
    for name in PART_NAMES:
        certs.extend(json.loads((directory / name).read_text())["certificates"])
    data = {"roots": roots_data["roots"], "certificates": certs}
    nodes = {}
    for cert in data["certificates"]:
        p = int(cert["p"])
        if p in nodes:
            raise ValueError(f"duplicate certificate for {p}")
        fac = {}
        prod = 1
        for q, e in cert.get("f", cert.get("factors")):
            q = int(q)
            e = int(e)
            if q < 2 or e < 1:
                raise ValueError(f"bad factor entry for {p}")
            prod *= q ** e
            fac[q] = e
        if prod != p - 1:
            raise ValueError(f"factorization does not multiply to p-1 for {p}")
        a = int(cert.get("w", cert.get("witness")))
        if not (1 < a < p):
            raise ValueError(f"bad witness range for {p}")
        nodes[p] = (fac, a)

    verified = set()
    for p in sorted(nodes):
        fac, a = nodes[p]
        if p < 3 or p % 2 == 0:
            raise ValueError(f"candidate {p} is not an odd integer > 1")
        for q in fac:
            if q <= LIMIT:
                if not is_prime_trial(q):
                    raise ValueError(f"leaf factor {q} of {p} is not prime")
            else:
                if q not in nodes:
                    raise ValueError(f"missing recursive certificate for factor {q} of {p}")
                if q >= p:
                    raise ValueError(f"factor {q} of {p} is not smaller than p")
                if q not in verified:
                    raise ValueError(f"factor {q} of {p} was not verified before use")
        if pow(a, p - 1, p) != 1:
            raise ValueError(f"Fermat condition fails for {p} with witness {a}")
        for q in fac:
            if math.gcd(pow(a, (p - 1) // q, p) - 1, p) != 1:
                raise ValueError(f"Pocklington gcd condition fails for {p}, q={q}")
        verified.add(p)

    roots = []
    for root in data["roots"]:
        p = int(root["p"]) if isinstance(root, dict) else root
        if p not in verified:
            raise ValueError(f"root {p} is not certified")
        roots.append(p)

    if verbose:
        print(f"certificates verified: {len(verified)} nodes (> 2^32), "
              f"leaves checked by trial division <= {LIMIT}")
        print(f"roots verified: {len(roots)} (chain primes p_64..p_89 and "
              f"the 14 good companions q=(p+1)/2)")
    return verified, roots


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else None
    try:
        verify_file(path)
    except Exception as exc:  # noqa: BLE001 - report any verification failure
        print(f"VERIFICATION FAILED: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
