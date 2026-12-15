import sys, json, re, unicodedata, difflib, os, collections
sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1/tools'); sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu')
from gem_common import call, find_key
from pinyin_chuan import py as PYC
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
S = json.load(open(f'{K}/seg_list.json'))['segs']; C = json.load(open(f'{K}/con_nghi.json'))
names = [l.split()[1] for l in open(f'{K}/lo_asr3_ten.txt') if l.startswith('BATCH')]
res = {}
for name in names:
    r = call('GET', name, timeout=900); items = find_key(r, 'inlinedResponses') or []
    while isinstance(items, dict): items = find_key(items, 'inlinedResponses') or []
    for it in items:
        resp = it.get('response') or {}
        try: t = resp['candidates'][0]['content']['parts'][0]['text'].strip()
        except Exception: t = ''
        res[it['metadata']['key']] = t
json.dump(res, open(f'{K}/asr3_raw.json', 'w'), ensure_ascii=False, indent=0)
src = open(f'{K}/doc_asr_giong.py').read()
a = src.index('def nz'); b = src.index('bad = []')
exec(src[a:b])
out = {}
for k in C['con_nghi'] + C['ngoai_ds']:
    voice, model, lang, text = S[k]; row = {}
    for tag in 'ab':
        o = res.get(f'{k}__{tag}')
        if o is None: continue
        if lang == 'zh':
            want = zh_norm(text); h = zh_norm(o.split('\n')[0]); ok = h == want or (len(want) >= 14 and difflib.SequenceMatcher(None, h, want).ratio() >= 0.95)
            tb = tone_bad(o.split('\n')[-1], PYC(text, noi=True)); row[tag] = ('OK' if ok and not tb else ('CHU' if not ok else 'THANH'), o.split('\n')[0][:40])
        else:
            nf = en_norm if lang == 'en' else vi_norm
            r_ = difflib.SequenceMatcher(None, nf(o), nf(text)).ratio(); row[tag] = ('OK' if r_ >= (0.85 if lang == 'en' else 0.8) else f'LECH{r_:.2f}', o[:40])
    out[k] = row
json.dump(out, open(f'{K}/asr3_ket_qua.json', 'w'), ensure_ascii=False, indent=0)
cnt = collections.Counter((r.get('a', ('-',))[0] == 'OK', r.get('b', ('-',))[0] == 'OK') for r in out.values())
print('(gốc đạt, làm lại đạt):', cnt)
for k, r in out.items():
    if not any(v[0] == 'OK' for v in r.values()): print(S[k][2], S[k][3][:40], '=>', {t: v for t, v in r.items()})
