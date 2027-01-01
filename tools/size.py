#!/usr/bin/env python3
"""量每一隻在 attack 第 1 幀裡的身體有幾 px（build.mjs 會自動呼叫，寫進 index.json 的 body）。
  python3 tools/size.py                      列出全部：官方身高、身體 px
  python3 tools/size.py --preview out.png    畫出「照官方身高」的大小對照圖，上傳前自己看一次
  python3 tools/size.py --json               給 build.mjs 用
meta.json："height" 官方身高（公尺）；身體橫著或彎著、官方數字其實是身長的（鯊魚、長條的龍）再加 "measure": "length"；翅膀、裝飾高過頭頂很多的，用 "top": 頭頂的 y 座標，只量頭頂到腳底。需要 Pillow"""
import json, os, sys
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fx'); rows = {}
for k in sorted(os.listdir(ROOT)):
    try: m = json.load(open(f'{ROOT}/{k}/meta.json', encoding='utf8')); im = Image.open(f'{ROOT}/{k}/{m["actions"]["attack"]["file"]}').convert('RGBA').crop((0, 0, *m['cell']))
    except Exception: continue   # 資料錯誤由 build.mjs 報
    b = im.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
    if b: rows[k] = (max(b[2] - b[0], b[3] - b[1]) if m.get('measure') == 'length' else b[3] - max(b[1], m.get('top', 0)), m, im.crop(b))
if '--json' in sys.argv: print(json.dumps({k: r[0] for k, r in rows.items()})); sys.exit()
for k, (px, m, _) in rows.items(): print(f'{k}（{m.get("name")}）：官方 {m.get("height", "沒填")} m，圖裡 {px} px' + ('（量身長）' if m.get('measure') == 'length' else ''))
if '--preview' in sys.argv:
    from PIL import ImageDraw
    rs = sorted((r for r in rows.values() if r[1].get('height')), key=lambda r: r[1]['height']); M = 90   # 1 公尺＝90px，照實際倍率、不設下限
    ims = [(im.resize((max(1, round(im.width * m['height'] * M / px)), max(1, round(im.height * m['height'] * M / px))), Image.LANCZOS), m) for px, m, im in rs]
    W = sum(max(i.width, 46) + 14 for i, _ in ims) + 14; H = max(i.height for i, _ in ims) + 50; c = Image.new('RGB', (W, H), (225, 228, 234)); d = ImageDraw.Draw(c); x = 14
    for y in range(1, H // M + 1): d.line((0, H - 30 - y * M, W, H - 30 - y * M), fill=(190, 196, 206)); d.text((2, H - 30 - y * M), f'{y}m', fill=(110, 118, 130))
    for i, m in ims: c.paste(i, (x, H - 30 - i.height), i); d.text((x, H - 24), f'{m["height"]}m', fill=(20, 30, 50)); x += max(i.width, 46) + 14
    c.save(sys.argv[sys.argv.index('--preview') + 1])
