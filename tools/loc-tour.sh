#!/bin/bash
# tour.sh <lang> [langdir]
L=$1; D=/tmp/wxtour/$L; rm -rf $D; mkdir -p $D
cd "$(dirname "$0")/.."
if [ -n "$2" ]; then export ZAN_LANG_DIR=$2; fi
caffeinate -d -i -t 200 & CP=$!
ZAN_LANG=$L WX_TOUR=$D WX_LOC_REPORT=$D/missing.json timeout 180 ./build/wuxia >$D.log 2>&1; echo "$L rc=$? shots=$(ls $D/*.png | wc -l) uniq=$(md5 -q $D/*.png | sort -u | wc -l) missing=$( [ -f $D/missing.json ] && cat $D/missing.json | tr -d '\n ' | head -c 200 || echo none)"
kill $CP 2>/dev/null
