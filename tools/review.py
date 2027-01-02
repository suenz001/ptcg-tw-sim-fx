#!/usr/bin/env python3
"""一次看一批寶可夢的全部格子，旁邊是官方卡圖；紅框＝打中那一格。python3 tools/review.py <批號> <代號>…  → reports/<批號>-動畫.jpg（給自己檢查，也給維護 AI 審查）"""
import io, json, os, sys, urllib.request
from PIL import Image, ImageDraw
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); X = json.load(open(f'{R}/index.json', encoding='utf8'))['items']; N = {c['name']: c['image'] for c in json.load(open(f'{R}/names.json', encoding='utf8'))}; no, ks = sys.argv[1], sys.argv[2:]; S = 150; C = 8
def card(name):
    try: return Image.open(io.BytesIO(urllib.request.urlopen('https://suenz001.github.io/ptcg-tw-sim-img/w450/' + N[name].split('/')[-1].replace('.png', '.webp'), timeout=20).read())).convert('RGB').resize((S * 3 - 90, int((S * 3 - 90) * 1.397)))
    except Exception as e: print('卡圖抓不到', name, e)
rows = []
for k in ks:
    m = X[k]; f = []
    for a in ('attack', 'hurt'):
        d = m['actions'][a]; im = Image.open(f'{R}/fx/{k}/{d["file"]}').convert('RGBA'); f += [(im.crop((i % d['cols'] * 384, i // d['cols'] * 384, i % d['cols'] * 384 + 384, i // d['cols'] * 384 + 384)).resize((S, S)), a == 'attack' and i == d['hit'] - 1) for i in range(d['frames'])]
    row = Image.new('RGB', (S * C + S * 3 - 80, max(-(-len(f) // C) * S, int((S * 3 - 90) * 1.397)) + 24), (150, 165, 190)); dr = ImageDraw.Draw(row)
    for i, (q, h) in enumerate(f): p = (i % C * S, 24 + i // C * S); row.paste(q, p, q); h and dr.rectangle((*p, p[0] + S - 2, p[1] + S - 2), outline='#e00', width=4)
    c = card(m['cards'][0]); c and row.paste(c, (S * C + 5, 24)); dr.text((6, 5), f'{k}  rev {m["rev"]}  height {m.get("height")}  body {m.get("body")}px  hit {m["actions"]["attack"]["hit"]}', fill='#000'); rows.append(row)
out = Image.new('RGB', (rows[0].width, sum(r.height for r in rows))); y = 0
for r in rows: out.paste(r, (0, y)); y += r.height
os.makedirs(f'{R}/reports', exist_ok=True); p = f'{R}/reports/{no}-動畫.jpg'; out.save(p, quality=82); print(p, out.size)
