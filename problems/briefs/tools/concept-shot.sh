#!/usr/bin/env bash
# a concept as the panel shows it, as a PNG: concept-shot.sh <id> [vi]
set -e
id=$1; lang=${2:-en}; out=$(cd "$(dirname "$0")" && pwd)/shots/concept-$id-$lang.png; mkdir -p "$(dirname "$out")"
b=$(command -v google-chrome || command -v google-chrome-stable || command -v chromium || command -v brave-browser)
timeout 40 "$b" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=6000 --window-size=480,${HEIGHT:-1300} --screenshot="$out" "http://localhost:5173/dev/concepts?id=$id&lang=$lang" >/dev/null 2>&1
echo "$out"
