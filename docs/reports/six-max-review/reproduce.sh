#!/bin/bash
# Run from the repository root in the pinned environment. Compare raw digests
# embedded in the reports as well as derived values. Preserve partial outputs.
set -euo pipefail
out=$1
nets=$2
tables=$3
noise=$4
d=docs/reports/six-max-review
export PYTHONPATH=. OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python "$d/check.py"
bash "$d/run.sh" "$out" "$nets" "$tables"
python "$d/summarize.py" "$out" > "$out/measures.json"
python "$d/continuations.py" "$noise" docs/reports/advantage-target-noise/report.json > "$out/continuation-summary.json"
bash "$d/allocation.sh" "$out" "$nets" "$tables"
python "$d/score.py" "$out/allocation.csv" > "$out/allocation.json"
bash "$d/transfer.sh" "$out" "$nets" "$tables"
python "$d/transfer.py" "$out/transfer" > "$out/fits.json"
bash "$d/reach.sh" "$out" "$nets" "$tables"
python "$d/reach.py" "$out" > "$out/reach.json"
bash "$d/hands.sh" "$out" "$nets" "$tables" > "$out/hands.json"
RAYON_NUM_THREADS=6 python "$d/control.py" "$out" "$nets" "$tables" > "$out/control.json"
for report in measures continuation-summary allocation fits reach hands control; do
    cmp "$out/$report.json" "$d/$report.json"
    echo "$report matches"
done
