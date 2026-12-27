#!/usr/bin/env python3
"""Recompute, from the recorded result files, the summary numbers quoted in
README.md / RESEARCH.md: per-a node and candidate counts, totals, exact
solution count and closest near-miss.

Reads results/search_a15.log, results/search_a16.log (if present) and the
corresponding candidate files candidates_a15.txt, candidates_a16.txt.
"""
from fractions import Fraction
import re
import os

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = os.path.join(base, "results")

rows = {}
for name in ("search_a15.log", "search_a16.log"):
    fn = os.path.join(res, name)
    if not os.path.exists(fn):
        continue
    for line in open(fn):
        m = re.match(r"a=(\d+) nodes=(\d+) cands=(\d+)", line.strip())
        if m:
            a, nodes, cands = (int(x) for x in m.groups())
            rows[a] = (nodes, cands)

print("table (a, nodes, cands):")
for a in sorted(rows):
    print(" ", (a, rows[a][0], rows[a][1]))
print("sum nodes =", sum(v[0] for v in rows.values()))
print("sum cands (logs) =", sum(v[1] for v in rows.values()))

best = None
bestpath = None
bestsum = None
n = 0
exact = 0
for name in ("candidates_a15.txt", "candidates_a16.txt"):
    fn = os.path.join(res, name)
    if not os.path.exists(fn):
        continue
    for line in open(fn):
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
if best is not None:
    print("closest |sum-1| =", best, "approx", float(best))
    print("sum-1 is negative?", bestsum < 1)
    print("closest path =", bestpath)
