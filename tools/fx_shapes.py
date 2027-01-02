#!/usr/bin/env python3
"""實心形狀的範例：尖石攻擊、蜜糖風暴、叢林拋擲。python3 tools/fx_shapes.py
重點：① 主角是看得出來的「東西」（石頭、蜜糖、藤蔓），光只是配角 ② 打中第 1～3 格就要衝到最大 ③ 圖層 blend 寫 normal"""
import json, math, os, random, sys
from fxlib import Frame, ease, sheet
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'effects'); out = lambda k: min(1, max(0, (1 - k) / .28))   # 最後 28% 淡出

# ── 岩殿居蟹｜尖石攻擊：地面刺出岩柱。on ground，所以底邊就是地面 ──
def rocks(f: Frame, k, i):
    k = .06 + k * .94   # 第一格就已經刺出來
    for j, (x, w, h, d) in enumerate([(.22, .13, .34, .10), (.80, .14, .40, .13), (.34, .17, .58, .05), (.67, .18, .66, .06), (.50, .23, .88, 0)]):
        t = ease((k - d) / .14) if k > d else 0
        if t > 0: f.rock(x, .97, w, h * t, '#9a7a5a', out(k), seed=j + 3, lean=(x - .5) * .35)
    for j in range(16):
        rd = random.Random(j); t = k / .75; an = -math.pi * (.12 + .76 * rd.random()); v = .5 * (.5 + .5 * rd.random())
        if t < 1: f.shard(.5 + math.cos(an) * v * ease(t), .9 + math.sin(an) * v * 1.3 * t + .95 * t * t, .022 + .02 * rd.random(), rd.random() * 6 + t * 8, '#8a6a4a', 1 - t ** 3)
    for j in range(5): f.smoke(.18 + j * .16, .93 - .05 * ease(k), .07 + .10 * ease(k), '#c9b295', .75 * out(k * 1.15) * min(1, k * 9), seed=j)
    f.glow(.5, .85, .34, '#ffd9a0', max(0, 1 - k / .22))

# ── 蜜集大蛇ex｜蜜糖風暴 ──
def honey_shot(f: Frame, k, i):
    f.goo([(.70, .5, .115), (.60, .5 + .02 * math.sin(i), .085)] + [(.52 - j * .085, .5 + .05 * math.sin(i * .9 + j * 1.3), .058 - j * .008) for j in range(5)], '#ffab1f')
def honey_hit(f: Frame, k, i):
    k = .05 + k * .95
    b = [(.5, .48, .17 * ease(k / .15) * (1 - .45 * k))]
    for j in range(13):
        rd = random.Random(j + 7); an = j / 13 * 6.283 + rd.random() * .3; v = (.20 + .17 * rd.random()) * ease(k / .28); x, y = .5 + math.cos(an) * v, .48 + math.sin(an) * v; r = (.035 + .03 * rd.random()) * (1 - .45 * k); drop = max(0, k - .25) * (.18 + .3 * rd.random()); b.append((x, y + drop, r))
        b += [(x, y + drop * u, r * .55) for u in (.2, .45, .7)] if drop > .03 else [(.5 + math.cos(an) * v * u, .48 + math.sin(an) * v * u, r * .6) for u in (.45, .72)]
    f.goo(b, '#ffab1f', out(k)); f.glow(.5, .48, .40, '#ffd66b', max(0, 1 - k / .25)); f.particles(k, 14, ['#fff6cf', '#ffd66b'], spread=.44, size=.03, gravity=.25, seed=2)

# ── 超級妙蛙花ex｜叢林拋擲 ──
def vine_shot(f: Frame, k, i):
    g = .35 + .65 * ease(k * 1.3)
    for j, (y0, y1, b) in enumerate([(.30, .46, -.13), (.70, .52, .13), (.52, .50, .05)]): f.vine((-.03, y0), (.95, y1), b, .085, ['#2f9e4f', '#278844', '#3bb35e'][j], grow=g, phase=i * .9 + j * 2)
def vine_hit(f: Frame, k, i):
    k = .04 + k * .96
    for j, (y0, y1, b) in enumerate([(.16, .62, -.16), (.86, .40, .16), (.52, .50, .10)]):
        a = out(k * 1.35)
        if a > 0: f.vine((-.03, y0), (.80 - .1 * k, y1), b * (1 + .6 * math.sin(k * 9 + j)), .085, ['#2f9e4f', '#278844', '#3bb35e'][j], a, phase=i * .8 + j * 2)
    f.star(.56, .5, .36 * ease(k / .1), '#9dff9a', max(0, 1 - k / .28), n=10, seed=2)
    for j in range(18):
        rd = random.Random(j + 40); an = j / 18 * 6.283 + rd.random() * .4; v = (.22 + .22 * rd.random()) * ease(k / .6); f.leaf(.54 + math.cos(an) * v * .95, .5 + math.sin(an) * v + .16 * k * k, .035 + .025 * rd.random(), an + k * 7 * (1 if j % 2 else -1), ['#3bb35e', '#6fd36a', '#2a8a48'][j % 3], out(k))
    f.glow(.55, .5, .36, '#a8ffb0', max(0, 1 - k / .2))

def save(key, layers, **style):
    """layers：(檔名, 畫法, 幀數, 欄數, 格子, 設定)"""
    d = os.path.join(ROOT, key); m = json.load(open(os.path.join(d, 'meta.json'), encoding='utf8')); m['rev'] += '--keep-rev' not in sys.argv; m['style'].update(style); m['layers'] = []
    for name, fn, n, cols, px, o in layers: sheet(fn, f'{d}/{name}.webp', n, cols, px); m['layers'].append({'file': f'{name}.webp', 'cell': [px, px], 'frames': n, 'cols': cols, 'fps': 20, 'blend': 'normal', **o})
    json.dump(m, open(os.path.join(d, 'meta.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=2)

if __name__ == '__main__':
    save('crustle-edge', [('hit', rocks, 18, 6, 288, {'at': 'hit', 'on': 'ground', 'scale': 1.3})], mode='still', shake=18)
    save('hydrapple-honey', [('shot', honey_shot, 8, 4, 224, {'at': 'shot', 'on': 'target', 'scale': 1}), ('hit', honey_hit, 18, 6, 288, {'at': 'hit', 'on': 'target', 'scale': 1.35})])
    save('venusaur-jungle', [('shot', vine_shot, 6, 3, 224, {'at': 'shot', 'on': 'target', 'scale': 1.5}), ('hit', vine_hit, 16, 4, 256, {'at': 'hit', 'on': 'target', 'scale': 1.45})])
