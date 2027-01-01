"""畫特效的工具箱：把網站上那套特效的畫法做成 Python 版。特效請用這個「用程式畫」，不要用產圖 AI 一格一格畫。
為什麼好看：① 疊加發光（add）讓重疊處變亮發白 ② 中心白、外圍才是屬性色 ③ 一開始最快、後面慢慢散（ease） ④ 同時有大中小三種尺度：一團光＋放射光芒／圓環＋很多小粒子
用法見 tools/fx_demo.py。需要 Pillow、numpy"""
import math, random
import numpy as np
from PIL import Image

def ease(x): return 1 - (1 - min(1, max(0, x))) ** 3
def rgb(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])

class Frame:
    """一格畫布。座標 0～1（中心是 0.5, 0.5），大小也是 0～1；a＝亮度 0～1。最後 to_image() 變成透明背景"""
    def __init__(s, n=256):
        s.n = n; s.c = np.zeros((n, n, 3)); s.y, s.x = np.mgrid[0:n, 0:n] / n
    def add(s, mask, color, a=1): s.c += mask[..., None] * rgb(color) * max(0, a)
    def glow(s, x, y, r, color, a=1, core=.3):
        """光點：外圍是顏色、中心變白。core 是白心的大小"""
        if r <= 0 or a <= 0: return
        d = np.hypot(s.x - x, s.y - y) / r; s.add(np.clip(1 - d, 0, 1) ** 2, color, a)
        if core: s.add(np.clip(1 - d / core, 0, 1) ** 2, '#ffffff', a)
    def streak(s, x, y, ang, r0, r1, w, color, a=1):
        """兩頭尖的光條：從中心 (x, y) 往 ang 方向，離中心 r0 到 r1"""
        if r1 <= r0 or a <= 0: return
        dx, dy = s.x - x, s.y - y; u = (dx * math.cos(ang) + dy * math.sin(ang) - r0) / (r1 - r0); v = np.abs(-dx * math.sin(ang) + dy * math.cos(ang)); half = w / 2 * np.clip(1 - np.abs(u * 2 - 1), 0, 1)
        s.add(np.where((u > 0) & (u < 1), np.clip(1 - v / np.maximum(half, 1e-4), 0, 1), 0), color, a)
    def ring(s, x, y, r, w, color, a=1, flat=1):
        """圓環；flat 小於 1 就是壓扁的（地面的環用 0.25）"""
        if r <= 0 or a <= 0: return
        d = np.hypot(s.x - x, (s.y - y) / flat); s.add(np.clip(1 - np.abs(d - r) / max(w / 2, 1e-4), 0, 1), color, a)
    def slash(s, x, y, r, ang, sweep, color, a=1):
        """新月形刀光；sweep 0～1 是揮到哪裡"""
        dx, dy = s.x - x, s.y - y; X = dx * math.cos(ang) + dy * math.sin(ang); Y = -dx * math.sin(ang) + dy * math.cos(ang)
        R = r * 1.5; o = np.hypot(X + R * .75, Y); i = np.hypot(X + R * .98, Y); t = np.arctan2(Y, X + R * .75)
        u = (t + 1.15) / max(2.3 * sweep, 1e-4)  # 沿刀光的位置 0~1
        taper = np.clip(1 - np.abs(u * 2 - 1), 0, 1) ** 1.5  # 兩端變窄變淡
        soft = 2.0 / s.n  # 約 2px 柔邊
        edge = np.clip((R - o) / soft, 0, 1) * np.clip((i - R * 1.02) / soft, 0, 1)
        m = np.where((u > 0) & (u < 1), taper * edge, 0)
        s.add(m * .8, color, a); s.add(m * np.clip(1 - (R - o) / (r * .12), 0, 1), '#ffffff', a)
    def bolt(s, x0, y0, x1, y1, seed, w, color, a=1):
        """閃電；每一格換不同的 seed 就會跳動"""
        rd = random.Random(seed); n = 10; L = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / L, (x1 - x0) / L; p = [(x0 + (x1 - x0) * k / n + nx * (o := (rd.random() - .5) * L * .24 * (0 < k < n)), y0 + (y1 - y0) * k / n + ny * o) for k in range(n + 1)]
        d = np.full_like(s.x, 9.)
        for (ax, ay), (bx, by) in zip(p, p[1:]):
            q = (bx - ax) ** 2 + (by - ay) ** 2 or 1e-9; t = np.clip(((s.x - ax) * (bx - ax) + (s.y - ay) * (by - ay)) / q, 0, 1); d = np.minimum(d, np.hypot(s.x - ax - t * (bx - ax), s.y - ay - t * (by - ay)))
        s.add(np.clip(1 - d / (w * 3), 0, 1) ** 2, color, a * .8); s.add(np.clip(1 - d / w, 0, 1), '#ffffff', a)
    def burst(s, k, main, lite, x=.5, y=.5, size=.45, rays=13):
        """打中的標準組合：白熱核心＋放射光芒＋衝擊環。k 是 0～1 的進度"""
        q = lambda m: min(1, k / m)
        s.glow(x, y, size * (.5 + .7 * q(.25)), main, 1 - q(.6)); s.glow(x, y, size * (.3 + .35 * q(.2)), '#ffffff', 1 - q(.4))
        for i in range(rays):
            rd = random.Random(i); an = i / rays * 6.283 + rd.random() * .35; L = size * (.7 + rd.random() * .6); s.streak(x, y, an, L * (.15 + .5 * q(.6)), L * (.3 + .9 * ease(k / .35)), size * .09 * (1 - q(.6)) + .004, lite if i % 3 else '#ffffff', 1 - q(.6))
        s.ring(x, y, size * 1.05 * ease(k / .7), size * .11 * (1 - q(.7)) + .004, lite, 1 - q(.7))
    def particles(s, k, n, colors, x=.5, y=.5, spread=.42, size=.05, up=0, gravity=0, seed=1, spin=0):
        """往外噴的粒子。up 往上飄（火）、gravity 往下掉（水、碎石）、spin 繞圈（念力、葉片）"""
        for i in range(n):
            rd = random.Random(seed * 1000 + i); t = (k - rd.random() * .18) / (.6 + .4 * rd.random())
            if not 0 < t < 1: continue
            an = rd.random() * 6.283 + spin * t; v = spread * (.35 + .65 * rd.random()) * ease(t); s.glow(x + math.cos(an) * v, y + math.sin(an) * v - up * t + gravity * t * t, size * (.6 + .8 * rd.random()) * (1 - .6 * t), colors[min(len(colors) - 1, int(t * len(colors)))], 1 - t)
    def to_image(s):
        c = np.clip(s.c, 0, None); e = .04; r = np.minimum(1, np.minimum.reduce([s.x, s.y, 1 - s.x, 1 - s.y]) / e); c = c * r[..., None]   # 邊緣淡出，不會被格子切平
        a = np.clip(c.max(-1), 0, 1); m = np.maximum(c.max(-1, keepdims=True), 1); col = np.where(a[..., None] > 0, c / m / np.maximum(a[..., None], 1e-4), 0)
        return Image.fromarray((np.dstack([np.clip(col, 0, 1), a]) * 255).round().astype('uint8'), 'RGBA')

def sheet(draw, path, frames=16, cols=4, n=256):
    """draw(畫布, 進度 0～1, 第幾格) 每格呼叫一次，排成大圖存檔；另外存一張深色底的 *-看.png 給自己檢查"""
    im = Image.new('RGBA', (cols * n, -(-frames // cols) * n))
    for i in range(frames):
        f = Frame(n); draw(f, i / (frames - 1), i); im.paste(f.to_image(), (i % cols * n, i // cols * n))
    im.save(path, 'WEBP', quality=88, method=6); bg = Image.new('RGBA', im.size, (16, 18, 30, 255)); bg.alpha_composite(im); bg.convert('RGB').save(str(path).rsplit('.', 1)[0] + '-看.png'); print(path, im.size)
