#!/bin/bash
# Runs a stage with run 4's stops (protocol: Stops): GPU 87 C, below 20 GB free disk under $W or
# 4 GB of available memory. Logs resources every 5 s to $W/resources.csv and notices the job's end
# within 0.1 s (PR484). Rented machines expose no CPU or VRM sensors to the container.
set -u
"$@" &
JOB=$!
trap 'kill $JOB 2>/dev/null' EXIT
while kill -0 $JOB 2>/dev/null; do
  GPU=$(nvidia-smi --query-gpu=temperature.gpu --format=csv,noheader,nounits 2>/dev/null | head -1 | cut -d. -f1)
  DISK=$(df --output=avail -B1G "$W" | tail -1 | tr -d ' ')
  AV=$(free -g | awk '/Mem/{print $7}')
  echo "$(date -u +%FT%TZ),${GPU:-},$(free -m | awk '/Mem/{print $3}'),$DISK,$(cut -d' ' -f1 /proc/loadavg)" >> "$W/resources.csv"
  if [ "${GPU:-0}" -ge 87 ]; then echo "thermal stop GPU=$GPU" >&2; kill $JOB; wait $JOB; exit 3; fi
  if [ "${DISK:-0}" -lt 20 ]; then echo "disk stop: $DISK GB free (plumbing)" >&2; kill $JOB; wait $JOB; exit 5; fi
  if [ "${AV:-99}" -lt 4 ]; then echo "memory stop: $AV GB available (plumbing)" >&2; kill $JOB; wait $JOB; exit 6; fi
  for _ in $(seq 50); do kill -0 $JOB 2>/dev/null || break; sleep 0.1; done
done
wait $JOB
