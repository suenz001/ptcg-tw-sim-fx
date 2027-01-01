#!/usr/bin/env python3
"""上傳前自己驗收：攻擊、受擊每一格和官方卡圖排在同一張。  python3 tools/compare.py <代號> [輸出.png]（沒寫就存 /tmp/<代號>-比對.png）"""
import io, json, sys, urllib.request
from PIL import Image, ImageDraw
k = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else f'/tmp/{k}-比對.png'; m = json.load(open(f'fx/{k}/meta.json', encoding='utf8')); W, H = m['cell']; n = {x['name']: x['image'] for x in json.load(open('names.json', encoding='utf8'))}
A, B = (Image.open(f'fx/{k}/{m["actions"][a]["file"]}').convert('RGBA') for a in ('attack', 'hurt')); u = 'https://suenz001.github.io/ptcg-tw-sim-img/w450/' + n[m['cards'][0]].split('/')[-1].replace('.png', '.webp')
card = Image.open(io.BytesIO(urllib.request.urlopen(u).read())).convert('RGB'); c = Image.new('RGB', (A.width + 560, A.height + B.height), (150, 165, 190)); c.paste(A, (0, 0), A); c.paste(B, (0, A.height), B); c.paste(card.resize((560, 560 * card.height // card.width)), (A.width, 0))
d = ImageDraw.Draw(c); a = m['actions']['attack']; f = a['hit'] - 1; x, y = f % a['cols'] * W, f // a['cols'] * H; d.rectangle((x + 2, y + 2, x + W - 3, y + H - 3), outline=(255, 40, 40), width=5); c.save(out); print(out, '（紅框是打中那一幀）')
