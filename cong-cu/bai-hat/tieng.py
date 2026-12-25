#!/usr/bin/env python3
"""BƯỚC 4 – thêm tiếng động vui (bụp, tưng, xì hơi, đổ sập…) khớp hình của phim, tự tạo bằng mã, không dùng mẫu của ai.
Đọc danh sách PHIM[mã].tieng trong day-online/phim/<mã>.js, trộn nhỏ vào CẢ hai bản (có giọng, chỉ nhạc) do hat.py ghép.
Chạy: python3 cong-cu/bai-hat/tieng.py <mã>   (luôn chạy sau hat.py; hat.py để lại bản chưa có tiếng động ở /tmp/<mã>-goc*.wav)"""
import sys, os, json, subprocess, numpy as np
from scipy.signal import butter, sosfilt
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); MA = sys.argv[1]; SR = 24000; PI = np.pi; rng = np.random.default_rng(3)
js = f"global.window=global;require('./day-online/bai-hat.js');require('./day-online/phim/{MA}.js');console.log(JSON.stringify(PHIM['{MA}'].tieng(HAT['{MA}'].tl)))"
DS = json.loads(subprocess.check_output(['node', '-e', "global.window=global;window.PHIM={};" + js]))
T = lambda d: np.arange(int(d * SR)) / SR
def quet(f0, f1, d, k=1., h=(1, .3)): t = T(d); f = f0 * (f1 / f0) ** ((t / d) ** k); p = 2 * PI * np.cumsum(f) / SR; return sum(a * np.sin(p * (i + 1)) for i, a in enumerate(h))
on = lambda d: rng.normal(size=int(d * SR))
def loc(x, a, b): return sosfilt(butter(2, [a, b], 'bp', fs=SR, output='sos'), x)
def bao(x, vao=.004, ra=8.): t = np.arange(len(x)) / SR; return x * np.minimum(1, t / vao) * np.exp(-t * ra) * np.minimum(1, (len(x) / SR - t) / .02)
def gop(ds):
    y = np.zeros(max(int(t * SR) + len(a) for t, a in ds))
    for t, a in ds: y[int(t * SR):int(t * SR) + len(a)] += a
    return y
def nay(): t = T(.42); f = 170 + 190 * np.exp(-t * 7) * np.abs(np.sin(2 * PI * 9 * t)) + 150 * t; return bao(np.sin(2 * PI * np.cumsum(f) / SR) + .3 * np.sin(4 * PI * np.cumsum(f) / SR), .004, 6)
def bup(): return bao(quet(280, 760, .11), .003, 14) * 1.1
def bep(i): return np.r_[bao(quet(330 * 2 ** (i / 7), 150 * 2 ** (i / 7), .16), .003, 13)] + .25 * bao(loc(on(.16), 500, 2500), .002, 30)
def chuong(f, d=.6): t = T(d); return bao(np.sin(2 * PI * f * t) + .4 * np.sin(2 * PI * f * 2.76 * t) * np.exp(-t * 14), .002, 7)
def no(): return gop([(0, bao(on(.13), .001, 32) * .9), (0, bao(quet(500, 90, .1), .001, 20))])
def xi():
    t = T(.95); f = 520 + 260 * np.sin(2 * PI * 6 * t) * (1 - t) + 300 * (1 - t); x = np.sign(np.sin(2 * PI * np.cumsum(f) / SR)) * .35 + .5 * loc(on(.95), 1500, 6000); return loc(x, 300, 6000)[:len(t)] * np.minimum(1, t * 60) * (1 - t / .95) ** .6
def sap(): return bao(loc(on(.5), 60, 900), .002, 9) * 2.2 + .6 * bao(quet(130, 45, .5), .002, 8)
def voi(): t = T(.75); f = 330 + 330 * np.minimum(1, t * 7) + 40 * np.sin(2 * PI * 26 * t) - 260 * np.maximum(0, t - .5); p = 2 * PI * np.cumsum(f) / SR; return bao(sum(np.sin(p * k) / k ** .7 for k in range(1, 9)) * .4, .03, 2.2)
def vit():
    def q(d): t = T(d); f = 300 - 90 * t / d; p = 2 * PI * np.cumsum(f) / SR; return bao(loc(sum(np.sin(p * k) for k in range(1, 16)) * .3, 700, 2600), .008, 9)
    return np.r_[q(.17), np.zeros(int(.07 * SR)), q(.2)] * 1.6
def ga():
    def q(d, f0): t = T(d); f = f0 * (1 + .25 * np.sin(PI * t / d)); p = 2 * PI * np.cumsum(f) / SR; return bao(loc(sum(np.sin(p * k) for k in range(1, 12)) * .3, 600, 3200), .01, 6)
    z = np.zeros(int(.05 * SR)); return np.r_[q(.09, 420), z, q(.09, 430), z, q(.3, 640)] * 1.4
def sang(): return gop([(i * .055, chuong(f, .6)) for i, f in enumerate((784, 988, 1175, 1568, 1976, 2349))])
def bien(): return gop([(0, bao(loc(on(.35), 700, 5000), .1, 5) * .8), (.05, sang() * .5)])
def nhai(): return np.r_[bao(loc(on(.07), 300, 1800), .004, 30), np.zeros(int(.05 * SR)), bao(loc(on(.08), 300, 1500), .004, 28)] * 1.8
def o_(): t = T(.5); f = 105 + 25 * np.sin(2 * PI * 5 * t) - 40 * t; p = 2 * PI * np.cumsum(f) / SR; return bao(loc(sum(np.sin(p * k) for k in range(1, 20)) * .35, 150, 1100) * (1 + .5 * np.sign(np.sin(2 * PI * 24 * t))), .02, 3) * 1.5
def ket(): t = T(.3); f = 420 + 330 * t / .3 + 30 * np.sin(2 * PI * 31 * t); p = 2 * PI * np.cumsum(f) / SR; return bao(loc(sum(np.sin(p * k) for k in range(1, 7)) * .3, 500, 4000), .03, 4)
def giay(): return np.r_[bao(loc(on(.12), 2000, 9000), .02, 16), bao(loc(on(.14), 1500, 8000), .02, 14)] * .9
def trong(): return bao(quet(210, 70, .3), .002, 11) * 1.2 + .3 * bao(loc(on(.3), 200, 1200), .001, 34)
def phao(): x = np.r_[quet(500, 1700, .18) * .2, no()]; return np.r_[x, bao(loc(on(.3), 2500, 9000), .01, 9) * .6]
def coi(): t = T(.5); return sum(np.sin(2 * PI * f * t) for f in (622, 784, 932)) * .4 * np.minimum(1, t * 40) * np.minimum(1, (.5 - t) * 12)
def xoay(): t = T(1.3); f = 380 + 420 * (t / 1.3) ** 2 + 90 * np.sin(2 * PI * (4 + 5 * t) * t); return np.sin(2 * PI * np.cumsum(f) / SR) * .6 * np.minimum(1, t * 12) * np.minimum(1, (1.3 - t) * 5)
def chay(): return np.concatenate([np.r_[bao(loc(on(.05), 300, 1500), .002, 40), np.zeros(int(.09 * SR))] for _ in range(9)])
def trung(): return np.concatenate([np.r_[bao(loc(on(.05), 1500, 7000), .001, 60), np.zeros(int(.03 * SR))] for _ in range(4)] + [bup()])
G = dict(nay=nay, bup=bup, no=no, xi=xi, sap=sap, voi=voi, vit=vit, ga=ga, sang=sang, bien=bien, nhai=nhai, o=o_, ket=ket, giay=giay, trong=trong, phao=phao, coi=coi, xoay=xoay, chay=chay, trung=trung,
         bong=lambda: quet(320, 900, .5, 1.4, (1, .15)) * .6 * np.minimum(1, (.5 - T(.5)) * 9), len=lambda: quet(300, 1300, .5, 1.2, (1, .12)) * .6 * np.minimum(1, (.5 - T(.5)) * 9), xuong=lambda: quet(1500, 220, .45, .8, (1, .12)) * .6, tach=lambda: chuong(2093, .3), lach=lambda: gop([(i * .07, bup()) for i in range(7)]))
for i in range(7): G[f'bep{i}'] = (lambda i=i: bep(i)); G[f'ding{i}'] = (lambda i=i: chuong(523.25 * 2 ** ([0, 2, 4, 5, 7, 9, 12][i] / 12), .4))
import soundfile as sf
for duoi in ('', '-nhac'):
    x, _ = sf.read(f'/tmp/{MA}-goc{duoi}.wav'); y = np.zeros(len(x) + SR * 3)
    for t, k, v in DS: a = G[k](); a = a / (np.abs(a).max() + 1e-9) * v * .34; i = int(t * SR); y[i:i + len(a)] += a
    z = x + y[:len(x)]; z = np.where(np.abs(z) > .85, np.sign(z) * (.85 + .13 * np.tanh((np.abs(z) - .85) / .13)), z); sf.write('/tmp/h.wav', z, SR); f = f'tai-nguyen/cp/bai-hat/{MA}{duoi}.mp3'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/h.wav', '-b:a', '72k', '-ac', '1', f], check=True); print(f, 'tiếng động', len(DS), 'mức nhạc', round(float(np.sqrt(np.mean(x ** 2))), 3), 'mức tiếng động', round(float(np.sqrt(np.mean(y[y != 0] ** 2))), 3), 'đỉnh', round(float(np.abs(z).max()), 2))
