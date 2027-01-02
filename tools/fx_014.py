#!/usr/bin/env python3
# 小秘書提供：014批特效重做4（wellspring水流左噴右水花goo／floatzel水花下往上／share-dragon碎石螺旋／meowth地上後散塵土）
# ＋新招牌7（絕對零度冰晶收縮／純真火焰白焰柱／勝利象徵念力環／雪花冰落雪／火人加農炮火球／暴風雪斜掃／短路閃電下劈）
# 禁身體部位；同排法最多2，方向各異：左→右、下→上、螺旋、後散、收縮、上竄、環擴、上→下、左→右火球、斜掃、下劈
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
    # 移除舊 shot 層檔案殘留（meowth/share-dragon 舊 shot 不再用）
    for old in ('shot.webp', 'shot-看.png'):
        p = os.path.join(d, old)
        if os.path.exists(p): os.remove(p)
    m['layers'] = [{'file': 'hit.webp', 'cell': [256, 256], 'frames': 16, 'cols': 4, 'fps': 20,
                    'blend': 'normal', 'at': 'hit', 'on': on, 'scale': scale}]
    json.dump(m, open(mp, 'w'), ensure_ascii=False, indent=2); print(key, 'rev', m['rev'])

def drops(f, k, n, seed, x0=.5, y0=.5, spread=.38, col='#bfe9ff', grav=.25, up=0):
    for j in range(n):
        rd = random.Random(seed + j); t = (k - rd.random() * .15) / .75
        if 0 < t < 1:
            ang = rd.random() * 6.283; v = spread * (.4 + .6 * rd.random()) * ease(t)
            f.goo([(x0 + math.cos(ang) * v, y0 + math.sin(ang) * v * .8 - up * t + grav * t * t, .02 * (1 - t * .5))], col, .9 * (1 - t))

# 1 wellspring-pump: 左噴右水流，前端撞開水花 goo 不規則
def wellspring(f, k, i):
    k = .06 + k * .94; a = out(k); e = ease(k / .22)
    # 水流主體：左細右粗 goo 串，邊緣抖動不規則
    blobs = []
    for j in range(9):
        t = j / 8; x = .06 + .52 * t * e
        y = .5 + math.sin(t * 7 + i * 1.3) * .035 * t
        r = (.035 + .075 * t) * (1 - .35 * k) * (0.85 + .3 * math.sin(j * 2.7 + i))
        blobs.append((x, y, max(.012, r)))
    f.goo(blobs, '#1f8fe8', a)
    f.goo([(x, y - r * .35, r * .55) for x, y, r in blobs[3:]], '#7fd0ff', .8 * a)
    # 前端撞開水花：向右扇形散開
    hx = .06 + .58 * e
    splash = []
    for j in range(14):
        rd = random.Random(300 + j); ang = (rd.random() - .5) * 2.2; t = ease(min(1, k / .5))
        splash.append((hx + math.cos(ang) * .26 * t * (.5 + rd.random() * .7),
                       .5 + math.sin(ang) * .34 * t, .045 * (1 - k * .6) * (.6 + rd.random() * .8)))
    f.goo(splash, '#aee6ff', .95 * a)
    drops(f, k, 16, 310, hx, .5, .3, '#dff6ff', .3)

# 2 floatzel-waterfall: 大量水花由下往上衝，不直矩形（寬窄不一水柱簇+頂端散花）
def waterfall(f, k, i):
    k = .06 + k * .94; a = out(k); e = ease(k / .25)
    for c, (cx, w, hgt, col) in enumerate([(.32, .09, .62, '#1f9fe0'), (.5, .13, .8, '#35b6e8'), (.68, .08, .55, '#7fd0ff')]):
        blobs = []
        for j in range(7):
            t = j / 6; y = .92 - hgt * e * t
            x = cx + math.sin(t * 6 + i * 1.1 + c * 2) * .03 * t
            r = w * (1 - .45 * t) * (0.8 + .4 * math.sin(j * 3.1 + i + c))
            blobs.append((x, y, max(.015, r)))
        f.goo(blobs, col, a)
    # 頂端水花散開往下掉
    splash = []
    for j in range(16):
        rd = random.Random(400 + j); cx = [.32, .5, .68][j % 3]
        t = ease(min(1, max(0, (k - .1) / .6)))
        splash.append((cx + (rd.random() - .5) * .34 * t, .92 - [.62, .8, .55][j % 3] * e - .06 + .3 * t * t,
                       .04 * (1 - k * .5) * (.6 + rd.random() * .8)))
    f.goo(splash, '#c8f2ff', .95 * a)
    # 底部水花圈
    f.goo([(.5 + math.cos(j / 10 * 6.283) * .3, .9 + math.sin(j / 10 * 6.283) * .05, .045) for j in range(10)], '#aee6ff', .8 * a)

# 3 share-dragon: 碎石 rock/shard 沿螺旋飛出，煙只留一點
def dragon(f, k, i):
    k = .06 + k * .94; a = out(k); e = ease(k / .3)
    f.smoke(.5, .66, .1 * e + .03 * k, '#8a6a4a', .22 * a, seed=5)  # 一點煙
    for j in range(26):
        rd = random.Random(500 + j)
        t = (k - rd.random() * .12) / .8
        if not 0 < t < 1: continue
        ang = j * 2.4 + t * 5.5  # 螺旋
        rad = .06 + .36 * ease(t)
        x, y = .5 + math.cos(ang) * rad, .52 + math.sin(ang) * rad * .78 - .12 * t
        sz = .085 * (1 - t * .4) * (.7 + rd.random() * .7)
        if j % 3 == 0:
            f.rock(x, y + sz, sz * 1.5, sz * 2.1, '#a9743f', a * (1 - t * .4), seed=j + 3, lean=math.cos(ang) * .5)
        else:
            f.shard(x, y, sz, ang + 1.2, '#c98a4d' if j % 2 else '#8a5a30', a * (1 - t * .4))
    for j in range(14):  # 小碎石粒
        rd = random.Random(560 + j); t = (k - rd.random() * .2) / .7
        if 0 < t < 1:
            ang = j * 2.4 + t * 5.5
            f.shard(.5 + math.cos(ang) * (.1 + .38 * ease(t)), .52 + math.sin(ang) * .3 * ease(t) - .1 * t,
                    .038 * (1 - t), ang, '#e0aa6a', a * (1 - t))

# 4 meowth-flee: 地上往後（左）散開塵土 smoke
def flee(f, k, i):
    k = .06 + k * .94; a = out(k); e = ease(k / .3)
    # 塵土由右（腳下）往左後方擴散，貼地面
    for j in range(9):
        t = j / 8
        x = .78 - .62 * e * t
        y = .8 - .1 * t * e + math.sin(j * 2.3) * .02
        r = (.07 + .15 * t) * (0.75 + .5 * e)
        f.smoke(x, y, r, '#c9a86a' if j % 2 else '#a98a52', (.85 - .45 * t) * a, seed=20 + j)
    for j in range(18):  # 揚起土粒往左飛
        rd = random.Random(600 + j); t = (k - rd.random() * .25) / .65
        if 0 < t < 1:
            f.shard(.75 - .55 * ease(t) * (.5 + rd.random() * .7), .82 - .22 * t + .18 * t * t,
                    .026 * (1 - t), rd.random() * 3, '#8a6f3f', a * (1 - t))
    f.ring(.72, .86, .16 * e + .04, .05, '#e8d6a8', .5 * a, flat=.28)

# 新招牌
def vanilluxe_zero(f, k, i):  # 絕對零度：冰晶由外往中心收縮凍結
    k = .06 + k * .94; a = out(k)
    for j in range(18):
        rd = random.Random(700 + j); ang = j / 18 * 6.283 + rd.random() * .2
        rad = .44 - .3 * ease(min(1, k / .45)) + .05 * max(0, k - .6)
        f.shard(.5 + math.cos(ang) * rad, .5 + math.sin(ang) * rad * .85, .075 * (1 - k * .35),
                ang + math.pi, '#9fdcff' if j % 2 else '#e6f7ff', a)
    f.ring(.5, .5, .42 - .28 * ease(min(1, k / .45)), .045, '#c8f2ff', .8 * a)
    f.goo([(.5, .5, .1 * ease(min(1, k / .4)) * (1 - k * .4))], '#eafaff', .9 * a)
    drops(f, k, 12, 730, .5, .5, .34, '#ffffff', .12)

def reshiram_flame(f, k, i):  # 純真火焰：白藍焰柱上竄
    k = .06 + k * .94; a = out(k); e = ease(k / .22)
    for j, (x, w, h) in enumerate([(.3, .2, .55), (.5, .27, .78), (.7, .2, .6)]):
        f.flame(x, .9, w, h * e * (1 - .3 * k), '#3f8fe8', core='#ffffff', a=a, phase=i * .7 + j * 2)
    for j in range(16):
        rd = random.Random(800 + j); t = (k - rd.random() * .2) / .7
        if 0 < t < 1:
            f.glow(.3 + rd.random() * .4, .88 - .68 * t, .035 * (1 - t), '#bfe6ff', a * (1 - t))

def sigilyph_symbol(f, k, i):  # 勝利象徵：念力同心環擴張+晶片繞圈
    k = .06 + k * .94; a = out(k)
    for j in range(3):
        t = (k - j * .14) / .6
        if 0 < t < 1:
            f.ring(.5, .5, .1 + .34 * ease(t), .05 * (1 - t) + .012, ['#ff5fa8', '#b45fff', '#ffd24d'][j], .95 * a * (1 - t * .5))
    for j in range(12):
        ang = j / 12 * 6.283 + k * 4.5
        rad = .3 + .07 * math.sin(k * 9 + j)
        f.shard(.5 + math.cos(ang) * rad, .5 + math.sin(ang) * rad * .85, .045 * (1 - k * .4), ang + 1.57,
                '#e0aaff' if j % 2 else '#ffe08a', a)
    f.glow(.5, .5, .16 * (1 - k * .6), '#ff8ac2', .8 * a)

def vanillite_snow(f, k, i):  # 雪花冰：雪花由上往下落
    k = .06 + k * .94; a = out(k)
    for j in range(26):
        rd = random.Random(900 + j); t = (k * 1.15 + rd.random() * .3) % 1.15
        x = .14 + rd.random() * .72 + math.sin(t * 7 + j) * .035
        y = .06 + .82 * t
        f.shard(x, y, .062 * (.7 + rd.random() * .7) * (1 - max(0, t - .85) * 4), j * 1.1 + k * 3,
                '#ffffff' if j % 3 else '#aee6ff', a * .95)
    f.goo([(.3,.9,.09*ease(min(1,k/.5)) ),(.5,.92,.11*ease(min(1,k/.5)) ),(.7,.9,.09*ease(min(1,k/.5)) )], '#eafaff', .8 * a)

def darmanitan_cannon(f, k, i):  # 火人加農炮：火球左→右飛撞爆
    k = .06 + k * .94; a = out(k); e = ease(k / .3)
    hx = .14 + .5 * e
    for j in range(6):  # 尾焰
        t = j / 5
        f.flame(hx - .08 - .22 * t, .58, .22 * (1 - t * .6), .42 * (1 - t * .55) * (1 - k * .35),
                '#ff5a2f', core='#ffd24d', a=a * (1 - t * .55), phase=i * .8 + j)
    f.goo([(hx, .5, .17 * (1 - k * .3))], '#ff7a2f', a)
    f.goo([(hx + .03, .47, .1 * (1 - k * .3))], '#ffd24d', a)
    if k > .32:  # 撞爆火花向右扇
        for j in range(14):
            rd = random.Random(1000 + j); ang = (rd.random() - .5) * 2.4; t = ease(min(1, (k - .32) / .5))
            f.shard(hx + .08 + math.cos(ang) * .28 * t, .5 + math.sin(ang) * .34 * t,
                    .04 * (1 - t * .5), ang, '#ffb52e' if j % 2 else '#ff5a2f', a * (1 - t * .4))

def vanillish_blizzard(f, k, i):  # 暴風雪：斜向雪流左上→右下掃
    k = .06 + k * .94; a = out(k); e = ease(k / .28)
    for j in range(34):
        rd = random.Random(1100 + j)
        t = (k * 1.2 + rd.random() * .35) % 1.2
        x = .02 + .9 * t; y = .12 + rd.random() * .55 + .22 * t
        f.streak(x, y, .42, 0, .2 + .12 * rd.random(), .05, '#dff6ff', .85 * a * (1 - max(0, t - .9) * 5))
        f.shard(x + .08, y + .03, .055 * (.7 + rd.random() * .7), .42 + j, '#ffffff' if j % 2 else '#9fdcff', a)
    f.goo([(.78, .78, .12 * e * (1 - k * .4)), (.62, .85, .09 * e * (1 - k * .4))], '#eafaff', .7 * a)

def joltik_short(f, k, i):  # 劈哩啪啦短路：閃電由上往下劈分支
    k = .06 + k * .94; a = out(k)
    for j, x in enumerate([.3, .5, .7]):
        t = (k - j * .1) / .55
        if 0 < t < 1:
            f.bolt(x, .05, x + (0.08 if j % 2 else -0.08), .05 + .78 * ease(min(1, t / .35)),
                   seed=i * 3 + j + 1, w=.02, color='#ffd24d', a=a * (1 - t * .45))
            f.bolt(x, .42, x + (.2 if j % 2 else -.2), .68, seed=i * 5 + j + 7, w=.012, color='#ffe98a', a=.8 * a * (1 - t * .45))
    for j in range(16):
        rd = random.Random(1200 + j); t = (k - rd.random() * .2) / .7
        if 0 < t < 1:
            f.glow(.24 + rd.random() * .52, .8 - .1 * t, .03 * (1 - t), '#fff3b0', a * (1 - t))
    f.ring(.5, .84, .3 * ease(min(1, k / .4)), .04, '#ffd24d', .55 * a, flat=.3)

if __name__ == '__main__':
    save('wellspring-pump', wellspring, ['#2f9eff', '#c8f2ff', '#062a5a'], 'shot', 14, 430)
    save('floatzel-waterfall', waterfall, ['#35b6e8', '#e8feff', '#0b3a5c'], 'rush', 13, 440)
    save('share-dragon', dragon, ['#c98a4d', '#ffe0b8', '#3a2410'], 'rush', 14, 420)
    save('meowth-flee', flee, ['#e8c860', '#fff3cf', '#5a4410'], 'rush', 10, 340, on='ground', scale=1.45)
    save('vanilluxe-zero', vanilluxe_zero, ['#7fd0ff', '#eafaff', '#0b3a5c'], 'shot', 16, 480, name='絕對零度', moves=['N的多多冰|絕對零度'])
    save('reshiram-flame', reshiram_flame, ['#3f8fe8', '#ffffff', '#0b2a5a'], 'shot', 15, 460, name='純真火焰', moves=['N的萊希拉姆|純真火焰'], on='ground', scale=1.45)
    save('sigilyph-symbol', sigilyph_symbol, ['#ff5fa8', '#ffd24d', '#2a0b38'], 'shot', 13, 430, name='勝利象徵', moves=['N的象徵鳥|勝利象徵'])
    save('vanillite-snow', vanillite_snow, ['#aee6ff', '#ffffff', '#0b3a5c'], 'shot', 10, 360, name='雪花冰', moves=['N的迷你冰|雪花冰'], on='ground', scale=1.45)
    save('darmanitan-cannon', darmanitan_cannon, ['#ff5a2f', '#ffd24d', '#5a1400'], 'shot', 16, 470, name='火人加農炮', moves=['N的達摩狒狒|火人加農炮'])
    save('vanillish-blizzard', vanillish_blizzard, ['#9fdcff', '#ffffff', '#0b3a5c'], 'shot', 14, 450, name='暴風雪', moves=['N的雙倍多多冰|暴風雪'])
    save('joltik-short', joltik_short, ['#ffd24d', '#fff3b0', '#5a4410'], 'rush', 13, 420, name='劈哩啪啦短路', moves=['N的電電蟲|劈哩啪啦短路'], on='ground', scale=1.45)
    # 併 share（不加 rev、第一招不動）
    for key, mv in [('share-claw-dark', 'N的扒手貓|暗槓'), ('share-claw-dark', 'N的索羅亞|抓'), ('share-fire', 'N的火紅不倒翁|火焰')]:
        mp = os.path.join(ROOT, key, 'meta.json'); m = json.load(open(mp))
        if mv not in m['moves']: m['moves'].append(mv)
        json.dump(m, open(mp, 'w'), ensure_ascii=False, indent=2); print(key, 'add', mv, 'rev', m['rev'])
