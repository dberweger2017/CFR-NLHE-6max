#!/bin/bash
set -euo pipefail
bash "$(dirname "$0")/../multi-update-forks/inputs.sh" "$1" "$2" "$3" "$4"
cd "$5"
echo "9473f9eb0c7d311e98afc464125f18c43d25bdb9185f1444c5af984c0fd14761  complete.sha256" | shasum -a 256 -c -
shasum -a 256 -c complete.sha256
