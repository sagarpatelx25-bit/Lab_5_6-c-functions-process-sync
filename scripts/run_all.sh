#!/usr/bin/env bash
set -euo pipefail

make all

echo "============================================"
echo "  ST5039CMD Lab 5: C Function Categories"
echo "============================================"
for t in type1 type2 type3 type4; do
    echo ""
    echo "[RUN] ./bin/${t}"
    ./bin/"${t}"
done

echo ""
echo "============================================"
echo "  ST5039CMD Lab 6: fork() & wait() Parallel"
echo "============================================"
echo "[RUN] ./bin/process_approach"
./bin/process_approach

echo ""
echo "[RUN] ./bin/process_approach_safe"
./bin/process_approach_safe
