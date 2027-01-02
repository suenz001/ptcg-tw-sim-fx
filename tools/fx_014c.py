#!/usr/bin/env python3
# 小秘書提供：014批第3輪特效重做3（charizardy火焰中心四面爆／gengar多錯開紫黑暗影煙／
# zygarde六角往中心收縮再爆）＋新招牌8（鬼火九焰／意志強念環列／金勾臂凝膠鉤／雙刃斬金弧／
# 魔法射擊粉藍星雨／大地粉碎岩柱／精神尖槍長矛／破壞光束暗紅光束）
# 禁身體部位；同排法最多2，方向各異。併share：不良蛙掌擊→share-fighting、伊布電光一閃→share-impact（不加rev）
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fxlib import Frame, ease, sheet
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'effects')
out = lambda k: min(1, max(0, (1 - k) / .3))

def save(key, fn, colors, mode, shake=14, stop=430, name=None, moves=None, on='target', scale=1.35):
    d = os.path.join(ROOT, key); os.makedirs(d, exist_ok=True); mp = os.path.join(d, 'meta.json')
    if os.path.exists(mp):
        m = json.load(open(mp)); m['rev'] += 1
    else:
        m = {'name': name, 'rev': 1, 'moves': moves}
    m.setdefault('style', {}).update({"colors": colors, "mode": mode, "stop": stop, "shake": shake, "builtin": False})
    sheet(fn, f'{d}/hit.webp', 16, 4, 256)
    for old in ('shot.webp', 'shot-看.png'):
        p = os.path.join(d, old)
        if os.path.exists(p): os.remove(p)
    m['layers'] = [{'file': 'hit.webp', 'cell': [256, 256], 'frames': 16, 'cols': 4, 'fps': 20,
                    'blend': 'normal', 'at': 'hit', 'on': on, 'scale': scale}]
    json.dump(m, open(mp, 'w'), ensure_ascii=False, indent=2); print(key, 'rev', m['rev'])

def drops(f, k, n, seed, x0=.5, y0=.5, spread=.38, col='#bfe9ff', grav=.25):
    for j in range(n):
        rd = random.Random(seed + j); t = (k - rd.random() * .15) / .75
        if 0 < t < 1:
            ang = rd.random() * 6.283; v = spread * (.4 + .6 * rd.random()) * ease(t)
            f.goo([(x0 + math.cos(ang) * v, y0 + math.sin(ang) * v * .8 + grav * t * t, .02 * (1 - t * .5))], col, .9 * (1 - t))

# ── 重做3 ──
def charizardy(f, k, i):  # 火焰從中心往四面八方爆開（放射火舌，非單向噴射）
    k = .04 + k * .96; a = out(k); e = ease(k / .3)
    for j in range(12):
        ang = j / 12 * 6.283 + .26
        rad = .08 + .3 * e * (0.75 + .25 * math.sin(j * 2.7))
        x, y = .5 + math.cos(ang) * rad, .5 + math.sin(ang) * rad * .88
        # 火舌朝外：用 streak 拉長 + flame 頭（flame 朝上，靠位置放射感）
        f.streak(.5, .5, ang, .05, rad + .1, .07 * (1 - k * .5), '#ff5a2f', .85 * a)
        f.flame(x, y + .05, .13 * (1 - k * .4), .2 * (1 - k * .45) * (0.8 + .3 * math.sin(i * 1.2 + j * 2)),
                '#ff7a1f' if j % 2 else '#e83a12', core='#ffe9a8', a=a, phase=i * .8 + j * 1.3)
    f.glow(.5, .5, .3 * (1 - k * .55), '#ffd6a8', .95 * a)
    f.flame(.5, .62, .3 * (1 - k * .4), .44 * e * (1 - k * .4), '#ff5a2f', core='#fff6d8', a=a, phase=i)
    drops(f, k, 22, 1100, .5, .5, .42, '#ffb52e', .12)

def gengar(f, k, i):  # 好幾個錯開的紫黑色暗影團＋煙，依序在不同位置浮現（無爪）
    k = .04 + k * .96; a = out(k)
    spots = [(.3, .32, .17), (.62, .26, .14), (.72, .55, .19), (.38, .66, .15), (.55, .45, .21), (.24, .52, .12)]
    for s, (x, y, r) in enumerate(spots):
        t = (k - s * .09) / .55
        if t <= 0: continue
        e = ease(min(1, t / .4)); rr = r * e * (1 - .3 * max(0, t - .5))
        f.smoke(x + math.sin(i * .7 + s * 2) * .02, y, rr, '#241040' if s % 2 else '#3a1a66', .95 * a, seed=120 + s)
        f.smoke(x - rr * .3, y - rr * .35, rr * .6, '#5a2ea6', .8 * a, seed=140 + s)
        f.glow(x, y, rr * .8, '#8a4dff', .45 * a)  # 暗影核心微光
    # 拖尾煙往左下散
    for j in range(7):
        t = (k - j * .05) / .7
        if 0 < t < 1:
            f.smoke(.68 - .5 * ease(t), .3 + .42 * t, .07 + .08 * t, '#2e1652', .6 * a * (1 - t), seed=160 + j)
    drops(f, k, 14, 1200, .5, .5, .36, '#b18cff', -.05)

def zygarde(f, k, i):  # 六角塊往中心收縮，再一次爆開
    k = .04 + k * .96; a = out(k)
    def hexat(x, y, r, rot, c1, c2):
        pts = [(x + math.cos(rot + q * 1.047) * r, y + math.sin(rot + q * 1.047) * r) for q in range(6)]
        f.poly(pts, c1, .95 * a)
        f.poly([(x + (px - x) * .6, y + (py - y) * .6) for px, py in pts], c2, .95 * a)
    if k < .48:  # 收縮：六角環半徑縮小、旋轉加速
        t = k / .48; rad = .42 - .3 * ease(t)
        for j in range(12):
            ang = j / 12 * 6.283 + t * 2.2
            hexat(.5 + math.cos(ang) * rad, .5 + math.sin(ang) * rad * .88,
                  .075 - .02 * t, ang + t * 3, '#1f9e2e' if j % 2 else '#57e83a', '#d8ffb0')
        f.glow(.5, .5, .08 + .16 * ease(t), '#d8ffb0', .9 * a)
        f.ring(.5, .5, rad, .03, '#57e83a', .6 * a)
    else:  # 爆開
        t = (k - .48) / .52; e = ease(t / .35)
        for j in range(16):
            rd = random.Random(1300 + j); ang = j / 16 * 6.283 + rd.random() * .25
            rad = .06 + .38 * e * (.55 + rd.random() * .65)
            hexat(.5 + math.cos(ang) * rad, .5 + math.sin(ang) * rad * .88,
                  .08 * (1 - t * .45), ang + t * 5, '#57e83a' if j % 2 else '#1f9e2e', '#eaffc8')
        f.glow(.5, .5, .34 * (1 - t * .6), '#eaffc8', .95 * a)
        f.ring(.5, .5, .1 + .36 * e, .05 * (1 - t) + .01, '#ffffff', .85 * a)
        drops(f, k, 16, 1350, .5, .5, .4, '#a8ff7a', .1)

# ── 新招牌8 ──
def ninetales_wisp(f, k, i):  # 鬼火：九團藍紫火沿弧依序亮起往右飄
    k = .04 + k * .96; a = out(k)
    for j in range(9):
        t = (k - j * .055) / .6
        if t <= 0: continue
        u = j / 8; x = .14 + .72 * u + .05 * ease(min(1, t))
        y = .72 - .48 * math.sin(u * 3.14) + math.sin(i * .9 + j * 1.7) * .025
        inten = ease(min(1, t / .35)) * (1 - .35 * max(0, t - .55))
        f.glow(x, y, .09 * inten, '#7a9bff', .8 * a * inten)
        f.flame(x, y + .06, .11 * inten, .19 * inten * (0.85 + .3 * math.sin(i * 1.1 + j * 2.1)),
                '#4a5aff' if j % 2 else '#8a4dff', core='#dbe6ff', a=a * inten, phase=i * .8 + j * 1.4)
    drops(f, k, 12, 1400, .5, .45, .36, '#a8bcff', -.12)

def azelf_will(f, k, i):  # 意志強念：念力環一列由左往右依序擴大穿過
    k = .04 + k * .96; a = out(k)
    for j in range(5):
        t = (k - j * .1) / .55
        if t <= 0: continue
        x = .18 + j * .17; e = ease(min(1, t / .45))
        f.ring(x, .5, .06 + .2 * e, .045 * (1 - t * .5), '#ff5a8a' if j == 2 else '#5ab8ff', .9 * a * (1 - .4 * t), flat=.62)
        f.ring(x, .5, .03 + .12 * e, .03, '#ffffff', .8 * a * (1 - .4 * t), flat=.62)
    f.streak(.5, .5, 0, .02, .44 * ease(k / .4), .035, '#bfe6ff', .7 * a)
    drops(f, k, 14, 1500, .55, .5, .34, '#ffc2d6', -.06)

def reuniclus_arm(f, k, i):  # 進化金勾臂：綠凝膠鉤弧由左上勾掃到右下（goo 串，無手臂）
    k = .04 + k * .96; a = out(k); e = ease(min(1, k / .5))
    blobs = []
    for j in range(16):
        u = j / 15 * e
        ang = -2.4 + u * 3.4  # 鉤弧
        x = .48 + math.cos(ang) * .34; y = .48 + math.sin(ang) * .34
        blobs.append((x, y, .045 + .075 * math.sin(u * 3.14) * (1 - .3 * k)))
    f.goo(blobs, '#58c96a', a)
    f.goo([(x, y - r * .35, r * .55) for x, y, r in blobs[3:]], '#c8f2c8', .85 * a)
    # 粉紅核心點沿弧
    for j in range(5):
        u = (j / 4) * e; ang = -2.4 + u * 3.4
        f.goo([(.48 + math.cos(ang) * .34, .48 + math.sin(ang) * .34, .035)], '#ff8ab0', a)
    drops(f, k, 16, 1600, .55, .55, .36, '#a8e8a8', .18)

def kingambit_blades(f, k, i):  # 雙刃斬：兩道金色刀弧先後交叉斬下
    k = .04 + k * .96; a = out(k)
    g1 = ease(min(1, k / .4)); g2 = ease(min(1, max(0, (k - .16) / .4)))
    f.slash(.46, .48, .4, -0.7, 2.2 * g1, '#8a6a1a', .95 * a)
    f.slash(.46, .48, .34, -0.7, 2.2 * g1, '#ffd94d', .95 * a)
    if g2 > 0:
        f.slash(.56, .52, .4, 2.2, 2.2 * g2, '#8a6a1a', .95 * a)
        f.slash(.56, .52, .34, 2.2, 2.2 * g2, '#fff0a8', .95 * a)
    f.star(.51, .5, .16 * ease(k / .35) * (1 - .4 * k), '#ffffff', .9 * a, n=8, seed=3)
    drops(f, k, 16, 1700, .5, .5, .38, '#ffd94d', .22)

def sylveon_magic(f, k, i):  # 魔法射擊：粉藍星星由左上斜雨射向右下
    k = .04 + k * .96; a = out(k)
    for j in range(18):
        rd = random.Random(1800 + j); t = (k - rd.random() * .35) / .55
        if not (0 < t < 1): continue
        x0, y0 = .08 + rd.random() * .35, .06 + rd.random() * .3
        x, y = x0 + .5 * ease(t), y0 + .5 * ease(t)
        col = '#ff8ac2' if j % 3 == 0 else ('#7ac2ff' if j % 3 == 1 else '#ffffff')
        f.star(x, y, .075 * (1 - t * .35), col, .95 * a * (1 - t * .4), n=4, seed=j + 1, inner=.3)
        f.streak(x, y, -2.36, .02, .13 * (1 - t * .5), .028, col, .7 * a * (1 - t * .4))
    f.glow(.68, .68, .2 * ease(k / .5) * (1 - .5 * k), '#ffd6ec', .8 * a)

def terrakion_earth(f, k, i):  # 大地粉碎：高岩柱由地面依序衝起＋裂痕碎石
    k = .04 + k * .96; a = out(k)
    for j, (x, h) in enumerate([(.2, .34), (.36, .52), (.52, .64), (.68, .5), (.84, .36)]):
        t = (k - j * .07) / .55
        if t <= 0: continue
        e = ease(min(1, t / .35)) * (1 - .25 * max(0, t - .6))
        f.rock(x, .9, .15, h * e, '#7a6a58' if j % 2 else '#96836a', a, seed=20 + j, lean=(j - 2) * .06)
        f.rock(x - .02, .9, .08, h * .8 * e, '#c2b096', .9 * a, seed=30 + j, lean=(j - 2) * .06)
    for j in range(18):  # 碎石上噴
        rd = random.Random(1900 + j); t = (k - rd.random() * .25) / .65
        if 0 < t < 1:
            f.shard(.15 + rd.random() * .7, .88 - .55 * t + .3 * t * t, .03 * (1 - t * .5),
                    rd.random() * 3, '#8a7a62', a * (1 - t * .5))
    f.ring(.52, .9, .12 + .34 * ease(k / .45), .04, '#e8dcc2', .55 * a, flat=.2)

def deoxys_lance(f, k, i):  # 精神尖槍：一支長念力槍由左貫穿到右＋穿透環
    k = .04 + k * .96; a = out(k); e = ease(min(1, k / .42))
    tipx = .08 + .82 * e
    # 槍身（細長三角 poly）＋槍尖
    f.poly([(.06, .47), (tipx - .16, .44), (tipx, .5), (tipx - .16, .56), (.06, .53)], '#7a3aff', .95 * a)
    f.poly([(.06, .485), (tipx - .18, .475), (tipx - .02, .5), (tipx - .18, .525), (.06, .515)], '#e6d9ff', .95 * a)
    for j in range(3):  # 螺旋念力環沿槍身
        x = .2 + j * .22 * e + .1 * e
        if x < tipx:
            f.ring(x, .5, .1 + .04 * math.sin(i + j * 2), .028, '#4ad8d8', .85 * a, flat=.45)
    if k > .42:  # 貫穿爆點
        t = (k - .42) / .58
        f.star(.84, .5, .24 * ease(t / .3) * (1 - .45 * t), '#c9a8ff', a, n=9, seed=5)
        f.glow(.84, .5, .18 * (1 - t * .6), '#ffffff', .9 * a)
    drops(f, k, 12, 2000, .7, .5, .3, '#b18cff', .05)

def yveltal_beam(f, k, i):  # 破壞光束：暗紅黑光束左→右貫穿，末端爆開
    k = .04 + k * .96; a = out(k); e = ease(min(1, k / .38))
    tipx = .06 + .8 * e; w = .13 * (1 - .35 * k) * (0.85 + .2 * math.sin(i * 1.6))
    f.poly([(.04, .5 - w), (tipx, .5 - w * .55), (tipx + .06, .5), (tipx, .5 + w * .55), (.04, .5 + w)], '#8a1220', .95 * a)
    f.poly([(.04, .5 - w * .5), (tipx, .5 - w * .28), (tipx + .04, .5), (tipx, .5 + w * .28), (.04, .5 + w * .5)], '#ff3a3a', .95 * a)
    f.poly([(.04, .5 - w * .18), (tipx, .5 - w * .1), (tipx + .02, .5), (tipx, .5 + w * .1), (.04, .5 + w * .18)], '#1a0a12', .9 * a)
    for j in range(8):  # 黑紅火花沿光束跳
        rd = random.Random(2100 + j + i * 13)
        x = .1 + rd.random() * (tipx - .12)
        f.shard(x, .5 + (rd.random() - .5) * .3, .035, rd.random() * 3, '#ff6a5a', .9 * a)
    if k > .38:
        t = (k - .38) / .62
        f.smoke(.86, .5, .2 * ease(t / .35) * (1 - .3 * t), '#3a0a14', .9 * a, seed=77)
        f.star(.86, .5, .26 * ease(t / .3) * (1 - .5 * t), '#ff8a7a', a, n=10, seed=9)
    drops(f, k, 16, 2200, .75, .5, .34, '#ff8a7a', .12)

if __name__ == '__main__':
    W = sys.argv[1:]
    def save2(key, *a, **kw):
        if not W or key in W: save(key, *a, **kw)
    save2('charizardy-inferno', charizardy, ['#ff5a2f', '#ffd6a8', '#5a1400'], 'shot', shake=17, stop=470, scale=1.5)
    save2('gengar-chaos', gengar, ['#8a4dff', '#d9c8ff', '#1a0b38'], 'shot', shake=14, scale=1.45)
    save2('zygarde-zero', zygarde, ['#57e83a', '#d8ffb0', '#0a2a0a'], 'shot', shake=16, stop=470, scale=1.45)
    save2('ninetales-wisp', ninetales_wisp, ['#6a7aff', '#dbe6ff', '#141a5a'], 'shot',
          name='鬼火', moves=['九尾|鬼火'])
    save2('azelf-will', azelf_will, ['#5ab8ff', '#ffffff', '#123a6a'], 'shot',
          name='意志強念', moves=['亞克諾姆|意志強念'])
    save2('reuniclus-arm', reuniclus_arm, ['#58c96a', '#c8f2c8', '#14401e'], 'rush',
          name='進化金勾臂', moves=['人造細胞卵|進化金勾臂'], scale=1.15)
    save2('kingambit-blades', kingambit_blades, ['#ffd94d', '#ffffff', '#4a3600'], 'rush', shake=16,
          name='雙刃斬', moves=['仆斬將軍|雙刃斬'])
    save2('sylveon-magic', sylveon_magic, ['#ff8ac2', '#ffffff', '#5a1a3e'], 'shot',
          name='魔法射擊', moves=['仙子伊布|魔法射擊'])
    save2('terrakion-earth', terrakion_earth, ['#96836a', '#f2e6cc', '#3a2e1e'], 'rush', shake=18, stop=480,
          name='大地粉碎', moves=['代拉基翁|大地粉碎'], on='ground', scale=1.45)
    save2('deoxys-lance', deoxys_lance, ['#7a3aff', '#e6d9ff', '#1a0b38'], 'shot', shake=15,
          name='精神尖槍', moves=['代歐奇希斯|精神尖槍'])
    save2('yveltal-beam', yveltal_beam, ['#ff3a3a', '#ffd0c8', '#2a050c'], 'shot', shake=17, stop=470,
          name='破壞光束', moves=['伊裴爾塔爾|破壞光束'])
    for key, add in ([] if W else [('share-fighting', ['不良蛙|掌擊']),
                     ('share-impact', ['伊布|電光一閃'])]):
        mp = os.path.join(ROOT, key, 'meta.json'); m = json.load(open(mp))
        for mv in add:
            if mv not in m['moves']: m['moves'].append(mv)
        json.dump(m, open(mp, 'w'), ensure_ascii=False, indent=2); print(key, 'moves', len(m['moves']), 'rev', m['rev'])
