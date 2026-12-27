#!/bin/bash
# Checkpointed runner for the a=16 search.
# Splits the search into the 64 subtrees given by the first 6 gaps and
# stores one output / marker per subtree in /tmp/a16tasks, so the run can be
# resumed after an interruption.  Use src/assemble_a16.py to combine results.
set -u
cd "$(dirname "$0")/.." || exit 1
export OMP_NUM_THREADS=1
d=/tmp/a16tasks
mkdir -p "$d"
python3 - <<'EOF' > "$d/patterns.txt"
import itertools
for t in itertools.product('12', repeat=6):
    print(''.join(t))
EOF
while read -r p; do
  [ -f "$d/done_$p" ] && continue
  ./src/search287 16 "$d/cand_$p.txt" 1 16 "$p" > "$d/res_$p.txt" 2> "$d/err_$p.txt"
  rc=$?
  if [ "$rc" -ne 0 ]; then
    echo "FAIL $p rc=$rc"
    exit 1
  fi
  touch "$d/done_$p"
done < "$d/patterns.txt"
echo ALL_TASKS_FINISHED
