# -*- coding: utf-8 -*-
"""Áp các sửa đã được chị Duyên duyệt lên canopy-data.js SAU khi chạy build_canopy.py.
Chạy được nhiều lần: chỗ nào đã sửa thì bỏ qua. canopy-data.js do build_canopy.py sinh ra, nên mọi sửa tay đặt ở đây để không mất khi dựng lại.
    python3 cong-cu/sau_build.py            (chạy ở gốc kho)
1) pinyin 一月: yí yuè -> yīyuè (chị duyệt 17/12/2026, CC-CEDICT)
2) 5 câu truyện tiếng Trung đang nói Xiaomei trong khi lời Anh nói Leo: đổi chữ, pinyin và giọng sang Leo (chị chọn 18/12/2026)
2b) hình đại diện người nói Xiaomei -> Leo ở bản Trung của ngày 1, 3, 11, 13, 37 cho khớp bản Anh
3) tranh cảnh Unit 1 (ngày 5–12) thay tranh nền chung ls_class.webp (chị duyệt 18/12/2026, trần 0,50 USD)"""
import json, os, hashlib, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'canopy-data.js')
s = open(P, encoding='utf8').read(); i = s.index('window.SD=') + 10
SD, n = json.JSONDecoder().raw_decode(s[i:]); head, tail = s[:i], s[i + n:]
stat = {'yiyue': 0, 'ten_leo': 0, 'who_leo': 0, 'yi_thu': 0, 'tranh': 0}
def fid(t): return 'zh_' + hashlib.md5(('zh:' + t).encode()).hexdigest()[:10]
def has(p):
    if not os.path.exists(os.path.join(ROOT, p)): sys.exit('Thiếu file ' + p)
# ---- 1) 一月
def walk(o, f):
    if isinstance(o, dict):
        f(o)
        for v in list(o.values()): walk(v, f)
    elif isinstance(o, list):
        for v in o: walk(v, f)
def yiyue(o):
    if o.get('zh') == '一月' and o.get('py') == 'yí yuè': o['py'] = 'yīyuè'; stat['yiyue'] += 1
    for k, v in list(o.items()):
        if isinstance(v, str) and 'Yí yuè, èryuè' in v: o[k] = v.replace('Yí yuè, èryuè', 'Yīyuè, èryuè'); stat['yiyue'] += 1
walk(SD, yiyue)
# ---- 2) Xiaomei -> Leo
CAU = ['Xiaomei，你好！这是我的朋友Bông。', '星期一？老师好！大家好！星期二，我去见我的朋友Xiaomei。', '太好了！星期天见，Xiaomei！',
       '周末，Bông和Xiaomei在游泳池边玩。星期天，他们去看猴子。太好了！', 'Xiaomei，告诉我今天几月几号。']
MOI = {c: c.replace('Xiaomei', 'Leo') for c in CAU}
for c, m in MOI.items(): has(f'tai-nguyen/cp/giong/{fid(m)}.mp3')
def ten(o):
    z = o.get('zh')
    if z in MOI:
        o['zh'] = MOI[z]
        if o.get('py'): o['py'] = o['py'].replace('Xiaomei', 'Leo')
        o['a_zh'] = f'tai-nguyen/cp/giong/{fid(MOI[z])}.mp3'; stat['ten_leo'] += 1
walk(SD, ten)
def ten_map(o):                      # bảng chữ -> file giọng: "zh:<câu>": đường dẫn
    for c, m in MOI.items():
        if 'zh:' + c in o:
            o.pop('zh:' + c); o['zh:' + m] = f'tai-nguyen/cp/giong/{fid(m)}.mp3'; stat['ten_leo'] += 1
walk(SD, ten_map)
# ---- 2b) hình đại diện người nói: bản Trung còn who='xiaomei' trong khi bản Anh của cùng truyện là 'leo' (ngày 1, 3, 11, 13, 37)
for d in (1, 3, 11, 13, 37):
    for st in SD['days'][str(d)]['steps']:
        if st.get('type') != 'truyen' or not st.get('scenes_zh'): continue
        if not any(x.get('who') == 'leo' for x in st.get('scenes_en', [])): sys.exit(f'ngày {d}: bản Anh không có Leo, không đổi who')
        for x in st['scenes_zh']:
            if x.get('who') == 'xiaomei': x['who'] = 'leo'; stat['who_leo'] += 1
if 'leo' not in SD['who']: sys.exit('SD.who thiếu leo')
# ---- 2c) pinyin tên thứ: 星期一 viết xīngqīyī (CC-CEDICT: Xing1 qi1 yi1); dữ liệu web có 2 chỗ "Xīngqīyí" (trước 到, 下午). Chỉ sửa chữ pinyin, không đụng giọng
import re as _re
def yi_thu(o):
    for k, v in list(o.items()):
        if isinstance(v, str) and _re.search(r'[Xx]īngqīyí', v):
            o[k] = _re.sub(r'([Xx])īngqīyí', r'\1īngqīyī', v); stat['yi_thu'] += 1
walk(SD, yi_thu)
# ---- 3) tranh cảnh
DIR = 'tai-nguyen/canh/u1/sc_'
IMG = {5: {'scenes': 'A1 A2 A3'}, 6: {'scenes': 'A4 A5 A6 A8'}, 7: {'scenes': 'A9 A9 B2 B3 B4'}, 8: {'scenes': 'R1 R5 B7 B8'},
       9: {'scenes': 'R3 R2 R4 C3'}, 10: {'scenes_en': 'C4 A7 C6', 'scenes_zh': 'C4 A7'},
       11: {'scenes_en': 'A1 R1 R5 R3 R2 R4', 'scenes_zh': 'A1 A1 R1 R5 R3 R2 R4'}, 12: {'scenes': 'A1 R1 R5 B3 B4 R3 R2 R4'}}
for d, spec in IMG.items():
    st = [x for x in SD['days'][str(d)]['steps'] if x['type'] == 'truyen'] if isinstance(SD['days'], dict) and str(d) in SD['days'] else None
    if st is None: sys.exit(f'không thấy ngày {d}')
    st = st[0]
    for key, cells in spec.items():
        cells = cells.split(); sc = st[key]
        if len(sc) != len(cells): sys.exit(f'ngày {d} {key}: {len(sc)} cảnh nhưng {len(cells)} tranh')
        for x, c in zip(sc, cells):
            p = f'{DIR}{c}.webp'; has(p)
            if x['img'] != p: x['img'] = p; stat['tranh'] += 1
open(P, 'w', encoding='utf8').write(head + json.dumps(SD, ensure_ascii=False, separators=(',', ':')) + tail)
print('đã áp:', stat)
