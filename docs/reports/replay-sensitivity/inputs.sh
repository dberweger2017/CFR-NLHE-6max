#!/bin/bash
set -euo pipefail
bash "$(dirname "$0")/../advantage-values/inputs.sh" "$1" "$2"
cd "$3"
echo "ad327b156f2e64afd06aa56c02ba0238b79acb441b183f3542dbe7e5d3094e53  complete.sha256" | shasum -a 256 -c -
shasum -a 256 -c complete.sha256
