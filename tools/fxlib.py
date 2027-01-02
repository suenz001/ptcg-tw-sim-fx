"""畫特效的工具箱：把網站上那套特效的畫法做成 Python 版。特效請用這個「用程式畫」，不要用產圖 AI 一格一格畫。
為什麼好看：① 疊加發光（add）讓重疊處變亮發白 ② 中心白、外圍才是屬性色 ③ 一開始最快、後面慢慢散（ease） ④ 同時有大中小三種尺度：一團光＋放射光芒／圓環＋很多小粒子
用法見 tools/fx_demo.py。需要 Pillow、numpy"""
import math, random
import numpy as np
from PIL import Image, ImageDraw

def ease(x): return 1 - (1 - min(1, max(0, x))) ** 3
def rgb(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])

class Frame:
    """一格畫布。座標 0～1（中心是 0.5, 0.5），大小也是 0～1；a＝亮度 0～1。最後 to_image() 變成透明背景"""
    def __init__(s, n=256):
        s.n = n; s.c = np.zeros((n, n, 3)); s.y, s.x = np.mgrid[0:n, 0:n] / n
        s.q = 3; s.p = None   # 實心形狀畫在 3 倍大的圖上再縮小，邊緣才不會鋸齒
    # ── 實心形狀（石頭、葉片、藤蔓、蜜糖、牙齒、火舌、爪痕）。圖層的 blend 要寫 "normal" ──
    def _mix(s, c, d, t): a, b = rgb(c), rgb(d); return tuple(int(v * 255) for v in a + (b - a) * t)
    def poly(s, pts, color, a=1):
        """任意多邊形。color 可以是 '#rrggbb' 或 (r, g, b)"""
        if a <= 0 or len(pts) < 3: return
        s.p = s.p or Image.new('RGBA', (s.n * s.q,) * 2); t = Image.new('RGBA', s.p.size); c = color if isinstance(color, tuple) else s._mix(color, color, 0)
        ImageDraw.Draw(t).polygon([(x * s.n * s.q, y * s.n * s.q) for x, y in pts], fill=(*c, int(255 * min(1, a)))); s.p.alpha_composite(t)
    def rock(s, x, y, w, h, color, a=1, seed=1, lean=0):
        """從地面往上刺的尖岩。(x, y) 是底部中間，w 寬、h 高；左面亮、右面暗、有稜線"""
        rd = random.Random(seed); j = lambda v: v * (.8 + .4 * rd.random()); tip = (x + lean * h, y - h); m = (x + w * .08, y); L = [(x - w / 2, y), (x - j(w * .42), y - j(h * .3)), (x - j(w * .2) + lean * h * .6, y - j(h * .62)), tip]; R = [tip, (x + j(w * .22) + lean * h * .6, y - j(h * .55)), (x + j(w * .44), y - j(h * .25)), (x + w / 2, y)]; mid = [(m[0] + lean * h * .5, y - h * .5), m]
        o = w * .05; s.poly([(px + (px - x) * .1, py - (o if py < y else 0)) for px, py in L + R[1:]], s._mix(color, '#000000', .72), a); s.poly(L + mid, s._mix(color, '#ffffff', .28), a); s.poly(R + mid[::-1], s._mix(color, '#000000', .42), a); s.poly([L[1], L[2], mid[0], (x - w * .1, y - h * .2)], color, a)
    def shard(s, x, y, size, ang, color, a=1):
        """碎片：冰晶、水晶、金屬片、小石塊。有亮面暗面"""
        c, n = math.cos(ang), math.sin(ang); P = lambda u, v: (x + (u * c - v * n) * size, y + (u * n + v * c) * size); A, B, C, D = P(1, 0), P(.1, .42), P(-.8, 0), P(.1, -.42)
        s.poly([A, D, C], s._mix(color, '#ffffff', .5), a); s.poly([A, B, C], s._mix(color, '#000000', .35), a); s.poly([A, P(.1, -.12), C, P(.1, .12)], color, a)
    def leaf(s, x, y, size, ang, color, a=1):
        """葉片：尖頭、有葉脈、半邊亮半邊暗。花瓣也可以用"""
        c, n = math.cos(ang), math.sin(ang); P = lambda u, v: (x + (u * c - v * n) * size, y + (u * n + v * c) * size); up = [P(-1 + 2 * k / 12, -.42 * math.sin(math.pi * (k / 12) ** .8)) for k in range(13)]; dn = [P(-1 + 2 * k / 12, .42 * math.sin(math.pi * (k / 12) ** .8)) for k in range(13)]
        s.poly(up + dn[::-1], s._mix(color, '#000000', .3), a); s.poly(up + [P(1, 0), P(-1, 0)], s._mix(color, '#ffffff', .22), a); s.poly([P(-1.25, -.035), P(.9, 0), P(-1.25, .035)], s._mix(color, '#ffffff', .6), a)
    def vine(s, p0, p1, bend, w, color, a=1, grow=1, leaves=5, phase=0):
        """粗藤蔓、觸手、鞭子：從 p0 伸到 p1，bend 彎多少，grow 0～1 伸出多少，phase 每格加一點就會甩動"""
        (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0) or 1e-6; nx, ny = -(y1 - y0) / L, (x1 - x0) / L; N = 40; m = max(2, int(N * min(1, grow))); q = []
        for k in range(m + 1): t = k / N; o = bend * math.sin(math.pi * t) + .035 * t * math.sin(t * 9 + phase); q.append((x0 + (x1 - x0) * t + nx * o, y0 + (y1 - y0) * t + ny * o))
        def band(f, off): up, dn = [], []; [(lambda d, g: (up.append((x + d[0] * (off + f) * g, y + d[1] * (off + f) * g)), dn.append((x + d[0] * (off - f) * g, y + d[1] * (off - f) * g))))((-(b[1] - c[1]) / (math.hypot(b[0] - c[0], b[1] - c[1]) or 1), (b[0] - c[0]) / (math.hypot(b[0] - c[0], b[1] - c[1]) or 1)), w / 2 * (1 - .85 * k / m)) for k, (x, y) in enumerate(q) for b, c in [(q[min(m, k + 1)], q[max(0, k - 1)])]]; return up + dn[::-1]
        for k in range(1, leaves + 1):
            i = int(m * k / (leaves + 1)); x, y = q[i]; s.leaf(x, y + (w * .7 if k % 2 else -w * .7), w * .95, math.atan2(y1 - y0, x1 - x0) + (.9 if k % 2 else -.9), color, a)
        s.poly(band(1.25, 0), s._mix(color, '#000000', .6), a); s.poly(band(1, 0), color, a); s.poly(band(.28, -.4), s._mix(color, '#ffffff', .45), a)
    def goo(s, blobs, color, a=1, shine=True):
        """黏稠液體：蜜糖、水花、泥巴、毒液。blobs＝[(x, y, 半徑), …]，靠近的會自己黏在一起；有厚度、暗邊、反光"""
        if a <= 0 or not blobs: return
        n = s.n * 2; yy, xx = np.mgrid[0:n, 0:n] / n; f = np.zeros((n, n))
        for x, y, r in blobs:
            if r > 0: f += (r * r / ((xx - x) ** 2 + (yy - y) ** 2 + 1e-5)) ** 1.5
        h = np.clip((f - 1) / 1.6, 0, 1) ** .5; gy, gx = np.gradient(h); li = np.clip((gx + gy) * -18 * (n / 448), -1, 1); al = np.clip((f - .9) / .2, 0, 1); b = rgb(color); col = b * (.55 + .45 * h[..., None]); col = col + (1 - col) * np.clip(-li, 0, 1)[..., None] * 0 + np.where(li[..., None] > 0, (1 - col) * li[..., None] * .55, col * li[..., None] * .35)
        if shine:
            for x, y, r in blobs:
                if r > .018: g = np.clip(1 - np.hypot((xx - x + r * .35) / (r * .32), (yy - y + r * .42) / (r * .18)), 0, 1)[..., None]; col = col + (1 - col) * np.clip(g * 1.8, 0, .9) * (h[..., None] > .2)
        t = Image.fromarray((np.dstack([np.clip(col, 0, 1), al * min(1, a)]) * 255).astype('uint8'), 'RGBA').resize((s.n * s.q,) * 2, Image.BICUBIC); s.p = s.p or Image.new('RGBA', t.size); s.p.alpha_composite(t)
    def flame(s, x, y, w, h, color, core='#fff3b0', a=1, phase=0):
        """火舌：(x, y) 是底部中間；phase 每格加 0.6 左右就會竄動。畫好幾條、高低不同才像火"""
        for f, c in ((1, s._mix(color, '#000000', .25)), (.78, color), (.48, core)):
            H, W = h * (.55 + .45 * f), w * f; side = lambda d: [(x + d * W / 2 * math.sin(math.pi * min(1, .5 + t / 2) ** 1.1) * (1 - t) ** .55 * 1.15 + W * .22 * t * math.sin(t * 5 + phase), y - H * t) for t in [k / 14 for k in range(15)]]
            s.poly(side(-1) + side(1)[::-1] + [(x + W * .3, y + W * .12), (x, y + W * .2), (x - W * .3, y + W * .12)], c, a)
    def claw(s, x, y, size, ang, color, a=1, n=3, grow=1):
        """平行的爪痕：n 道，中間粗兩頭尖，grow 0～1 劃到哪裡。白心＋色邊"""
        c, d = math.cos(ang), math.sin(ang)
        for i in range(n):
            o = (i - (n - 1) / 2) * size * .34; L = size * (1 - .16 * abs(i - (n - 1) / 2)); E = lambda w: [(x + c * u - d * (o + v), y + d * u + c * (o + v)) for sg in (1, -1) for t in ([k / 16 for k in range(17)][::sg]) for g in [min(t, grow)] for u in [(g * 2 - 1) * L] for v in [L * .22 * (1 - (g * 2 - 1) ** 2) + sg * w * math.sin(math.pi * min(1, t)) * size]]
            s.poly(E(.085), color, a); s.poly(E(.045), '#ffffff', a)
    def jaws(s, k, x=.5, y=.5, size=.4, color='#f4f1ea', a=1, n=5):
        """上下兩排尖牙咬合：k 0 張開、1 咬緊"""
        g = size * (.95 - .8 * min(1, max(0, k)))
        for up in (-1, 1):
            for i in range(n):
                t = (i - (n - 1) / 2) / ((n - 1) / 2 or 1); h = size * (.62 if i in (1, n - 2) else .46); w = size * 2 / n; bx, by = x + t * size * .85, y + up * (g + size * .2 - abs(t) * size * .18) ; P = [(bx - w / 2, by), (bx - w * .28, by - up * h * .55), (bx, by - up * h), (bx + w * .28, by - up * h * .55), (bx + w / 2, by)]
                s.poly([(px + (px - bx) * .22, py - up * size * .03) for px, py in P], s._mix(color, '#000000', .75), a); s.poly(P, color, a); s.poly(P[2:] + [(bx + w * .05, by)], s._mix(color, '#000000', .28), a)
    def star(s, x, y, r, color, a=1, n=9, seed=1, inner=.45):
        """漫畫式的撞擊爆炸星形：拳頭、踢腿、衝撞。白心＋色邊"""
        rd = random.Random(seed); J = [(.8 + .4 * rd.random()) for _ in range(n)]
        for f, c in ((1, color), (.66, '#ffffff')): s.poly([(x + math.cos(i * math.pi / n) * r * f * (J[i // 2] if i % 2 == 0 else inner), y + math.sin(i * math.pi / n) * r * f * (J[i // 2] if i % 2 == 0 else inner)) for i in range(n * 2)], c, a)
    def smoke(s, x, y, r, color, a=1, seed=1):
        """一團實心的煙、揚塵、暗霧：上面亮、下面暗"""
        rd = random.Random(seed); d = np.min([np.hypot(s.x - x - (o := rd.random() * 6.283, math.cos(o) * r * .45)[1], s.y - y - math.sin(o) * r * .35) / (r * (.5 + .25 * rd.random())) for _ in range(7)], axis=0); al = np.clip((1 - d) * 2.2, 0, 1) * min(1, a); sh = np.clip(.5 - (s.y - y) / r * .5, 0, 1)[..., None]; c = rgb(color) * (.55 + .6 * sh)
        t = Image.fromarray((np.dstack([np.clip(c, 0, 1), al]) * 255).astype('uint8'), 'RGBA').resize((s.n * s.q,) * 2, Image.BICUBIC); s.p = s.p or Image.new('RGBA', t.size); s.p.alpha_composite(t)
    # ── 發光（疊加）──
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
        g = Image.fromarray((np.dstack([np.clip(col, 0, 1), a]) * 255).round().astype('uint8'), 'RGBA')
        if not s.p: return g
        im = np.asarray(s.p.resize((s.n, s.n), Image.LANCZOS)).copy(); im[..., 3] = (im[..., 3] * r).astype('uint8'); im = Image.fromarray(im, 'RGBA'); im.alpha_composite(g); return im

def sheet(draw, path, frames=16, cols=4, n=256):
    """draw(畫布, 進度 0～1, 第幾格) 每格呼叫一次，排成大圖存檔；另外存一張深色底的 *-看.png 給自己檢查"""
    im = Image.new('RGBA', (cols * n, -(-frames // cols) * n))
    for i in range(frames):
        f = Frame(n); draw(f, i / (frames - 1), i); im.paste(f.to_image(), (i % cols * n, i // cols * n))
    im.save(path, 'WEBP', quality=88, method=6); bg = Image.new('RGBA', im.size, (16, 18, 30, 255)); bg.alpha_composite(im); bg.convert('RGB').save(str(path).rsplit('.', 1)[0] + '-看.png'); print(path, im.size)
