#!/usr/bin/env bash
# 无头冒烟测试：规则断言 + 机器人整局
set -euo pipefail
cd "$(dirname "$0")"
ZAN_HOME="${ZAN_HOME:-$(cd "$(dirname "$0")" && while [ "$PWD" != "/" ] && [ ! -d "$PWD/zan-lang" ]; do cd ..; done; [ -d "$PWD/zan-lang" ] && echo "$PWD/zan-lang" || echo "$HOME/Desktop/zan-lang")}"
ZAN_PACKAGES_DIR="${ZAN_PACKAGES_DIR:-$(dirname "$ZAN_HOME")/zan-packages-split}"
ZAN_PKG_ARGS=()
[ -d "$ZAN_PACKAGES_DIR" ] && ZAN_PKG_ARGS=(--pkg-dir "$ZAN_PACKAGES_DIR")
mkdir -p build
"$ZAN_HOME/build/zanc" tests/smoke.zan src/game "${COMMON:-../common}/platform/src" --auto-stdlib --package-project "$ZAN_HOME" "${ZAN_PKG_ARGS[@]}" -o build/smoke 2>&1 | grep -v -E "debug info with an invalid version|duplicate libraries|nounwind|^Optimization report|^  (Escape|ARC|DCE|Devirt):|ZANPKG_MISSING" || true
./build/smoke
COMMON="${COMMON:-../common}"
"$ZAN_HOME/build/zanc" tests/save.zan src/game src/view/Profile.zan "$COMMON/platform/src" "$COMMON/steam/src" --auto-stdlib --package-project "$ZAN_HOME" "${ZAN_PKG_ARGS[@]}" -o build/save 2>&1 | grep -v -E "debug info with an invalid version|duplicate libraries|nounwind|^Optimization report|^  (Escape|ARC|DCE|Devirt):|ZANPKG_MISSING|^Compiled" || true
./build/save
# 多语言：10 种语言对 zh-Hans 的缺键/多余键/占位符/空译文/残留汉字（超长只警告）
python3 -I "$COMMON/platform/tools/loc.py" check lang --quiet
