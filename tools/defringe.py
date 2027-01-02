#!/usr/bin/env python3
"""清掉去背後留下的洋紅／紫色（或綠色）色邊與碎塊。python3 tools/defringe.py <代號> [--key magenta|green]   會直接改 attack、hurt 並把 rev 加 1，改完一定要看圖。
做法：從透明處往內，一圈一圈看最外圍的像素；帶著底色的就去掉（碎塊），碰到正常顏色就停；最後剩下的邊緣再把底色的成分拿掉。"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); k = sys.argv[1]; green = 'green' in sys.argv; P = f'{R}/fx/{k}/meta.json'; m = json.load(open(P, encoding='utf8')); tot = 0
def grow(b): o = b.copy(); o[1:] |= b[:-1]; o[:-1] |= b[1:]; o[:, 1:] |= b[:, :-1]; o[:, :-1] |= b[:, 1:]; return o
for a in ('attack', 'hurt'):
    f = f'{R}/fx/{k}/{m["actions"][a]["file"]}'; A = np.asarray(Image.open(f).convert('RGBA')).astype(int).copy(); r, g, b, t = (A[..., i] for i in range(4))
    tint = (g - np.maximum(r, b)) if green else (np.minimum(r, b) - g)
    for _ in range(40 if '--deep' in sys.argv else 2):   # 去掉外圍帶底色的像素；平常最多 2px，--deep 會一路清掉大片碎塊
        edge = grow(t < 40) & (t >= 40) & (tint > 22) & ((np.maximum(r, b) < 150) | (tint > 70)); tot += int(edge.sum())
        if not edge.any(): break
        t[edge] = 0
    near = grow(grow(t < 40)) & (t >= 40) & (tint > 10)   # 留下的邊緣：拿掉多出來的底色
    if green: g[near] = np.maximum(r, b)[near]
    else: r[near] = np.minimum(r, g + 12)[near]; b[near] = np.minimum(b, g + 12)[near]
    Image.fromarray(np.dstack([r, g, b, t]).astype('uint8'), 'RGBA').save(f, 'WEBP', quality=90, method=6)
m['rev'] += 1; json.dump(m, open(P, 'w', encoding='utf8'), ensure_ascii=False, indent=2); print(k, '去掉', tot, 'px，rev', m['rev'])
