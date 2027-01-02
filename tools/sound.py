#!/usr/bin/env python3
"""音效整理與檢查。
  python3 tools/sound.py make <原始檔.wav> <代號> "<中文名>" "<來源>"   去頭尾空白、單聲道、統一音量、存成 sounds/<代號>.mp3 並登記
  python3 tools/sound.py check                                        檢查全部，並畫 reports/音效.png（波形＋頻譜）
代號開頭決定播放時機：charge- 蓄力、hit- 打中。來源寫「程式合成」，或「CC0 網址」。
"""
import json, os, re, subprocess, sys
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = os.path.join(ROOT, 'sounds'); J = os.path.join(D, 'sounds.json'); SR = 44100
RMS = {'hit': -16.0, 'charge': -20.0}; LONG = {'hit': 1500, 'charge': 900}   # 最大聲 50 毫秒的音量（dB）、最長毫秒

def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], stdout=subprocess.PIPE, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(float)
def db(x): return 20 * np.log10(max(float(x), 1e-9))
def loud(a):
    n = SR // 20; p = np.convolve(a ** 2, np.ones(n) / n, 'same' if len(a) >= n else 'full'); return db(np.sqrt(p.max()))
def start(a): return int(np.argmax(np.abs(a) > np.abs(a).max() * .05))

def make(src, code, name, origin):
    kind = code.split('-')[0]
    if kind not in RMS or not re.fullmatch(r'[a-z0-9-]{3,40}', code): sys.exit('代號要用 charge- 或 hit- 開頭，只能用小寫英文、數字、-')
    a = load(src); a = a - a.mean()
    if np.abs(a).max() < 1e-4: sys.exit('沒有聲音')
    a = a[max(0, start(a) - SR // 500):]; end = len(a) - int(np.argmax(np.abs(a[::-1]) > np.abs(a).max() * .003)); a = a[:min(end, SR * LONG[kind] // 1000)].copy()
    f = min(len(a) // 4, SR * 60 // 1000); a[-f:] *= np.linspace(1, 0, f) ** 2; a[:44] *= np.linspace(0, 1, 44)
    a *= 10 ** ((RMS[kind] - loud(a)) / 20); a = np.where(np.abs(a) > .5, np.sign(a) * (.5 + .25 * np.tanh((np.abs(a) - .5) / .25)), a)   # 太尖的地方壓圓，不爆音
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '96k', '-map_metadata', '-1', os.path.join(D, code + '.mp3')], input=a.astype(np.float32).tobytes(), check=True)
    d = json.load(open(J, encoding='utf8')); o = d['sounds'].get(code)
    d['sounds'][code] = {'name': name, 'source': origin, 'rev': (o['rev'] + 1) if o else 1}
    json.dump(d, open(J, 'w', encoding='utf8'), ensure_ascii=False, indent=2); print('存好', code, f'{len(a) / SR * 1000:.0f} 毫秒')

def check():
    d = json.load(open(J, encoding='utf8'))['sounds']; bad = 0; rows = []
    files = {f[:-4] for f in os.listdir(D) if f.endswith('.mp3')}
    for k in files ^ set(d): print('✗', k, '檔案和 sounds.json 對不上'); bad += 1
    for k in sorted(files & set(d)):
        p = os.path.join(D, k + '.mp3'); a = load(p); kind = k.split('-')[0]; e = []; n = SR // 100
        env = np.sqrt(np.convolve(a ** 2, np.ones(n) / n, 'same')); peak = (int(env.argmax()) - start(a)) / SR * 1000
        sp = np.abs(np.fft.rfft(a)) ** 2; fq = np.fft.rfftfreq(len(a), 1 / SR); hi = sp[fq > 6000].sum() / sp.sum(); lo = sp[fq < 150].sum() / sp.sum()
        if len(a) / SR * 1000 > LONG[kind] + 80: e.append('太長')
        if abs(loud(a) - RMS[kind]) > 3: e.append(f'音量 {loud(a):.0f} dB，應該約 {RMS[kind]:.0f}')
        if np.abs(a).max() > .99: e.append('爆音')
        if start(a) / SR > .06: e.append('開頭有空白')
        if kind == 'hit' and peak > 90: e.append(f'最大聲在第 {peak:.0f} 毫秒，打中要一開始就最大聲')
        if hi > .5: e.append('太刺耳（高音太多）')
        if lo > .8: e.append('手機喇叭會聽不到（幾乎全是低音）')
        if os.path.getsize(p) > 30000: e.append('檔案超過 30KB')
        if not (d[k].get('source') == '程式合成' or re.match(r'CC0 https://\S+', d[k].get('source', ''))): e.append('來源要寫「程式合成」或「CC0 網址」')
        bad += bool(e); print('✗' if e else '✓', k, d[k]['name'], f'{len(a) / SR * 1000:.0f} 毫秒', '；'.join(e)); rows.append((k, a))
    for i, (k, a) in enumerate(rows):   # 兩個聲音的頻譜走勢太像就提醒
        for k2, b in rows[i + 1:]:
            if k.split('-')[0] == k2.split('-')[0] and np.corrcoef(feat(a), feat(b))[0, 1] > .97: print('⚠', k, k2, '聽起來可能太像')
    if rows:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(len(rows), 2, figsize=(12, 1.5 * len(rows)), squeeze=False)
        for (k, a), (l, r) in zip(rows, ax):
            l.plot(np.arange(len(a)) / SR, a, lw=.4); l.set_xlim(0, 1.5); l.set_ylim(-1, 1); l.set_ylabel(k, rotation=0, ha='right', fontsize=8); r.specgram(a + 1e-9, NFFT=512, Fs=SR, noverlap=384, vmin=-140); r.set_xlim(0, 1.5); r.set_ylim(0, 12000)
        os.makedirs(os.path.join(ROOT, 'reports'), exist_ok=True); plt.tight_layout(); plt.savefig(os.path.join(ROOT, 'reports', '音效.png'), dpi=70)
    sys.exit(1 if bad else 0)
def feat(a):
    a = np.pad(a, (0, max(0, SR * 3 // 2 - len(a))))[:SR * 3 // 2]; n = 2048; s = np.abs(np.fft.rfft(a[:len(a) // n * n].reshape(-1, n) * np.hanning(n))) ; e = np.unique(np.geomspace(2, n // 2, 20).astype(int))
    return np.log(np.add.reduceat(s, e[:-1], axis=1) + .05).ravel()

if len(sys.argv) == 6 and sys.argv[1] == 'make': make(*sys.argv[2:])
elif sys.argv[1:] == ['check']: check()
else: sys.exit(__doc__)
