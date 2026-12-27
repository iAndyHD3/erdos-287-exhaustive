#!/usr/bin/env python3
"""Recompute, from the recorded result files, the summary numbers quoted in
README.md / RESEARCH.md: node total, candidate count, exact-solution count and
closest near-miss."""
from fractions import Fraction
import re, sys, os

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
log = os.path.join(base, "results", "search_a15.log")
cand = os.path.join(base, "results", "candidates_a15.txt")

rows = []
for line in open(log):
    m = re.match(r"a=(\d+) nodes=(\d+) cands=(\d+)", line.strip())
    if m:
        rows.append(tuple(int(x) for x in m.groups()))
print("table (a, nodes, cands):")
for r in rows:
    print(" ", r)
print("sum nodes =", sum(r[1] for r in rows))
print("sum cands (log) =", sum(r[2] for r in rows))

best = None; bestpath = None; bestsum = None; n = 0; exact = 0
for line in open(cand):
    line = line.strip()
    if not line.startswith("CAND"):
        continue
    p = [int(x) for x in line.split()[1:]]
    n += 1
    s = sum(Fraction(1, x) for x in p)
    if s == 1:
        exact += 1
        print("EXACT COUNTEREXAMPLE:", p)
    d = abs(s - 1)
    if best is None or d < best:
        best, bestpath, bestsum = d, p, s
print("candidates checked =", n, "exact =", exact)
print("closest |sum-1| =", best, "approx", float(best))
print("sum-1 is negative?", bestsum < 1)
print("closest path =", bestpath)
