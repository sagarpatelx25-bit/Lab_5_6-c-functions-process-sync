#!/usr/bin/env bash
set -euo pipefail
make -s all
echo "Running defensive process_approach_safe and confirming zero zombie children..."
./bin/process_approach_safe
ps -eo pid,ppid,stat,cmd | awk 'NR==1 || $3 ~ /Z/'
