#!/usr/bin/env python3
"""Dựng bài hát Anh – Trung CÙNG MỘT GIAI ĐIỆU, không dùng nhạc hay giọng của video ngoài.
Khuôn (chị Duyên, 25/12/2026): gọi từ vựng (Anh 1 lần, Trung 2 lần) → hát tiếng Anh → hát tiếng Trung, cùng một nền nhạc.
- Giai điệu: dân gian hết bản quyền. Nhạc nền: tự tạo bằng mã (đàn gảy, chuông, trống lắc).
- Giọng hát NHÁP: Kokoro (mã nguồn mở, chạy tại chỗ, 0 đồng) đọc từng âm tiết, WORLD kéo dài và chỉnh cao độ theo nốt.
Chạy: python3 -W ignore cong-cu/bai-hat/hat.py <thư mục có kokoro-v1.0.int8.onnx, voices-v1.0.bin>
Cần: pip install pyworld kokoro-onnx "misaki[zh]" soundfile scipy; ffmpeg.
Ra: tai-nguyen/cp/bai-hat/<mã>.mp3 (có giọng), <mã>-nhac.mp3 (chỉ nhạc) và day-online/bai-hat.js (chữ chạy theo thời gian)."""
import sys, os, json, subprocess, numpy as np, pyworld as pw, soundfile as sf
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
M = sys.argv[1]; SR = 24000
from kokoro_onnx import Kokoro
from misaki import zh as mzh
K = Kokoro(M + '/kokoro-v1.0.int8.onnx', M + '/voices-v1.0.bin'); G = mzh.ZHG2P()
rng = np.random.default_rng(7)

# ---------- bài: Seven Days / 一个星期七天 (giai điệu Oh My Darling, Clementine – dân gian Mỹ, hết bản quyền), giọng Rê trưởng, 3/4 ----------
D4, A3, FS4, A4, G4, E4, CS4 = 62, 57, 66, 69, 67, 64, 61
# mỗi mục: (chữ hiện, âm đọc, [(nốt, phách)...]); '|' đầu chữ = dính vào chữ trước, '_' cuối = có dấu cách sau
EN = [
 [("Mon", 'mˈʌn', [(D4, .5)]), ("day, ", 'dˌeɪ', [(D4, .5)]), ("Tues", 'tˈuːz', [(D4, 1)]), ("day, ", 'dˌeɪ', [(A3, 1)]), ("Wednes", 'wˈɛnz', [(FS4, .5)]), ("day, ", 'dˌeɪ', [(FS4, .5)]), ("Thurs", 'θˈɜːz', [(FS4, 1)]), ("day,", 'dˌeɪ', [(D4, 1)])],
 [("Fri", 'fɹˈaɪ', [(D4, .5)]), ("day, ", 'dˌeɪ', [(FS4, .5)]), ("Sat", 'sˈæt', [(A4, 1)]), ("ur", 'ɚ', [(A4, .5)]), ("day ", 'dˌeɪ', [(A4, .5)]), ("and ", 'ænd', [(G4, .5), (FS4, .5)]), ("Sun", 'sˈʌn', [(E4, 1)]), ("day,", 'dˌeɪ', [(E4, 1)])],
 [("sev", 'sˈɛv', [(E4, .5)]), ("en ", 'vən', [(FS4, .5)]), ("days ", 'dˈeɪz', [(G4, 1)]), ("and ", 'ænd', [(G4, 1)]), ("then ", 'ðˈɛn', [(FS4, .5)]), ("a", 'ə', [(E4, .5)]), ("gain:", 'ɡˈɛn', [(FS4, 1), (D4, 1)])],
 [("What ", 'wˈʌt', [(D4, .5)]), ("day ", 'dˈeɪ', [(FS4, .5)]), ("is ", 'ɪz', [(E4, 1)]), ("it? ", 'ɪt', [(A3, 1)]), ("It ", 'ɪt', [(CS4, .5)]), ("is ", 'ɪz', [(E4, .5)]), ("Mon", 'mˈʌn', [(D4, 1)]), ("day!", 'dˌeɪ', [(D4, 1)])]]
ZH = [
 [("星", 0, [(D4, .5)]), ("期", 0, [(D4, .5)]), ("一", 0, [(D4, 1)]), ("二", 0, [(A3, 1)]), ("三", 0, [(FS4, .5)]), ("四", 0, [(FS4, .5)]), ("五，", 0, [(FS4, 1), (D4, 1)])],
 [("星", 0, [(D4, .5)]), ("期", 0, [(FS4, .5)]), ("六", 0, [(A4, 1)]), ("和", 0, [(A4, 1)]), ("星", 0, [(G4, .5)]), ("期", 0, [(FS4, .5)]), ("天，", 0, [(E4, 2)])],
 [("一", 0, [(E4, .5)]), ("个", 0, [(FS4, .5)]), ("星", 0, [(G4, 1)]), ("期", 0, [(G4, 1)]), ("有", 0, [(FS4, .5)]), ("七", 0, [(E4, .5)]), ("天，", 0, [(FS4, 1), (D4, 1)])],
 [("今", 0, [(D4, .5)]), ("天", 0, [(FS4, .5)]), ("星", 0, [(E4, .5)]), ("期", 0, [(E4, .5)]), ("几？", 0, [(A3, 1)]), ("星", 0, [(CS4, .5)]), ("期", 0, [(E4, .5)]), ("一！", 0, [(D4, 2)])]]
PYZ = ["Xīngqī yī èr sān sì wǔ,", "xīngqīliù hé xīngqītiān,", "yí ge xīngqī yǒu qī tiān,", "jīntiān xīngqī jǐ? Xīngqīyī!"]
CHORD = ['D', 'D', 'D', 'A', 'A', 'D', 'A', 'D']
BAI = dict(ma='u1-seven-days', bpm=100, ten=dict(en='Seven Days', zh='一个星期七天'),
  tu=[(e, z, 'cp/tu/' + (e.lower() if e != 'Sunday' else 'on_sunday')) for e, z in zip('Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(), '星期一 星期二 星期三 星期四 星期五 星期六 星期天'.split())]
     + [('week', '星期', 'cp/tu/week'), ('What day is it today?', '今天星期几？', 'cp/tu/what_day')])
B = 60 / BAI['bpm']; hz = lambda n: 440 * 2 ** ((n - 69) / 12)

# ---------- giọng hát ----------
def goc(c):
    r = G(c); return r[0] if isinstance(r, tuple) else r
# máy nghe (sherpa-onnx SenseVoice) cho biết từng chữ Hán bắt đầu lúc nào trong câu đọc tự nhiên
import sherpa_onnx, glob
from scipy.signal import resample_poly
D_ = glob.glob(M + '/sherpa-onnx-sense*/')[0]
def may(l): return sherpa_onnx.OfflineRecognizer.from_sense_voice(model=D_ + 'model.int8.onnx', tokens=D_ + 'tokens.txt', language=l, use_itn=False)
NGHE = dict(zh=may('zh'), en=may('en'))
def nghe(a, l):
    st = NGHE[l].create_stream(); st.accept_waveform(16000, resample_poly(np.r_[np.zeros(2400), a, np.zeros(2400)], 2, 3).astype(np.float32)); NGHE[l].decode_stream(st); return st.result
def tach(a, n, moc):
    """cắt sóng của một câu hoặc một từ thành n âm tiết: mỗi âm = (đầu phụ âm, đầu nguyên âm, cuối nguyên âm, cuối)"""
    f, t = pw.harvest(a, SR, f0_floor=90, f0_ceil=600); sp = pw.cheaptrick(a, f, t, SR); ap = pw.d4c(a, f, t, SR)
    az = np.r_[a, np.zeros(480)]; e = np.sqrt([np.mean(az[int(x * SR):int(x * SR) + 240] ** 2) + 1e-12 for x in t]); ok = e > e.max() * .02
    vo = (f > 0) & (e > e.max() * .10); on = np.where(ok)[0]; ls = np.log(sp[:, 2:200] + 1e-12); ds = np.r_[np.zeros(4), np.mean(abs(ls[8:] - ls[:-8]), 1), np.zeros(4)]
    c = []
    for k, m in enumerate(moc):
        x = int(m / .005); lo, hi = max(on[0], x - 26), min(len(f) - 1, x + 22)
        if k == 0: b = on[0]; g = b + int(np.argmax(vo[b:])) ; c.append((b, g)); continue
        u = [q for q in range(lo, hi) if not vo[q]]
        if len(u) >= 4:
            q = u[len(u) // 2]; b = g = q
            while b > 0 and not vo[b - 1]: b -= 1
            while g < len(f) - 1 and not vo[g]: g += 1
            c.append((b, g))
        else: q = lo + int(np.argmax(ds[lo:hi])); c.append((q, q))
    o = []
    for k, (b, g) in enumerate(c):
        z = c[k + 1][0] if k + 1 < len(c) else on[-1]; v = np.where(vo[g:z + 1])[0]; v1 = g + (v[-1] if len(v) else 3); o.append((f, sp, ap, b, g, max(v1, g + 6), z if k + 1 == len(c) else v1, 0))
    return o
def cat(dong, v, l):
    """đọc cả câu (Trung) hoặc từng từ (Anh) thật tự nhiên rồi tách thành âm tiết để hát"""
    if l == 'zh':
        chu = ''.join(x[0] for x in dong); han = [x[0].strip('，。？！') for x in dong]; n = len(han)
        for sp in (.8, .7, .9, .75):
            a, _ = K.create(goc(chu.strip('，')), voice=v, speed=sp, is_phonemes=True); a = a.astype(np.float64); r = nghe(a, 'zh'); tk = list(r.tokens)[-n:]
            if len(tk) == n and sum(p == q for p, q in zip(tk, han)) >= n - 2: 
                o = tach(a, n, [x - .1 for x in list(r.timestamps)[-n:]])
                for k, y in enumerate(o):  # chữ quá ngắn (thanh thấp, giọng khàn): đọc riêng chữ đó
                    if (y[0][y[4]:y[5] + 1] > 0).sum() < 10: q, _ = K.create(goc(han[k]), voice=v, speed=.8, is_phonemes=True); o[k] = tach(q.astype(np.float64), 1, [0])[0]
                return o
        raise SystemExit('không dò được chữ: ' + chu + ' ' + ''.join(tk))
    o = []; tu = []
    for x in dong:
        tu.append(x); 
        if not x[0].endswith((' ', ',', ':', '!', '?')): continue
        a, _ = K.create(''.join(q[1] for q in tu), voice=v, speed=.75, is_phonemes=True); a = a.astype(np.float64); n = len(tu)
        e = np.convolve(a ** 2, np.ones(480) / 480, 'same'); w = np.where(e > e.max() * .02)[0]; p0, p1 = w[0], w[-1]; moc = [p0 / SR]
        for k in range(1, n): c = p0 + (p1 - p0) * k / n; d = (p1 - p0) / n * .38; z = e[int(c - d):int(c + d)]; moc.append((c - d + int(np.argmin(z))) / SR)
        o += tach(a, n, moc); tu = []
    return o
def hat(loi, v, l):
    """trả về (sóng, giây lệch đầu, [(giây bắt đầu, giây kết thúc)] theo từng chữ)"""
    N = sum(p for d in loi for s in d for _, p in s[2]); out = np.zeros(int((N * B + 2) * SR)); lech = .5; t = 0; moc = []; truoc = None; muc = []
    for d in loi:
        am = cat(d, v, l)
        for j, (_, ph, notes) in enumerate(d):
            f, sp, ap, a0, v0, v1, a1, em = am[j]; T = sum(p for _, p in notes) * B; cuoi = j == len(d) - 1
            L = int(round((T * (.86 if cuoi else .97)) / .005)); on = max(0, min(v0 - a0, 28)); q = min(12, (v1 - v0) // 4); r = min(16 if a1 - v1 < 6 else 10, (v1 - v0) // 4); duoi = max(0, min(a1 - v1, 14))
            gi = max(L - q - r, 4); idx = np.r_[np.arange(v0 - on, v0 + q), np.linspace(v0 + q, v1 - r, gi), np.arange(v1 - r, v1 + 1 + duoi)]
            vf = np.arange(v0, v1 + 1); vf = vf[f[vf] > 0]
            if len(vf) >= 3: k0 = on; giua = idx[on:len(idx) - duoi]; idx[on:len(idx) - duoi] = np.interp((giua - v0) / max(1, v1 - v0), np.linspace(0, 1, len(vf)), vf)  # nguyên âm chỉ lấy khung có thanh
            lo = np.floor(idx).astype(int); hi = np.minimum(lo + 1, len(f) - 1); w = (idx - lo)[:, None]
            S = np.exp(np.log(sp[lo] + 1e-16) * (1 - w) + np.log(sp[hi] + 1e-16) * w); A = ap[lo] * (1 - w) + ap[hi] * w
            n = len(idx); F = np.zeros(n); k = on
            nv = n - on - duoi; F[on:on + nv] = hz(notes[0][0]); x = on
            for m, (nt, p) in enumerate(notes):
                b = min(on + nv, x + int(round(p * B / .005))) if m < len(notes) - 1 else on + nv; F[x:b] = hz(nt)
                g0 = hz(notes[m - 1][0]) if m else (hz(truoc) if truoc and abs(truoc - nt) < 8 else hz(nt)); g = min(9 if m else 6, b - x)
                if g > 0: F[x:x + g] = np.exp(np.linspace(np.log(g0 * .4 + hz(nt) * .6 if not m else g0), np.log(hz(nt)), g))
                x = b
            i = np.arange(nv) * .005; rung = np.clip((i - .32) / .3, 0, 1) * .011 * np.sin(2 * np.pi * 5.4 * i); F[on:on + nv] *= 1 + rung
            y = pw.synthesize(F, S.copy(order='C'), A.copy(order='C'), SR); y *= .16 / (np.sqrt(np.mean(y[on * 120:(on + nv) * 120] ** 2)) + 1e-9)
            h = min(len(y) // 4, 360); y[:h] *= np.linspace(0, 1, h); y[-h * 2:] *= np.linspace(1, 0, h * 2)
            p0 = int((lech + t) * SR) - on * 120; out[p0:p0 + len(y)] += y; moc.append((t, t + T)); truoc = notes[-1][0]; t += T; muc.append((lech + moc[-1][0], notes))
    return out, lech, moc, muc
# ---------- nhạc nền tự tạo ----------
def gay(n, d, am=.3, t=.996):
    N = int(SR / hz(n)); b = rng.uniform(-1, 1, N); b = np.convolve(np.r_[b[-3:], b, b[:3]], np.ones(4) / 4, 'same')[3:-3]; L = int(d * SR); o = np.zeros(L)
    for i in range(0, L, N): m = min(N, L - i); o[i:i + m] = b[:m]; b = t * .5 * (b + np.roll(b, 1))
    return am * o * np.minimum(1, np.linspace(6, 0, L))
def chuong(n, d, am=.12):
    t = np.arange(int(d * SR)) / SR; f = hz(n + 12); return am * (np.sin(2 * np.pi * f * t) * np.exp(-t * 4) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 11)) * np.minimum(1, t * 400)
def lac(am=.05): L = int(.07 * SR); x = np.diff(rng.normal(size=L + 1)); return am * x * np.exp(-np.arange(L) / SR * 60)
HA = dict(D=(38, [62, 66, 69]), A=(33, [61, 64, 69]))
def cong(o, y, t):
    i = int(t * SR); m = min(len(y), len(o) - i)
    if m > 0: o[i:i + m] += y[:m]
def nen(o, t0, loi, mel=.10, nhip=8):
    for b in range(nhip):
        bs, ch = HA[CHORD[b % 8]]; T = t0 + (1 + b * 3) * B; cong(o, gay(bs + 12, 1.5, .34), T)
        for q in (1, 2):
            for i, n in enumerate(ch): cong(o, gay(n, .8, .12), T + q * B + i * .012)
        for q in range(3): cong(o, lac(.05 if q else .02), T + q * B)
    t = t0
    for d in loi:
        for s in d:
            for n, p in s[2]: cong(o, chuong(n, max(.5, p * B * 1.3), mel), t); t += p * B
def doc(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout; a = np.frombuffer(r, np.float32).astype(float); i = np.where(abs(a) > .01)[0]; a = a[max(0, i[0] - 500):i[-1] + 1500]; return a * .15 / (np.sqrt(np.mean(a[abs(a) > .02] ** 2)) + 1e-9)

s = subprocess.check_output(['node', '-e', 'global.window={};require("./canopy-data.js");console.log(JSON.stringify(window.SD.aumap))']); AU = json.loads(s)
tong = np.zeros(SR * 180); giong = np.zeros(SR * 180); TL = []; t = .3
# mở đầu
for n, p, x in ((D4, .5, 0), (FS4, .5, .5), (E4, 1, 1), (A3, 1, 2), (CS4, .5, 3), (E4, .5, 3.5), (D4, 2, 4)): cong(tong, chuong(n, 1.2, .13), t + x * B)
TL.append(dict(k='ten', t=0)); t += 6 * B
for e, z, a in BAI['tu']:
    TL.append(dict(k='tu', t=round(t, 3), en=e, zh=z, img=a)); [cong(tong, gay(n, 1.2, .08), t) for n in (62, 66, 69)]; t += .15
    x = doc(AU['en:' + e]); cong(tong, x, t); t += len(x) / SR + .3; TL[-1]['z'] = round(t, 3)
    x = doc(AU['zh:' + z]); cong(tong, x, t); t += len(x) / SR + .4; TL[-1]['z2'] = round(t, 3); cong(tong, x, t); t += len(x) / SR + .5
kt = []
for l, loi, v1, v2 in (('en', EN, 'af_heart', 'af_bella'), ('zh', ZH, 'zf_xiaoxiao', 'zf_xiaoyi')):
    TL.append(dict(k='dem', t=round(t, 3), l=l, b=B)); [cong(tong, gay(n, .5, .3), t + q * B) for q, n in enumerate((50, 57, 57))]; [cong(tong, lac(.09), t + q * B) for q in range(3)]; t += 2 * B
    a, le, moc, muc = hat(loi, v1, l); b, *_ = hat(loi, v2, l)
    for luot in (1, 2):
        g = a + .3 * b if luot == 1 else a + .55 * b; cong(giong, g, t - le); nen(tong, t, loi, .07 if luot == 1 else .10); i = 0
        for di, d in enumerate(loi):
            TL.append(dict(k='cau', t=round(t + moc[i][0], 3), l=l, luot=luot, c=di, py=PYZ[di] if l == 'zh' else '', s=[[x[0], round(t + moc[i + q][0], 3), round(t + moc[i + q][1], 3)] for q, x in enumerate(d)])); i += len(d)
        t += 24 * B
    kt.append((l, a, muc)); t += B
TL.append(dict(k='het', t=round(t, 3))); [cong(tong, gay(n, 2.2, .25), t) for n in (38, 50, 57, 62, 66)]; t += 2.4
# tự đo cao độ giọng hát so với nốt
for l, a, muc in kt:
    f, tt = pw.harvest(a, SR, f0_floor=90, f0_ceil=600); sai = []; ten = [x[0] for d in dict(en=EN, zh=ZH)[l] for x in d]
    for m0, notes in muc:
        x = m0
        for n, p in notes:
            w = f[int((x + min(.1, p * B * .4)) / .005):int((x + p * B * .8) / .005)]; w = w[w > 0]; x += p * B
            sai.append(abs(1200 * np.log2(np.median(w) / hz(n))) if len(w) else 999)
    print('   chữ lệch:', [(q, round(z)) for q, z in zip([ten[i] for i, (_, ns) in enumerate(muc) for _ in ns], sai) if z >= 30])
    print(l, 'nốt:', len(sai), '| lệch dưới 30 cent:', sum(z < 30 for z in sai), '| lệch lớn nhất:', round(max(sai)))
E_ = int(t * SR); tong, giong = tong[:E_], giong[:E_]
def vang(x):
    o = x.copy()
    for d, g in ((.031, .16), (.047, .12), (.071, .08)): i = int(d * SR); o[i:] += g * x[:-i]
    return o
for l, a, muc in kt:
    for d in range(4): print(' ', l, 'máy nghe câu', d + 1, ':', nghe(a[int((.5 + d * 6 * B - .2) * SR):int((.5 + (d + 1) * 6 * B + .1) * SR)] * 2, l).text)
os.makedirs('tai-nguyen/cp/bai-hat', exist_ok=True)
hai = dict(co=tong + vang(giong) * 1.25, nhac=tong); dinh = max(abs(v).max() for v in hai.values())
for k, v in hai.items():
    f = f"tai-nguyen/cp/bai-hat/{BAI['ma']}{'' if k == 'co' else '-nhac'}.mp3"; sf.write('/tmp/h.wav', np.tanh(v / dinh * 1.5) * .82, SR); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/h.wav', '-b:a', '72k', '-ac', '1', f], check=True); print(f, os.path.getsize(f) // 1024, 'KB')
json.dump(TL, open('/tmp/tl.json', 'w'), ensure_ascii=False)
open('day-online/bai-hat.js', 'w').write('/* sinh bởi cong-cu/bai-hat/hat.py, đừng sửa tay */\nwindow.HAT=' + json.dumps({BAI['ma']: dict(ten=BAI['ten'], dai=round(t, 2), tl=TL)}, ensure_ascii=False) + ';\n')
print('dài', round(t, 1), 'giây;', len(TL), 'mốc')
