#!/usr/bin/env python3
"""Reproduce the search for the new good-prime chain entries p_67 .. p_89.

A prime p is good when (p-1)/2 or (p+1)/2 is prime.  Starting from the May
2026 endpoint p_66 = 147573952589666836319:

  * p_67: first good prime scanning odd integers downward from the top
    T = 2 p_66 - 3 of the original interval (p_66, 2 p_66 - 3);
  * p_68: first good prime scanning upward from p_67 + 2 (the smallest step
    that reaches the doubling threshold n_1 >= 2*old);
  * p_69 .. p_89: for each current endpoint p, first good prime scanning odd
    integers downward from T = 2p - 3 (so each step roughly doubles p and the
    covered M-range).

Screening uses sympy.isprime (BPSW above 2^64).  This script only finds
candidates and measures the search cost; primality is proved by the complete
Pocklington certificates in results/pocklington_roots.json and
results/pocklington_cert_part*.json, checked independently by
src/verify_pocklington.py.
"""
import json
import time
from pathlib import Path

import sympy as sp

PM = 147573952589666836319
OLD_BOUND = 39943925344138028689
TARGET = 2 * OLD_BOUND
TOP = 2 * PM - 3
LOG = Path(__file__).resolve().parent.parent / "results" / "good_prime_search.log"


def good_partner(p):
    """Return q=(p-1)/2 or (p+1)/2 when both p and q are probable primes."""
    if p % 4 == 3:
        q = (p - 1) // 2
    elif p % 4 == 1:
        q = (p + 1) // 2
    else:
        return None
    if sp.isprime(p) and sp.isprime(q):
        return q
    return None


def search_down(lower, top):
    t0 = time.time()
    scanned = 0
    p = top if top % 2 == 1 else top - 1
    while p > lower:
        scanned += 1
        q = good_partner(p)
        if q is not None:
            return {"p": p, "q": q, "scanned_odd_integers": scanned,
                    "wall_seconds": round(time.time() - t0, 4)}
        p -= 2
    raise RuntimeError("no good prime found in interval")


def search_up(lower, upper):
    t0 = time.time()
    scanned = 0
    p = lower if lower % 2 == 1 else lower + 1
    while p <= upper:
        scanned += 1
        q = good_partner(p)
        if q is not None:
            return {"p": p, "q": q, "scanned_odd_integers": scanned,
                    "wall_seconds": round(time.time() - t0, 4)}
        p += 2
    raise RuntimeError("no good prime found in interval")


def main():
    steps = []
    p67 = search_down(PM, TOP)
    if not (PM < p67["p"] <= TOP):
        raise RuntimeError("p_67 is outside (p_m, 2p_m-3]")
    steps.append({"label": "p_67", **p67})

    p68 = search_up(p67["p"] + 2, 2 * p67["p"] - 3)
    if not (p67["p"] < p68["p"] <= 2 * p67["p"] - 3):
        raise RuntimeError("p_68 is outside the chain interval")
    steps.append({"label": "p_68", **p68})

    p = p68["p"]
    for idx in range(69, 90):
        nxt = search_down(p, 2 * p - 3)
        if not (p < nxt["p"] <= 2 * p - 3):
            raise RuntimeError(f"p_{idx} is outside the chain interval")
        steps.append({"label": f"p_{idx}", **nxt})
        p = nxt["p"]

    data = {
        "old_endpoint": PM,
        "old_n1_bound": OLD_BOUND,
        "double_target": TARGET,
        "top_of_first_interval": TOP,
        "steps": steps,
        "total_new_primes": len(steps),
        "total_scanned_odd_integers": sum(s["scanned_odd_integers"] for s in steps),
        "total_search_wall_seconds": round(sum(s["wall_seconds"] for s in steps), 4),
        "note": (
            "Single-step doubling is impossible: floor((2p-3)/e^2)+1 >= 2*old "
            "first holds at odd p = 2p_m-3 = 295147905179333672635, which is "
            "divisible by 5. Two chain steps p_67, p_68 are therefore needed; "
            "p_69..p_89 then push the covered range further."
        ),
    }
    LOG.parent.mkdir(parents=True, exist_ok=True)
    LOG.write_text(json.dumps(data, indent=2) + "\n")
    print(f"wrote {LOG}: {len(steps)} new primes, "
          f"{data['total_scanned_odd_integers']} odd integers scanned, "
          f"{data['total_search_wall_seconds']} s")


if __name__ == "__main__":
    main()
