#!/bin/sh
# 上傳做好的東西：sh tools/publish.sh "說明" <代號> [<代號>…]   只會上傳列出來的那幾個（fx/ 或 effects/；音效寫 sounds），畫到一半的不會被帶上去。
set -e
cd "$(dirname "$0")/.."
[ $# -ge 2 ] || { echo '用法：sh tools/publish.sh "說明" <代號> [<代號>…]'; exit 1; }
MSG=$1; shift; git pull -q --rebase --autostash origin main
for k in "$@"; do F=0; for d in "fx/$k" "effects/$k" "音效/$k"; do [ "$d" = "音效/sounds" ] && d=sounds; if [ -d "$d" ] || [ -n "$(git ls-files "$d")" ]; then git add -A "$d"; F=1; fi; done; [ $F = 1 ] || { echo "找不到 $k"; exit 1; }; done
K=""; for k in "$@"; do [ -d "fx/$k" ] && K="$K $k"; done   # 有哪一格幾乎是空的就不上傳
SND=0; for k in "$@"; do [ "$k" = sounds ] && SND=1; done; [ $SND = 0 ] || python3 tools/sound.py check
mkdir -p reports; git add names.json tools reports; git commit -qm "$MSG"
D=$(mktemp -d "$(dirname "$PWD")/.fx-tmp-XXXXXX"); git worktree add -q --detach "$D" HEAD; trap 'git worktree remove --force "$D"' EXIT   # 放在倉庫旁邊，不放 /tmp（太小會爆）；在乾淨的副本裡檢查，結果才等於真的上傳的內容
(cd "$D" && node tools/build.mjs && { [ -z "$K" ] || python3 -W ignore tools/review.py 檢查 $K; } && node tools/approved.mjs && git add index.json approved.json && { git diff --cached --quiet || git commit -qm "更新目錄與通過清單"; } && git push -q origin HEAD:main && git log --oneline -1) || { git reset -q --soft HEAD~1; echo '沒有上傳，請照上面的訊息修好再跑一次'; exit 1; }
git checkout -q -- index.json approved.json 2>/dev/null || true; git pull -q --rebase --autostash origin main
