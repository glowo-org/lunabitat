#!/usr/bin/env bash
# hint-sheets.sh <folder> <slug> <checkpoints> <v1> <v2> <v3>: the briefs without the pages after, as text and as pictures
cd "$(dirname "$0")/../../.."; H=$1; s=$2; n=$3; shift 3; mkdir -p $H/$s
.venv/bin/python problems/briefs/tools/brief-sheet.py $s $* > $H/$s.md
p=$(seq -s, 1 2 $((2*n-1)))
for v in $*; do timeout 100 node web/scripts/proof-sheet.mjs $s --v $v --page $p --out $H/$s > /dev/null 2>&1 & done; wait; ls $H/$s | wc -l
