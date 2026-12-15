"""Tạo yêu cầu lô NGHE KIỂM cho các đoạn giọng vừa tạo (không gọi API). Trung nghe 2 lần (chữ + pinyin nghe được), Anh và Việt 1 lần.
python3 -I dung_asr_giong.py [giong_wav] [file_chi_nghe_lai.json]"""
import json, os, sys, base64, subprocess, tempfile
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
SEG = sys.argv[1] if len(sys.argv) > 1 else f'{K}/giong_wav'
ONLY = set(json.load(open(sys.argv[2]))) if len(sys.argv) > 2 else None
MODEL = 'gemini-3.5-flash-lite'
S = json.load(open(f'{K}/seg_list.json'))['segs']
Q = {'zh': 'Transcribe this Mandarin audio exactly in simplified Chinese characters, then on a new line give Hanyu Pinyin with tone marks for what you actually HEAR (do not correct tones). Output only those two lines.',
     'en': 'Transcribe this English audio exactly. Output only the transcript.',
     'vi': 'Chép lại chính xác lời nói trong đoạn âm thanh (tiếng Việt, và mọi từ nước ngoài). Chỉ ghi lời.'}
tmp = tempfile.mkdtemp(); reqs = []
for k, (voice, model, lang, text) in S.items():
    if ONLY is not None and k not in ONLY: continue
    w = os.path.join(SEG, k + '.wav')
    if not os.path.exists(w): continue
    mp = os.path.join(tmp, k + '.mp3')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-ac', '1', '-ar', '16000', '-b:a', '32k', mp], check=True)
    a = base64.b64encode(open(mp, 'rb').read()).decode()
    for n in range(2 if lang == 'zh' else 1):
        reqs.append({'key': f'{k}__{n}', 'contents': [{'role': 'user', 'parts': [{'text': Q[lang]}, {'inlineData': {'mimeType': 'audio/mpeg', 'data': a}}]}],
                     'generationConfig': {'temperature': 0 if n == 0 else 0.4}})
out = f'{K}/req_asr' if ONLY is None else f'{K}/req_asr_lai'
os.makedirs(out, exist_ok=True)
for f in os.listdir(out): os.remove(f'{out}/{f}')
n = 0; size = 0; cur = []
def flush():
    global n, cur
    if cur:
        n += 1; json.dump({'model': MODEL, 'display_name': f'canopy-dot1-asr-{n}', 'requests': cur}, open(f'{out}/req_asr_{n:02d}.json', 'w')); cur = []
for r in reqs:
    s = len(r['contents'][0]['parts'][1]['inlineData']['data'])
    if size + s > 15_000_000 or len(cur) >= 400: flush(); size = 0
    cur.append(r); size += s
flush(); print(len(reqs), 'yêu cầu nghe kiểm ->', n, 'lô', out)
