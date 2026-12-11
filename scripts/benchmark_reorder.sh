#!/usr/bin/env bash
set -euo pipefail
RUNS="${1:-25}"
make -s all
echo "Running ./bin/process_approach ${RUNS} times..."
for i in $(seq 1 "$RUNS"); do
    ./bin/process_approach | grep "Child Process" | sed -E 's/.*Child Process ([0-9]+).*/\1/' | paste -sd '->' -
done | sort | uniq -c | sort -nr
