#!/bin/bash
# Prepares a fresh vast.ai instance (Ubuntu image with CUDA, root) for run 4, then starts the
# watchdog. The owner copies the four pinned networks into $NETS first (protocol: Pinned inputs).
# Usage: bash setup.sh BRANCH   (from anywhere; clones the repository into /workspace/src)
set -euo pipefail
BRANCH=${1:-research/deep-cfr-run4}
REPO=https://github.com/dberweger2017/CFR-NLHE-6max.git
WS=/workspace
mkdir -p $WS/k50 $WS/nets
apt-get update -qq && apt-get install -y -qq build-essential pkg-config git curl zstd rsync python3-venv lsof > /dev/null
command -v cargo > /dev/null || { curl -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal > /dev/null; }
export PATH=$HOME/.cargo/bin:$PATH
[ -d $WS/src ] || git clone -q --branch "$BRANCH" $REPO $WS/src
# The repository's requirements need Python 3.10 or 3.11 (pokers); uv provides 3.11 on any image.
command -v uv > /dev/null || { curl -LsSf https://astral.sh/uv/install.sh | sh > /dev/null; }
export PATH=$HOME/.local/bin:$PATH
[ -x $WS/venv/bin/python ] && $WS/venv/bin/python -c 'import sys; sys.exit(sys.version_info[:2] != (3, 11))' || { rm -rf $WS/venv; uv venv -q --python 3.11 $WS/venv; }
uv pip install -q --python $WS/venv/bin/python -r $WS/src/requirements-gpu.txt pytest vastai
# K50 tables from the public v0.5.3 release, checked against its SHA256SUMS.
cd $WS/k50
for f in flop-k50.bin turn-k50.bin river-k50.bin SHA256SUMS; do
  [ -s $f ] || curl -sSfL -o $f https://github.com/dberweger2017/CFR-NLHE-6max/releases/download/v0.5.3/$f
done
grep -E ' (flop|turn|river)-k50\.bin$' SHA256SUMS | sha256sum -c -
# The watchdog can manage this instance (vast.ai sets CONTAINER_ID and CONTAINER_API_KEY).
$WS/venv/bin/vastai show instance "$CONTAINER_ID" --api-key "$CONTAINER_API_KEY" > /dev/null
pgrep -f deep-cfr-run4/watchdog.sh > /dev/null || nohup bash $WS/src/docs/reports/deep-cfr-run4/watchdog.sh > $WS/watchdog.log 2>&1 &
df -h $WS; free -g; nproc; nvidia-smi --query-gpu=name,memory.total --format=csv
echo "setup done: copy the networks to $WS/nets, then: cd $WS/src && nohup bash docs/reports/deep-cfr-run4/run.sh > $WS/run.log 2>&1 &"
