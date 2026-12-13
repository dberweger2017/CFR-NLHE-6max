#!/bin/bash
set -euo pipefail
verify() (
    cd "$1"
    echo "$2  complete.sha256" | shasum -a 256 -c -
    shasum -a 256 -c complete.sha256
)
verify "$1" 53d365fbbec3da35d8e3cadca7b121198f8ba2e63f22392f409cf233d129e1dc
verify "$2" 9473f9eb0c7d311e98afc464125f18c43d25bdb9185f1444c5af984c0fd14761
