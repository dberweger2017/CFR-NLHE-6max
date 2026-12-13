#!/bin/bash
set -euo pipefail
# Separate, zero-game pass for the after-the-fact score audit.
mkdir "$5/probe"
for s in 20261213049501 20261213049502 20261213049503; do
    mkdir "$5/probe/$s"
    "$1" "$2" "$3" "$4" "$s" 0 "$5/probe/$s"
    cmp "$5/probe/$s/cards.csv" "$5/data/$s/cards.csv"
done
