"""Vòng nghe kiểm thứ ba (mô hình mạnh hơn, dặn nghe hết) cho các đoạn còn nghi nặng: nghe cả bản gốc (a) và bản làm lại (b)."""
import json, os, base64, subprocess, tempfile
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
S = json.load(open(f'{K}/seg_list.json'))['segs']; C = json.load(open(f'{K}/con_nghi.json'))
keys = C['con_nghi'] + C['ngoai_ds']
Q = {'zh': 'Transcribe this ENTIRE Mandarin audio exactly in simplified Chinese characters. Include every sentence until the very end of the audio; do not stop early and do not summarize. Then on a new line give Hanyu Pinyin with tone marks for what you actually HEAR (do not correct tones). Output only those two lines.',
     'en': 'Transcribe this English audio exactly, every word until the end. Output only the transcript.',
     'vi': 'Chép lại chính xác toàn bộ lời nói trong đoạn âm thanh (tiếng Việt, và mọi từ nước ngoài), đến hết đoạn. Chỉ ghi lời.'}
tmp = tempfile.mkdtemp(); reqs = []
for k in keys:
    lang = S[k][2]
    for tag, name in (('a', k), ('b', k + '__r1')):
        w = f'{K}/giong_wav/{name}.wav'
        if not os.path.exists(w): continue
        mp = f'{tmp}/{name}.mp3'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-ac', '1', '-ar', '16000', '-b:a', '32k', mp], check=True)
        a = base64.b64encode(open(mp, 'rb').read()).decode()
        reqs.append({'key': f'{k}__{tag}', 'contents': [{'role': 'user', 'parts': [{'text': Q[lang]}, {'inlineData': {'mimeType': 'audio/mpeg', 'data': a}}]}], 'generationConfig': {'temperature': 0}})
os.makedirs(f'{K}/req_asr3', exist_ok=True)
json.dump({'model': 'gemini-3.8-flash', 'display_name': 'canopy-dot1-asr3', 'requests': reqs}, open(f'{K}/req_asr3/req_asr3_01.json', 'w'))
print(len(keys), 'đoạn;', len(reqs), 'yêu cầu')
