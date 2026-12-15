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
res = json.load(open(f'{K}/asr_raw.json')) if os.path.exists(f'{K}/asr_raw.json') and (os.environ.get('GOP') or os.environ.get('OFFLINE')) else {}
for name in ([] if os.environ.get('OFFLINE') else names):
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
def flat_tones(s):
    s = unicodedata.normalize('NFC', s.lower()); out = []
    for c in s:
        if c in TONE: out.append((TONE[c][0], TONE[c][1]))
        elif re.match(r'[a-zü]', c): out.append((c, 0))
    return out
def tone_bad(heard, want):
    H = syl(heard); Wf = flat_tones(want); Hf = flat_tones(heard)
    if not H or ''.join(b for b, _ in Hf) != ''.join(b for b, _ in Wf): return False
    spans = []; pos = 0
    for b, t in H: spans.append((pos, pos + len(b), t)); pos += len(b)
    wt = [max([x[1] for x in Wf[a:z]] + [0]) for a, z, _ in spans]
    for i, (a, z, ht) in enumerate(spans):
        t = wt[i]
        if t == 0: continue
        nxt = wt[i + 1] if i + 1 < len(wt) else 0
        if ht == t or ht == 0: continue
        if t == 3 and ht == 2 and nxt == 3: continue
        if Wf[a][0] + ''.join(c for c, _ in Wf[a + 1:z]) in ('yi', 'bu'): continue
        return True
    return False
from pypinyin import lazy_pinyin, Style
from num2words import num2words
DIG = dict(zip('0123456789', '零一二三四五六七八九'))
def cn_num(n):
    n = int(n)
    if n < 10: return DIG[str(n)]
    if n < 20: return '十' + ('' if n == 10 else DIG[str(n % 10)])
    if n < 100: return DIG[str(n // 10)] + '十' + ('' if n % 10 == 0 else DIG[str(n % 10)])
    return ''.join(DIG[c] for c in str(n))
def zh_norm(t):
    t = re.sub(r'(\d+)', lambda m: cn_num(m.group(1)), t)
    return ''.join(lazy_pinyin(re.sub(r'[^一-鿿]', '', t.replace('兒', '儿').replace('儿', '')), style=Style.NORMAL))
def en_norm(t):
    t = re.sub(r"(\d+):00", lambda m: num2words(int(m.group(1))) + " o'clock", t)
    t = re.sub(r"(\d+)(st|nd|rd|th)\b", lambda m: num2words(int(m.group(1)), to='ordinal'), t)
    t = re.sub(r"(\d+)", lambda m: num2words(int(m.group(1))), t)
    HOMO = {'too': 'to', 'two': 'to', 'four': 'for', 'ate': 'eight', 'won': 'one', 'hour': 'our', 'lori': 'lorry', 'wear': 'where', 'their': 'there', 'theyre': 'there', 'sea': 'see', 'eye': 'i', 'right': 'write'}
    ws = re.findall(r"[a-z]+", t.lower().replace('colour', 'color').replace('mum', 'mom'))
    return ''.join(HOMO.get(w, w) for w in ws)
def vi_norm(t):
    t = unicodedata.normalize('NFD', t.lower().replace('đ', 'd')); t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]', '', t)
bad = []
for k, (voice, model, lang, text) in S.items():
    if lang == 'zh':
        outs = [res.get(f'{k}__{n}', '') for n in (0, 1)]
        if f'{k}__0' not in res: continue
        if not all(outs): bad.append((k, lang, text, outs, 'thiếu kết quả')); continue
        want = zh_norm(text); n_syl = len(want)
        def okc(o):
            h = zh_norm(o.split('\n')[0])
            if h == want: return True
            return n_syl >= 14 and difflib.SequenceMatcher(None, h, want).ratio() >= 0.95
        ch = [not okc(o) for o in outs]
        wpy = PYC(text, noi=True); py = [tone_bad(o.split('\n')[-1], wpy) for o in outs]
        if all(ch): bad.append((k, lang, text, outs, 'chữ lệch cả 2 lần'))
        elif all(py): bad.append((k, lang, text, outs, 'thanh điệu lệch cả 2 lần'))
        elif any(ch) or any(py): bad.append((k, lang, text, outs, 'nghi: 1 lần lệch'))
    else:
        o = res.get(f'{k}__0')
        if o is None: continue
        nf = en_norm if lang == 'en' else vi_norm
        r = difflib.SequenceMatcher(None, nf(o), nf(text)).ratio()
        if r < (0.85 if lang == 'en' else 0.8): bad.append((k, lang, text, [o], f'lệch {r:.2f}'))
json.dump(bad, open(f'{K}/asr_bad.json', 'w'), ensure_ascii=False, indent=0)
print(collections.Counter(b[4].split(' 0.')[0].split(' 1')[0] if b[4].startswith('lệch') else b[4] for b in bad), 'tổng đoạn', len(S), 'đã nghe', len({k.split('__')[0] for k in res}))
