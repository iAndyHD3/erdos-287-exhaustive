#!/usr/bin/env python3
"""Exact-rational verifier for candidate sets emitted by search287.

Checks, for every CAND line:
  - at least two elements, a = n_1 >= 2, strictly increasing,
  - all consecutive gaps in {1,2},
  - largest element <= M_max(a), the exact finite bound from Lemma 1,
  - exact reciprocal sum.
Exit status: 0 if every candidate is structurally valid and none sums to 1;
1 if any candidate is structurally invalid; 2 if an exact counterexample exists.
"""
from fractions import Fraction
import sys


def B(a, M):
    d = M - a
    k = d // 2
    s = sum(Fraction(1, a + 2 * j) for j in range(k + 1))
    if d & 1:
        s += Fraction(1, M)
    return s


def mmax(a):
    s = Fraction(0)
    k = 0
    while True:
        s += Fraction(1, a + 2 * k)
        if s > 1:
            break
        k += 1
    # even offsets k'=0..k-1 have B<=1; odd offsets up to a+2k-1 are checked too
    vals = [M for M in range(a, a + 2 * k) if B(a, M) <= 1]
    return max(vals)


def main():
    fn = sys.argv[1]
    cache = {}
    n = 0
    exact = 0
    invalid = 0
    for line in open(fn):
        line = line.strip()
        if not line.startswith("CAND"):
            continue
        p = [int(t) for t in line.split()[1:]]
        n += 1
        a = p[0] if p else 0
        if a not in cache:
            cache[a] = mmax(a) if a >= 2 else 0
        M = p[-1] if p else 0
        struct = (
            len(p) >= 2
            and a >= 2
            and all(p[i + 1] > p[i] for i in range(len(p) - 1))
            and all(p[i + 1] - p[i] in (1, 2) for i in range(len(p) - 1))
            and M <= cache[a]
        )
        s = sum(Fraction(1, x) for x in p)
        if not struct:
            invalid += 1
            print("INVALID-STRUCTURE2, p)
        if s == 1:
            exact += 1
            print("EXACT-COUNTEREXAMPLE", p)
    print(f"checked {n} candidate(s): {exact} exact, {invalid} invalid structure")
    if exact:
        sys.exit(2)
    if invalid:
        sys.exit(1)


if __name__ == "__main__":
    main()
