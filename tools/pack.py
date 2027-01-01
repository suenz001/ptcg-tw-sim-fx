#!/usr/bin/env python3
"""把一個資料夾裡的單張 PNG（依檔名排序）排成一張大圖。
用法：python3 tools/pack.py <資料夾> <輸出.webp> [--cols 5] [--cell 384] [--quality 82]   需要 Pillow"""
import argparse, glob, math, os, sys
from PIL import Image
p = argparse.ArgumentParser(); p.add_argument('src'); p.add_argument('out'); p.add_argument('--cols', type=int, default=5); p.add_argument('--cell', type=int, default=384); p.add_argument('--quality', type=int, default=82); p.add_argument('--flat', type=int, default=24, help='左右邊直線超過幾 px 算被切掉；看過圖、確定造型本來就直才調大')
a = p.parse_args(); fs = sorted(glob.glob(os.path.join(a.src, '*.png')))
if not fs: sys.exit('找不到 PNG')
ims = [Image.open(f).convert('RGBA') for f in fs]; bad = []
for f, i in zip(fs, ims):
    n = os.path.basename(f); al = i.getchannel('A'); box = al.point(lambda v: 255 if v > 16 else 0).getbbox()
    if i.size != (a.cell, a.cell): bad.append(f'{n} 是 {i.size}，要 {a.cell}×{a.cell}')
    if not box: bad.append(f'{n} 是空白的')
    elif al.getpixel((0, 0)) > 16 or al.getpixel((i.width - 1, 0)) > 16: bad.append(f'{n} 角落不是透明（背景沒去乾淨）')
    elif box[0] == 0 or box[1] == 0 or box[2] == i.width or box[3] == i.height: bad.append(f'{n} 碰到邊界，可能被切掉')
    else:   # 從大圖切格子時切到角色：左右最外側一開始就是長直線，往內幾乎不變；自然的圓弧往內 3px 會快速變長
        def run(x):
            r = best = 0
            for y in range(i.height):
                r = r + 1 if al.getpixel((x, y)) > 40 else 0; best = max(best, r)
            return best
        def top(y):
            r = best = 0
            for x in range(i.width):
                r = r + 1 if al.getpixel((x, y)) > 40 else 0; best = max(best, r)
            return best
        if top(box[1]) >= a.flat and top(box[1] + 3) < top(box[1]) * 1.5: bad.append(f'{n} 上方被切平（{top(box[1])}px 直線），頭或翅膀可能被切掉了')
        for side, x, d in (('左', box[0], 1), ('右', box[2] - 1, -1)):
            e, inner = run(x), run(x + 3 * d)
            if e >= a.flat and inner < e * 1.5: bad.append(f'{n} {side}邊被切平（{e}px 直線），手、翅膀或尾巴可能被切掉了')
area = [sum(i.getchannel('A').histogram()[41:]) for i in ims]; mid = sorted(area)[len(area) // 2]
for f, n in zip(fs, area):   # 切圖把兩格併成一格：角色面積會突然變兩倍
    if len(ims) >= 4 and n > mid * 1.6: bad.append(f'{os.path.basename(f)} 的角色面積是其他幀的 {n / mid:.1f} 倍，可能把兩格併成一格（畫面上有兩隻）')
if bad: sys.exit('\n'.join(bad))
rows = math.ceil(len(ims) / a.cols); sheet = Image.new('RGBA', (a.cols * a.cell, rows * a.cell), (0, 0, 0, 0))
for k, i in enumerate(ims): sheet.paste(i, (k % a.cols * a.cell, k // a.cols * a.cell))
os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True); sheet.save(a.out, 'WEBP', quality=a.quality, method=6, exact=False)
print(f'{len(ims)} 幀 → {a.out} {sheet.size} {os.path.getsize(a.out) // 1024}KB')
