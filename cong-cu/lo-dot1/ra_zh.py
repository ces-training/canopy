"""Rà tiếng Trung: (1) tra từ điển tự động CC-CEDICT + jieba + pypinyin, (2) người rà độc lập là model Gemini (khác hãng với Claude).
Khoá Gemini chỉ đọc từ biến môi trường. python3 -I ra_zh.py [tu_dong|llm|llm2]"""
import sys, json, re, time, concurrent.futures as cf
sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1/tools')
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
D = json.load(open(f'{K}/danh_sach_giong_moi.json', encoding='utf8'))
lines = sorted(set(D['zh']) | set(D['thay_zh']) | set(D['emb_zh']))
mode = sys.argv[1] if len(sys.argv) > 1 else 'tu_dong'
CJK = re.compile(r'[一-鿿]')

if mode == 'tu_dong':
    import jieba, pypinyin
    from pycccedict.cccedict import CcCedict
    jieba.setLogLevel(60)
    c = CcCedict()
    RISK = set('了得的地数行长好重还着为都会发只觉给干没教调差传参朝乐间将切少看和中种便处假空相省量')
    NUM = '一二两三四五六七八九十几'
    out = {}
    cache = {}

    def entry(w):
        if w not in cache:
            try:
                x = c.get_entry(w)
                e = [x] if x else []
            except Exception:
                e = None
            cache[w] = e or []
        return cache[w]
    for t in lines:
        info = {'ky_la': [], 'da_am': [], 'luong_tu': [], 'hai_ba': []}
        toks = [x for x in jieba.cut(t) if CJK.search(x)]
        for w in toks:
            if not entry(w) and not all(entry(ch) for ch in w):
                info['ky_la'].append(w)       # từ không có trong CC-CEDICT và có chữ lẻ cũng không tra được
        py = pypinyin.pinyin(t, style=pypinyin.Style.TONE, heteronym=False)
        flat = []
        for ch, p in zip([x for x in t], pypinyin.pinyin(t, style=pypinyin.Style.TONE, errors=lambda x: list(x))):
            pass
        for m in re.finditer(r'[一-鿿]', t):
            ch = m.group(0)
            if ch in RISK and len(pypinyin.pinyin(ch, heteronym=True)[0]) > 1:
                ctx = t[max(0, m.start() - 2):m.end() + 2]
                info['da_am'].append(f'{ch}({"/".join(pypinyin.pinyin(ch, style=pypinyin.Style.TONE, heteronym=True)[0])}) trong "{ctx}" → {"".join(pypinyin.lazy_pinyin(ctx, style=pypinyin.Style.TONE))}')
        for m in re.finditer(r'([一二两三四五六七八九十几])([个只条张本支辆朵碗杯件双把])([一-鿿]{1,3})', t):
            n, cl, noun = m.groups()
            if n == '二' and cl in '个只条张本支辆朵碗杯件双把':
                info['hai_ba'].append(f'"{m.group(0)}": 二 + lượng từ thường đọc 两')
            ew = None
            for L in (2, 1):
                for e in entry(noun[:L]):
                    ew = e
                    break
                if ew: break
            if ew:
                cls = [d for d in ew.get('definitions', []) if d.startswith('CL:')]
                if cls and cl != '个' and not any(cl in d for d in cls):
                    info['luong_tu'].append(f'"{m.group(0)}": CC-CEDICT {noun[:L]} {cls[0]} (không thấy {cl})')
        info['pinyin_may'] = ' '.join(pypinyin.lazy_pinyin(t, style=pypinyin.Style.TONE, errors=lambda x: [x]))
        out[t] = info
    json.dump(out, open(f'{K}/zh_ra_tu_dong.json', 'w'), ensure_ascii=False, indent=0)
    print('câu', len(out), '| có từ lạ', sum(1 for v in out.values() if v['ky_la']), '| có đa âm', sum(1 for v in out.values() if v['da_am']),
          '| nghi lượng từ', sum(1 for v in out.values() if v['luong_tu'] or v['hai_ba']))
    sys.exit()

from gem_common import call
MODEL = 'gemini-3.8-flash' if mode == 'llm' else 'gemini-3.1-pro-preview'
SRC = lines
if mode == 'llm2':   # lượt thứ hai (model mạnh hơn) chỉ cho câu lượt 1 gắn cờ
    prev = json.load(open(f'{K}/zh_ra_llm.json', encoding='utf8'))
    SRC = [t for t in lines if prev.get(t, {}).get('verdict', 'ok') != 'ok']
PROMPT = ("You are a native Mandarin teacher in a mainland-China primary school, now teaching Putonghua to 7-10 year-old Vietnamese children "
          "(YCT level 1-2, very simple Chinese). Below are numbered lines that will be read aloud by a text-to-speech voice in a children's lesson: "
          "story narration, short dialogue, questions and answers, single words and short phrases. The names Anna, Leo, Bông, Xiaomei are kept in Latin letters on purpose. "
          "Some lines are fragments of a longer sentence split across screens (a trailing dash or a trailing particle) - mention it only if the fragment would sound wrong when read alone. "
          "Check each line for: wrong or unnatural wording, grammar errors, wrong measure word (两 vs 二, 个/只/条...), omission or wrong use of 是/了/吗/呢, "
          "unnatural register for children, and anything a TTS voice might read wrongly (polyphonic characters). "
          "Reply ONLY with a JSON array, one object per line: {\"i\": number, \"verdict\": \"ok\"|\"fix\"|\"unnatural\"|\"optional\", \"fix\": \"corrected Chinese line or empty\", \"reason\": \"one short sentence in English, empty if ok\"}. "
          "Use \"fix\" only for real errors, \"unnatural\" if grammatical but a native teacher would not say it to children, \"optional\" for a minor stylistic choice. Be strict but do not invent problems.\n\nLINES:\n")
res = {}


def work(batch):
    body = {'contents': [{'role': 'user', 'parts': [{'text': PROMPT + '\n'.join(f'{i}. {t}' for i, t in batch)}]}],
            'generationConfig': {'temperature': 0, 'responseMimeType': 'application/json'}}
    for tr in range(3):
        try:
            r = call('POST', f'models/{MODEL}:generateContent', body, timeout=600)
            txt = r['candidates'][0]['content']['parts'][0]['text']
            arr = json.loads(txt)
            return batch, arr, r.get('usageMetadata', {})
        except Exception as e:
            err = str(e)[:200]; time.sleep(5)
    return batch, None, {'error': err}


batches = []
idx = list(enumerate(SRC))
for i in range(0, len(idx), 45):
    batches.append(idx[i:i + 45])
tok_in = tok_out = 0
with cf.ThreadPoolExecutor(4) as ex:
    for batch, arr, u in ex.map(work, batches):
        if arr is None:
            print('LỖI lô', batch[0][0], u); continue
        tok_in += u.get('promptTokenCount', 0); tok_out += u.get('candidatesTokenCount', 0) + u.get('thoughtsTokenCount', 0)
        by = {a.get('i'): a for a in arr if isinstance(a, dict)}
        for i, t in batch:
            a = by.get(i)
            res[t] = {'verdict': a.get('verdict', '?'), 'fix': a.get('fix', ''), 'reason': a.get('reason', '')} if a else {'verdict': '?', 'fix': '', 'reason': 'không có trả lời'}
fn = f'{K}/zh_ra_llm.json' if mode == 'llm' else f'{K}/zh_ra_llm2.json'
json.dump(res, open(fn, 'w'), ensure_ascii=False, indent=0)
import collections
print(mode, MODEL, 'câu', len(res), collections.Counter(v['verdict'] for v in res.values()), '| token vào', tok_in, 'ra', tok_out)
