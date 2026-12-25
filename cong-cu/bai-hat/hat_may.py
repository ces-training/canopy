#!/usr/bin/env python3
"""BƯỚC 1 – máy HÁT thật (không phải giọng đọc bị kéo): SoulX-Singer, mã nguồn mở Apache 2.0, chạy tại chỗ, 0 đồng.
Nhận đúng nốt + đúng lời của tệp bai_*.py, ra giọng hát không nhạc ở cong-cu/bai-hat/giong/<mã>-<en|zh>[-2].mp3.
Giọng mẫu là giọng máy Kokoro (tạo bằng mau_giong.py), KHÔNG dùng giọng ca sĩ hay người thật nào khi chưa được phép.
Chạy: python hat_may.py bai_u1_seven_days <thư mục mã SoulX-Singer> <model.pt> <thư mục giọng mẫu> [số lượt]
Cài: git clone github.com/Soul-AILab/SoulX-Singer; model.pt (2,8 GB) ở huggingface.co/Soul-AILab/SoulX-Singer;
  python 3.11 + torch==2.5.1 torchaudio==2.5.1 "numpy<2" librosa transformers==4.41.2 omegaconf einops accelerate soundfile pyworld sherpa-onnx "setuptools<81"
Máy 2 nhân, 7 GB nhớ: khoảng 6 phút cho 15 giây hát. Hát cả bài một lượt, rồi chỉ hát lại riêng câu còn lỗi."""
import sys, os, re, json, importlib, subprocess, time, glob, numpy as np
DAY = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, DAY)
BAI_ = importlib.import_module(sys.argv[1]); MA, CK, MAU = map(os.path.abspath, sys.argv[2:5]); LUOT = int(sys.argv[5]) if len(sys.argv) > 5 else 2
sys.path.insert(0, MA); os.chdir(MA)
import torch, soundfile as sf, pyworld as pw, sherpa_onnx
from scipy.signal import resample_poly
from soulxsinger.utils.file_utils import load_config
from soulxsinger.models.soulxsinger import SoulXSinger
from soulxsinger.utils.data_processor import DataProcessor
SR = 24000; B = 60 / BAI_.BAI['bpm']; DAU = .6
GIONG = [('', 'zf_xiaoyi'), ('-2', 'af_heart')]  # giọng chính, giọng phụ hoà vào lượt 2
def ban(loi, l):
    """bảng nốt: loại 1 = nghỉ, 2 = âm mới, 3 = luyến; cuối câu chừa 0,16 giây lấy hơi"""
    r = [('<SP>', DAU, 0, 1)]
    for d in loi:
        for i, (_, a, ns) in enumerate(d):
            for j, (n, p) in enumerate(ns):
                c = i == len(d) - 1 and j == len(ns) - 1; r.append((l + '_' + a, p * B - .16 * c, n, 3 if j else 2))
                if c: r.append(('<SP>', .16 if d is not loi[-1] else 1.0, 0, 1))
    return dict(zip(('phoneme', 'duration', 'note_pitch', 'note_type'), (' '.join(map(str, x)) for x in zip(*r))))
m = SoulXSinger(load_config('soulxsinger/config/soulxsinger.yaml')); m.load_state_dict(torch.load(CK, weights_only=True, map_location='cpu', mmap=True)['state_dict'], strict=True, assign=True); m.eval()
dp = DataProcessor(480, SR, 'soulxsinger/utils/phoneme/phone_set.json', 'cpu')
D_ = glob.glob(MAU + '/sherpa-onnx-sense*/')[0]
R = {l: sherpa_onnx.OfflineRecognizer.from_sense_voice(model=D_ + 'model.int8.onnx', tokens=D_ + 'tokens.txt', language=l, use_itn=False) for l in ('en', 'zh')}
def nghe(a, l):
    s = R[l].create_stream(); s.accept_waveform(16000, resample_poly(np.r_[np.zeros(2400), a, np.zeros(2400)], 2, 3).astype(np.float32)); R[l].decode_stream(s); return s.result.text
def du_am(a, loi):
    """máy hay bật thêm một âm tiết sau chữ cuối câu (vd "Monday" + "cây"): đang ngân thì tắt hẳn rồi lại to lên, trước khi câu sau bắt đầu"""
    from scipy.signal import butter, sosfilt
    W = 240; a = sosfilt(butter(4, 1200, fs=SR, output='sos'), a); e = 20 * np.log10(np.sqrt((a[:len(a) // W * W].reshape(-1, W).astype(float) ** 2).mean(1)) + 1e-6); t = DAU; r = []
    for k, d in enumerate(loi):
        T = [sum(p for _, p in x[2]) * B for x in d]; s = t + sum(T[:-1]) + .12; t += sum(T); f = t - .06 if k < len(loi) - 1 else len(a) / SR
        w = e[int(s * 100):int(f * 100)]; im = np.where(w < -40)[0]
        if len(im) and im[0] > 0 and w[im[0]:].max() > -33: r.append((d[-1][0], round(s + im[0] / 100, 2)))
    return r
def kiem(a, loi, l):
    """chấm từng câu: số nốt lệch quá 50 cent + 3 nếu máy nghe sai chữ + 5 nếu thừa âm cuối câu"""
    a = a.astype(float); f, _ = pw.harvest(a, SR, f0_floor=90, f0_ceil=800); t = x0 = DAU; r = []; W = SR // 100; thua = du_am(a, loi)
    loc = lambda s: re.sub(r'(it)\1', r'\1', ''.join(q for q in s.lower() if q.isalnum()))
    for d in loi:
        sai = []
        for x in d:
            for n, p in x[2]:
                w = f[int((t + p * B * .35) / .005):int((t + p * B * .75) / .005)]; w = w[w > 0]; c = 1200 * np.log2(np.median(w) / (440 * 2 ** ((n - 69) / 12))) if len(w) else 9999
                if abs(c) > 50: sai.append((x[0], round(c)))
                t += p * B
        g = nghe(a[int((x0 - .1) * SR):int((t + .05) * SR)], l); lech = loc(g) != loc(''.join(x[0] for x in d)); th = [q for q in thua if x0 <= q[1] < t + .9]
        r.append((len(sai) + 3 * lech + 5 * len(th), sai, g if lech else '', th)); x0 = t
    return r
def hat(loi, l, v, h):
    p = dp.process(json.load(open(f'{MAU}/mau_{v}.json')), None); w, _ = sf.read(f'{MAU}/mau_{v}.wav', dtype='float32'); W = torch.tensor(w)[None]; k = min(p['mel2note'].shape[1], W.shape[1] // 480); p['mel2note'] = p['mel2note'][:, :k]; p['waveform'] = W[:, :k * 480]; torch.manual_seed(h)
    with torch.no_grad(): return m.infer(dict(prompt=p, target=dp.process(ban(loi, l), None)), auto_shift=False, pitch_shift=0, n_steps=32, cfg=3, control='score').squeeze().numpy().astype(float)
os.makedirs(DAY + '/giong', exist_ok=True); rms = lambda x: np.sqrt(np.mean(x ** 2) + 1e-12)
for duoi, v in GIONG:
    for l, loi in (('en', BAI_.EN), ('zh', BAI_.ZH)):
        if l not in os.environ.get('TIENG', 'en,zh'): continue
        tam = f"/tmp/hat_{BAI_.BAI['ma']}-{l}{duoi}_{BAI_.BAI['bpm']}.npy"; t0 = time.time(); a = np.load(tam) if os.path.exists(tam) else hat(loi, l, v, 0); np.save(tam, a); q = kiem(a, loi, l); print(v, l, 'cả bài', q, round(time.time() - t0), 's', flush=True)
        for i, d in enumerate(loi):  # câu nào còn lỗi thì hát lại riêng câu đó, thay vào giữa hai khoảng lặng
            s = sum(p for e in loi[:i] for x in e for _, p in x[2]) * B; D = sum(p for x in d for _, p in x[2]) * B
            for h in range(1, LUOT + 1):
                if not q[i][0]: break
                b = hat([d], l, v, h); z = kiem(b, [d], l)[0]; print('   câu', i + 1, 'lượt', h, z, round(time.time() - t0), 's', flush=True)
                if z[0] < q[i][0]:
                    c = b[int((DAU - .09) * SR):int((DAU + D - .09) * SR)]; k0 = int((DAU + s - .09) * SR); g = a[k0:k0 + len(c)]; c = c[:len(g)] * np.clip(rms(g) / rms(c[:len(g)]), .6, 1.6); F = int(.02 * SR); e = np.ones(len(c)); e[:F] = np.linspace(0, 1, F); e[-F:] = np.linspace(1, 0, F); a[k0:k0 + len(c)] = c * e + g * (1 - e); q[i] = z
        np.save(tam.replace('.npy', '-xong.npy'), a); sf.write('/tmp/g.wav', a, SR); print('  xong', l + duoi, [x[0] for x in kiem(a, loi, l)], flush=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/g.wav', '-b:a', '128k', f"{DAY}/giong/{BAI_.BAI['ma']}-{l}{duoi}.mp3"], check=True)
