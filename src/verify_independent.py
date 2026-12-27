#!/usr/bin/env python3
"""Independent exact-rational exhaustive check for small smallest denominator.

Different algorithm from search287.c: no floating point, no adaptive pruning.
For each a it computes the exact finite bound Mmax(a) from the lemma
    sum_{n in S} 1/n >= B(a, M),  B(a,M) = minimal sum of a gap<=2 set
with min a and max M.
Then it enumerates, with exact Fractions, every gap<=2 set with min a and
max element <= Mmax(a), and checks whether the sum is exactly 1.
"""
from fractions import Fraction
import sys

def B(a, M):
    d = M - a
    if d == 0:
        return Fraction(1, a)
    k = d // 2
    s = sum(Fraction(1, a + 2*j) for j in range(k + 1))
    if d & 1:
        s += Fraction(1, M)
    return s

def mmax(a, cap=400):
    return max(M for M in range(a, a + cap) if B(a, M) <= 1)

def run(A):
    total_nodes = 0
    total_sets = 0
    for a in range(2, A + 1):
        Mm = mmax(a)
        nodes = 0
        sols = []
        def dfs(last, s, depth):
            nonlocal nodes
            nodes += 1
            if s == 1:
                sols.append(depth)
                return
            for nxt in (last + 1, last + 2):
                if nxt > Mm:
                    continue
                if s + Fraction(1, nxt) > 1:
                    continue
                dfs(nxt, s + Fraction(1, nxt), depth + 1)
        dfs(a, Fraction(1, a), 1)
        total_nodes += nodes
        print(f"a={a} Mmax={Mm} nodes={nodes} solutions={len(sols)}", flush=True)
        if sols:
            print("FOUND SOLUTION at a=", a, sols)
            return False
    print("TOTAL nodes", total_nodes)
    return True

if __name__ == "__main__":
    A = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    ok = run(A)
    print("RESULT:", "no counterexample" if ok else "COUNTEREXAMPLE FOUND")
