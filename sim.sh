#!/usr/bin/env bash
# 平衡仿真：机器人各门派打 N 局（默认 40，可 ./sim.sh 100）
set -euo pipefail
cd "$(dirname "$0")"
ZAN_HOME="${ZAN_HOME:-$HOME/Desktop/zan-lang}"
mkdir -p build
"$ZAN_HOME/build/zanc" tests/sim.zan src/game "${COMMON:-../common}/platform/src" --auto-stdlib --package-project "$ZAN_HOME" -o build/sim 2>&1 | grep -v -E "debug info with an invalid version|duplicate libraries|nounwind|^Optimization report|^  (Escape|ARC|DCE|Devirt):|ZANPKG_MISSING|^Compiled" || true
WX_SIM_RUNS="${1:-40}" ./build/sim
