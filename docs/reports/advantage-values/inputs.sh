#!/bin/bash
set -euo pipefail
verify() (
    cd "$1"
    echo "$2  complete.sha256" | shasum -a 256 -c -
    shasum -a 256 -c complete.sha256
)
verify "$1" 53d365fbbec3da35d8e3cadca7b121198f8ba2e63f22392f409cf233d129e1dc
verify "$2" 81bb22cbde0d935738fce549fe0c24a7731f362c7cf8cfb618683c5074ad42b6
