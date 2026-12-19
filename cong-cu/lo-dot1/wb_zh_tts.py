# -*- coding: utf-8 -*-
"""Thu giọng Trung cho các câu NGHE/NÓI MỚI của Workbook Canopy Unit 1 (chị Duyên duyệt 19/12/2026: trần 0,15 USD).
Chỉ thu câu chưa có trong out/clips.json và chưa có trong audio_zh/extra_clips.json. Giọng giống web Canopy:
zh-cn-techagent-1, mô hình gemini-3.8-flash-lite-tts. Khoá chỉ đọc từ biến môi trường GEMINI_API_KEY, không bao giờ ghi vào tệp.
  python3 -I wb_zh_tts.py dry                         -> liệt kê câu cần thu và ước tiền, không gọi mạng
  GEMINI_API_KEY=… python3 -I wb_zh_tts.py tts        -> thu từng câu vào <WORK>/wav/*.wav (bỏ qua câu đã có), ghi sổ chi tiêu
  GEMINI_API_KEY=… python3 -I wb_zh_tts.py asr        -> nghe lại bằng máy (gemini-3.8-flash), so với chữ cần đọc
  python3 -I wb_zh_tts.py ghep                        -> cắt khoảng lặng, ghi mp3 vào cong-cu/workbook/audio_zh/ và extra_clips.json
Dừng ngay nếu gặp 402 / hết tiền; không thử lại."""
import json, os, sys, hashlib, subprocess, base64, re
sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1/tools')
REPO = '/home/claude/canopy'
WBD = f'{REPO}/cong-cu/workbook'
sys.path.insert(0, WBD)
import wb_zh
WORK = '/tmp/claude-0/s/472068799818/scratchpad/zhtts'
AUD = f'{WBD}/audio_zh'
MODEL, VOICE, ASR_MODEL = 'gemini-3.8-flash-lite-tts', 'zh-cn-techagent-1', 'gemini-3.8-flash'
CAP_USD = 0.15
# giá giữ cao cho an toàn (USD / 1 triệu token): âm thanh ra 10, chữ vào 1, âm thanh vào 1,5, chữ ra 1
P_AUDIO_OUT, P_TEXT_IN, P_AUDIO_IN, P_TEXT_OUT = 10.0, 1.0, 1.5, 1.0
TRIM = 'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.12,areverse'
def fid(l, t): return f"{l}_{hashlib.md5((l + ':' + t).encode()).hexdigest()[:10]}"

def need():
    c = json.load(open(f'{WBD}/out/clips.json', encoding='utf-8'))['zh']
    ep = f'{AUD}/extra_clips.json'
    extra = json.load(open(ep, encoding='utf-8')) if os.path.exists(ep) else {}
    return [t for t in wb_zh.all_audio_lines() if t not in c and t not in extra]

def ledger_add(entry):
    os.makedirs(WORK, exist_ok=True); p = f'{WORK}/spend.json'
    L = json.load(open(p)) if os.path.exists(p) else []
    L.append(entry); json.dump(L, open(p, 'w'), indent=1)
    return L
def spent():
    p = f'{WORK}/spend.json'
    return sum(e['usd'] for e in json.load(open(p))) if os.path.exists(p) else 0.0

def usd(um, audio_out=False, audio_in=False):
    if not um: return 0.0
    o = um.get('candidatesTokenCount', 0); i = um.get('promptTokenCount', 0)
    return (o * (P_AUDIO_OUT if audio_out else P_TEXT_OUT) + i * (P_AUDIO_IN if audio_in else P_TEXT_IN)) / 1e6

mode = sys.argv[1] if len(sys.argv) > 1 else ''
lines = need()
if mode == 'dry':
    est = len(lines) * (40 * P_AUDIO_OUT + 30 * P_TEXT_IN) / 1e6
    print(len(lines), 'câu cần thu · ước', round(est, 4), 'USD (giá giữ cao) · trần', CAP_USD)
    for t in lines: print(' ', t)
elif mode == 'tts':
    from gem_common import call, find_key
    os.makedirs(f'{WORK}/wav', exist_ok=True)
    for t in lines:
        out = f'{WORK}/wav/{fid("zh", t)}.wav'
        if os.path.exists(out): print('đã có', t); continue
        if spent() > CAP_USD: sys.exit(f'ĐÃ CHẠM TRẦN {CAP_USD} USD (đã chi ~{spent():.4f}). Dừng, báo chị.')
        r = call('POST', f'models/{MODEL}:generateContent', {'contents': [{'role': 'user', 'parts': [{'text': t}]}],
            'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': VOICE}}}}})
        d = find_key(r, 'inlineData') or find_key(r, 'inline_data')
        if not d: sys.exit('không có âm thanh: ' + json.dumps(r)[:400])
        data = base64.b64decode(d['data']); mt = d.get('mimeType', '')
        if 'wav' in mt: open(out, 'wb').write(data)
        else:
            raw = out + '.pcm'; open(raw, 'wb').write(data)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', raw, out], check=True); os.remove(raw)
        um = r.get('usageMetadata'); ledger_add({'kind': 'tts', 'text': t, 'usage': um, 'usd': usd(um, audio_out=True)})
        print('ok', t, mt, um and um.get('candidatesTokenCount'))
    print(f'chi ước tính cộng dồn: {spent():.4f} USD (trần {CAP_USD})')
elif mode == 'asr':
    from gem_common import call, find_key
    res_p = f'{WORK}/asr.json'; res = json.load(open(res_p)) if os.path.exists(res_p) else {}
    bad = 0
    for t in wb_zh.all_audio_lines():
        w = f'{WORK}/wav/{fid("zh", t)}.wav'
        if not os.path.exists(w): continue
        if t in res: heard = res[t]
        else:
            if spent() > CAP_USD: sys.exit(f'ĐÃ CHẠM TRẦN {CAP_USD} USD. Dừng.')
            b64 = base64.b64encode(open(w, 'rb').read()).decode()
            r = call('POST', f'models/{ASR_MODEL}:generateContent', {'contents': [{'role': 'user', 'parts': [
                {'text': 'Transcribe this short Mandarin audio exactly. Output only the Chinese characters you hear, with punctuation, nothing else.'},
                {'inlineData': {'mimeType': 'audio/wav', 'data': b64}}]}]})
            heard = ''.join(p.get('text', '') for c in r.get('candidates', []) for p in c.get('content', {}).get('parts', [])).strip()
            um = r.get('usageMetadata'); ledger_add({'kind': 'asr', 'text': t, 'usage': um, 'usd': usd(um, audio_in=True)})
            res[t] = heard; json.dump(res, open(res_p, 'w'), ensure_ascii=False, indent=1)
        norm = lambda s: re.sub(r'[\s，。？！、,.?!“”"\']', '', s)
        ok = norm(heard) == norm(t)
        if not ok: bad += 1
        print('OK ' if ok else '?? ', t, '→', heard)
    print('lệch:', bad, f'· chi ước tính cộng dồn {spent():.4f} USD')
elif mode == 'ghep':
    os.makedirs(AUD, exist_ok=True); ep = f'{AUD}/extra_clips.json'
    extra = json.load(open(ep, encoding='utf-8')) if os.path.exists(ep) else {}
    for t in lines:
        w = f'{WORK}/wav/{fid("zh", t)}.wav'
        if not os.path.exists(w): print('thiếu wav', t); continue
        out = f'{AUD}/{fid("zh", t)}.mp3'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-af', TRIM, '-ac', '1', '-ar', '24000', '-b:a', '48k', out], check=True)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout)
        extra[t] = [os.path.relpath(out, REPO)]; print(round(dur, 2), 's', t)
    json.dump(extra, open(ep, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
else:
    sys.exit(__doc__)
