#!/usr/bin/env python3
"""BƯỚC 2 – ghép bài hát Anh – Trung CÙNG MỘT GIAI ĐIỆU, không dùng nhạc hay giọng của video ngoài.
Khuôn (chị Duyên, 25/12/2026): gọi từ vựng (Anh 1 lần, Trung 2 lần) → hát tiếng Anh → hát tiếng Trung, cùng một nền nhạc.
- Lời, nốt, từ vựng: bai_<mã>.py. Giai điệu: dân gian hết bản quyền. Nhạc nền: tự tạo bằng mã (đàn gảy, chuông, trống lắc).
- Giọng hát: giong/<mã>-en.mp3, -zh.mp3 (giọng chính) và -en-2, -zh-2 (giọng phụ lượt 2) do hat_may.py hát.
  Có người thật thu thì thay đúng các tệp đó: bắt đầu hát ở giây 0,6, theo nhịp của nền nhạc.
Chạy: python3 -W ignore cong-cu/bai-hat/hat.py bai_u1_seven_days
Sau đó chạy tieng.py <mã> nếu bài có phim hoạt hình (day-online/phim/<mã>.js).
Ra: tai-nguyen/cp/bai-hat/<mã>.mp3 (có giọng), <mã>-nhac.mp3 (chỉ nhạc) và day-online/bai-hat.js (chữ chạy theo thời gian)."""
import sys, os, json, subprocess, importlib, numpy as np, soundfile as sf
DAY = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, DAY); os.chdir(os.path.join(DAY, '..', '..'))
_b = importlib.import_module(sys.argv[1]); EN, ZH, PYZ, CHORD, BAI = _b.EN, _b.ZH, _b.PYZ, _b.CHORD, _b.BAI
D4, A3, FS4, A4, G4, E4, CS4 = 62, 57, 66, 69, 67, 64, 61; SR = 24000
rng = np.random.default_rng(7)
B = 60 / BAI['bpm']; hz = lambda n: 440 * 2 ** ((n - 69) / 12)

# ---------- giọng hát (do hat_may.py hát sẵn) ----------
def hat(loi, duoi, l):
    """trả về (sóng, giây lệch đầu, [(giây bắt đầu, giây kết thúc)] theo từng chữ)"""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f"{DAY}/giong/{BAI['ma']}-{l}{duoi}.mp3", '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(r, np.float32).astype(float); a = a * .17 / np.sqrt(np.mean(a[abs(a) > .02] ** 2)); t = 0; moc = []
    for d in loi:
        for x in d: T = sum(p for _, p in x[2]) * B; moc.append((t, t + T)); t += T
    return a, .6, moc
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
def doc(f, cham=1.):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'rubberband=tempo={cham}:pitchq=quality:formant=preserved', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout; a = np.frombuffer(r, np.float32).astype(float); i = np.where(abs(a) > .01)[0]; a = a[max(0, i[0] - 500):i[-1] + 1500]; return a * .15 / (np.sqrt(np.mean(a[abs(a) > .02] ** 2)) + 1e-9)

s = subprocess.check_output(['node', '-e', 'global.window={};require("./canopy-data.js");console.log(JSON.stringify(window.SD.aumap))']); AU = json.loads(s)
tong = np.zeros(SR * 180); giong = np.zeros(SR * 180); TL = []; t = .3
# mở đầu
for n, p, x in ((D4, .5, 0), (FS4, .5, .5), (E4, 1, 1), (A3, 1, 2), (CS4, .5, 3), (E4, .5, 3.5), (D4, 2, 4)): cong(tong, chuong(n, 1.2, .13), t + x * B)
TL.append(dict(k='ten', t=0)); t += 6 * B
# chậm cho trẻ (chị Duyên, 25/12/2026): đọc chậm, sau MỖI lượt đọc có khoảng lặng đủ để con nhắc lại; câu dài đọc chậm và nghỉ lâu hơn
for e, z, a in BAI['tu']:
    dai = len(e) > 12; cham = .78 if dai else .86; xe, xz = doc(AU['en:' + e], cham), doc(AU['zh:' + z], cham); nghi = lambda x: max(.9, len(x) / SR * (.95 if dai else .8))
    TL.append(dict(k='tu', t=round(t, 3), en=e, zh=z, img=a)); [cong(tong, gay(n, 1.2, .08), t) for n in (62, 66, 69)]; t += .5; TL[-1]['e'] = round(t, 3)
    cong(tong, xe, t); t += len(xe) / SR + nghi(xe); TL[-1]['z'] = round(t, 3)
    cong(tong, xz, t); t += len(xz) / SR + nghi(xz); TL[-1]['z2'] = round(t, 3); cong(tong, xz, t); t += len(xz) / SR + nghi(xz) + .2
for l, loi, v1, v2 in (('en', EN, '', '-2'), ('zh', ZH, '', '-2')):
    TL.append(dict(k='dem', t=round(t, 3), l=l, b=B)); [cong(tong, gay(n, .5, .3), t + q * B) for q, n in enumerate((50, 57, 57))]; [cong(tong, lac(.09), t + q * B) for q in range(3)]; t += 2 * B
    a, le, moc = hat(loi, v1, l); b, *_ = hat(loi, v2, l); L_ = max(len(a), len(b)); a = np.pad(a, (0, L_ - len(a))); b = np.pad(b, (0, L_ - len(b)))
    for luot in (1, 2):
        g = a if luot == 1 else .85 * a + .5 * b; cong(giong, g, t - le); nen(tong, t, loi, .07 if luot == 1 else .10); i = 0
        for di, d in enumerate(loi):
            TL.append(dict(k='cau', t=round(t + moc[i][0], 3), l=l, luot=luot, c=di, py=PYZ[di] if l == 'zh' else '', s=[[x[0], round(t + moc[i + q][0], 3), round(t + moc[i + q][1], 3)] for q, x in enumerate(d)])); i += len(d)
        t += 24 * B
    t += B
TL.append(dict(k='het', t=round(t, 3))); [cong(tong, gay(n, 2.2, .25), t) for n in (38, 50, 57, 62, 66)]; t += 2.4
E_ = int(t * SR); tong, giong = tong[:E_], giong[:E_]
def vang(x):
    o = x.copy()
    for d, g in ((.031, .16), (.047, .12), (.071, .08)): i = int(d * SR); o[i:] += g * x[:-i]
    return o
os.makedirs('tai-nguyen/cp/bai-hat', exist_ok=True)
hai = dict(co=tong + vang(giong) * 1.25, nhac=tong); dinh = max(abs(v).max() for v in hai.values())
for k, v in hai.items():
    f = f"tai-nguyen/cp/bai-hat/{BAI['ma']}{'' if k == 'co' else '-nhac'}.mp3"; sf.write('/tmp/h.wav', np.tanh(v / dinh * .9) * 1.15, SR); sf.write(f"/tmp/{BAI['ma']}-goc{'' if k == 'co' else '-nhac'}.wav", np.tanh(v / dinh * .9) * 1.15, SR); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/h.wav', '-b:a', '72k', '-ac', '1', f], check=True); print(f, os.path.getsize(f) // 1024, 'KB')
json.dump(TL, open('/tmp/tl.json', 'w'), ensure_ascii=False)
open('day-online/bai-hat.js', 'w').write('/* sinh bởi cong-cu/bai-hat/hat.py, đừng sửa tay */\nwindow.HAT=' + json.dumps({BAI['ma']: dict(ten=BAI['ten'], dai=round(t, 2), tl=TL)}, ensure_ascii=False) + ';\n')
print('dài', round(t, 1), 'giây;', len(TL), 'mốc')
