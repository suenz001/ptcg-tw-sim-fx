#!/usr/bin/env python3
# 小秘書提供：重畫特效（禁身體部位）kangaskhan-thug 三連星芒+暗紫煙 / persian-cruelcut 交叉紅爪痕
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fxlib import Frame, ease, sheet
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'effects')
out = lambda k: min(1, max(0, (1 - k) / .3))
def save(key, fn, colors, shake, stop):
    d = os.path.join(ROOT, key); mp = os.path.join(d, 'meta.json')
    m = json.load(open(mp)); m['rev'] += 1
    m.setdefault('style', {}).update({"colors": colors, "mode": "rush", "stop": stop, "shake": shake, "builtin": False})
    sheet(fn, f'{d}/hit.webp', 16, 4, 256)
    m['layers'] = [{'file': 'hit.webp', 'cell': [256, 256], 'frames': 16, 'cols': 4, 'fps': 20,
                    'blend': 'normal', 'at': 'hit', 'on': 'target', 'scale': 1.4}]
    json.dump(m, open(mp, 'w'), ensure_ascii=False, indent=2); print(key, 'rev', m['rev'])
def thug(f, k, i):
    k=.07+k*.93
    a = out(k); e = ease(k / .18)
    f.smoke(.5, .52, .34 * e + .1 * k, '#3a2358', .85 * a, seed=7)
    f.smoke(.36, .62, .22 * e, '#24143d', .8 * a, seed=11)
    f.smoke(.66, .4, .2 * e, '#4b2d73', .75 * a, seed=13)
    for j, (x, y, t0) in enumerate([(.3, .4, 0.0), (.52, .6, .14), (.72, .36, .28)]):
        t = (k - t0) / .34
        if 0 < t < 1:
            r = .2 * ease(min(1, t / .35)) * (1 - .35 * t)
            f.star(x, y, r, '#ffb52e', a * (1 - t * .55), n=8, seed=31 + j)
            f.star(x, y, r * .55, '#fff3d6', a * (1 - t * .4), n=8, seed=31 + j)
    for j in range(18):
        rd = random.Random(j + 71); t = (k - rd.random() * .2) / .7
        if 0 < t < 1:
            ang = rd.random() * 6.283
            f.shard(.5 + math.cos(ang) * .36 * ease(t), .5 + math.sin(ang) * .3 * ease(t), .035 * (1 - t), ang, '#5b3a8a', a * (1 - t))
def cruel(f, k, i):
    k=.09+k*.91
    a = out(k); e = ease(k / .16)
    f.smoke(.5, .5, .3 * e + .08 * k, '#2a1626', .55 * a, seed=17)
    f.claw(.5, .5, .42, .72, '#c81e1e', a, n=3, grow=ease(k / .3))
    t2 = (k - .16) / .3
    if t2 > 0:
        f.claw(.5, .5, .42, -.72, '#e63a2e', a, n=3, grow=ease(min(1, t2)))
    for j in range(16):
        rd = random.Random(j + 97); t = (k - rd.random() * .25) / .65
        if 0 < t < 1:
            s = 1 if j % 2 else -1; u = (rd.random() * 2 - 1) * .34
            f.shard(.5 + u, .5 + s * u * .9 + (rd.random() - .5) * .08, .03 * (1 - t), rd.random() * 3, '#ff6b5e', a * (1 - t))
if __name__ == '__main__':
    save('kangaskhan-thug', thug, ['#ffb52e', '#fff3d6', '#24143d'], 16, 480)
    save('persian-cruelcut', cruel, ['#e63a2e', '#ffffff', '#2a1626'], 13, 440)
