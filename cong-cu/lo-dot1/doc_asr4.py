import sys, json, re, unicodedata, difflib, os, collections
sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu/canopy-dot1/tools'); sys.path.insert(0, '/home/claude/seedling-repo/chuong-trinh/cong-cu')
from gem_common import call, find_key
from pinyin_chuan import py as PYC
K = '/tmp/claude-0/s/472068799818/scratchpad/kehoach'
S = json.load(open(f'{K}/seg_list.json'))['segs']; keys = json.load(open(f'{K}/redo2_keys.json'))
names = [l.split()[1] for l in open(f'{K}/lo_asr4_ten.txt') if l.startswith('BATCH')]
res = {}
for name in names:
    r = call('GET', name, timeout=900); items = find_key(r, 'inlinedResponses') or []
    while isinstance(items, dict): items = find_key(items, 'inlinedResponses') or []
    for it in items:
        try: t = it['response']['candidates'][0]['content']['parts'][0]['text'].strip()
        except Exception: t = ''
        res[it['metadata']['key']] = t
json.dump(res, open(f'{K}/asr4_raw.json', 'w'), ensure_ascii=False, indent=0)
src = open(f'{K}/doc_asr_giong.py').read(); exec(src[src.index('def nz'):src.index('bad = []')])
out = {}
for k in keys:
    lang, text = S[k][2], S[k][3]
    for t in 'abcd':
        nm = f'{k}__r2{t}'; o = res.get(nm)
        if o is None: continue
        if lang == 'zh':
            want = zh_norm(text); h = zh_norm(o.split('\n')[0]); ok = h == want
            tb = tone_bad(o.split('\n')[-1], PYC(text, noi=True)); v = 'OK' if ok and not tb else ('CHU' if not ok else 'THANH')
        else:
            r_ = difflib.SequenceMatcher(None, en_norm(o), en_norm(text)).ratio(); v = 'OK' if r_ >= 0.85 else f'LECH{r_:.2f}'
        out[nm] = (v, o.split('\n')[0][:30])
json.dump(out, open(f'{K}/asr4_ket_qua.json', 'w'), ensure_ascii=False, indent=0)
for k in keys:
    print(S[k][3], {t: out.get(f'{k}__r2{t}') for t in 'abcd'})
