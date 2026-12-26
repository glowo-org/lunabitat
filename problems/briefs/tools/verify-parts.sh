#!/usr/bin/env bash
# The whole bank in five parallel parts (about 3 minutes): bash problems/briefs/tools/verify-parts.sh [log folder]
cd "$(dirname "$0")/../../.."; out=${1:-$(mktemp -d)}; mkdir -p "$out"
mapfile -t all < <(for d in problems/*/; do [ -f "$d/problem.md" ] && basename "$d"; done)
for i in 0 1 2 3 4; do
  ( s=$(date +%s); part=(); for k in "${!all[@]}"; do [ $((k % 5)) = $i ] && part+=("${all[$k]}"); done
    .venv/bin/python judge/judge.py verify "${part[@]}" > "$out/part$i.log" 2>&1; echo "part $i: ${#part[@]} problems, exit $?, $(( $(date +%s) - s )) s" ) &
done; wait; echo "logs: $out"; grep -h "^catalog:\|^figures of" "$out"/part?.log | sort -u | head
