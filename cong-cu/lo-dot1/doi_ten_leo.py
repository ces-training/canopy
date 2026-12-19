# -*- coding: utf-8 -*-
"""Đổi tên Xiaomei -> Leo trong 5 câu truyện tiếng Trung của web Canopy (chị Duyên chọn 18/12/2026: theo lời Anh).
Cách làm giống lô giọng đợt 1: đoạn đọc bằng giọng zh-cn-techagent-1 (3.8-flash-lite-tts), tên Leo/Bông chèn từ file tên đã duyệt (ten/), nghỉ 0,12 s giữa các đoạn.
  python3 -I doi_ten_leo.py req              -> ghi req_leo/req_aud_leo.json (chỉ các đoạn chưa có sẵn; không gọi API)
  python3 -I doi_ten_leo.py ghep             -> ghép 5 clip mp3 vào tai-nguyen/cp/giong/ và ghi leo_clip_map.json
Khoá Gemini chỉ đọc từ biến môi trường GEMINI_API_KEY, không bao giờ ghi vào tệp."""
import json, os, re, sys, hashlib, subprocess, tempfile, shutil
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'            # thư mục làm việc của lô giọng đợt 1
REPO = '/home/claude/canopy'
MODEL, VOICE = 'gemini-3.8-flash-lite-tts', 'zh-cn-techagent-1'
TEN = {'Leo': f'{K}/ten/zh_d837161621.mp3', 'Anna': f'{K}/ten/zh_279d83ed99.mp3', 'Bông': f'{K}/ten/zh_fe7a3fbb5b.mp3'}
CU_MOI = {  # chữ cũ (Xiaomei) -> chữ mới (Leo)
    'Xiaomei，你好！这是我的朋友Bông。': 'Leo，你好！这是我的朋友Bông。',
    '星期一？老师好！大家好！星期二，我去见我的朋友Xiaomei。': '星期一？老师好！大家好！星期二，我去见我的朋友Leo。',
    '太好了！星期天见，Xiaomei！': '太好了！星期天见，Leo！',
    '周末，Bông和Xiaomei在游泳池边玩。星期天，他们去看猴子。太好了！': '周末，Bông和Leo在游泳池边玩。星期天，他们去看猴子。太好了！',
    'Xiaomei，告诉我今天几月几号。': 'Leo，告诉我今天几月几号。'}
def h(*a): return hashlib.md5('|'.join(a).encode()).hexdigest()[:12]
def fid(t): return 'zh_' + hashlib.md5(('zh:' + t).encode()).hexdigest()[:10]
def key(text): return f'zh_{VOICE[:4]}_{h(VOICE, MODEL, "zh", text)}'
def split(x):
    out = []
    for p in re.split('(' + '|'.join(map(re.escape, TEN)) + ')', x):
        if not p: continue
        if p in TEN: out.append(('ten', p))
        elif re.search(r'[A-Za-z一-鿿0-9]', p): out.append(('tts', p.strip(' ,，')))
    return out
S = json.load(open(f'{K}/seg_list.json'))['segs']; have = {v[3]: k for k, v in S.items() if v[2] == 'zh' and v[0] == VOICE and v[1] == MODEL}
plan = {}; new = {}
for old, nw in CU_MOI.items():
    seq = []
    for kind, v in split(nw):
        if kind == 'ten': seq.append(['ten', v])
        else:
            k = have.get(v) or key(v)
            if v not in have: new[k] = v
            seq.append(['tts', k, v])
    plan[fid(nw)] = {'old': fid(old), 'text': nw, 'seq': seq}
if __name__ == '__main__' and sys.argv[1:] == ['req']:
    os.makedirs(f'{K}/req_leo', exist_ok=True)
    reqs = [{'key': k, 'contents': [{'role': 'user', 'parts': [{'text': t}]}],
             'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': VOICE}}}}} for k, t in new.items()]
    json.dump({'model': MODEL, 'display_name': 'canopy-doi-ten-leo', 'requests': reqs}, open(f'{K}/req_leo/req_aud_leo.json', 'w'), ensure_ascii=False)
    json.dump({'new': new, 'plan': plan}, open(f'{K}/req_leo/plan.json', 'w'), ensure_ascii=False, indent=1)
    print('đoạn mới', len(new), '| dùng lại', sum(1 for p in plan.values() for s in p['seq'] if s[0] == 'tts' and s[1] not in new)); [print(' ', k, t) for k, t in new.items()]
elif __name__ == '__main__' and sys.argv[1:] == ['ghep']:
    TRIM = 'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.12,areverse'
    tmp = tempfile.mkdtemp(); gap = f'{tmp}/gap.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.12', gap], check=True)
    cm = {}; n = 0
    for cid, p in plan.items():
        parts = []
        for s in p['seq']:
            src = TEN[s[1]] if s[0] == 'ten' else next((f for f in (f'{K}/giong_wav_leo/{s[1]}.wav', f'{K}/giong_wav_cuoi/{s[1]}.wav') if os.path.exists(f)), None)
            if not src: sys.exit('thiếu đoạn ' + str(s))
            dst = f'{tmp}/n{n}.wav'; n += 1
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', TRIM, '-ac', '1', '-ar', '24000', dst], check=True); parts.append(dst)
        seq = []
        for i, q in enumerate(parts):
            if i: seq.append(gap)
            seq.append(q)
        lst = f'{tmp}/l.txt'; open(lst, 'w').write(''.join(f"file '{q}'\n" for q in seq))
        out = f'{REPO}/tai-nguyen/cp/giong/{cid}.mp3'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-ac', '1', '-ar', '24000', '-b:a', '48k', out], check=True)
        cm[cid] = {'old': p['old'], 'text': p['text']}
        print(cid, p['text'], round(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout), 2), 's')
    json.dump(cm, open(f'{K}/leo_clip_map.json', 'w'), ensure_ascii=False, indent=1)
