#!/usr/bin/env python3
"""上傳前自動修兩件事：① 受擊的縮放跟攻擊不一樣 ② 去背殘留的底色（腳下影子、邊緣色邊）。
用法：python3 tools/fix.py <代號> [--key magenta|green] [--check]   （--check 只檢查不改）   需要 Pillow、numpy"""
import argparse, json, statistics as st, sys
from PIL import Image
import numpy as np
p = argparse.ArgumentParser(); p.add_argument('key_'); p.add_argument('--key', default='magenta', choices=['magenta', 'green', 'blue']); p.add_argument('--check', action='store_true'); a = p.parse_args()
D = f'fx/{a.key_}/'; m = json.load(open(D + 'meta.json', encoding='utf8')); W, H = m['cell']; ax, ay = m['anchor']
def cells(n):
    A = m['actions'][n]; im = Image.open(D + A['file']).convert('RGBA')
    return [im.crop((f % A['cols'] * W, f // A['cols'] * H, f % A['cols'] * W + W, f // A['cols'] * H + H)) for f in range(A['frames'])]
def clean(im):
    """底色整塊去掉；邊緣 2px 的色邊去色"""
    x = np.asarray(im).astype(int).copy(); r, g, b, al = (x[..., i] for i in range(4))
    hard = (np.minimum(r, b) > 70) & (g < np.minimum(r, b) * .38) & (abs(r - b) < np.maximum(r, b) * .35) if a.key == 'magenta' else (g > 70) & (np.maximum(r, b) < g * .6) if a.key == 'green' else (b > 70) & (np.maximum(r, g) < b * .6)
    x[hard, 3] = 0; solid = x[..., 3] > 40; inner = solid.copy()
    for _ in range(2):
        q = np.pad(inner, 1); inner = q[1:-1, 1:-1] & q[:-2, 1:-1] & q[2:, 1:-1] & q[1:-1, :-2] & q[1:-1, 2:]
    edge = (x[..., 3] > 0) & ~inner; e = x[edge]
    if a.key == 'magenta': s = np.clip(np.minimum(e[:, 0], e[:, 2]) - e[:, 1], 0, None); e[:, 0] -= s; e[:, 2] -= s
    else: c = 1 if a.key == 'green' else 2; e[:, c] = np.minimum(e[:, c], np.maximum(e[:, (c + 1) % 3], e[:, (c + 2) % 3]))
    x[edge] = e; return Image.fromarray(x.clip(0, 255).astype('uint8')), int((hard & (al > 40)).sum())
size = lambda im: (sum(im.getchannel('A').histogram()[41:]) or 1) ** .5
att, hurt = cells('attack'), cells('hurt'); ca = [clean(i) for i in att]; ch = [clean(i) for i in hurt]; left = sum(n for _, n in ca + ch)
att, hurt = [i for i, _ in ca], [i for i, _ in ch]; base = size(att[0]); mid = range(1, len(hurt) - 1); ratio = st.median(size(hurt[f]) / base for f in mid)
print(f'{a.key_}：受擊比例 {ratio:.2f}（1.0 左右才對），殘留底色 {left} 點')
ends = [f for f in (0, len(hurt) - 1) if not .88 <= size(hurt[f]) / base <= 1.12]   # 首末幀要和 attack 第 1 幀一樣大（2027-01-01 來悲粗茶：只量中間幾幀，漏掉首末幀只有一半大）
if ends: print('受擊第 ' + '、'.join(str(f + 1) for f in ends) + ' 幀跟攻擊第 1 幀不一樣大' + ('' if a.check else '，已換成攻擊第 1 幀的圖'))
if a.check: sys.exit(1 if ratio > 1.15 or ratio < .75 or left > 60 or ends else 0)
for f in ends: hurt[f] = att[0].copy()
if ratio > 1.15 or ratio < .75:
    k = .98 / ratio
    for f in mid:
        box = hurt[f].getbbox(); s = hurt[f].crop(box); s = s.resize((max(1, round(s.width * k)), max(1, round(s.height * k))), Image.LANCZOS)
        o = Image.new('RGBA', (W, H)); o.alpha_composite(s, (max(0, round(ax + ((box[0] + box[2]) / 2 - ax) * k - s.width / 2)), max(0, ay - round((ay - box[3]) * k) - s.height))); hurt[f] = o
for n, fr in (('attack', att), ('hurt', hurt)):
    A = m['actions'][n]; c = A['cols']; sh = Image.new('RGBA', (c * W, -(-len(fr) // c) * H))
    for f, i in enumerate(fr): sh.paste(i, (f % c * W, f // c * H))
    sh.save(D + A['file'], 'WEBP', quality=86, method=6)
m['rev'] += 1; open(D + 'meta.json', 'w', encoding='utf8').write(json.dumps(m, ensure_ascii=False, indent=2) + '\n'); print(f'已修正，rev {m["rev"]}')
