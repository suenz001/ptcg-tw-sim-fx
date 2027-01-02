#!/usr/bin/env python3
"""特效放到對戰畫面上看（每個特效一列：飛過去、打中第 1 格、0.1、0.25、0.45、0.7 秒）。
  python3 tools/fx_preview.py <代號> <代號>…   --no=005 → reports/005-特效.jpg（沒寫 --no 就是 特效.jpg）
  python3 tools/fx_preview.py --guess [代號…]  → reports/猜.jpg：只放打中 0.15 秒的一格、不寫名字，用來檢查「不看名字猜不猜得出是什麼招」「有沒有兩個長得一樣」"""
import json, os, sys
from PIL import Image, ImageChops, ImageDraw
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); X = json.load(open(os.path.join(R, 'index.json'), encoding='utf8')); os.makedirs(os.path.join(R, 'reports'), exist_ok=True)
NO = next((a[5:] + '-' for a in sys.argv if a.startswith('--no=')), ''); args = [a for a in sys.argv[1:] if not a.startswith('--')] or sorted(os.listdir(os.path.join(R, 'effects'))); W, H, B = 640, 340, 250
def cell(path, c, r, n, i): im = Image.open(path).convert('RGBA'); return im.crop((i % c * n[0], i // c * n[1], i % c * n[0] + n[0], i // c * n[1] + n[1]))
def mon(key, hurt, i): a = 'hurt' if hurt else 'attack'; m = X['items'][key]; d = m['actions'][a]; im = cell(f'{R}/fx/{key}/{d["file"]}', d['cols'], 0, (384, 384), min(i, d['frames'] - 1)).resize((B, B)); return im.transpose(Image.FLIP_LEFT_RIGHT) if hurt else im
def scene(key, t):
    m = json.load(open(f'{R}/effects/{key}/meta.json', encoding='utf8')); card = (m.get('moves') or [''])[0].split('|')[0]; me = next((k for k, v in X['items'].items() if card in v['cards']), 'mega-lucario'); foe = 'mega-dragonite' if me != 'mega-dragonite' else 'archaludon'
    bg = Image.new('RGBA', (W, H), (9, 11, 20, 255)); rush = m.get('style', {}).get('mode') == 'rush'; hit = t >= 0
    bg.alpha_composite(mon(me, False, X['items'][me]['actions']['attack']['hit'] - 1), (190 if rush and hit else 40, H - B - 20)); bg.alpha_composite(mon(foe, True, 1 if hit else 0), (350, H - B - 20)); tx, ty = 475, H - 20 - B * .42
    for l in m.get('layers', []):
        w, h = l['cell']; s = B * l.get('scale', 1)
        if l['at'] == 'shot' and not hit: q, i = -t, int((.4 + t) * l['fps']); px = 190 + (tx - 190) * (1 + t / .4); py = ty
        elif l['at'] == 'hit' and hit and t * 1000 >= l.get('delay', 0): i = int((t - l.get('delay', 0) / 1000) * l['fps']); px, py = tx, ty
        else: continue
        if l.get('on') == 'attacker': px = 165
        if i >= l['frames']: continue
        im = cell(f'{R}/effects/{key}/{l["file"]}', l['cols'], 0, (w, h), i).resize((int(s), int(s * h / w))); px += l.get('dx', 0) * B; py += l.get('dy', 0) * B
        if l.get('on') == 'ground': py = H - 20 - im.height / 2
        lay = Image.new('RGBA', (W, H)); lay.paste(im, (int(px - im.width / 2), int(py - im.height / 2)))
        if l.get('blend') == 'normal': bg.alpha_composite(lay)
        else: bk = Image.new('RGBA', (W, H), (0, 0, 0, 255)); bk.alpha_composite(lay); bg = ImageChops.add(bg, bk); bg.putalpha(255)
    return bg.convert('RGB')
if '--guess' in sys.argv:
    c = 4; out = Image.new('RGB', (c * 480, -(-len(args) // c) * 255)); d = ImageDraw.Draw(out)
    for n, k in enumerate(args): out.paste(scene(k, .15).resize((480, 255)), (n % c * 480, n // c * 255)); d.text((n % c * 480 + 8, n // c * 255 + 6), str(n + 1), fill='#fff')
    p = f'{R}/reports/猜.jpg'; print('\n'.join(f'{n + 1} {k}' for n, k in enumerate(args)))
else:
    T = [-.15, 0, .1, .25, .45, .7]; out = Image.new('RGB', (len(T) * 400, len(args) * 212)); d = ImageDraw.Draw(out)
    for n, k in enumerate(args):
        for j, t in enumerate(T): out.paste(scene(k, t).resize((400, 212)), (j * 400, n * 212))
        d.text((6, n * 212 + 4), k, fill='#fff')
    p = f'{R}/reports/{NO}特效.jpg'
out.save(p, quality=82); print(p, out.size)
