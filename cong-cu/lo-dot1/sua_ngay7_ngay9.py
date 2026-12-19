# -*- coding: utf-8 -*-
"""Sửa nhẹ truyện ngày 9 (Tick-Tock) và ngày 7 (Twelve Months) của web Canopy, chị Duyên duyệt 19/12/2026.
Giọng Anh despina, giọng Trung zh-cn-techagent-1, mô hình 3.8-flash-lite-tts (giống lô giọng đợt 1). Chỉ thu 3 đoạn ngắn, còn lại ghép từ đoạn đã duyệt.
  GEMINI_API_KEY=… python3 -I sua_ngay7_ngay9.py tts     -> thu 3 đoạn mới vào K/n9/*.wav
  python3 -I sua_ngay7_ngay9.py ghep                      -> ghép các clip mp3 vào tai-nguyen/cp/giong/ và ghi K/n9/clip_map.json
Khoá Gemini chỉ đọc từ biến môi trường, không bao giờ ghi vào tệp."""
import json, os, sys, hashlib, subprocess, tempfile, base64
sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1/tools')
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
N9 = f'{K}/n9'; REPO = '/home/claude/canopy'
GIONG = f'{REPO}/tai-nguyen/cp/giong'
MODEL = 'gemini-3.8-flash-lite-tts'
def fid(l, t): return f"{l}_{hashlib.md5((l + ':' + t).encode()).hexdigest()[:10]}"

# đoạn thu mới: tên file -> (giọng, lời)
NEW = {
    'en_5min': ('despina', 'Five minutes, Bông! Time for school!'),
    'zh_gai': ('zh-cn-techagent-1', '该去学校了！'),
    'en_12th': ('despina', "Let's count the months! January, February, March… December."),
}
# clip cần ghép: (lang, lời hiển thị trên web, [đoạn nguồn]); nguồn: file mp3 trong tai-nguyen/cp/giong, wav đã duyệt trong K, hoặc đoạn mới
SEG = lambda n: f'{K}/giong_wav_cuoi/{n}.wav'
CLIPS = [
    ('en', "Seven o'clock? Oh no! Five minutes, Bông! Time for school!", [f'{GIONG}/en_f2f2752dc1.mp3', f'{N9}/en_5min.wav']),
    ('zh', '七点？哎呀！还有五分钟，Bông！该去学校了！', [f'{GIONG}/zh_54d82cd78c.mp3', SEG('zh_zh-c_4a98a9cf4d5e'), f'{K}/ten/zh_fe7a3fbb5b.mp3', f'{N9}/zh_gai.wav']),
    ('en', 'Five minutes, Bông! Time for school!', [f'{N9}/en_5min.wav']),
    ('zh', '还有五分钟，Bông！该去学校了！', [SEG('zh_zh-c_4a98a9cf4d5e'), f'{K}/ten/zh_fe7a3fbb5b.mp3', f'{N9}/zh_gai.wav']),
    ('en', "Let's count the months! January, February, March… December.", [f'{N9}/en_12th.wav']),
]
TRIM = 'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.12,areverse'

if sys.argv[1:] == ['tts']:
    from gem_common import call, find_key
    os.makedirs(N9, exist_ok=True)
    for name, (voice, text) in NEW.items():
        out = f'{N9}/{name}.wav'
        if os.path.exists(out): print('đã có', name); continue
        r = call('POST', f'models/{MODEL}:generateContent', {'contents': [{'role': 'user', 'parts': [{'text': text}]}],
            'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voice}}}}})
        d = find_key(r, 'inlineData') or find_key(r, 'inline_data')
        if not d: sys.exit('không có âm thanh: ' + json.dumps(r)[:400])
        data = base64.b64decode(d['data']); mt = d.get('mimeType', '')
        if 'wav' in mt:                       # Gemini trả sẵn file WAV có tiêu đề: ghi thẳng
            open(out, 'wb').write(data)
        else:                                  # PCM 16-bit 24 kHz không tiêu đề
            raw = f'{N9}/{name}.pcm'; open(raw, 'wb').write(data)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', raw, out], check=True); os.remove(raw)
        print('ok', name, voice, text, mt)
elif sys.argv[1:] == ['ghep']:
    tmp = tempfile.mkdtemp(); gap = f'{tmp}/gap.wav'; cm = {}; n = 0
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.12', gap], check=True)
    for lang, text, srcs in CLIPS:
        parts = []
        for s in srcs:
            if not os.path.exists(s): sys.exit('thiếu ' + s)
            dst = f'{tmp}/n{n}.wav'; n += 1
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', s, '-af', TRIM, '-ac', '1', '-ar', '24000', dst], check=True); parts.append(dst)
        seq = []
        for i, q in enumerate(parts):
            if i: seq.append(gap)
            seq.append(q)
        lst = f'{tmp}/l{n}.txt'; open(lst, 'w').write(''.join(f"file '{q}'\n" for q in seq))
        cid = fid(lang, text); out = f'{GIONG}/{cid}.mp3'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-ac', '1', '-ar', '24000', '-b:a', '48k', out], check=True)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
        cm[cid] = {'lang': lang, 'text': text}; print(cid, lang, text, round(dur, 2), 's')
    json.dump(cm, open(f'{N9}/clip_map.json', 'w'), ensure_ascii=False, indent=1)
else:
    sys.exit(__doc__)
