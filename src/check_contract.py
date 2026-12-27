#!/usr/bin/env python3
"""Regression test for the candidate-recording contract of search287.c.

Every CAND line must satisfy:
  - structurally valid gap-{1,2} set with a >= 2 and max <= M_max(a),
  - |exact sum - 1| <= 1e-9 (the RECORD window).
It also checks that the two near-miss sets found during the adversarial audit
are present when the candidate file covers their range:
  - (12,14,...,58) with sum 1 - 1.03988e-10 (required if min a <= 12),
  - (11,13,...,53) with sum 1 + 9.02575e-10 (required if min a <= 11).
For a run starting above those values (e.g. a=16) the corresponding check is
skipped with a note.
"""
from fractions import Fraction
import sys

MISSED_BELOW = [12, 14, 16, 18, 19, 20, 22, 24, 25, 27, 29, 31, 32, 33, 35,
                36, 38, 40, 41, 43, 45, 47, 48, 50, 51, 52, 54, 56, 58]
ABOVE_ONE = [11, 13, 15, 16, 18, 20, 21, 23, 25, 27, 28, 30, 31, 33, 35,
             37, 38, 39, 41, 43, 45, 46, 48, 50, 51, 52, 53]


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
    return max(M for M in range(a, a + 2 * k) if B(a, M) <= 1)


def main():
    fn = sys.argv[1]
    cache = {}
    seen = set()
    n = 0
    bad = 0
    for line in open(fn):
        line = line.strip()
        if not line.startswith("CAND"):
            continue
        p = tuple(int(t) for t in line.split()[1:])
        seen.add(p)
        n += 1
        a = p[0]
        if a not in cache:
            cache[a] = mmax(a)
        s = sum(Fraction(1, x) for x in p)
        if abs(s - 1) > Fraction(1, 10**9):
            bad += 1
            print("OUTSIDE 1e-9:", p, float(abs(s - 1)))
        if not (len(p) >= 2 and a >= 2
                and all(p[i + 1] > p[i] for i in range(len(p) - 1))
                and all(p[i + 1] - p[i] in (1, 2) for i in range(len(p) - 1))
                and p[-1] <= cache[a]):
            bad += 1
            print("BAD STRUCTURE:", p)
    amin = min((p[0] for p in seen), default=2)
    if amin <= 12:
        if tuple(MISSED_BELOW) not in seen:
            print("REGRESSION: known in-window set missing:", MISSED_BELOW)
            bad += 1
    else:
        print("note: below-1 regression set belongs to a=12, skipped for a>=" + str(amin))
    if amin <= 11:
        if tuple(ABOVE_ONE) not in seen:
            print("REGRESSION: known in-window above-1 set missing:", ABOVE_ONE)
            bad += 1
    else:
        print("note: above-1 regression set belongs to a=11, skipped for a>=" + str(amin))
    print(f"checked {n} candidate(s), violations: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
