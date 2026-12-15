"""Dựng lô giọng đợt 1 cho web Canopy từ dữ liệu web đã sửa (không gọi API).
 - Lời bài học Anh/Trung (web_thieu.json): despina / zh-cn-techagent-1, mô hình 3.8-flash-lite-tts.
 - Lời thầy Nam (SD.nam, SD.nam_ngay) và lời Việt (cầu nối, luật chơi): Puck, 3.8-flash-tts.
Ghi muc_giong.json (danh sách clip), seg_list.json (đoạn + kế hoạch ghép), req_giong/*.json (≤400 yêu cầu/lô, tách theo mô hình).
python3 -I dung_lenh_giong.py"""
import json, re, hashlib, os, collections
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
TEN = {('en', 'Xiaomei'): 'ten/en_a348ca9859.mp3', ('zh', 'Leo'): 'ten/zh_d837161621.mp3',
       ('zh', 'Anna'): 'ten/zh_279d83ed99.mp3', ('zh', 'Bông'): 'ten/zh_fe7a3fbb5b.mp3'}
M_LITE, M_FLASH = 'gemini-3.8-flash-lite-tts', 'gemini-3.8-flash-tts'
s = open('/home/claude/canopy/canopy-data.js', encoding='utf8').read()
SD = json.JSONDecoder().raw_decode(s[s.index('window.SD=') + 10:])[0]
W = json.load(open(f'{K}/web_thieu.json', encoding='utf8'))
def h(*a): return hashlib.md5('|'.join(a).encode()).hexdigest()[:12]
def fid(l, t): return f"{l}_{hashlib.md5((l + ':' + t).encode()).hexdigest()[:10]}"
segs = {}   # key -> [voice, model, lang, text]
def add(voice, model, lang, text):
    k = f'{lang}_{voice[:4]}_{h(voice, model, lang, text)}'; segs[k] = [voice, model, lang, text]; return k
def prep(t, l):
    x = t.replace('“', '').replace('”', '').replace('"', '')
    if l == 'zh':
        x = re.sub(r'(^|(?<=[。！？]))\s*(女|男|A|B|老师|妈妈|爸爸|服务员)：', r'\1', x)
        x = x.replace('Xiaomei', '小美')
    return x.strip()
def split_names(x, l):
    names = [n for (ll, n) in TEN if ll == l]
    if l == 'zh': names = [n for n in names]
    if not names: return [('tts', x)]
    out = []
    for p in re.split('(' + '|'.join(map(re.escape, names)) + ')', x):
        if not p: continue
        if (l, p) in TEN: out.append(('ten', TEN[(l, p)]))
        elif re.search(r'[A-Za-z一-鿿0-9]', p): out.append(('tts', p.strip(' ,，')))
    return out
muc = []; plan = {}
V = {'en': 'despina', 'zh': 'zh-cn-techagent-1'}
# 1) lời bài học
for l in ('en', 'zh'):
    for r in W[l]:
        t = r['t']; cid = fid(l, t)
        x = prep(t, l); seq = []
        for kind, v in split_names(x, l):
            seq.append(['ten', v] if kind == 'ten' else ['tts', add(V[l], M_LITE, l, v)])
        if not seq: continue
        plan[cid] = seq; muc.append({'id': cid, 'lang': l, 'text': t, 'kind': 'bai', 'ngay': r['days'][:3]})
# 2) lời thầy Nam: SD.nam (id d01…), SD.nam_ngay (g01…) -> thay_<id>_en / _zh
nam_lines = {}
for k, L in SD['nam'].items():
    for p in L: nam_lines[p['id']] = (p['en'], p['zh'])
for k, (e, z) in SD['nam_ngay'].items(): nam_lines[k] = (e, z)
for i, (e, z) in nam_lines.items():
    plan[f'thay_{i}_en'] = [['tts', add('Puck', M_FLASH, 'en', prep(e, 'en'))]]
    plan[f'thay_{i}_zh'] = [['tts', add('Puck', M_FLASH, 'zh', prep(z, 'zh'))]]
    muc.append({'id': f'thay_{i}', 'lang': 'thay', 'text': e + ' | ' + z, 'kind': 'thay'})
# 3) lời Việt (cầu nối + luật chơi) có chèn {en:}/{zh:}
vi_lines = collections.OrderedDict()
for n, d in SD['days'].items():
    for st in d['steps']:
        if st.get('vi'): vi_lines[st['vi']] = vi_lines.get(st['vi'], []) + [int(n)]
for k, v in (SD.get('vi_type') or {}).items():
    if v: vi_lines.setdefault(v, [])
for t, days in vi_lines.items():
    cid = 'vi_' + hashlib.md5(t.encode()).hexdigest()[:10]; seq = []
    for part in re.split(r'(\{(?:en|zh):[^}]+\})', t):
        m = re.match(r'\{(en|zh):([^}]+)\}', part)
        if m:
            lang, txt = m.group(1), m.group(2)
            if lang == 'zh': txt = txt.replace('Xiaomei', '小美')
            seq.append(['tts', add('Puck', M_FLASH, lang, txt)])
        else:
            p = part.strip()
            if re.fullmatch(r'[\s.,:;!?]*', p): continue
            seq.append(['tts', add('Puck', M_FLASH, 'vi', p.lstrip(',;: '))])
    plan[cid] = seq; muc.append({'id': cid, 'lang': 'vi', 'text': t, 'kind': 'vi', 'ngay': days[:3]})
json.dump(muc, open(f'{K}/muc_giong.json', 'w'), ensure_ascii=False, indent=0)
json.dump({'segs': segs, 'plan': plan}, open(f'{K}/seg_list.json', 'w'), ensure_ascii=False, indent=0)
os.makedirs(f'{K}/req_giong', exist_ok=True)
for f in os.listdir(f'{K}/req_giong'): os.remove(f'{K}/req_giong/{f}')
by = collections.OrderedDict()
for k, (v, m, l, t) in segs.items(): by.setdefault(m, []).append(k)
nf = 0; files = []
for m, keys in by.items():
    for i in range(0, len(keys), 400):
        nf += 1
        reqs = [{'key': k, 'contents': [{'role': 'user', 'parts': [{'text': segs[k][3]}]}],
                 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': segs[k][0]}}}}} for k in keys[i:i + 400]]
        p = f'{K}/req_giong/req_aud_{nf:02d}.json'
        json.dump({'model': m, 'display_name': f'canopy-dot1-aud-{nf}', 'requests': reqs}, open(p, 'w'), ensure_ascii=False); files.append((p, m, len(reqs)))
c = collections.Counter((m, l) for v, m, l, t in segs.values())
print('clip', len(plan), '| đoạn đọc', len(segs), '| lô', nf); print(dict(c)); print(files)
print('vi lines', len(vi_lines), '| nam', len(nam_lines))
tok = {}
for v, m, l, t in segs.values():
    per = {'zh': 35, 'en': 52, 'vi': 90}[l]; tok[m] = tok.get(m, 0) + per
print('ước token âm thanh (theo lô thử):', tok)
