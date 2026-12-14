#!/bin/bash
# Controller for run 4 (docs/reports/deep-cfr-run4/protocol.md) on a rented Linux GPU instance.
# Run 3's controller (docs/reports/neural-deep-cfr-run3/run.sh) with run 1's network and one change:
# band roots. Stops at the first failure and never retries. Every stage is skipped when its output
# exists, so a stopped run resumes where it stopped.
# Usage, from the repository root after setup.sh: bash docs/reports/deep-cfr-run4/run.sh
set -euo pipefail
export PATH=$HOME/.cargo/bin:$PATH
D=$(cd "$(dirname "$0")" && pwd)
W=${W:-/workspace/run4}                  # evidence tree
R=${R:-$W/buffers}                       # live reservoirs (memory-mapped; NVMe and page cache)
NETS=${NETS:-/workspace/nets}            # pinned networks (protocol: Pinned inputs)
K50=${K50:-/workspace/k50}
TORCH=${TORCH:-/workspace/venv/bin/python}
DEVICE=${DEVICE:-cuda}
THREADS=${THREADS:-$(nproc)}
B=$W/bin
G="$D/guarded.sh"
export W
DCFR="$TORCH -m scripts.neural_deep_cfr"
stage() { echo "{\"stage\":\"$1\",\"at\":\"$(date -u +%FT%TZ)\"}" >> $W/stages.jsonl; }
sha() { sha256sum "$1" | cut -d' ' -f1; }
json() { $TORCH -c "import json,sys;print(json.load(open(sys.argv[1]))$2)" "$1"; }

# The recipe: run 1's (docs/neural-deep-cfr-scratch.md) with band roots.
SEED=20261214040001
PLAYERS=6
ROOTS=band
ADV_HIDDEN=512,256,128
STRATEGY_HIDDEN=1024,1024,512
TRAVERSALS=20000
CAPACITY=30000000
ADV_STEPS=1000
MONITOR_STEPS=4000
FINAL_STEPS=20000
PER_STREET=3
DEPTH=8
MAX_ITERATIONS=1375
WINDOW=172800                            # 48 hours of training time
MONITOR="25 50 100 200 400 800 1200"
SNAPSHOT_EVERY=100
EVAL_SEED=20261214500000                 # monitoring roots: EVAL_SEED + 1000 * iteration
FINAL_SEED=20261214900000
MONITOR_BLOCKS=512
FINAL_BLOCKS=12288
LAYOUT=33d180c77adfd1d322afa313949cb5b7bade2469a92b86022458635d650adb8b
RUN1_IT1_RECORDS=16090fbb4868e7ff43b913ce8e7662a9bd156a7a5569ffe2572f051cc924673c
declare -A PINS=(
  [adv1375]=d57c79d81cf5656ce5a7c45912e2047817cb1dd715b8c50666accd90df87d9db
  [net1]=5e276263f7bbd3700a2ce652cbf6d1558072fb839628c7ea9b67ba2af442a1b5
  [strategy800-s4000]=2012022d2c170932b61a7ae7bdfe12de867ebea9c131ce4d7c577be0f0135835
  [strategy1375-s20000]=b3f67d45e6fcb468fbab4a4a3248fbd02c404beacd4d8f948d165dbe3fc4c606
)
mkdir -p $W/qualification $W/models $W/iterations $W/monitor $W/snapshots $W/final $R

if [ ! -e $B/binaries.sha256 ]; then
  stage build
  bash $D/build.sh $B > $W/build.log 2>&1
  git rev-parse HEAD > $W/source-commit
fi

P=$W/qualification
if [ ! -e $P/receipt.json ]; then
  stage qualification
  for n in "${!PINS[@]}"; do
    # strategy1375 (secondary contrast only) may arrive later; when present it must match its pin.
    [ $n = strategy1375-s20000 ] && [ ! -e $NETS/$n.npnet ] && { echo "$n absent: secondary contrast skipped until it is copied" >&2; continue; }
    [ "$(sha $NETS/$n.npnet)" = "${PINS[$n]}" ] || { echo "pin $n differs" >&2; exit 2; }
  done
  (cd native/hu20-trainer && HU20_K50_TABLES=$K50 cargo test --release --locked --lib) > $P/native-tests.log 2>&1
  for t in band_roots_match_the_494_pilot_draw_for_draw band_traversals_match_the_494_pilot_records \
           exploration_bounds_limit_the_tree_and_only_drop_bounded_advantage_samples sampling_past_the_bound_keeps_the_root_value_unbiased; do
    grep -q "$t ... ok" $P/native-tests.log || { echo "native test $t did not pass" >&2; exit 2; }
  done
  $TORCH -m pytest -q tests/test_neural_deep_cfr.py tests/test_deep_cfr.py > $P/python-tests.log 2>&1
  $TORCH -m scripts.check_gpu --require $DEVICE > $P/gpu.json
  { lscpu; nproc; free -g; df -h $W; nvidia-smi; $TORCH -c 'import torch;print(torch.__version__, torch.version.cuda)'; rustc --version; } > $P/machine.txt 2>&1
  $DCFR init --hidden $ADV_HIDDEN --layout $LAYOUT --seed 1 --uniform --out $P/uniform > /dev/null
  $DCFR export --model $P/uniform --out $P/uniform.npnet > /dev/null
  U="--advantage $P/uniform.npnet $(sha $P/uniform.npnet) --tables $K50 --explore-per-street $PER_STREET --explore-depth $DEPTH"
  # This machine reproduces run 1's iteration-1 records (wide roots, uniform play).
  $B/nplayer_deep_cfr traverse $U --seed 20261110000001 --iteration 1 --traversals $TRAVERSALS --players 3,4,5,6 \
    --threads $THREADS --out $P/run1-it1.npdcf > $P/run1-it1.json
  [ "$(json $P/run1-it1.json "['records_sha256']")" = $RUN1_IT1_RECORDS ] || { echo "run 1 iteration 1 not reproduced" >&2; exit 2; }
  # Band records don't depend on the thread count.
  for T in $THREADS 7; do
    $B/nplayer_deep_cfr traverse $U --seed $SEED --iteration 1 --traversals 3000 --players $PLAYERS --roots $ROOTS \
      --threads $T --out $P/threads$T.npdcf > $P/threads$T.json
  done
  [ "$(json $P/threads$THREADS.json "['records_sha256']")" = "$(json $P/threads7.json "['records_sha256']")" ]
  # The rate on a late strategy, for the record (the cap doesn't change).
  $B/nplayer_deep_cfr traverse --advantage $NETS/adv1375.npnet ${PINS[adv1375]} --tables $K50 --explore-per-street $PER_STREET \
    --explore-depth $DEPTH --seed $SEED --iteration 1375 --traversals 3000 --players $PLAYERS --roots $ROOTS --threads $THREADS \
    --out $P/bench.npdcf > $P/bench-adv1375.json
  rm -f $P/*.npdcf
  echo '{"pins":"verified","native_tests":"passed","python_tests":"passed","gpu":"passed","run1_iteration1":"reproduced","thread_determinism":"passed"}' > $P/receipt.json
  stage qualification-passed
fi

iteration() {  # root T traversals capacity buffers steps
  local D=$1 T=$2 N=$3 C=$4 BUF=$5 STEPS=$6
  local M=$D/models/adv$T PNET=$D/models/adv$(($2 - 1)).npnet
  [ -e $M.npnet ] && return 0
  local OUT=$D/iterations/it$T.npdcf t0 t1 t2 t3
  t0=$(date +%s.%N)
  if [ ! -s $D/iterations/it$T.json ]; then
    rm -f $OUT
    $G $B/nplayer_deep_cfr traverse --advantage $PNET $(sha $PNET) --tables $K50 --seed $SEED --iteration $T --traversals $N \
      --players $PLAYERS --roots $ROOTS --explore-per-street $PER_STREET --explore-depth $DEPTH --threads $THREADS \
      --out $OUT > $D/iterations/it$T.json.tmp || { echo "traversal $T failed" >&2; exit 3; }
    mv $D/iterations/it$T.json.tmp $D/iterations/it$T.json
  fi
  t1=$(date +%s.%N)
  if [ -e $OUT ]; then
    $G $DCFR add --samples $OUT --advantage-buffer $BUF/advantage --strategy-buffer $BUF/strategy --capacity $C --seed $SEED \
      > $D/iterations/it$T.add.json
    rm -f $OUT
  fi
  t2=$(date +%s.%N)
  rm -rf $M
  $G $DCFR train --kind advantage --buffer $BUF/advantage --init ${PNET%.npnet} --steps $STEPS --seed $((SEED + T)) \
    --device $DEVICE --out $M --export $M.npnet > $M.train.json
  t3=$(date +%s.%N)
  rm -rf $D/models/adv$((T - 1))   # T-1's optimizer state: nothing needs it now. Its 2 MB network stays.
  echo "$T,$t0,$t1,$t2,$t3" >> $D/progress.csv
}
strategy() {  # root buffers iteration steps seed: a fresh strategy network
  local M=$1/models/strategy$3-s$4
  [ -e $M.npnet ] && return 0
  rm -rf $M
  $G $DCFR train --kind strategy --buffer $2/strategy --init none --hidden $STRATEGY_HIDDEN --layout $LAYOUT --steps $4 --seed $5 \
    --device $DEVICE --out $M --export $M.npnet > $M.train.json
  rm -rf $M
}
evaluate() {  # dir candidate.npnet seed blocks
  local E=$1 NET=$2
  mkdir -p $E
  [ -s $E/arena.csv ] || { $G $B/run4_arena play $K50 $NETS $NET $(sha $NET) $3 $4 > $E/arena.csv.tmp && mv $E/arena.csv.tmp $E/arena.csv; }
  [ -s $E/panel.f8 ] || { $B/run4_arena panel $NET $(sha $NET) > $E/panel.f8.tmp && mv $E/panel.f8.tmp $E/panel.f8; }
  [ -e $E/networks.json ] || printf '{"candidate":{"path":"%s","sha256":"%s"},"seed":%d,"blocks":%d}\n' $NET $(sha $NET) $3 $4 > $E/networks.json
}
snapshot() {  # iteration: one compressed copy of both reservoirs, replacing the last
  local T=$1
  [ "$(json $W/snapshots/snapshot.json "['iteration']" 2>/dev/null || echo 0)" = $T ] && return 0
  stage "snapshot-$T"
  rm -f $W/snapshots/snapshot.tmp.tar.zst
  tar -C $R -cf - advantage strategy | zstd -T0 -3 -q -o $W/snapshots/snapshot.tmp.tar.zst
  zstd -t -q $W/snapshots/snapshot.tmp.tar.zst
  mv -f $W/snapshots/snapshot.tmp.tar.zst $W/snapshots/snapshot.tar.zst
  printf '{"iteration":%d,"sha256":"%s","bytes":%d,"at":"%s"}\n' $T $(sha $W/snapshots/snapshot.tar.zst) \
    $(stat -c %s $W/snapshots/snapshot.tar.zst) "$(date -u +%FT%TZ)" > $W/snapshots/snapshot.json
  cat $W/snapshots/snapshot.json >> $W/snapshots.jsonl
}

# Smoke: the loop's plumbing at toy size from uniform play, then a smoke evaluation.
K=$W/smoke
if [ ! -s $K/eval/arena.csv ]; then
  stage smoke
  mkdir -p $K/models $K/iterations $K/buffers
  [ -e $K/models/adv0.npnet ] || { $DCFR init --hidden $ADV_HIDDEN --layout $LAYOUT --seed $SEED --uniform --out $K/models/adv0 > /dev/null; \
    $DCFR export --model $K/models/adv0 --out $K/models/adv0.npnet > /dev/null; }
  for T in 1 2 3; do iteration $K $T 500 200000 $K/buffers 50; done
  strategy $K $K/buffers 3 200 $SEED
  evaluate $K/eval $K/models/strategy3-s200.npnet 1 64
  stage smoke-passed
fi

# The run's first iterate: uniform play.
[ -e $W/models/adv0.npnet ] || { $DCFR init --hidden $ADV_HIDDEN --layout $LAYOUT --seed $SEED --uniform --out $W/models/adv0 > /dev/null; \
  $DCFR export --model $W/models/adv0 --out $W/models/adv0.npnet > /dev/null; }

[ -e $W/window.json ] || echo "{\"start\":$(date +%s),\"seconds\":$WINDOW}" > $W/window.json
# Stops and pauses (deviations.jsonl) are added back, so the run gets its full training time.
END=$(( $(json $W/window.json "['start']") + WINDOW + $(json $W/window.json ".get('paused_seconds', 0)") ))
stage deep-cfr
T=1
[ -s $W/progress.csv ] && T=$(( $(tail -1 $W/progress.csv | cut -d, -f1) + 1 ))
while [ "$(date +%s)" -lt $END ] && [ $T -le $MAX_ITERATIONS ]; do
  iteration $W $T $TRAVERSALS $CAPACITY $R $ADV_STEPS
  if [[ " $MONITOR " == *" $T "* ]] && [ ! -s $W/monitor/it$T/arena.csv ]; then
    stage "monitor-$T"
    strategy $W $R $T $MONITOR_STEPS $((SEED + 100000 + T))
    evaluate $W/monitor/it$T $W/models/strategy$T-s$MONITOR_STEPS.npnet $((EVAL_SEED + 1000 * T)) $MONITOR_BLOCKS
  fi
  [ $((T % SNAPSHOT_EVERY)) -eq 0 ] && snapshot $T
  T=$((T + 1))
done
# The last iteration completed (MAX_ITERATIONS or the window) is final, whatever its scores.
FINAL=$((T - 1))
[ -e $W/final.json ] || echo "{\"iteration\":$FINAL,\"window_end\":$END}" > $W/final.json
FINAL=$(json $W/final.json "['iteration']")
stage "final-$FINAL"
strategy $W $R $FINAL $FINAL_STEPS $((SEED + 200000 + FINAL))
snapshot $FINAL
NET=$W/models/strategy$FINAL-s$FINAL_STEPS.npnet
evaluate $W/final $NET $FINAL_SEED $FINAL_BLOCKS
# The final games are replayed with identical inputs and must match byte for byte.
if [ ! -e $W/final/replay.ok ]; then
  $B/run4_arena play $K50 $NETS $NET $(sha $NET) $FINAL_SEED $FINAL_BLOCKS | cmp - $W/final/arena.csv
  touch $W/final/replay.ok
fi
$TORCH $D/report.py $W > $W/report.json
stage done
