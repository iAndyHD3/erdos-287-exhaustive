#!/usr/bin/env python3
"""Checkpointed 2-worker runner for the a=16 search.

Splits the search into the 64 subtrees given by the first 6 gaps and
stores one output / marker per subtree in /tmp/a16tasks, so the run can be
resumed after an interruption.  Use src/assemble_a16.py to combine results.
"""
import itertools
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = "/tmp/a16tasks"
os.makedirs(d, exist_ok=True)
patterns = ["".join(t) for t in itertools.product("12", repeat=6)]
env = dict(os.environ, OMP_NUM_THREADS="1")


def run(p):
    if os.path.exists(os.path.join(d, f"done_{p}")):
        return
    with open(os.path.join(d, f"res_{p}.txt"), "w") as out, \
         open(os.path.join(d, f"err_{p}.txt"), "w") as err:
        rc = subprocess.call(
            ["./src/search287", "16", os.path.join(d, f"cand_{p}.txt"),
             "1", "16", p],
            cwd=base, stdout=out, stderr=err, env=env)
    if rc == 0:
        open(os.path.join(d, f"done_{p}"), "w").close()
    else:
        print("FAIL", p, rc, flush=True)


with ThreadPoolExecutor(max_workers=2) as ex:
    list(ex.map(run, patterns))
print("ALL_TASKS_FINISHED")
