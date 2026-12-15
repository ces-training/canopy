"""Đọc kết quả nghe kiểm -> asr_bad.json. Khoá chỉ từ biến môi trường. python3 -I doc_asr_giong.py <ten_lo>... (hoặc file ten_lo.txt)"""
import sys, json, re, unicodedata, difflib, os, collections
sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1/tools'); sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu')
from gem_common import call, find_key
from pinyin_chuan import py as PYC
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
S = json.load(open(f'{K}/seg_list.json'))['segs']
names = []
for a in sys.argv[1:]:
    names += [l.split()[1] for l in open(a) if l.startswith('BATCH')] if os.path.exists(a) else [a]
res = json.load(open(f'{K}/asr_raw.json')) if os.path.exists(f'{K}/asr_raw.json') and os.environ.get('GOP') else {}
for name in names:
    r = call('GET', name, timeout=900); items = find_key(r, 'inlinedResponses') or []
    while isinstance(items, dict): items = find_key(items, 'inlinedResponses') or []
    for it in items:
        k = it['metadata']['key']; resp = it.get('response') or {}
        try: t = resp['candidates'][0]['content']['parts'][0]['text'].strip()
        except Exception: t = ''
        res[k] = t
json.dump(res, open(f'{K}/asr_raw.json', 'w'), ensure_ascii=False, indent=0)
def nz(s): return re.sub(r'[^一-鿿]', '', s.replace('兒', '儿'))
def ne(s): return re.sub(r'[^a-z0-9]', '', s.lower().replace('colour', 'color'))
TONE = {'ā':('a',1),'á':('a',2),'ǎ':('a',3),'à':('a',4),'ē':('e',1),'é':('e',2),'ě':('e',3),'è':('e',4),'ī':('i',1),'í':('i',2),'ǐ':('i',3),'ì':('i',4),
        'ō':('o',1),'ó':('o',2),'ǒ':('o',3),'ò':('o',4),'ū':('u',1),'ú':('u',2),'ǔ':('u',3),'ù':('u',4),'ǖ':('ü',1),'ǘ':('ü',2),'ǚ':('ü',3),'ǜ':('ü',4)}
def syl(s):
    s = unicodedata.normalize('NFC', s.lower()); out = []
    for w in re.findall(r"[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]+", s):
        b = ''.join(TONE.get(c, (c, 0))[0] for c in w); t = max([TONE.get(c, (c, 0))[1] for c in w] + [0]); out.append((b, t))
    return out
def tone_bad(heard, want):
    W = syl(want); H = syl(heard)
    if ''.join(b for b, _ in H) != ''.join(b for b, _ in W): return False
    flat = []
    for b, t in H: flat += [(c, t) for c in b]
    pos = 0
    for i, (b, t) in enumerate(W):
        seg = flat[pos:pos + len(b)]; pos += len(b); ht = max([x[1] for x in seg] + [0])
        if t == 0: continue
        nxt = W[i + 1][1] if i + 1 < len(W) else 0
        if ht == t or ht == 0: continue
        if t == 3 and ht == 2 and nxt == 3: continue
        if b in ('yi', 'bu') and ht in (2, 4): continue      # 一/不 đổi thanh
        return True
    return False
bad = []
for k, (voice, model, lang, text) in S.items():
    if lang == 'zh':
        outs = [res.get(f'{k}__{n}', '') for n in (0, 1)]
        if not any(outs) and f'{k}__0' not in res: continue
        if not all(outs): bad.append((k, lang, text, outs, 'thiếu kết quả')); continue
        want = nz(text); ch = [difflib.SequenceMatcher(None, nz(o.split('\n')[0]), want).ratio() < 0.999 for o in outs]
        wpy = PYC(text, noi=True); py = [tone_bad(o.split('\n')[-1], wpy) for o in outs]
        if all(ch): bad.append((k, lang, text, outs, 'chữ lệch cả 2 lần'))
        elif all(py): bad.append((k, lang, text, outs, 'thanh điệu lệch cả 2 lần'))
        elif any(ch) or any(py): bad.append((k, lang, text, outs, 'nghi: 1 lần lệch'))
    else:
        o = res.get(f'{k}__0')
        if o is None: continue
        r = difflib.SequenceMatcher(None, ne(o), ne(text)).ratio()
        if r < 0.85: bad.append((k, lang, text, [o], f'lệch {r:.2f}'))
json.dump(bad, open(f'{K}/asr_bad.json', 'w'), ensure_ascii=False, indent=0)
print(collections.Counter(b[4].split(' 0.')[0].split(' 1')[0] if b[4].startswith('lệch') else b[4] for b in bad), 'tổng đoạn', len(S), 'đã nghe', len({k.split('__')[0] for k in res}))
