#!/bin/sh
# 只更新通過清單（給排程每 30 分鐘跑）。在另外的暫存資料夾做，不會碰到你畫到一半的東西。
set -e
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
git clone -q --depth 1 "$(git -C "$(dirname "$0")/.." remote get-url origin)" "$D"
cd "$D"; node tools/approved.mjs; git add approved.json
git diff --cached --quiet && exit 0
git -c user.name=muse -c user.email=muse@users.noreply.github.com commit -qm "更新通過清單"; git push -q origin HEAD:main; echo 已上傳
