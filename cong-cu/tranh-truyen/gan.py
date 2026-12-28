# -*- coding: utf-8 -*-
"""Gắn tranh truyện (canh.txt), tranh từ (tu.txt) và giọng còn thiếu vào dữ liệu web học. Gọi từ cong-cu/sau_build.py; web dạy lấy lại tranh qua bo_do.js.
Truyện b.0, b.1 = truyện của hai ngày web trước buổi b (ngay.json)."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); D = 'tai-nguyen/canh/'
RIENG = {'on', 'sun', 'how old', 'how many', 'older', 'like'}   # trước đây dùng chung hình với từ khác
def tep(k): return D + (k if k[:3] == 'u1/' else 'tr/' + k.replace('/', '-').replace('.', '_') if k[:3] != 'tu/' else k) + '.webp'
def truyen():
    T, k = {}, None
    for l in open(os.path.join(H, 'canh.txt'), encoding='utf8'):
        if l[:3] == '## ': k = l[3:].strip(); T[k] = {}
        elif l[:3] in ('E: ', 'Z: '): T[k][l[0]] = [x if '/' in x else f'{k}/{x}' for x in l[3:].split()]
    return T
def tu():
    R = {}
    for l in open(os.path.join(H, 'tu.txt'), encoding='utf8'):
        m = re.match(r'^(.+?) = (\w+): ', l)
        if m and l[0] != '#':
            for w in m[1].split(';'): R[w.strip()] = 'tu/' + m[2]
    return R
def ap(SD, stat, G, fidl, has):
    NG = json.load(open(os.path.join(H, 'ngay.json'))); D_ = SD['days']; W = tu(); n = {'canh': 0, 'tu': 0, 'giong': 0}
    for k, t in truyen().items():
        st = [x for x in D_[str(NG[k])]['steps'] if x['type'] == 'truyen'][0]; gop = 'scenes' in st and not st.get('scenes_en')
        for l, key in (('E', 'scenes_en'), ('Z', 'scenes_zh')):
            sc = [x for x in (st['scenes'] if gop else st[key]) if x['en' if l == 'E' else 'zh']]
            if gop and l == 'Z': continue
            if len(sc) != len(t[l]): raise SystemExit(f'{k} {l}: {len(sc)} cảnh, {len(t[l])} tranh')
            for x, c in zip(sc, t[l]):
                has(tep(c)); n['canh'] += x['img'] != tep(c); x['img'] = tep(c)
    def di(o, loai):
        if isinstance(o, list):
            for v in o: di(v, loai)
        elif isinstance(o, dict):
            loai = o['type'] if isinstance(o.get('type'), str) else loai
            if loai != 'truyen' and 'img' in o and not o['img'] and o.get('en') in W: has(tep(W[o['en']])); o['img'] = tep(W[o['en']]); n['tu'] += 1
            if loai in ('the', 'nen', 'goi') and o.get('en') in RIENG and o.get('img') and o['img'] != tep(W[o['en']]): has(tep(W[o['en']])); o['img'] = tep(W[o['en']]); n['tu'] += 1
            if 'a_zh' in o and o.get('zh') and not o['a_zh']:
                p = G + fidl('zh', o['zh']) + '.mp3'; has(p); o['a_zh'] = p; n['giong'] += 1; SD['aumap']['zh:' + o['zh']] = p
            for v in o.values(): di(v, loai)
    di(D_, ''); stat.update(n)
