#!/usr/bin/env python3
# 小秘書提供：014批第2輪特效重做4（wugtrio三股水流依序撞／snorlax地面矮塵浪裂痕／
# golisopod四爪兩兩交叉／chandelure紫火方形迴圈）＋新招牌7（磁力爆破收縮爆／家族行軍
# 地面塵列／暗冥強擊暗星／棉花之翼棉絮羽／雷電球電球滾／蟲蟲恐慌蜂巢六角散／三首啃咬三組牙）
# 禁身體部位；同排法最多2，方向各異。併share：齒輪兒/齒輪組→share-metal、一對鼠→share-impact（不加rev）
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

# ── 重做4 ──
def wugtrio(f, k, i):  # 三股水流依序（上→中→下）左噴右，前端撞散水花
    k = .04 + k * .96; a = out(k)
    for s, (y0, col, lite) in enumerate([(.27, '#1f8fe8', '#aee6ff'), (.5, '#12b5c9', '#c8fbff'), (.73, '#ffd94d', '#fff3b0')]):
        t = (k - s * .13) / .55
        if t <= 0: continue
        e = ease(min(1, t / .45)); hx = .05 + .62 * e
        blobs = []
        for j in range(14):
            tt = j / 13; x = .05 + (hx - .05) * tt
            y = y0 + math.sin(tt * 6 + i * 1.4 + s * 2) * .025 * tt
            r = (.04 + .055 * tt) * (1 - .3 * max(0, t - .5)) * (0.85 + .3 * math.sin(j * 2.9 + i))
            blobs.append((x, y, max(.01, r)))
        f.goo(blobs, col, a)
        f.goo([(x, y - r * .35, r * .55) for x, y, r in blobs[3:]], lite, .8 * a)
        if t > .4:  # 前端撞散
            sp = ease(min(1, (t - .4) / .45))
            splash = []
            for j in range(12):
                rd = random.Random(100 + s * 40 + j); ang = (rd.random() - .5) * 2.4
                splash.append((hx + .04 + math.cos(ang) * .2 * sp * (.5 + rd.random() * .7),
                               y0 + math.sin(ang) * .17 * sp, .038 * (1 - t * .45) * (.6 + rd.random() * .8)))
            f.goo(splash, lite, .95 * a)

def snorlax(f, k, i):  # 地面矮塵浪往兩旁擴散＋低裂痕，無高尖岩
    k = .05 + k * .95; a = out(k); e = ease(k / .3)
    # 裂痕：地面放射低折線（poly 細長三角貼地）
    for j, ang in enumerate([-.15, .12, 2.95, 3.25, -.55, 3.6]):
        L = .42 * e * (0.75 + .1 * (j % 3)); x1, y1 = .5 + math.cos(ang) * L, .86 + math.sin(ang) * L * .32
        mx, my = .5 + math.cos(ang + .18) * L * .55, .86 + math.sin(ang + .18) * L * .18
        w = .024 * (1 - k * .4)
        f.poly([(.5, .86 - w), (mx, my - w * .6), (x1, y1), (mx, my + w * .6), (.5, .86 + w)], '#4a3826', .95 * a)
    # 矮塵浪：兩旁低矮 smoke 串往外推
    for side in (-1, 1):
        for j in range(5):
            t = j / 4; x = .5 + side * (.08 + .38 * e * t)
            y = .84 - .05 * math.sin(t * 3.1) * e
            r = (.06 + .1 * t) * (0.7 + .5 * e) * (1 - .25 * k)
            f.smoke(x, y, r, '#c9b18a' if j % 2 else '#a68d63', (.85 - .4 * t) * a, seed=30 + j + (0 if side < 0 else 9))
    for j in range(20):  # 低揚土粒往兩旁
        rd = random.Random(200 + j); t = (k - rd.random() * .2) / .7
        if 0 < t < 1:
            side = 1 if j % 2 else -1
            f.shard(.5 + side * .45 * ease(t) * (.4 + rd.random() * .7), .85 - .16 * t + .13 * t * t,
                    .024 * (1 - t), rd.random() * 3, '#8a6f4a', a * (1 - t))
    f.ring(.5, .87, .14 + .3 * e, .045, '#e8d6a8', .55 * a, flat=.24)

def golisopod(f, k, i):  # 四道爪痕兩兩交叉（兩組 X），先後劃出
    k = .05 + k * .95; a = out(k)
    g1 = ease(min(1, k / .35)); g2 = ease(min(1, max(0, (k - .14) / .35)))
    # 第一組 X（左上→右下 與 左下→右上，各一道，n=1）
    f.claw(.44, .42, .34, .72, '#0e7a5f', a, n=1, grow=g1)
    f.claw(.44, .42, .34, -.72, '#12a37c', a, n=1, grow=g1)
    # 第二組 X 錯開右下
    if g2 > 0:
        f.claw(.58, .6, .33, .72, '#0e7a5f', a, n=1, grow=g2)
        f.claw(.58, .6, .33, -.72, '#39d0a5', a, n=1, grow=g2)
    drops(f, k, 10, 260, .5, .5, .3, '#bff5e2', .18)

def chandelure(f, k, i):  # 紫火沿方形迴圈路線依序亮起
    k = .04 + k * .96; a = out(k)
    # 方形路徑點（順時針），亮起進度 head 沿路徑走，尾跡漸暗
    pts = []
    for t in [j / 24 for j in range(24)]:
        p = t * 4; seg = int(p) % 4; u = p - int(p)
        corners = [(.22, .24), (.78, .24), (.78, .8), (.22, .8)]
        x0, y0 = corners[seg]; x1, y1 = corners[(seg + 1) % 4]
        pts.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u))
    head = ease(min(1, k / .55)) * 24
    for j, (x, y) in enumerate(pts):
        d = head - j
        if d < 0: continue
        inten = max(.18, 1 - d / 14) * a
        h = .11 * inten * (0.8 + .35 * math.sin(i * 1.3 + j * 1.7)) * (1 - .3 * k)
        f.glow(x, y, .055 * inten + .015, '#a678ff', .8 * inten)
        f.flame(x, y + .04, .085 * inten + .025, max(.03, h), '#7a3aff', core='#e6d9ff', a=inten, phase=i * .8 + j)
    if head >= 24:  # 迴圈閉合後中心紫火升起
        f.flame(.5, .78, .3, .42 * ease(min(1, (k - .5) / .3)) * (1 - .35 * k), '#8a4dff', core='#f2eaff', a=a, phase=i * .9)
    drops(f, k, 10, 300, .5, .5, .34, '#c9a8ff', -.1)

# ── 新招牌7 ──
def klinklang_mag(f, k, i):  # 磁力爆破：金屬片往中心收縮再爆開
    k = .05 + k * .95; a = out(k)
    if k < .45:
        rad = .44 - .3 * ease(k / .45)
        for j in range(20):
            ang = j / 20 * 6.283 + k * 3
            f.shard(.5 + math.cos(ang) * rad, .5 + math.sin(ang) * rad * .85, .06, ang + math.pi,
                    '#c8ccd4' if j % 2 else '#5fd8c9', a)
        f.ring(.5, .5, rad, .04, '#9fe8dc', .7 * a)
    else:
        t = (k - .45) / .55; e = ease(t / .4)
        for j in range(26):
            rd = random.Random(400 + j); ang = j / 26 * 6.283 + rd.random() * .2
            rad = .1 + .36 * e * (.6 + rd.random() * .6)
            f.shard(.5 + math.cos(ang) * rad, .5 + math.sin(ang) * rad * .85, .07 * (1 - t * .4), ang,
                    '#e8ecf2' if j % 3 else '#5fd8c9', a * (1 - t * .4))
        f.glow(.5, .5, .3 * (1 - t * .6), '#bff5ec', .9 * a)
        f.ring(.5, .5, .12 + .34 * e, .05 * (1 - t) + .01, '#ffffff', .8 * a)

def maushold_march(f, k, i):  # 家族行軍：地面塵團一列依序左→右推進
    k = .05 + k * .95; a = out(k)
    for j in range(6):
        t = (k - j * .09) / .5
        if t <= 0: continue
        x = .14 + j * .14; e = ease(min(1, t / .4))
        f.smoke(x, .84 - .04 * math.sin(i + j * 2), (.05 + .09 * e) * (1 - .3 * k),
                '#d8c9a8' if j % 2 else '#b8a37e', .85 * a, seed=50 + j)
        if .3 < t < .9:
            f.star(x + .05, .68, .07 * (1 - abs(t - .6)), '#ffd94d', .8 * a, n=7, seed=j + 3)
    f.ring(.5, .88, .1 + .32 * ease(k / .5), .04, '#e8d6a8', .5 * a, flat=.22)

def urshifu_strike(f, k, i):  # 暗冥強擊：一記巨大暗紫撞擊星＋左側收束光條
    k = .05 + k * .95; a = out(k); e = ease(k / .25)
    for j in range(9):  # 左方光條收束到撞擊點
        ang = math.pi + (j - 4) * .16
        f.streak(.58, .5, ang, .12 * e, (.2 + .3 * e) * (0.7 + .06 * abs(j - 4)), .05, '#8a4dff', .8 * a * (1 - k * .5))
    f.star(.58, .5, .34 * e * (1 - .3 * k), '#2a1450', a, n=11, seed=7, inner=.5)
    f.star(.58, .5, .22 * e * (1 - .3 * k), '#7a3aff', a, n=11, seed=7, inner=.5)
    f.glow(.58, .5, .2 * (1 - k * .6), '#ffb52e', .9 * a)
    drops(f, k, 14, 500, .58, .5, .34, '#c9a8ff', .15)

def altaria_wing(f, k, i):  # 棉花之翼：白棉絮團斜掃＋藍羽毛
    k = .05 + k * .95; a = out(k); e = ease(k / .35)
    for j in range(7):
        t = j / 6; x = .12 + .68 * e * t + .08 * t
        y = .3 + .42 * t - .1 * math.sin(t * 3.4 + i * .6)
        f.smoke(x, y, (.07 + .11 * math.sin(t * 3.14)) * (1 - .25 * k), '#ffffff' if j % 2 else '#dcefff', .92 * a, seed=70 + j)
    for j in range(12):
        rd = random.Random(600 + j); t = (k - rd.random() * .2) / .7
        if 0 < t < 1:
            f.leaf(.15 + .65 * ease(t), .28 + .5 * rd.random() + .12 * t, .07 * (1 - t * .4),
                   .6 + rd.random(), '#7fc8f0' if j % 2 else '#ffffff', a * (1 - t * .4))

def magneton_volt(f, k, i):  # 雷電球：電球左→右滾，閃電繞球跳動
    k = .05 + k * .95; a = out(k); e = ease(k / .5); cx = .16 + .56 * e; cy = .5 + math.sin(k * 9) * .03
    for j in range(5):  # 尾跡電弧
        f.bolt(cx - .1 - j * .07, cy - .12 + j * .05, cx - .04 - j * .07, cy + .1 - j * .04,
               seed=i * 3 + j, w=.014, color='#ffd94d', a=.7 * a)
    f.goo([(cx, cy, .17 * (1 - .25 * k))], '#ffcf2e', a)
    f.goo([(cx + .03, cy - .04, .1 * (1 - .25 * k))], '#fff3b0', a)
    for j in range(6):  # 繞球閃電
        ang = j / 6 * 6.283 + i * .9
        f.bolt(cx + math.cos(ang) * .14, cy + math.sin(ang) * .14,
               cx + math.cos(ang + .5) * .27, cy + math.sin(ang + .5) * .27,
               seed=i * 5 + j + 11, w=.016, color='#ffe98a', a=a)
    if k > .5:
        drops(f, k, 12, 700, cx + .1, cy, .26, '#fff3b0', .2)

def combee_panic(f, k, i):  # 蟲蟲恐慌：琥珀蜂巢六角往外散開翻滾
    k = .05 + k * .95; a = out(k); e = ease(k / .4)
    for j in range(14):
        rd = random.Random(800 + j); ang = j / 14 * 6.283 + rd.random() * .4
        rad = .06 + .36 * e * (.55 + rd.random() * .65)
        x, y = .5 + math.cos(ang) * rad, .5 + math.sin(ang) * rad * .82 - .06 * k + .1 * k * k
        r = .075 * (1 - k * .35) * (.7 + rd.random() * .6); rot = ang + k * (3 + j % 3)
        hexpts = [(x + math.cos(rot + q * 1.047) * r, y + math.sin(rot + q * 1.047) * r) for q in range(6)]
        f.poly(hexpts, '#b87700' if j % 2 else '#e8a81c', .95 * a)
        f.poly([(x + (px - x) * .62, y + (py - y) * .62) for px, py in hexpts], '#ffd94d', .95 * a)
    for j in range(8):
        rd = random.Random(850 + j); t = (k - rd.random() * .2) / .7
        if 0 < t < 1:
            f.leaf(.5 + math.cos(j * 2.4) * .4 * ease(t), .5 + math.sin(j * 2.4) * .3 * ease(t),
                   .055 * (1 - t * .4), j * 1.3 + k * 4, '#7ac74f', a * (1 - t * .4))

def hydreigon_bite(f, k, i):  # 三首啃咬：三組牙上下中依序咬合
    k = .05 + k * .95; a = out(k)
    for s, (x, y, sz) in enumerate([(.42, .26, .2), (.62, .5, .24), (.42, .74, .2)]):
        t = (k - s * .16) / .6
        if t <= 0: continue
        bite = ease(min(1, t / .4)) * (1 - .35 * max(0, t - .55))
        f.jaws(bite, x=x, y=y, size=sz, color='#f4f1ea', a=a, n=5)
        f.smoke(x - .12, y, .11 * (1 - k * .4), '#3a2a5a', .5 * a, seed=90 + s)
    drops(f, k, 12, 900, .55, .5, .32, '#c95fff', .18)

if __name__ == '__main__':
    W = sys.argv[1:]
    def save2(key, *a, **kw):
        if not W or key in W: save(key, *a, **kw)
    save2('wugtrio-cannon', wugtrio, ['#1f8fe8', '#c8fbff', '#0a2a5a'], 'shot', shake=15)
    save2('snorlax-slam', snorlax, ['#c9b18a', '#f2e6c8', '#4a3826'], 'rush', shake=18, stop=480, on='ground', scale=1.45)
    save2('golisopod-claws', golisopod, ['#12a37c', '#d8fff2', '#063d2c'], 'rush', shake=15)
    save2('chandelure-maze', chandelure, ['#7a3aff', '#e6d9ff', '#1a0b38'], 'shot', on='ground', scale=1.4)
    save2('klinklang-magnetic', klinklang_mag, ['#5fd8c9', '#ffffff', '#1a3a3a'], 'shot',
         name='磁力爆破', moves=['N的齒輪怪|磁力爆破'])
    save2('maushold-march', maushold_march, ['#d8c9a8', '#fff6dd', '#6a5636'], 'rush',
         name='家族行軍', moves=['一家鼠|家族行軍'], on='ground', scale=1.45)
    save2('urshifu-strike', urshifu_strike, ['#7a3aff', '#ffb52e', '#160a30'], 'rush', shake=18, stop=480,
         name='暗冥強擊', moves=['一擊武道熊師|暗冥強擊'])
    save2('altaria-wing', altaria_wing, ['#7fc8f0', '#ffffff', '#1a4a6a'], 'rush',
         name='棉花之翼', moves=['七夕青鳥|棉花之翼'])
    save2('magneton-volt', magneton_volt, ['#ffcf2e', '#fff3b0', '#5a4300'], 'shot', shake=15,
         name='雷電球', moves=['三合一磁怪|雷電球'])
    save2('combee-panic', combee_panic, ['#e8a81c', '#ffe98a', '#5a3a00'], 'shot',
         name='蟲蟲恐慌', moves=['三蜜蜂|蟲蟲恐慌'])
    save2('hydreigon-bite', hydreigon_bite, ['#7a3aff', '#f4f1ea', '#160a30'], 'rush', shake=16,
         name='三首啃咬', moves=['三首惡龍|三首啃咬'])
    # 併 share（不加 rev）
    for key, add in ([] if W else [('share-metal', ['N的齒輪兒|雙重旋轉', 'N的齒輪組|轉轉齒輪']),
                     ('share-impact', ['一對鼠|嬉鬧'])]):
        mp = os.path.join(ROOT, key, 'meta.json'); m = json.load(open(mp))
        for mv in add:
            if mv not in m['moves']: m['moves'].append(mv)
        json.dump(m, open(mp, 'w'), ensure_ascii=False, indent=2); print(key, 'moves', len(m['moves']), 'rev', m['rev'])
