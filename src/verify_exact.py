#!/usr/bin/env python3
"""Exact-rational verifier for candidate sets emitted by search287."""
from fractions import Fraction
import sys
def check(path):
    s=Fraction(0)
    for x in path: s+=Fraction(1,x)
    return s
def main():
    fn=sys.argv[1]
    bad=0; good=0; n=0
    for line in open(fn):
        line=line.strip()
        if not line.startswith("CAND"): continue
        path=[int(t) for t in line.split()[1:]]
        n+=1
        s=check(path)
        ok=(s==1)
        # also structural checks
        struct=all(path[i+1]>path[i] for i in range(len(path)-1)) and all(path[i+1]-path[i] in (1,2) for i in range(len(path)-1))
        if ok and struct: good+=1; print("EXACT-COUNTEREXAMPLE",path)
        else:
            bad+=1
            if n<=5: print("candidate not exact:",path,"sum=",s)
    print(f"checked {n} candidate(s): {good} exact, {bad} non-exact")
if __name__=="__main__": main()
