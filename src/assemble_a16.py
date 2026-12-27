#!/usr/bin/env python3
"""Combine the 64 checkpointed a=16 task outputs from /tmp/a16tasks into
results/candidates_a16.txt and results/search_a16.log, and check consistency.
"""
import itertools
import os
import re
import sys

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = os.path.join(base, "results")
d = "/tmp/a16tasks"
patterns = ["".join(t) for t in itertools.product("12", repeat=6)]

missing = [p for p in patterns if not os.path.exists(os.path.join(d, f"done_{p}"))]
if missing:
    print(f"{len(missing)} task(s) not done; first missing: {missing[0]}")
    sys.exit(1)

preamble = None
total_nodes = 0
total_cands = 0
cand_lines = []
for p in patterns:
    line = open(os.path.join(d, f"res_{p}.txt")).read().strip()
    m = re.match(r"PATTERN (\d+) a=16 preamble=(\d+) nodes=(\d+) cands=(\d+)", line)
    if not m:
        print("bad result line for", p, repr(line))
        sys.exit(1)
    pre, nodes, cands = int(m.group(2)), int(m.group(3)), int(m.group(4))
    if preamble is None:
        preamble = pre
    elif pre != preamble:
        print("preamble mismatch", p, pre, preamble)
        sys.exit(1)
    total_nodes += nodes
    total_cands += cands
    fn = os.path.join(d, f"cand_{p}.txt")
    lines = [ln.strip() for ln in open(fn) if ln.startswith("CAND")]
    if len(lines) != cands:
        print("cand count mismatch", p, len(lines), cands)
        sys.exit(1)
    cand_lines.extend(lines)

total_nodes += preamble
if len(cand_lines) != total_cands:
    print("total cand mismatch", len(cand_lines), total_cands)
    sys.exit(1)
out = os.path.join(res, "candidates_a16.txt")
with open(out, "w") as f:
    for ln in cand_lines:
        f.write(ln + "\n")
log = os.path.join(res, "search_a16.log")
with open(log, "w") as f:
    f.write(f"a=16 nodes={total_nodes} cands={total_cands}\n")
    f.write(f"# checkpointed split: 64 tasks by first 6 gaps; preamble nodes={preamble}; task nodes={total_nodes-preamble}\n")
print(f"a=16 nodes={total_nodes} cands={total_cands} preamble={preamble}")
