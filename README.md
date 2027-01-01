# ptcg-tw-sim 對戰動畫素材

這個倉庫只放動畫圖片與目錄，網站經 GitHub Pages 讀取：<https://suenz001.github.io/ptcg-tw-sim-fx/>

本站為非官方、非營利的愛好者工具。寶可夢相關角色、名稱與商標之權利屬於 The Pokémon Company、Nintendo、Creatures Inc.、GAME FREAK 及各權利人。本倉庫圖片僅供 ptcg-tw-sim.com 使用，請勿轉載或另作他用。

## 資料夾

```
fx/<代號>/meta.json     這一隻的資料（手寫）
fx/<代號>/attack.webp   攻擊動作的大圖
fx/<代號>/hurt.webp     受擊動作的大圖
index.json              總目錄（tools/build.mjs 產生，不要手改）
approved.json           站長按過「通過」的動畫，網站只播這些（每小時自動產生，不要手改）
names.json              站上卡名與官方卡圖網址（對照用，維護 AI 產生）
tools/                  工具
```

`<代號>` 只用小寫英文、數字、`-`，例如 `mega-charizard-x`。同一個造型的卡共用一份，用 `cards` 列出所有卡名。

## meta.json

```json
{
  "name": "超級噴火龍Xex",
  "cards": ["超級噴火龍Xex"],
  "rev": 1,
  "cell": [384, 384],
  "anchor": [192, 360],
  "facing": "right",
  "note": "",
  "actions": {
    "attack": { "file": "attack.webp", "frames": 18, "cols": 5, "fps": 12, "hit": 11 },
    "hurt":   { "file": "hurt.webp",   "frames": 6,  "cols": 3, "fps": 12 }
  }
}
```

- `cards`：要跟 `names.json` 的卡名一字不差；同一個卡名不可以出現在兩個代號。
- `rev`：每次重畫、換圖都要加 1。沒有加，玩家和站長會看到舊圖。
- `cell`：單格寬高。`anchor`：腳底中心在單格裡的位置。`facing`：一律畫面向右。
- `hit`：第幾幀打中（從 1 開始）。
- 之後要加動作（例：`idle`、`ability`）就在 `actions` 多寫一項，網站不用改程式。

## 大圖

- 每格 384×384，由左到右、由上到下排，第一格是第 1 幀；最後一列不滿就留透明。
- 每一幀角色要完整（手、翅膀、尾巴、頭都在），四周至少留 20px 空白；不可以混到隔壁格的殘塊，腳下不可以留白色地板。`pack.py` 會擋掉左右被切平的圖。
- 每一幀只能有一隻角色；所有幀用同一個縮放比例、同一種畫風，`attack` 第一幀與 `hurt` 第一幀的身高要一樣，而且都朝右。
- 同一隻的 `attack` 與 `hurt` 畫風、比例要一致，兩張大圖的第一幀和最後一幀站姿要接得起來。
- 背景全透明的 WebP。大圖寬高都不可以超過 4096。
- `attack` 15～20 幀、建議 400KB 以內；`hurt` 4～8 幀、建議 150KB 以內。

## 每一隻都要照做（2026-12～2027-01 實際出過的錯）

1. **先看官方卡圖再畫**（`names.json` 的 `image`）。列出手、腳、翅膀、尾巴、角各幾個和 3～5 個特徵，寫進 `note`，畫完**逐幀數**。
   出過的錯：多龍巴魯托畫成有翅膀的小龍、烈空坐沒有前肢、來悲粗茶的茶筅上下顛倒、貓老大耳朵不是黑色。
2. **`hurt` 以 `attack` 第 1 幀當參考圖來畫**，不要分開憑文字產圖；`hurt` 首末幀直接用 `attack` 第 1 幀的圖。分開產圖一定會變成兩隻不同的。
3. **整隻用同一個縮放比例**。不要讓每張大圖各自縮放到填滿格子（出過受擊大 1.4～2.2 倍）。
4. **底色**：一般用純洋紅 `#FF00FF`；角色有粉紅、洋紅用純綠；細絲、半透明的角色去背後要放大看邊緣有沒有透出底色。不可以用白底（會把淺色的臉挖穿）。不要畫速度線、半透明殘影（會混進底色）。
5. **打中那一幀**（`hit`）一定是攻擊動作，不可以是站姿。
6. 不可以拿官方插畫當其中一幀。
7. 上傳前跑 `python3 tools/fix.py <代號> --check`（綠底加 `--key green`、藍底加 `--key blue`），把結果貼在回報裡；再把兩張大圖打開，一格一格看過。**工具只看得出大小和殘色，看不出少手少腳、畫錯造型。**
8. 維護 AI 有時會直接修圖並加 `rev`，上傳前一定先 `git pull --rebase`，不要用手上的舊圖蓋掉。

## 上傳步驟

```
git pull --rebase             # 自動排程也會提交，上傳前先更新
python3 tools/pack.py <放單張 PNG 的資料夾> fx/<代號>/attack.webp --cols 5
python3 tools/fix.py <代號>     # 兩張大圖都排好後跑：自動把受擊縮放對齊攻擊、清掉殘留底色（綠底產圖加 --key green）
node tools/build.mjs          # 檢查全部資料並產生 index.json；有錯就不會寫
git add fx/<代號> index.json && git commit -m "更新 <代號> rev N" && git push
```

GitHub Pages 大約 1～2 分鐘後更新。站長在 `https://www.ptcg-tw-sim.com/admin-animations` 檢查，按「通過」之後才會在對戰裡播放。
