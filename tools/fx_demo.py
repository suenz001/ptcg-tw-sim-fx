#!/usr/bin/env python3
"""範例：超級噴火龍X 的藍黑火焰「烈獄狂火X」。照這個改成別的招式。  python3 tools/fx_demo.py"""
import math, os
from fxlib import Frame, ease, sheet
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'effects', 'charizard-x-inferno'); os.makedirs(D, exist_ok=True)
MAIN, LITE, DEEP = '#2f7bff', '#bfe6ff', '#3a1a8a'

def charge(f: Frame, k, i):
    """蓄力：火星往身體收、藍光愈來愈亮（網站會循環播到打中為止）"""
    f.glow(.5, .5, .30 + .05 * math.sin(k * 6.283), MAIN, .55, core=0)
    for j in range(20):
        t = (k + j / 20) % 1; an = j * 2.4 + t * 1.5; r = .46 * (1 - t); f.glow(.5 + math.cos(an) * r, .5 + math.sin(an) * r, .02 + .03 * t, LITE if j % 2 else MAIN, t)

def shot(f: Frame, k, i):
    """飛過去的火球：往右飛，所以頭在右邊、尾巴拖在左邊"""
    for j in range(10):
        f.glow(.68 - j * .055, .5 + math.sin(k * 6.283 * 2 + j) * .015 * j / 3, .20 - j * .014, [LITE, MAIN, MAIN, DEEP][min(3, j // 3)], .85 - j * .07, core=.35 if j < 2 else 0)
    f.particles((k * 2) % 1, 10, [LITE, MAIN], x=.45, spread=.25, size=.03, seed=3)

def hit(f: Frame, k, i):
    """打中：標準組合＋往上竄的藍火＋第二圈衝擊環"""
    f.burst(k, MAIN, LITE, size=.42)
    f.particles(k, 40, ['#ffffff', LITE, MAIN, DEEP], spread=.34, size=.085, up=.30, seed=5)
    f.particles(k, 24, [LITE, MAIN], spread=.48, size=.022, gravity=.12, seed=6)
    f.ring(.5, .5, .48 * ease((k - .15) / .6), .03 * (1 - k) + .004, MAIN, 1 - k if k > .15 else 0)

sheet(charge, f'{D}/charge.webp', 12, 4, 192); sheet(shot, f'{D}/shot.webp', 8, 4, 192); sheet(hit, f'{D}/hit.webp', 20, 5, 256)
