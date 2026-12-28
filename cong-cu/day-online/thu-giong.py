# -*- coding: utf-8 -*-
"""Thu giọng cho câu chưa có giọng của web Canopy (chị Duyên duyệt 28/12/2026). Giọng như web: despina (Anh), zh-cn-techagent-1 (Trung), gemini-3.8-flash-lite-tts, gửi theo lô.
  python3 thu-giong.py dem | gui | lay | ghep      Khoá CHỈ đọc từ biến môi trường GEMINI_API_KEY.
Danh sách: $DS (json {en:{câu:…}, zh:{…}} do dsgiong.js); mp3 ra tai-nguyen/cp/giong/<id>.mp3 (web học) hoặc giong-day/ (web dạy)."""
import json, os, sys, re, hashlib, base64, subprocess, urllib.request, urllib.error, time
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); W = os.environ.get('GIONG_TAM', '/tmp/claude-0/s/250010202848/scratchpad/giongmoi'); os.makedirs(W + '/wav', exist_ok=True)
M = 'gemini-3.8-flash-lite-tts'; V = {'en': 'despina', 'zh': 'zh-cn-techagent-1'}
fid = lambda l, t: f"{l}_{hashlib.md5((l + ':' + t).encode()).hexdigest()[:10]}"
def doc(l, t):
    x = re.sub(r'\s*[（(][^）)]*[）)]', '', t)          # chú thích tranh trong ngoặc không đọc
    x = re.sub(r'[“”"]', '', x).replace(' – ', ', ')
    if l == 'zh': x = x.replace('Xiaomei', '小美')
    return x.strip()
def ds(): return [(fid(l, t), l, t) for l, d in json.load(open(W + '/ds.json')).items() for t in d]
def goi(m, d, b=None):
    q = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/' + d, method=m, data=json.dumps(b).encode() if b else None, headers={'Content-Type': 'application/json', 'x-goog-api-key': os.environ['GEMINI_API_KEY']})
    try: return json.load(urllib.request.urlopen(q, timeout=600))
    except urllib.error.HTTPError as e: sys.exit(f'LỖI {e.code}: ' + e.read().decode()[:400].replace(os.environ['GEMINI_API_KEY'], '***'))
def tim(o, k):
    if isinstance(o, dict):
        if k in o: return o[k]
        o = list(o.values())
    for x in o if isinstance(o, list) else []:
        r = tim(x, k)
        if r is not None: return r
v = (sys.argv + [''])[1]
if v == 'dem': L = ds(); print(len(L), 'câu, ≈', round(sum(len(t) / (15 if l == 'en' else 3.8) for _, l, t in L)), 'giây')
elif v == 'gui':
    L = [x for x in ds() if not os.path.exists(f'{W}/wav/{x[0]}.wav')]; lo = json.load(open(W + '/lo.json')) if os.path.exists(W + '/lo.json') else {}
    for i in range(0, len(L), 300):
        R = [{'request': {'contents': [{'role': 'user', 'parts': [{'text': doc(l, t)}]}], 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': V[l]}}}}}, 'metadata': {'key': k}} for k, l, t in L[i:i + 300]]
        r = goi('POST', f'models/{M}:batchGenerateContent', {'batch': {'display_name': f'canopy-giong-{i}', 'input_config': {'requests': {'requests': R}}}}); lo[r['name']] = [x[0] for x in L[i:i + 300]]; json.dump(lo, open(W + '/lo.json', 'w')); print(r['name'], len(R))
elif v == 'lay':
    lo = json.load(open(W + '/lo.json')); tk = 0
    for n, ks in lo.items():
        if os.path.exists(f'{W}/xong-{n[-8:]}'): continue
        r = goi('GET', n); print(n, tim(r, 'state')); D = tim(r, 'inlinedResponses'); D = tim(D, 'inlinedResponses') if isinstance(D, dict) else D; ok = 0
        for i, x in enumerate(D or []):
            k = (x.get('metadata') or {}).get('key') or ks[i]; d = tim(x, 'inlineData'); tk += tim(x, 'candidatesTokenCount') or 0
            if not d: print('không có tiếng', k, json.dumps(x)[:160]); continue
            b = base64.b64decode(d['data']); f = f'{W}/wav/{k}.wav'; ok += 1
            if 'wav' in d.get('mimeType', ''): open(f, 'wb').write(b)
            else: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', '-', f], input=b, check=True)
        if D: open(f'{W}/xong-{n[-8:]}', 'w').write(str(tk)); print('được', ok, 'token tiếng', tk)
