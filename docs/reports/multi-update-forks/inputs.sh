#!/bin/bash
set -euo pipefail
bash "$(dirname "$0")/../replay-sensitivity/inputs.sh" "$1" "$2" "$3"
cd "$4"
echo "677e6959f9b4cf30b25b529342911905c58c03a39249a6ee7c72b51c4cce2d12  complete.sha256" | shasum -a 256 -c -
shasum -a 256 -c complete.sha256
