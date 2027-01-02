#!/usr/bin/env python3
"""一次看一批寶可夢的全部格子，旁邊是官方卡圖；紅框＝打中那一格。python3 tools/review.py <批號> <代號>…  → reports/<批號>-動畫.jpg（給自己檢查，也給維護 AI 審查）"""
import io, json, os, sys, urllib.request
from PIL import Image, ImageChops, ImageDraw
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); X = json.load(open(f'{R}/index.json', encoding='utf8'))['items']; N = {c['name']: c['image'] for c in json.load(open(f'{R}/names.json', encoding='utf8'))}; no, ks = sys.argv[1], sys.argv[2:]; S = 150; C = 8
def card(name):
    try: return Image.open(io.BytesIO(urllib.request.urlopen('https://suenz001.github.io/ptcg-tw-sim-img/w450/' + N[name].split('/')[-1].replace('.png', '.webp'), timeout=20).read())).convert('RGB').resize((S * 3 - 90, int((S * 3 - 90) * 1.397)))
    except Exception as e: print('卡圖抓不到', name, e)
rows = []; FAIL = []
for k in ks:
    m = X[k]; f = []
    for a in ('attack', 'hurt'):
        d = m['actions'][a]; im = Image.open(f'{R}/fx/{k}/{d["file"]}').convert('RGBA'); f += [(im.crop((i % d['cols'] * 384, i // d['cols'] * 384, i % d['cols'] * 384 + 384, i // d['cols'] * 384 + 384)).resize((S, S)), a == 'attack' and i == d['hit'] - 1) for i in range(d['frames'])]
    # 自動抓：某一格比別格少一大塊（去背時主體或花瓣被丟掉）、太小、打中那格跟站姿太像
    area = [sum(q.getchannel('A').histogram()[128:]) for q, _ in f]; mid = sorted(area)[len(area) // 2]; n = m['actions']['attack']['frames']; name = lambda i: f'attack 第 {i + 1} 格' if i < n else f'hurt 第 {i - n + 1} 格'; h = m['actions']['attack']['hit'] - 1
    gone = [name(i) for i, v in enumerate(area) if v < mid * .3]; gone and (print(f'✗ {k}：{"、".join(gone)} 幾乎是空的，不可以上傳'), FAIL.append(k))
    bx = [q.getchannel('A').point(lambda v: 255 if v > 100 else 0).getbbox() or (0, 0, 1, 1) for q, _ in f]; wh = [(b[2] - b[0], b[3] - b[1]) for b in bx]; top = max(max(z) for z in wh); big = [z for z in wh if max(z) > top * .97]   # 姿勢差很多、卻每格都剛好一樣大＝每格各自放大過，播起來會忽大忽小
    if len(big) > len(wh) * .7 and len({round(w / h_, 1) for w, h_ in big}) >= 5: print(f'✗ {k}：每一格都被各自放大到填滿格子，播起來會忽大忽小。整隻要用同一個縮放比例'); FAIL.append(k)
    bad = [name(i) for i, v in enumerate(area) if v < mid * .62]; bad and print(f'⚠ {k}：{"、".join(bad)} 比別格少一大塊，是不是去背時弄丟了身體？')
    def hues(q):   # 各顏色佔多少；少了一塊身體，顏色比例會差很多
        h = [0] * 27
        for (r, g, b, t) in q.resize((48, 48)).getdata():
            if t > 128: h[r // 86 * 9 + g // 86 * 3 + b // 86] += 1
        t = sum(h) or 1; return [v / t for v in h]
    hs = [hues(q) for q, _ in f]; avg = [sorted(c)[len(c) // 2] for c in zip(*hs)]; miss = [name(i) for i, h_ in enumerate(hs) if sum(min(x, y) for x, y in zip(h_, avg)) / (sum(avg) or 1) < .62]
    miss and print(f'⚠ {k}：{"、".join(miss)} 的顏色跟別格差很多，是不是少了一塊、或混進別的東西？')
    if (m.get('body') or 999) < 230: print(f'⚠ {k}：第 1 幀只有 {m["body"]}px，太小會糊（要 280～330）')
    a0, a1 = (f[i][0].getchannel('A').point(lambda v: 255 if v > 128 else 0) for i in (0, h)); both = ImageChops.darker(a0, a1); either = ImageChops.lighter(a0, a1)
    if sum(both.histogram()[128:]) > .72 * sum(either.histogram()[128:]): print(f'⚠ {k}：hit 第 {h + 1} 格跟站姿幾乎一樣，是不是選錯格？')
    row = Image.new('RGB', (S * C + S * 3 - 80, max(-(-len(f) // C) * S, int((S * 3 - 90) * 1.397)) + 24), (150, 165, 190)); dr = ImageDraw.Draw(row)
    for i, (q, h) in enumerate(f): p = (i % C * S, 24 + i // C * S); row.paste(q, p, q); h and dr.rectangle((*p, p[0] + S - 2, p[1] + S - 2), outline='#e00', width=4)
    c = card(m['cards'][0]); c and row.paste(c, (S * C + 5, 24)); dr.text((6, 5), f'{k}  rev {m["rev"]}  height {m.get("height")}  body {m.get("body")}px  hit {m["actions"]["attack"]["hit"]}', fill='#000'); rows.append(row)
out = Image.new('RGB', (rows[0].width, sum(r.height for r in rows))); y = 0
for r in rows: out.paste(r, (0, y)); y += r.height
os.makedirs(f'{R}/reports', exist_ok=True); p = f'{R}/reports/{no}-動畫.jpg'; out.save(p, quality=82); print(p, out.size)
FAIL and sys.exit(1)
