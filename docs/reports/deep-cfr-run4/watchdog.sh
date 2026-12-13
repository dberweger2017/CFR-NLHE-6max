#!/bin/bash
# Destroys this vast.ai instance so it never bills unused (protocol: Machine).
# - Hard cap: 72 hours after the watchdog starts, whatever the state.
# - Idle: no run, build or evaluation process for 15 minutes once the evidence is copied off
#   ($W/copied.ok, written after the copy is verified on the receiving side), or for 12 hours
#   without that receipt, so a missed copy-off costs hours, not days.
set -u
W=${W:-/workspace/run4}
VAST="/workspace/venv/bin/vastai"
START=$(date +%s)
IDLE_SINCE=$START
destroy() {
  echo "$(date -u +%FT%TZ) destroying: $1"
  yes | $VAST destroy instance "$CONTAINER_ID" --api-key "$CONTAINER_API_KEY" || $VAST stop instance "$CONTAINER_ID" --api-key "$CONTAINER_API_KEY"
  exit 0
}
while true; do
  NOW=$(date +%s)
  [ $((NOW - START)) -ge $((72 * 3600)) ] && destroy "hard cap of 72 hours"
  if pgrep -f 'deep-cfr-run4/run.sh|nplayer_deep_cfr|run4_arena|scripts.neural_deep_cfr|cargo|rustc|pip install' > /dev/null; then
    IDLE_SINCE=$NOW
  fi
  IDLE=$((NOW - IDLE_SINCE))
  if [ -e $W/copied.ok ] && [ $IDLE -ge 900 ]; then destroy "idle 15 minutes after the copy-off"; fi
  [ $IDLE -ge $((12 * 3600)) ] && destroy "idle 12 hours without a copy-off receipt"
  echo "$(date -u +%FT%TZ) idle=${IDLE}s copied=$([ -e $W/copied.ok ] && echo yes || echo no)" > /workspace/watchdog.state
  sleep 60
done
